"""
Lost Bitcoin — Canadian Digital-Estate & Crypto-Inheritance Kit.

Standalone sales path for the $35 downloadable kit, deliberately
separate from the investigation checkout (payments.py / app.py
/api/checkout). The kit has no investigation record and no
credible-lead gate — anyone may buy it — so it must never pass
through the investigation gating that the 2026-11-17 audit put in
place. It reuses the proven patterns instead: hosted Stripe
Checkout, server-side webhook verification, idempotency, and demo
mode when Stripe is unconfigured.

Price — ONE constant, changeable in one line (payments.py):
  ESTATE_KIT_PRICE_CENTS = 3500, currency "cad" ($35 CAD).
  Mark has NOT confirmed price or currency yet (2026-11-29 brief
  recommends $35 CAD); the build defaults to that recommendation.
  No sale can complete until the lawyer review is done and Mark
  gives the go-live — this module is dev-only until then.

Honesty rules (same as the kit itself):
  - general information only, never legal or tax advice
  - no recovery promises anywhere
  - never record seed phrases, private keys, or wallet passwords
    (the kit teaches the opposite; this module collects only an
    email address, for the receipt and the download link)

Delivery: a verified webhook (or a verified demo payment) records
the purchase and mints a single-use download token, valid 72 hours,
re-issuable on request. The PDF is served only through
GET /api/kit/download?token=... — it is never reachable at a
guessable public URL. Never deliver on the success URL alone.
"""

import hashlib
import hmac
import json
import os
import sqlite3
import time
from pathlib import Path

import master_investigation_record as record
import payments

BASE_DIR = Path(__file__).resolve().parent
SECRET = os.environ.get("LOST_BITCOIN_SECRET", "DEV-ONLY-CHANGE-ME").encode()

# The delivery file. DRAFT render 2026-11-26 (17 pages) — replaced by
# the final re-render at launch, after Mark's full customer pass and
# the lawyer's required changes. Never edit the PDF in place;
# re-render it from kit-master.md.
KIT_PDF_PATH = BASE_DIR / "kit" / "kit.pdf"
KIT_PDF_FILENAME = "canadian-digital-estate-crypto-inheritance-kit.pdf"

# Download tokens live 72 hours from issue and work once each.
DOWNLOAD_TOKEN_TTL_SECONDS = 72 * 3600

KIT_PRODUCT = "estate_kit"
KIT_NAME = "Canadian Digital-Estate & Crypto-Inheritance Kit"


def price_cents():
    """Single source of truth for the kit price (see payments.py)."""
    return payments.ESTATE_KIT_PRICE_CENTS


def currency():
    return payments.ESTATE_KIT_CURRENCY.upper()


def price_label():
    return f"${price_cents() // 100} {currency()}"


def valid_email(email):
    """Minimal sanity check for the one field checkout collects."""
    if not isinstance(email, str):
        return False
    email = email.strip()
    if not (3 <= len(email) <= 254) or email.count("@") != 1:
        return False
    local, domain = email.rsplit("@", 1)
    return bool(local) and "." in domain and len(domain) >= 3


