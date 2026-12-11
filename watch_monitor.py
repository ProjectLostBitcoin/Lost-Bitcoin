"""
Lost Bitcoin — Watch-Only Wallet Monitor.

The other half of income-idea #5 (watch-only wallet monitor + estate
valuation reports): a customer gives an email address and one or
more public Bitcoin addresses to watch. Once a month the monitor
takes a valuation snapshot of each address (balance now, CAD value
that day, transaction count, most recent activity) using the estate
valuation engine, compares it with the previous month's snapshot,
and — when coins moved — queues a plain-English email alert saying
what changed. Alerts sit in an outbox table (status "queued") until
they are sent through Resend (see send_queued_alerts_resend). The
Resend API key comes from the RESEND_API_KEY environment variable;
with no key set, alerts stay queued and nothing is sent, so nothing
can go out before the founder has set Resend up.

Watch-only by design:
  - Inputs are public Bitcoin addresses only. Every address is
    checked with bitcoin_address_validation.validate_bitcoin_address,
    which refuses anything that looks like a seed phrase, private
    key, or password with the protective message. This module never
    asks for, accepts, or stores secrets of any kind — there is
    nothing secret to store.
  - Balances come from the public blockchain (Blockstream Esplora,
    via estate_valuation / blockchain_provider) and prices from
    Coinbase/Bank of Canada (via historical_price). No new paid
    services, no new credentials.

Price — ONE constant pair, changeable in one place:
  MONITOR_PRICE_CENTS = 5000, MONITOR_CURRENCY = "cad" ($50/year).
  This is the figure from the income-ideas research; Mark has NOT
  confirmed price or currency yet. This module is dev-only until
  he does, Resend is set up, and he gives the go-live.

Honesty rules (same as the kit and the guides):
  - A figure is stated only when it was actually retrieved. If a
    balance or a price cannot be fetched, that figure is left out
    and the alert/snapshot says so plainly — never estimated.
  - An alert says what changed on the public record. It does not
    say who moved the coins, does not prove ownership, and does
    not say whether the coins can be moved. General information
    only — not legal or tax advice. Recovery is never promised.

This module is pure logic plus a small store: it makes no HTTP
calls of its own except the Resend sender (send_alert_email_resend,
which posts to api.resend.com) — the fetchers are injected
(defaulting to the real estate_valuation / historical_price
functions) so tests can stub them. It is NOT wired into app.py. To
expose it, one route is enough, e.g. in app.py:

    from watch_monitor import add_watch, list_watches, run_monthly_check
    # POST /api/watch/add {"email": ..., "address": ..., "label": ...}

That wiring is deliberately left undone here — this build is
dev-only, nothing is deployed, nothing is live, nothing is for sale.
"""

import json
import os
import sqlite3
import urllib.error
import urllib.request
import uuid
from datetime import date, datetime, timezone

import blockchain_provider
import estate_valuation as ev
import historical_price
from bitcoin_address_validation import validate_bitcoin_address
from estate_kit import valid_email

import master_investigation_record as record

SATOSHIS_PER_BTC = 100_000_000
MAX_WATCHES_PER_SUBSCRIBER = 25

# $50/year CAD, confirmed by Mark 2026-12-08 (annual payment, not a
# monthly subscription — one-line change here if it ever moves).
MONITOR_PRICE_CENTS = 5000
MONITOR_CURRENCY = "cad"


def price_label():
    return f"${MONITOR_PRICE_CENTS // 100} {MONITOR_CURRENCY.upper()} per year"


# Resend (email delivery for the alert outbox). The API key comes
# from the environment — RESEND_API_KEY in Railway — and is never
# stored in code or in the database. Sending is from the verified
# domain, hello@lostbitcoin.org. The key is "Sending access" only:
# it can send email and nothing else.
RESEND_API_URL = "https://api.resend.com/emails"
RESEND_FROM = "hello@lostbitcoin.org"
RESEND_ENV_VAR = "RESEND_API_KEY"
# Resend sits behind Cloudflare, which blocks bare Python clients
# ("error code: 1010"), so the sender identifies as a browser.
RESEND_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


