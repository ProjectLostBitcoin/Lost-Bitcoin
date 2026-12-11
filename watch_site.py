"""
Lost Bitcoin — Watch-Only Wallet Monitor sales path.

Standalone sales path for the $50 CAD/year monitor, deliberately
separate from the investigation checkout (payments.py / app.py
/api/checkout). The monitor has no investigation record and no
credible-lead gate — anyone may buy it — so it must never pass
through the investigation gating that the 2026-11-17 audit put in
place. It reuses the proven patterns instead: hosted Stripe
Checkout, server-side webhook verification, idempotency, and demo
mode when Stripe is unconfigured.

Price — ONE constant pair, changeable in one place
(watch_monitor.py):
  MONITOR_PRICE_CENTS = 5000, currency "cad" ($50 CAD per year,
  annual payment — confirmed by Mark 2026-12-08).

Honesty rules (same as the monitor itself):
  - general information only, never legal or tax advice
  - no recovery promises anywhere
  - never record seed phrases, private keys, or wallet passwords
    (this module collects only an email address, for the receipt
    and the alerts; addresses are added only after payment, and
    watch_monitor.py refuses anything that looks like a secret)

Activation: a verified webhook (or a verified demo payment)
records the purchase. Watching is active for one year from the
purchase; only then can the buyer add addresses. An unpaid visitor
can read the page but cannot start a watch. Never activate on the
success URL alone.
"""

import hashlib
import hmac
import sqlite3
import time
from datetime import datetime, timezone

import master_investigation_record as record
import payments
import watch_monitor
from estate_kit import valid_email

WATCH_PRODUCT = "watch_monitor"
WATCH_NAME = "Lost Bitcoin — Watch-Only Wallet Monitor (1 year)"

# One year of watching per payment, in days.
WATCH_YEAR_DAYS = 365


def price_cents():
    """Single source of truth for the monitor price (see watch_monitor.py)."""
    return watch_monitor.MONITOR_PRICE_CENTS


def currency():
    return watch_monitor.MONITOR_CURRENCY.upper()


def price_label():
    return watch_monitor.price_label()


# ------------------------------------------------------------------ tables
def _ensure_tables(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS watch_purchases("
        "purchase_id TEXT PRIMARY KEY, email TEXT NOT NULL,"
        " amount_minor INTEGER NOT NULL, currency TEXT NOT NULL,"
        " status TEXT NOT NULL, payment_provider_reference TEXT UNIQUE,"
        " created_at TEXT NOT NULL)")


def _connect():
    conn = record.connect_database()
    _ensure_tables(conn)
    return conn


# --------------------------------------------------------------- purchases
def record_watch_purchase(email, amount_minor, currency_code, session_id):
    """Record a verified monitor payment. Duplicate webhook deliveries
    for the same Stripe session are rejected by the UNIQUE reference,
    exactly like investigation and kit purchases."""
    import uuid
    purchase_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO watch_purchases (purchase_id, email, amount_minor,"
            " currency, status, payment_provider_reference, created_at)"
            " VALUES (?, ?, ?, ?, 'completed', ?, ?)",
            (purchase_id, email.strip().lower(), amount_minor,
             currency_code.upper(), session_id, created_at))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        raise ValueError("This monitor payment has already been recorded.")
    finally:
        conn.close()
    return purchase_id


def find_watch_purchase_by_session(session_id):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT purchase_id, email, amount_minor, currency, status"
            " FROM watch_purchases WHERE payment_provider_reference = ?",
            (session_id,)).fetchone()
    finally:
        conn.close()
    if row is None:
        return None
    return {"purchase_id": row[0], "email": row[1], "amount_minor": row[2],
            "currency": row[3], "status": row[4]}