# ------------------------------------------------------------------ tables
def _ensure_tables(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS kit_purchases("
        "purchase_id TEXT PRIMARY KEY, email TEXT NOT NULL,"
        " amount_minor INTEGER NOT NULL, currency TEXT NOT NULL,"
        " status TEXT NOT NULL, payment_provider_reference TEXT UNIQUE,"
        " created_at TEXT NOT NULL)")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS kit_download_tokens("
        "token_hash TEXT PRIMARY KEY, purchase_id TEXT NOT NULL,"
        " expiry INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0,"
        " created_at TEXT NOT NULL)")


def _connect():
    conn = record.connect_database()
    _ensure_tables(conn)
    return conn


# --------------------------------------------------------------- purchases
def record_kit_purchase(email, amount_minor, currency_code, session_id):
    """Record a verified kit payment. Duplicate webhook deliveries
    for the same Stripe session are rejected by the UNIQUE reference,
    exactly like investigation purchases."""
    import uuid
    from datetime import datetime, timezone
    purchase_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    conn = _connect()
    try:
        conn.execute(
            "INSERT INTO kit_purchases (purchase_id, email, amount_minor,"
            " currency, status, payment_provider_reference, created_at)"
            " VALUES (?, ?, ?, ?, 'completed', ?, ?)",
            (purchase_id, email.strip().lower(), amount_minor,
             currency_code.upper(), session_id, created_at))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        raise ValueError("This kit payment has already been recorded.")
    finally:
        conn.close()
    return purchase_id


def find_kit_purchase_by_session(session_id):
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT purchase_id, email, amount_minor, currency, status"
            " FROM kit_purchases WHERE payment_provider_reference = ?",
            (session_id,)).fetchone()
    finally:
        conn.close()
    if row is None:
        return None
    return {"purchase_id": row[0], "email": row[1], "amount_minor": row[2],
            "currency": row[3], "status": row[4]}


def kit_purchases_total():
    """Count of recorded kit purchases (for /api/stats)."""
    try:
        conn = _connect()
        try:
            return conn.execute(
                "SELECT COUNT(*) FROM kit_purchases").fetchone()[0]
        finally:
            conn.close()
    except Exception:
        return 0


# ------------------------------------------------------------ demo payments
def complete_kit_demo_payment(demo_token, email):
    """Record a demo kit purchase. Refuses to run once Stripe is
    configured — demo money must never mix with real money."""
    if payments.stripe_configured():
        raise ValueError("Demo payments are disabled when Stripe is configured.")
    if not valid_email(email):
        raise ValueError("A valid email address is needed for the download link.")
    data = payments.verify_demo_token(demo_token)
    if data is None:
        raise ValueError("Invalid or expired demo checkout.")
    if data["product"] != KIT_PRODUCT or data["amount_cents"] != price_cents():
        raise ValueError("That demo checkout is not for the estate kit.")
    purchase_id = record_kit_purchase(
        email, data["amount_cents"], currency(),
        "demo_" + hashlib.sha256(demo_token.encode()).hexdigest()[:24])
    return {"purchase_id": purchase_id,
            "download_token": issue_download_token(purchase_id)}