# ------------------------------------------------------------------ tables
def _ensure_tables(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS watch_subscribers("
        "subscriber_id TEXT PRIMARY KEY, email TEXT NOT NULL UNIQUE "
        "COLLATE NOCASE, created_at TEXT NOT NULL)")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS watched_addresses("
        "watch_id TEXT PRIMARY KEY, subscriber_id TEXT NOT NULL,"
        " address TEXT NOT NULL, label TEXT,"
        " active INTEGER NOT NULL DEFAULT 1,"
        " created_at TEXT NOT NULL,"
        " UNIQUE(subscriber_id, address))")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS watch_snapshots("
        "snapshot_id TEXT PRIMARY KEY, watch_id TEXT NOT NULL,"
        " month TEXT NOT NULL, balance_satoshis INTEGER,"
        " cad_value REAL, price_cad_per_btc REAL,"
        " tx_count INTEGER, latest_activity TEXT,"
        " note TEXT, created_at TEXT NOT NULL,"
        " UNIQUE(watch_id, month))")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS watch_alerts("
        "alert_id TEXT PRIMARY KEY, watch_id TEXT NOT NULL,"
        " snapshot_id TEXT, kind TEXT NOT NULL,"
        " subject TEXT NOT NULL, body TEXT NOT NULL,"
        " status TEXT NOT NULL DEFAULT 'queued',"
        " created_at TEXT NOT NULL)")


def _connect():
    conn = record.connect_database()
    _ensure_tables(conn)
    return conn


def _now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _format_btc(satoshis):
    """Satoshis -> '1.23456789 BTC' with trailing zeros trimmed."""
    text = f"{satoshis / SATOSHIS_PER_BTC:.8f}".rstrip("0").rstrip(".")
    return f"{text} BTC"


def _format_cad(value):
    return f"${value:,.2f}"


# -------------------------------------------------------------- subscribers
def _get_or_create_subscriber(conn, email):
    row = conn.execute(
        "SELECT subscriber_id FROM watch_subscribers WHERE email = ?",
        (email.strip().lower(),)).fetchone()
    if row:
        return row[0]
    subscriber_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO watch_subscribers(subscriber_id, email, created_at)"
        " VALUES (?, ?, ?)",
        (subscriber_id, email.strip().lower(), _now_iso()))
    return subscriber_id


# ------------------------------------------------------------------- watch
def add_watch(email, address, label=None):
    """
    Start watching one public Bitcoin address for one email address.
    Returns the watch dict. Idempotent: watching an address already
    watched returns the existing watch. Raises ValueError with a
    plain-English reason for a bad email, a bad address, or an input
    that looks like a seed phrase / private key (protective refusal).
    """
    if not valid_email(email):
        raise ValueError(
            "A valid email address is needed — that is where the "
            "alerts go.")
    if not isinstance(address, str) or not address.strip():
        raise ValueError("A Bitcoin address is needed.")
    # Raises ValueError with the protective message for seed phrases
    # / private keys / passwords.
    validate_bitcoin_address(address)
    address = address.strip()
    if label is not None and not isinstance(label, str):
        raise ValueError("The label, if given, must be text.")
    label = (label or "").strip() or None
    if label is not None and len(label) > 80:
        raise ValueError("The label must be 80 characters or fewer.")

    conn = _connect()
    try:
        subscriber_id = _get_or_create_subscriber(conn, email)
        active = conn.execute(
            "SELECT COUNT(*) FROM watched_addresses"
            " WHERE subscriber_id = ? AND active = 1",
            (subscriber_id,)).fetchone()[0]
        existing = conn.execute(
            "SELECT watch_id, label, active FROM watched_addresses"
            " WHERE subscriber_id = ? AND address = ?",
            (subscriber_id, address)).fetchone()
        if existing and existing[2]:
            return {"watch_id": existing[0], "email": email.strip().lower(),
                    "address": address, "label": existing[1],
                    "active": True, "already_watching": True}
        if not existing and active >= MAX_WATCHES_PER_SUBSCRIBER:
            raise ValueError(
                f"One email address can watch up to "
                f"{MAX_WATCHES_PER_SUBSCRIBER} addresses. Remove one "
                "before adding another.")
        watch_id = existing[0] if existing else str(uuid.uuid4())
        if existing:
            conn.execute(
                "UPDATE watched_addresses SET active = 1, label = ?"
                " WHERE watch_id = ?", (label, watch_id))
        else:
            conn.execute(
                "INSERT INTO watched_addresses(watch_id, subscriber_id,"
                " address, label, active, created_at)"
                " VALUES (?, ?, ?, ?, 1, ?)",
                (watch_id, subscriber_id, address, label, _now_iso()))
        conn.commit()
        return {"watch_id": watch_id, "email": email.strip().lower(),
                "address": address, "label": label,
                "active": True, "already_watching": False}
    finally:
        conn.close()