def has_active_watch(email):
    """True when this email has a completed monitor purchase less
    than a year old. Watching is a one-year product: a lapsed
    purchase does not activate new watches."""
    if not isinstance(email, str):
        return False
    conn = _connect()
    try:
        rows = conn.execute(
            "SELECT created_at FROM watch_purchases"
            " WHERE email = ? AND status = 'completed'"
            " ORDER BY created_at DESC",
            (email.strip().lower(),)).fetchall()
    finally:
        conn.close()
    now = datetime.now(timezone.utc)
    for (created_at,) in rows:
        try:
            bought = datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=timezone.utc)
        except ValueError:
            continue
        if (now - bought).days < WATCH_YEAR_DAYS:
            return True
    return False


def watch_purchases_total():
    """Count of recorded monitor purchases (for /api/stats)."""
    try:
        conn = _connect()
        try:
            return conn.execute(
                "SELECT COUNT(*) FROM watch_purchases").fetchone()[0]
        finally:
            conn.close()
    except Exception:
        return 0


# ------------------------------------------------------------ demo payments
def complete_watch_demo_payment(demo_token, email):
    """Record a demo monitor purchase. Refuses to run once Stripe is
    configured — demo money must never mix with real money."""
    if payments.stripe_configured():
        raise ValueError("Demo payments are disabled when Stripe is configured.")
    if not valid_email(email):
        raise ValueError("A valid email address is needed for the receipt and alerts.")
    data = payments.verify_demo_token(demo_token)
    if data is None:
        raise ValueError("Invalid or expired demo checkout.")
    if data["product"] != WATCH_PRODUCT or data["amount_cents"] != price_cents():
        raise ValueError("That demo checkout is not for the watch-only monitor.")
    purchase_id = record_watch_purchase(
        email, data["amount_cents"], currency(),
        "demo_" + hashlib.sha256(demo_token.encode()).hexdigest()[:24])
    return {"purchase_id": purchase_id, "email": email.strip().lower()}


# -------------------------------------------------------------- product page
_WATCH_FAQ = [
    ("What does “watch-only” mean?",
     "It means we look at the public address only — the same record "
     "anyone can see on the blockchain. We never ask for, and never "
     "accept, a seed phrase, a private key, or a wallet password. "
     "There is nothing here anyone could spend from, so watching an "
     "address cannot put your coins at risk."),
    ("What do I get for $50 a year?",
     "One year of watching for up to 25 Bitcoin addresses. Once a "
     "month we check each address against the public blockchain and "
     "send you a short snapshot. If coins move in or out, we email "
     "you straight away, in plain English, saying what changed and "
     "what the balance is worth now in Canadian dollars."),
    ("Does this prove the Bitcoin is mine, or that I can move it?",
     "No — and nothing that only looks at a public address can. A "
     "balance shows what the address holds, not who owns it and not "
     "whether it can be moved. If you need ownership or access "
     "documented, that is what the Wallet Report and the "
     "Investigation Report are for."),
    ("What if the coins never move?",
     "Then you get a quiet monthly snapshot and nothing else — which "
     "is the point. For an executor, that monthly record is itself "
     "useful: it shows the estate file that the address was checked "
     "and nothing changed."),
    ("What happens after a year?",
     "Watching stops unless you renew. We do not take payment "
     "details and we do not auto-renew — if you want another year, "
     "you buy it again from this page."),
    ("Is this legal or tax advice?",
     "No. The monitor is general information in plain English. It "
     "does not replace advice from a lawyer or accountant who knows "
     "your situation."),
]


