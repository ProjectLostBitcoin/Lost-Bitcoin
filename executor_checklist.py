"""
Lost Bitcoin — Free Executor Checklist page.

A one-page printable checklist for executors settling an estate
that may include Bitcoin: first 72 hours, first week, first month,
and the scams aimed at estates. Free, no email gate, no payment —
the top of the estate funnel (checklist -> watch-only monitor ->
estate valuation pack -> $35 kit). The copy was approved as-is by
Mark on 2026-12-11 ("this checklist is really good") and Mark
chose "its own page" for the download, on lostbitcoin.org.

Delivery: the approved PDF is served as a plain public file at
GET /checklist/download — unlike the $35 kit, there is no purchase
and no download token, so there is nothing to gate. Never edit the
PDF in place; re-render it from the draft in the goal workspace
(files/estate-kit/free-executor-checklist-draft.md, build script
build-free-executor-checklist.py) and replace this copy.

Honesty rules (same as the checklist itself):
  - general information only, never legal or tax advice
  - no recovery promises anywhere
  - never ask for seed phrases, private keys, or wallet passwords
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# The approved render (2026-12-10, 1 page, Letter, navy/gold, 19 items).
CHECKLIST_PDF_PATH = BASE_DIR / "checklist" / "free-executor-checklist.pdf"
CHECKLIST_PDF_FILENAME = "executors-checklist-bitcoin-in-an-estate.pdf"


def render_page():
    """Checklist page in the site's midnight-navy/gold style: plain
    English intro, a clear download button, and one line pointing
    onward to the watch-only monitor."""
    import guides
    body = """<h1>Executor's Checklist: Bitcoin in an Estate — First Steps</h1>
<p class="dek">Someone has died and Bitcoin may be part of the estate. This one-page checklist covers what to do — and what NOT to do — in the first 72 hours, the first week, and the first month. Print it, tick things off as you go, and keep it with the estate file.</p>
<div class="cta"><p><b>Free — one page, printable PDF. No email needed, no payment.</b></p>
<p>For the executor (or the person the will or the court puts in charge). Only the executor should act on estate assets.</p>
<p><a href="/checklist/download" style="display:inline-block;background:#f0b90b;color:#060b16;font-weight:700;font-size:17px;text-decoration:none;border-radius:10px;padding:14px 22px">Download the checklist (PDF) ↓</a></p></div>
<p><b>General information only — not legal or tax advice.</b> Your estate lawyer and accountant handle the specifics of your case. We never ask for seed phrases, private keys, or wallet passwords — from anyone, ever.</p>
<h2>What's on the page</h2>
<ul>
<li><b>First 72 hours — preserve everything.</b> Don't delete the email, wipe a device, or guess a hardware-wallet PIN. Note what you found and where.</li>
<li><b>First week — follow the trail.</b> Email, bank statements, and tax returns name the exchanges and accounts. List them; don't log in as the deceased.</li>
<li><b>First month — exchanges, valuation, records.</b> Each exchange's deceased-account process, claims for exchanges that no longer exist, and a date-of-death valuation for the estate's accountant.</li>
<li><b>Scams aimed at estates — expect them.</b> Anyone who contacts you offering to "recover" the Bitcoin for a fee, or asks for a seed phrase, password, or remote access, is a scam.</li>
</ul>
<h2>What to do with the addresses you find</h2>
<p>A Bitcoin address is public information — writing one down is safe, and checking its balance needs no keys at all. If you want to know whether anything moves at an address while the estate is being settled, our <a href="/watch">watch-only monitor</a> keeps an eye on it for $50 CAD a year and emails you the moment coins move.</p>
<p><a href="/guides/executor-bitcoin-first-steps">Executor's first steps guide</a> · <a href="/guides/spouse-parent-passed-away-bitcoin">A spouse or parent passed away with Bitcoin</a> · <a href="/guides/watch-only-bitcoin-monitor">Watch your Bitcoin addresses</a> · <a href="/">Free Bitcoin assessment</a></p>"""
    return guides._page(
        "Executor's Checklist: Bitcoin in an Estate | Lost Bitcoin",
        "A free one-page printable checklist for executors settling an "
        "estate that may include Bitcoin: first 72 hours, first week, "
        "first month, and the scams aimed at estates. General "
        "information only, never legal or tax advice.",
        "/checklist", body)