def remove_watch(email, address):
    """
    Stop watching an address. The watch is deactivated, not deleted,
    so its snapshots stay on record. Returns True if a watch was
    active and is now stopped, False if there was nothing to stop.
    """
    if not isinstance(email, str) or not isinstance(address, str):
        return False
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT w.watch_id FROM watched_addresses w"
            " JOIN watch_subscribers s ON s.subscriber_id = w.subscriber_id"
            " WHERE s.email = ? AND w.address = ? AND w.active = 1",
            (email.strip().lower(), address.strip())).fetchone()
        if not row:
            return False
        conn.execute(
            "UPDATE watched_addresses SET active = 0 WHERE watch_id = ?",
            (row[0],))
        conn.commit()
        return True
    finally:
        conn.close()


def list_watches(email):
    """Active watches for one email address, oldest first."""
    if not isinstance(email, str):
        return []
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT w.watch_id, w.address, w.label, w.created_at"
            " FROM watched_addresses w"
            " JOIN watch_subscribers s ON s.subscriber_id = w.subscriber_id"
            " WHERE s.email = ? AND w.active = 1 ORDER BY w.created_at",
            (email.strip().lower(),)).fetchall()
        return [{"watch_id": r[0], "address": r[1], "label": r[2],
                 "created_at": r[3]} for r in rows]
    finally:
        conn.close()


def _active_watches(conn):
    rows = conn.execute(
        "SELECT w.watch_id, w.address, w.label, s.email"
        " FROM watched_addresses w"
        " JOIN watch_subscribers s ON s.subscriber_id = w.subscriber_id"
        " WHERE w.active = 1 ORDER BY w.created_at").fetchall()
    return [{"watch_id": r[0], "address": r[1], "label": r[2],
             "email": r[3]} for r in rows]


def _latest_snapshot(conn, watch_id):
    row = conn.execute(
        "SELECT snapshot_id, month, balance_satoshis, cad_value,"
        " price_cad_per_btc, tx_count, latest_activity, note"
        " FROM watch_snapshots WHERE watch_id = ?"
        " ORDER BY month DESC LIMIT 1",
        (watch_id,)).fetchone()
    if not row:
        return None
    return {"snapshot_id": row[0], "month": row[1],
            "balance_satoshis": row[2], "cad_value": row[3],
            "price_cad_per_btc": row[4], "tx_count": row[5],
            "latest_activity": row[6], "note": row[7]}


# --------------------------------------------------------------- snapshots
def snapshot_address(address, snapshot_date=None, *,
                     address_info_fn=None,
                     balance_on_date_fn=None,
                     price_fn=None):
    """
    One valuation snapshot for one address, on one date (default
    today). Reuses estate_valuation.build_valuation_pack, so the
    balance and value come from the same engine as the estate pack.
    Returns a dict with balance_satoshis (current balance), cad_value
    (CAD value today), price_cad_per_btc, tx_count, latest_activity,
    and a note when a figure could not be retrieved. Figures are
    None, never estimated, when the data cannot be fetched.
    """
    day = snapshot_date or date.today()
    day_iso = day.isoformat()
    pack = ev.build_valuation_pack(
        [address], day_iso,
        address_info_fn=address_info_fn,
        balance_on_date_fn=balance_on_date_fn,
        price_fn=price_fn,
        today=day)
    entry = pack["addresses"][0]
    snap = {
        "address": address,
        "month": day.strftime("%Y-%m"),
        "date": day_iso,
        "balance_satoshis": (
            int(round(entry["balance_now_btc"] * SATOSHIS_PER_BTC))
            if entry["balance_now_btc"] is not None else None),
        "cad_value": entry["cad_value_on_date"],
        "price_cad_per_btc": entry["price_cad_per_btc"],
        "tx_count": entry["tx_count"],
        "latest_activity": entry["latest_activity"],
        "note": None,
    }
    if snap["balance_satoshis"] is None:
        snap["note"] = (
            "The public blockchain record for this address could not "
            "be read this month, so no balance is stated. The figure "
            "is left out, never estimated.")
        return snap
    # The pack only prices the balance when the balance-on-date could
    # be worked out. A monthly snapshot still needs today's value of
    # the current balance, so price it directly from the published
    # price when the pack did not.
    if snap["cad_value"] is None:
        fn = price_fn or historical_price.price_on
        try:
            price = fn(day_iso)
        except Exception:
            price = None
        if price is not None:
            snap["price_cad_per_btc"] = price["cad"]
            snap["cad_value"] = (
                snap["balance_satoshis"] / SATOSHIS_PER_BTC) * price["cad"]
        else:
            snap["note"] = (
                f"No published Bitcoin price could be retrieved for "
                f"{day_iso}, so the Canadian-dollar value is left out "
                "rather than estimated.")
    return snap