def render_product_page():
    """Product page in the site's midnight-navy/gold style. Buy box
    above the fold (Mark's 1–2 click rule); the only field checkout
    collects is an email, for the receipt and the alerts. After a
    paid return, the page becomes the watch manager: add addresses,
    see what is being watched, stop watching one."""
    import guides
    price = price_label()
    body = f"""<h1>Watch-Only Bitcoin Monitor</h1>
<p class="dek">Give us a public Bitcoin address and we'll keep an eye on it for you — a monthly snapshot, and an email the moment coins move.</p>
<div class="cta" id="buyBox"><p><b>{price} — one payment, one year of watching, up to 25 addresses.</b></p>
<p>We watch the public blockchain record only. No subscription, no auto-renew, no other charges, no GST/HST added.</p>
<p><input id="watchEmail" type="email" placeholder="Your email for the receipt &amp; alerts" style="width:100%;box-sizing:border-box;padding:12px;border-radius:8px;border:1px solid #1c2c4e;background:#0a1526;color:#eaecef;font-size:16px" autocomplete="email"></p>
<p><button onclick="buyWatch()" style="cursor:pointer;background:#f0b90b;color:#060b16;font-weight:700;font-size:17px;border:0;border-radius:10px;padding:14px 22px">Start watching — {price} →</button></p>
<p id="watchMsg"></p>
<p style="font-size:14px">Already paid? <a href="#" onclick="showManage(document.getElementById('watchEmail').value.trim());return false">Manage my watches →</a></p></div>
<div class="cta" id="manageBox" style="display:none"><p><b>Your watches</b> <span id="manageEmail"></span></p>
<p><input id="watchAddress" type="text" placeholder="Bitcoin address to watch (e.g. 1A1z…, 3…, bc1…)" style="width:100%;box-sizing:border-box;padding:12px;border-radius:8px;border:1px solid #1c2c4e;background:#0a1526;color:#eaecef;font-size:16px"></p>
<p><input id="watchLabel" type="text" placeholder="Label (optional) — e.g. 'estate wallet'" style="width:100%;box-sizing:border-box;padding:12px;border-radius:8px;border:1px solid #1c2c4e;background:#0a1526;color:#eaecef;font-size:16px"></p>
<p><button onclick="addWatch()" style="cursor:pointer;background:#f0b90b;color:#060b16;font-weight:700;font-size:17px;border:0;border-radius:10px;padding:14px 22px">START WATCHING THIS ADDRESS →</button></p>
<p id="manageMsg"></p>
<div id="watchList"></div></div>
<p><b>General information only — not legal or tax advice.</b> The monitor reports what the public blockchain record shows. It never asks you for a seed phrase, private key, or wallet password — and neither do we.</p>
<h2>How it works</h2>
<ul>
<li><b>You give us public addresses only</b> — the same addresses you could paste into any block explorer. Nothing secret ever leaves your hands.</li>
<li><b>Once a month we check each address</b> — balance, Canadian-dollar value that day, and the most recent activity — and email you a short snapshot.</li>
<li><b>If coins move, you hear about it straight away</b> — an email in plain English saying what changed and what the balance is now.</li>
<li><b>Nothing moves, nothing happens</b> — no alert, just the monthly snapshot, so you have a record for the estate file.</li>
</ul>
<h2>Who it's for</h2>
<ul>
<li>Executors watching estate addresses while a file is open.</li>
<li>Families who found an address in papers and want to know if anything ever changes.</li>
<li>Anyone holding Bitcoin long-term who wants to know the moment their address moves.</li>
</ul>
{guides._faq_html(_WATCH_FAQ)}
<p><a href="/guides/watch-only-bitcoin-monitor">Read the guide: watching a Bitcoin address</a> · <a href="/guides/bitcoin-address-balance-access">What an address balance does and doesn't tell you</a> · <a href="/guides/leave-bitcoin-instructions-for-family">Leave Bitcoin instructions for your family</a> · <a href="/">Free Bitcoin assessment</a></p>
<script>
var watchEmail = '';
async function buyWatch(){{
  var email = document.getElementById('watchEmail').value.trim();
  var msg = document.getElementById('watchMsg');
  if(!email || email.indexOf('@') < 1){{ msg.textContent = 'Please enter your email first — it is only used for the receipt and your alerts.'; return; }}
  msg.textContent = 'Opening secure checkout…';
  var r = await fetch('/api/watch/checkout', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{email: email}})}});
  var d = await r.json();
  if(!r.ok){{ msg.textContent = d.error || 'Checkout could not start. Please try again.'; return; }}
  if(d.mode === 'stripe'){{ window.location.href = d.url; return; }}
  // Demo mode (no Stripe key configured): complete the demo payment here.
  var r2 = await fetch('/api/watch/demo-pay', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{demo_token: d.demo_token, email: email}})}});
  var d2 = await r2.json();
  if(!r2.ok){{ msg.textContent = d2.error || 'Demo payment failed.'; return; }}
  watchEmail = email;
  showManage(email);
}}
async function showManage(email){{
  if(!email || email.indexOf('@') < 1){{ document.getElementById('watchMsg').textContent = 'Enter your email above first.'; return; }}
  watchEmail = email;
  var r = await fetch('/api/watch/list?email=' + encodeURIComponent(email));
  var d = await r.json();
  if(!r.ok){{ document.getElementById('watchMsg').textContent = d.error || 'No active watch found for that email.'; return; }}
  document.getElementById('buyBox').style.display = 'none';
  document.getElementById('manageBox').style.display = 'block';
  document.getElementById('manageEmail').textContent = '(' + email + ')';
  renderList(d.watches || []);
}}
function renderList(watches){{
  var box = document.getElementById('watchList');
  if(!watches.length){{ box.innerHTML = '<p>No addresses being watched yet — add one above.</p>'; return; }}
  box.innerHTML = '<ul>' + watches.map(function(w){{
    return '<li>' + w.address + (w.label ? ' (' + w.label + ')' : '') + ' <a href="#" onclick="removeWatch(\\'' + w.address + '\\');return false">Stop watching</a></li>';
  }}).join('') + '</ul>';
}}
async function addWatch(){{
  var address = document.getElementById('watchAddress').value.trim();
  var label = document.getElementById('watchLabel').value.trim();
  var msg = document.getElementById('manageMsg');
  if(!address){{ msg.textContent = 'Enter a Bitcoin address first.'; return; }}
  msg.textContent = 'Adding…';
  var r = await fetch('/api/watch/add', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{email: watchEmail, address: address, label: label}})}});
  var d = await r.json();
  if(!r.ok){{ msg.textContent = d.error || 'That address could not be watched.'; return; }}
  msg.textContent = d.already_watching ? 'Already watching that address.' : 'Watching that address now — your first monthly snapshot is on its way.';
  document.getElementById('watchAddress').value = '';
  document.getElementById('watchLabel').value = '';
  showManage(watchEmail);
}}
async function removeWatch(address){{
  await fetch('/api/watch/remove', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{email: watchEmail, address: address}})}});
  showManage(watchEmail);
}}
(function paidReturn(){{
  var q = new URLSearchParams(window.location.search);
  if(q.get('paid') !== '1' || !q.get('session_id')) return;
  var msg = document.getElementById('watchMsg');
  msg.textContent = 'Payment received — activating your watch…';
  var tries = 0;
  var timer = setInterval(async function(){{
    tries++;
    var r = await fetch('/api/watch/status?session_id=' + encodeURIComponent(q.get('session_id')));
    var d = await r.json();
    if(d.paid){{ clearInterval(timer); showManage(d.email); }}
    else if(tries > 10){{ clearInterval(timer); msg.textContent = 'Your payment is still being confirmed. This page will show your watches once Stripe confirms it — if they do not appear within a few minutes, write to hello@lostbitcoin.org with the email you paid with.'; }}
  }}, 3000);
}})();
</script>"""
    page = guides._page(
        "Watch-Only Bitcoin Monitor | Lost Bitcoin",
        "A plain-English $50 CAD/year watch on public Bitcoin addresses: "
        "a monthly snapshot and an email the moment coins move. "
        "Watch-only — never asks for seed phrases, private keys, or "
        "passwords. General information only.",
        "/watch", body, extra_head=guides._faq_ld(_WATCH_FAQ))
    return page