# ------------------------------------------------------------ download tokens
def issue_download_token(purchase_id):
    """Mint a fresh single-use token for a paid kit purchase.
    Re-issuable on request: an earlier token stays valid until used
    or expired, so a buyer who lost the link can simply ask for a
    new one (delivery of the new link is a founder/operator action
    once email delivery exists; until then it is shown on the
    paid-return page)."""
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT status FROM kit_purchases WHERE purchase_id = ?",
            (purchase_id,)).fetchone()
        if row is None or row[0] != "completed":
            raise ValueError("No completed kit purchase for that id.")
        expiry = int(time.time()) + DOWNLOAD_TOKEN_TTL_SECONDS
        payload = f"kit.{purchase_id}.{expiry}"
        sig = hmac.new(SECRET, payload.encode(), hashlib.sha256).hexdigest()
        token = f"{payload}.{sig}"
        conn.execute(
            "INSERT INTO kit_download_tokens"
            " (token_hash, purchase_id, expiry, used, created_at)"
            " VALUES (?, ?, ?, 0, ?)",
            (hashlib.sha256(token.encode()).hexdigest(), purchase_id,
             expiry, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
        conn.commit()
    finally:
        conn.close()
    return token


def _token_purchase_id(token):
    """Return the purchase id if the token's signature and expiry
    check out and it has not been used yet; otherwise None.
    Does NOT mark the token used — the download handler does that
    only after the file has been served."""
    try:
        _, purchase_id, expiry, sig = token.split(".")
        payload = f"kit.{purchase_id}.{expiry}"
        expected = hmac.new(SECRET, payload.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, sig):
            return None
        if int(expiry) < int(time.time()):
            return None
    except (ValueError, AttributeError):
        return None
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT used, expiry FROM kit_download_tokens"
            " WHERE token_hash = ?",
            (hashlib.sha256(token.encode()).hexdigest(),)).fetchone()
    finally:
        conn.close()
    if row is None or row[0] != 0 or int(row[1]) < int(time.time()):
        return None
    return purchase_id


def consume_download_token(token):
    """Mark a valid token used and return its purchase id; None if
    the token is invalid, expired, or already used."""
    purchase_id = _token_purchase_id(token)
    if purchase_id is None:
        return None
    conn = _connect()
    try:
        cursor = conn.execute(
            "UPDATE kit_download_tokens SET used = 1"
            " WHERE token_hash = ? AND used = 0",
            (hashlib.sha256(token.encode()).hexdigest(),))
        conn.commit()
        if cursor.rowcount != 1:
            return None
    finally:
        conn.close()
    return purchase_id


# -------------------------------------------------------------- product page
_KIT_FAQ = [
    ("Is this legal or tax advice?",
     "No. The kit is general information in plain English — it explains how "
     "things generally work in Canada and helps you organize your records. "
     "It does not replace advice from a lawyer or accountant who knows your "
     "situation. For a will, please see a lawyer; this kit is not a "
     "substitute for one."),
    ("Do I write my seed phrase in the kit?",
     "Never. The kit's first rule is that seed phrases, private keys, and "
     "passwords are never written in it — or anywhere in your estate "
     "papers. The worksheets record where things are kept and how to access "
     "them, never the secrets themselves. Anyone who has your seed phrase "
     "can take your coins, so the kit is designed to give your family a map "
     "without creating a target."),
    ("What if I only bought crypto on an exchange — do I still need this?",
     "Yes — exchange accounts are exactly the kind families miss. If nobody "
     "knows the account exists or which email it was opened under, the "
     "estate may never find it. The kit covers exchange accounts as well as "
     "wallets you control yourself."),
    ("How is this different from just telling my spouse?",
     "Telling someone is a good start, but memory fades and details matter: "
     "which exchange, which email, where the backup envelope is, who the "
     "accountant is. The kit turns “I think he had some Bitcoin somewhere” "
     "into a written record your family can follow step by step."),
    ("What format is it, and how do I get it?",
     "A PDF you download immediately after purchase. Print the worksheets "
     "and write on them, or fill them in on your computer. Store the "
     "finished kit with your will or other important papers, and tell your "
     "executor where it is."),
]


def render_product_page():
    """Product page built from product-page-draft.md, in the site's
    midnight-navy/gold style. Buy box above the fold (Mark's 1–2
    click rule); the only field checkout collects is an email, for
    the receipt and the download link."""
    import guides
    price = price_label()
    body = f"""<h1>The Canadian Digital-Estate &amp; Crypto-Inheritance Kit</h1>
<p class="dek">Make sure your family can find — and actually reach — your digital assets and cryptocurrency if something happens to you.</p>
<div class="cta"><p><b>{price} — one-time payment, instant download (PDF).</b></p>
<p>Print it and fill it in by hand, or type into it on your computer. No subscription, no other charges, no GST/HST added.</p>
<p><input id="kitEmail" type="email" placeholder="Your email for the receipt &amp; download link" style="width:100%;box-sizing:border-box;padding:12px;border-radius:8px;border:1px solid #1c2c4e;background:#0a1526;color:#eaecef;font-size:16px" autocomplete="email"></p>
<p><button onclick="buyKit()" style="cursor:pointer;background:#f0b90b;color:#060b16;font-weight:700;font-size:17px;border:0;border-radius:10px;padding:14px 22px">Buy the kit — {price} →</button></p>
<p id="kitMsg"></p></div>
<p><b>General information only — not legal or tax advice.</b> The kit explains how things generally work in Canada and helps you organize your records. It never asks you to write down a seed phrase, private key, or password — and neither do we.</p>
<h2>What's inside</h2>
<ul>
<li><b>Digital-asset inventory worksheet</b> — every account, where the records live, and who your family should contact, all in one place.</li>
<li><b>Wallet &amp; exchange documentation worksheet</b> — for each wallet and exchange: where the device is, where the backup is kept (location only — never the secret words), and who knows.</li>
<li><b>“Letter to my executor” template</b> — a fill-in-the-blank letter that tells your executor where everything is and the first three things to do.</li>
<li><b>The tax piece in plain English</b> — how the CRA generally treats crypto at death (the deemed-disposition rule), and why your family will need a value as of the date of death.</li>
<li><b>After-a-death family checklist</b> — first-week and first-month steps, plus how to spot the “recovery” scams that target grieving families.</li>
</ul>
<h2>Who it's for</h2>
<ul>
<li>Canadians who own Bitcoin or other cryptocurrency and want their family to be able to find it.</li>
<li>Spouses and partners who share a home but not each other's accounts.</li>
<li>Anyone who has bought crypto on an exchange and never told anyone where the records are.</li>
<li>Executors who want a clear picture of what to look for.</li>
</ul>
{guides._faq_html(_KIT_FAQ)}
<p><a href="/guides/spouse-parent-passed-away-bitcoin">A spouse or parent passed away with Bitcoin</a> · <a href="/guides/executor-finds-crypto-statements">Executor? That exchange statement is a lead</a> · <a href="/">Free Bitcoin assessment</a></p>
<script>
async function buyKit(){{
  var email = document.getElementById('kitEmail').value.trim();
  var msg = document.getElementById('kitMsg');
  if(!email || email.indexOf('@') < 1){{ msg.textContent = 'Please enter your email first — it is only used for the receipt and your download link.'; return; }}
  msg.textContent = 'Opening secure checkout…';
  var r = await fetch('/api/kit/checkout', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{email: email}})}});
  var d = await r.json();
  if(!r.ok){{ msg.textContent = d.error || 'Checkout could not start. Please try again.'; return; }}
  if(d.mode === 'stripe'){{ window.location.href = d.url; return; }}
  // Demo mode (no Stripe key configured): complete the demo payment here.
  var r2 = await fetch('/api/kit/demo-pay', {{method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify({{demo_token: d.demo_token, email: email}})}});
  var d2 = await r2.json();
  if(!r2.ok){{ msg.textContent = d2.error || 'Demo payment failed.'; return; }}
  showDownload(d2.download_token);
}}
function showDownload(token){{
  var msg = document.getElementById('kitMsg');
  var url = '/api/kit/download?token=' + encodeURIComponent(token);
  msg.innerHTML = '<b>Your kit is ready.</b> <a href="' + url + '">Download the PDF now</a> — this link works once and expires in 72 hours. Save the file somewhere safe.';
  window.location.href = url;
}}
(function paidReturn(){{
  var q = new URLSearchParams(window.location.search);
  if(q.get('paid') !== '1' || !q.get('session_id')) return;
  var msg = document.getElementById('kitMsg');
  msg.textContent = 'Payment received — preparing your download…';
  var tries = 0;
  var timer = setInterval(async function(){{
    tries++;
    var r = await fetch('/api/kit/status?session_id=' + encodeURIComponent(q.get('session_id')));
    var d = await r.json();
    if(d.paid){{ clearInterval(timer); showDownload(d.download_token); }}
    else if(tries > 10){{ clearInterval(timer); msg.textContent = 'Your payment is still being confirmed. This page will show your download link once Stripe confirms it — if it does not appear within a few minutes, write to hello@lostbitcoin.org with the email you paid with.'; }}
  }}, 3000);
}})();
</script>"""
    page = guides._page(
        "Canadian Digital-Estate & Crypto-Inheritance Kit | Lost Bitcoin",
        "A plain-English $35 CAD downloadable kit that helps Canadian crypto "
        "owners leave their family a map — not the secrets. General "
        "information only, never legal or tax advice.",
        "/kit", body, extra_head=guides._faq_ld(_KIT_FAQ))
    return page.replace(' · <a href="/guides">Guides</a>', '')