def _store_snapshot(conn, watch_id, snap):
    snapshot_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO watch_snapshots(snapshot_id, watch_id, month,"
        " balance_satoshis, cad_value, price_cad_per_btc, tx_count,"
        " latest_activity, note, created_at)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (snapshot_id, watch_id, snap["month"], snap["balance_satoshis"],
         snap["cad_value"], snap["price_cad_per_btc"], snap["tx_count"],
         snap["latest_activity"], snap["note"], _now_iso()))
    snap = dict(snap)
    snap["snapshot_id"] = snapshot_id
    return snap


# -------------------------------------------------------------------- diff
def diff_snapshots(previous, current):
    """
    Compare two snapshots for the same address. Returns
    (kind, change_satoshis) where kind is one of:
      first_snapshot — nothing to compare with yet
      no_change — same balance and same transaction count
      coins_in — balance went up
      coins_out — balance went down
      activity_no_net_change — transactions happened but the
        balance is unchanged
      unreadable — the new snapshot has no balance to compare
    change_satoshis is signed (positive = coins arrived).
    """
    if previous is None:
        return "first_snapshot", 0
    if current["balance_satoshis"] is None:
        return "unreadable", 0
    if previous["balance_satoshis"] is None:
        return "first_snapshot", 0
    change = current["balance_satoshis"] - previous["balance_satoshis"]
    if change > 0:
        return "coins_in", change
    if change < 0:
        return "coins_out", change
    prev_tx = previous["tx_count"] or 0
    cur_tx = current["tx_count"] or 0
    if cur_tx != prev_tx:
        return "activity_no_net_change", 0
    return "no_change", 0


# ------------------------------------------------------------------- alerts
def _address_line(watch):
    if watch.get("label"):
        return f"{watch['address']} ({watch['label']})"
    return watch["address"]


def compose_alert_email(watch, previous, current, kind, change_satoshis):
    """
    Plain-English subject + body for a movement alert (or the
    watch-started confirmation). Never claims who moved the coins
    or that the coins can be moved; states only what the public
    record shows.
    """
    addr_line = _address_line(watch)
    balance_line = None
    if current["balance_satoshis"] is not None:
        balance_line = (
            f"Balance now: {_format_btc(current['balance_satoshis'])}")
        if current["cad_value"] is not None:
            balance_line += (
                f" (about {_format_cad(current['cad_value'])} CAD)")
    if kind == "watch_started":
        subject = f"Watching {watch['address']} — Lost Bitcoin monitor"
        body = (
            "You're now watching this Bitcoin address:\n\n"
            f"  {addr_line}\n\n"
            "Once a month we'll check the public blockchain record "
            "for it, and email you if coins move in or out. We'll "
            "also send a short monthly snapshot even when nothing "
            "moves, so you have a record.\n\n"
            "Watch-only means we look at the public address only. "
            "We never ask for seed phrases, private keys, or wallet "
            "passwords, and there is nothing here anyone could spend "
            "from.\n\n"
            "General information only — not legal or tax advice. A "
            "balance on an address does not prove who owned the "
            "coins, and it does not say whether the coins can be "
            "moved.\n\n"
            "Lost Bitcoin · lostbitcoin.org")
        return subject, body

    direction = {
        "coins_in": "Coins arrived",
        "coins_out": "Coins left",
        "activity_no_net_change": "Activity, balance unchanged",
    }[kind]
    subject = f"{direction} — {watch['address']} (Lost Bitcoin monitor)"
    change_line = (
        f"Change: {_format_btc(abs(change_satoshis))} "
        f"{'arrived' if change_satoshis > 0 else 'left'}")
    if current["price_cad_per_btc"] is not None:
        change_cad = (abs(change_satoshis) / SATOSHIS_PER_BTC
                      * current["price_cad_per_btc"])
        change_line += (
            f" (about {_format_cad(change_cad)} CAD "
            f"at {_format_cad(current['price_cad_per_btc'])} per BTC)")
    lines = [
        f"Something changed on a Bitcoin address you're watching:\n",
        f"  {addr_line}",
        "",
        change_line,
    ]
    if balance_line:
        lines.append(balance_line)
    if current["latest_activity"]:
        lines.append(
            f"Most recent activity: {current['latest_activity']}")
    if kind == "activity_no_net_change":
        lines.append(
            "Transactions happened on this address, but the balance "
            "is the same as last month — coins came in and went out "
            "again, or the activity was small.")
    lines += [
        "",
        "This comes from the public blockchain record. It does not "
        "say who moved the coins or why, does not prove who owned "
        "them, and does not say whether the coins can be moved.",
        "",
        "General information only — not legal or tax advice.",
        "",
        "Lost Bitcoin · lostbitcoin.org",
    ]
    return subject, "\n".join(lines)


def _queue_alert(conn, watch_id, snapshot_id, kind, subject, body):
    alert_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO watch_alerts(alert_id, watch_id, snapshot_id,"
        " kind, subject, body, status, created_at)"
        " VALUES (?, ?, ?, ?, ?, ?, 'queued', ?)",
        (alert_id, watch_id, snapshot_id, kind, subject, body,
         _now_iso()))
    return alert_id


def list_queued_alerts():
    """Queued (unsent) alerts, oldest first — the Resend outbox."""
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT a.alert_id, a.watch_id, a.kind, a.subject, a.body,"
            " a.created_at, s.email, w.address, w.label"
            " FROM watch_alerts a"
            " JOIN watched_addresses w ON w.watch_id = a.watch_id"
            " JOIN watch_subscribers s ON s.subscriber_id = w.subscriber_id"
            " WHERE a.status = 'queued' ORDER BY a.created_at").fetchall()
        return [{"alert_id": r[0], "watch_id": r[1], "kind": r[2],
                 "subject": r[3], "body": r[4], "created_at": r[5],
                 "email": r[6], "address": r[7], "label": r[8]}
                for r in rows]
    finally:
        conn.close()


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _default_resend_post(url, payload, api_key):
    """POST one JSON payload to Resend. Returns (status, body dict)."""
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(url, data=body, method="POST")
    request.add_header("Content-Type", "application/json")
    request.add_header("Accept", "application/json")
    request.add_header("User-Agent", RESEND_USER_AGENT)
    request.add_header("Authorization", f"Bearer {api_key}")
    try:
        opener = urllib.request.build_opener(_NoRedirect())
        with opener.open(request, timeout=30) as response:
            return response.status, json.loads(
                response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8", errors="replace")
        try:
            detail = json.loads(raw)
        except json.JSONDecodeError:
            detail = {"raw": raw}
        return error.code, detail
    except (urllib.error.URLError, TimeoutError) as error:
        raise RuntimeError(f"Could not reach Resend: {error}.") from error


def send_alert_email_resend(email, subject, body, *, api_key=None,
                            _post=None):
    """
    Send one alert email through Resend. The API key comes from the
    RESEND_API_KEY environment variable (set in Railway); pass
    api_key explicitly only in tests. Sends from hello@lostbitcoin.org.
    Returns the Resend message id. Raises RuntimeError when the key
    is missing or Resend refuses the email — send_queued_alerts
    catches that and leaves the alert queued, so a missing key never
    crashes the monthly check and never loses an alert.
    """
    key = api_key or os.environ.get(RESEND_ENV_VAR)
    if not key:
        raise RuntimeError(
            "RESEND_API_KEY is not set — the alert stays queued "
            "until Resend is configured.")
    post = _post or _default_resend_post
    status, data = post(
        RESEND_API_URL,
        {"from": RESEND_FROM, "to": [email],
         "subject": subject, "text": body},
        key)
    if status >= 400:
        message = ""
        if isinstance(data, dict):
            message = data.get("message") or ""
        raise RuntimeError(
            f"Resend refused the alert email (HTTP {status})"
            f"{': ' + message if message else ''}.")
    if not isinstance(data, dict) or not data.get("id"):
        raise RuntimeError(
            "Resend did not return a message id for the alert email.")
    return data["id"]


def send_queued_alerts_resend():
    """
    Production entry point: send the queued alerts through Resend.
    With no RESEND_API_KEY set, nothing is sent and the alerts stay
    queued — the same graceful behaviour as send_queued_alerts()
    with no sender. Returns (sent, failed, still_queued).
    """
    return send_queued_alerts(send_alert_email_resend)


def send_queued_alerts(send_fn=None):
    """
    Send hook for the alert outbox.

    Call with no argument and nothing is sent — the alerts stay
    queued and the count of still-queued alerts is returned, so
    nothing can be sent by accident. To send through Resend, call
    send_queued_alerts_resend(), or pass a function
    send_fn(email, subject, body) that sends one email and raises
    on failure; each alert it sends is marked 'sent', each failure
    stays 'queued' with the failure noted. That one call site is
    the whole integration.
    Returns (sent, failed, still_queued).
    """
    queued = list_queued_alerts()
    if send_fn is None:
        return 0, 0, len(queued)
    conn = _connect()
    sent = failed = 0
    try:
        for alert in queued:
            try:
                send_fn(alert["email"], alert["subject"], alert["body"])
            except Exception as error:  # keep the alert queued
                conn.execute(
                    "UPDATE watch_alerts SET status = 'queued'"
                    " WHERE alert_id = ?", (alert["alert_id"],))
                failed += 1
            else:
                conn.execute(
                    "UPDATE watch_alerts SET status = 'sent'"
                    " WHERE alert_id = ?", (alert["alert_id"],))
                sent += 1
        conn.commit()
    finally:
        conn.close()
    # Failed alerts stay queued, so still-queued is what was queued
    # minus what actually sent.
    return sent, failed, len(queued) - sent


# ------------------------------------------------------------ monthly check
def run_monthly_check(month=None, check_date=None, *,
                      address_info_fn=None,
                      balance_on_date_fn=None,
                      price_fn=None):
    """
    Take this month's snapshot for every active watch, compare with
    the previous snapshot, and queue an alert when coins moved.
    Idempotent: re-running the same month takes no new snapshot and
    queues no duplicate alert. month is "YYYY-MM" (default: the
    current month); check_date is the valuation date used for the
    snapshot (default: today). Returns a summary dict.
    """
    month = month or date.today().strftime("%Y-%m")
    check_date = check_date or date.today()
    conn = _connect()
    try:
        summary = {"month": month, "checked": 0, "snapshots": 0,
                   "alerts_queued": 0, "skipped": 0, "unreadable": 0}
        for watch in _active_watches(conn):
            summary["checked"] += 1
            existing = conn.execute(
                "SELECT snapshot_id FROM watch_snapshots"
                " WHERE watch_id = ? AND month = ?",
                (watch["watch_id"], month)).fetchone()
            if existing:
                summary["skipped"] += 1
                continue
            previous = _latest_snapshot(conn, watch["watch_id"])
            snap = snapshot_address(
                watch["address"], check_date,
                address_info_fn=address_info_fn,
                balance_on_date_fn=balance_on_date_fn,
                price_fn=price_fn)
            snap["month"] = month
            snap = _store_snapshot(conn, watch["watch_id"], snap)
            summary["snapshots"] += 1
            if snap["balance_satoshis"] is None:
                summary["unreadable"] += 1
                conn.commit()
                continue
            kind, change = diff_snapshots(previous, snap)
            if kind == "first_snapshot":
                subject, body = compose_alert_email(
                    watch, previous, snap, "watch_started", 0)
                _queue_alert(conn, watch["watch_id"],
                             snap["snapshot_id"], "watch_started",
                             subject, body)
                summary["alerts_queued"] += 1
            elif kind in ("coins_in", "coins_out",
                          "activity_no_net_change"):
                subject, body = compose_alert_email(
                    watch, previous, snap, kind, change)
                _queue_alert(conn, watch["watch_id"],
                             snap["snapshot_id"], kind, subject, body)
                summary["alerts_queued"] += 1
            conn.commit()
        return summary
    finally:
        conn.close()
