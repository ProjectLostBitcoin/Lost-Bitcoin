"""
Lost Bitcoin — Guides (public SEO content).

Plain-English guides for the exact situations the investigation
service handles, written from the phrases real people search and
post. Each guide is public, linked, and in the sitemap — no hidden
pages. Every guide ends with the same honest funnel: free
assessment first; a paid report only when a credible lead exists;
recovery is never guaranteed.
"""

import html
import json

BASE = "https://lostbitcoin.org"

_CSS = """body{margin:0;font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:linear-gradient(180deg,#0a1526 0%,#060b16 55%);background-color:#060b16;color:#eaecef;min-height:100vh}
main{max-width:760px;margin:40px auto;padding:0 22px}.card{background:#0d1830;border:1px solid #1c2c4e;border-radius:16px;padding:42px;box-shadow:0 18px 50px rgba(0,0,0,.45)}
h1{font-size:32px;color:#ffffff;line-height:1.25}p,li{line-height:1.7;color:#9aa7bd}a{color:#f0b90b}h2{color:#ffffff;margin-top:34px}
.dek{font-size:18px;color:#c7d2e4}.warn{background:rgba(240,185,11,.10);border:1px solid #f0b90b;border-radius:10px;padding:16px 18px;margin:22px 0}.warn p{margin:6px 0;color:#e8dfc0}
.cta{background:#12233f;border:1px solid #f0b90b;border-radius:12px;padding:20px 22px;margin:30px 0}.cta p{color:#c7d2e4;margin:6px 0}
.guide-link{display:block;background:#0d1830;border:1px solid #1c2c4e;border-radius:14px;padding:22px 24px;margin:16px 0;text-decoration:none}.guide-link b{color:#ffffff;font-size:19px}.guide-link span{display:block;color:#9aa7bd;margin-top:6px;line-height:1.6}
.crumb{font-size:14px}.bridge{background:#12233f;border:1px solid #f0b90b;border-radius:14px;padding:22px;margin:26px 0}.bridge h3{color:#fff;margin-top:0}.gbutton{display:inline-block;background:#f0b90b;color:#181a20;padding:16px 26px;border-radius:10px;font-size:17px;font-weight:800;text-decoration:none;min-height:52px}.gtrust{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:#9aa7bd;margin-top:12px}.gtrust span:before{content:"✓ ";color:#f0b90b;font-weight:800}.guide-sticky{position:fixed;left:0;right:0;bottom:0;z-index:50;background:rgba(8,17,32,.97);border-top:1px solid #f0b90b;padding:10px 14px;display:flex;justify-content:center;gap:14px;align-items:center}.guide-sticky p{margin:0;color:#eaecef}.guide-sticky .gbutton{padding:12px 20px;font-size:15px}main{padding-bottom:90px}@media(max-width:700px){.card{padding:26px 20px}.gbutton{width:100%;text-align:center;box-sizing:border-box}.guide-sticky p{display:none}}"""


def _page(title, description, path, body, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{BASE}{path}">
<link rel="icon" type="image/png" href="/logo.png">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:type" content="article">
<style>{_CSS}</style>{extra_head}</head>
<body><main><div class="card">
<p class="crumb"><img src="/logo.png" alt="Lost Bitcoin logo" style="width:26px;height:26px;border-radius:50%;vertical-align:-7px;margin-right:6px"><a href="/">Lost Bitcoin</a> · <a href="/guides">Guides</a></p>
{body}
</div></main></body></html>"""


def _faq_ld(faq):
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq
        ],
    }
    return ('<script type="application/ld+json">'
            + json.dumps(data) + "</script>")


def _faq_html(faq):
    parts = ["<h2>Questions people ask</h2>"]
    for q, a in faq:
        parts.append(f"<p><b>{html.escape(q)}</b><br>{html.escape(a)}</p>")
    return "\n".join(parts)


_CTA = """<div class="cta"><p><b>Start with a free assessment.</b></p>
<p>Lost Bitcoin investigates what actually happened to your Bitcoin —
records, old devices, and public blockchain evidence — and classifies
what is confirmed, what is a possible lead, and what is honestly
unknown. A full Investigation Report is $9.99 and is only offered
when a credible lead exists. <b>We never ask for seed phrases,
private keys, or wallet passwords.</b> Recovery is never guaranteed.</p>
<p><a class="gbutton" href="/?guide_bridge=1&utm_source=guide&utm_medium=bridge">Check my clues — free →</a></p><p>Investigation Report $9.99 only if a credible lead is found · AI Guided Next Steps $6.99 · Wallet Report $4.99 first address (+$1.99 each extra) · Watch-only monitor $50 CAD/year.</p></div>"""

def _bridge(slug, heading="Is this your situation?"):
    href = (f"/?guide_bridge=1&utm_source=guide&utm_medium=bridge"
            f"&utm_campaign={slug}")
    return f"""<div class="bridge"><h3>{heading}</h3>
<p>Run the free check: 9 plain questions, see your clues classified
as possible lead, strong possibility, or honestly unknown, and get
your safest first step.</p>
<p><a class="gbutton" href="{href}">Check my clues — free →</a></p>
<div class="gtrust"><span>About 2 minutes</span><span>No email to see results</span><span>Never ask for seed phrases</span><span>Recovery never guaranteed</span></div>
<p style="font-size:13px">Investigation Report $9.99 only if a credible lead is found · Wallet Report $4.99/address</p></div>"""


def _with_mid_bridge(body, slug):
    parts = body.split("<h2>")
    if len(parts) >= 3:
        return "<h2>".join(parts[:2]) + _bridge(slug, "Before you go further — check your clues") + "<h2>" + "<h2>".join(parts[2:])
    paras = body.split("</p>")
    if len(paras) >= 4:
        mid = len(paras) // 2
        return "</p>".join(paras[:mid]) + "</p>" + _bridge(slug, "Before you go further — check your clues") + "</p>".join(paras[mid:])
    return body + _bridge(slug, "Before you go further — check your clues")


GUIDES = [
    {
        "slug": "wallet-dat-forgot-password",
        "title": "Found a wallet.dat File but Forgot the Password? Read This First",
        "description": "You found your old Bitcoin wallet file (wallet.dat) but can't remember the password. Don't experiment on the only copy. Here's what to do — and what never to do.",
        "dek": "You found it — on an old laptop, a backup drive, or buried in a folder from 2013: a file called wallet.dat (or an Electrum wallet file). The file surviving is half the battle. The password is gone. Here's how to handle it without making it worse.",
        "body": """
<h2>What NOT to do</h2>
<ul>
<li><b>Don't experiment on the only copy.</b> Every random "recovery tool" or forum script you run against the original file risks corrupting the one thing you can't replace.</li>
<li><b>Don't keep guessing passwords into the original wallet.</b> Write your guesses down instead.</li>
<li><b>Don't send the file — or your password guesses — to anyone who messages you.</b> The moment you post about a found wallet anywhere, "recovery experts" appear in your DMs. Every one of them is a thief.</li>
<li><b>Don't update or reinstall wallet software over the old installation</b> before the file is safely copied. Work on copies, never the original.</li>
</ul>
<h2>What to do first</h2>
<ul>
<li><b>Copy the file, twice.</b> One copy on a USB stick, one in a second safe place. From now on, anything anyone does happens to a copy.</li>
<li><b>Note exactly where it was found</b> — which computer, which folder, what else was in it. Context is evidence.</li>
<li><b>Write down every password fragment you remember</b> — patterns you used back then, old email passwords, anything close. Partial memories are real leads; they belong on paper, not typed into the wallet.</li>
<li><b>Check the file before assuming riches.</b> A found wallet.dat is sometimes empty — many people spent or moved their coins in 2013 and forgot. A balance check against the public blockchain comes before any conclusions.</li>
</ul>
<h2>Where an investigation fits</h2>
<p>An investigation doesn't crack passwords and doesn't promise recovery. It does the unglamorous work that decides whether the file is worth anything at all: identifying the wallet type and era, checking the addresses it likely controlled against the blockchain, inventorying your password clues and records, and giving you an honest classification — confirmed, strong possibility, possible lead, or unknown.</p>
""",
        "faq": [
            ("Is my Bitcoin \"in\" the wallet.dat file?",
             "Not exactly — coins live on the blockchain; the file holds the keys that control them. That's why preserving the file matters so much."),
            ("Can the password be reset?",
             "No. Self-custody wallets have no company and no reset button. Anyone who says otherwise is selling something."),
            ("The file shows a zero balance. Is it hopeless?",
             "Zero usually means the Bitcoin moved at some point. A Wallet Report ($4.99) can document where it went and when."),
        ],
    },
    {
        "slug": "spouse-parent-passed-away-bitcoin",
        "title": "Your Spouse or Parent Passed Away and Had Bitcoin: First Steps for Families and Executors",
        "description": "If your spouse or parent died and owned Bitcoin, don't delete emails or wipe computers. A calm, step-by-step guide for executors and families — and the scams to avoid.",
        "dek": "First: we're sorry for your loss. This guide can wait until you're ready — nothing here is urgent this week, and the worst mistakes happen when grieving families rush. When you are ready, here's the calm version.",
        "body": """
<h2>The three rules that protect everything else</h2>
<ul>
<li><b>Don't delete their email, and don't wipe their computer.</b> Purchase confirmations, exchange accounts, wallet backups and password-reset paths all run through the deceased's email and devices. Tidying up too early is the #1 way families accidentally destroy the trail.</li>
<li><b>Only the executor should act.</b> A will grants authority — it never grants access — and the lawful route to exchange accounts is the exchange's own deceased-account process (death certificate + proof of authority), not logging in as the deceased.</li>
<li><b>Expect scam messages, and ignore all of them.</b> Bereaved families who post anywhere about inherited crypto get targeted by fake "recovery services" within minutes — the FBI has warned about exactly this. No legitimate service DMs you first, charges an upfront "release fee," or asks for a seed phrase.</li>
</ul>
<div class="warn"><p><b>We never ask for seed phrases, private keys, or wallet passwords</b> — from anyone, ever. If a "service" needs those, it isn't a service.</p></div>
<h2>Where Bitcoin hides in an estate</h2>
<ul>
<li><b>Tax returns and the accountant's file</b> — crypto purchases and disposals are often declared; this is frequently how families first learn it existed at all.</li>
<li><b>Email</b> — purchase confirmations, withdrawal notices, hardware wallet order emails, exchange statements.</li>
<li><b>Bank and card statements</b> — transfers to exchanges name the company and the dates.</li>
<li><b>Devices</b> — an old laptop or phone with a wallet app; a small USB-like hardware wallet (Ledger/Trezor) in a desk or safe. <b>Do not guess a hardware wallet's PIN</b> — a few wrong tries can wipe it.</li>
<li><b>Paper</b> — a folder of printouts, a notebook with 12–24 words written in it. If you find words: don't photograph them, don't send them to anyone, don't type them into any website. Store the paper securely and treat it like cash.</li>
</ul>
<h2>What an executor actually needs</h2>
<p>An estate needs a documented inventory: what accounts, wallets and addresses are known; what's confirmed on the public blockchain; what's a lead; and what's honestly unknown. That documentation is exactly what an investigation produces — evidence the estate file, the accountant, and the beneficiaries can rely on, without anyone promising the Bitcoin can be recovered. A single address found in the papers can be checked with a Wallet Report ($4.99). This guide is general information, not legal advice — for the estate's legal questions, your estate lawyer is the right call.</p>
<p>For the practical side, our <a href="https://lostbitcoin.org/checklist">free executor checklist</a> walks through the first 72 hours, first week, and first month in order. And if the papers turn up a public Bitcoin address, the <a href="https://lostbitcoin.org/watch">watch-only monitor</a> ($50 CAD/year) can email you if coins ever move — it only ever needs the public address, never keys or passwords.</p>
""",
        "faq": [
            ("The will mentions Bitcoin but there are no passwords. Is it gone?",
             "Not automatically. The trail is usually in email, statements, tax records and devices — that's the investigation."),
            ("Can we just use their password to log in?",
             "Use the exchange's deceased-account/estate process instead. It's the lawful route and it protects the executor."),
            ("We found a hardware wallet but no PIN and no words. Now what?",
             "Preserve it untouched. An investigation can document what exists and what the realistic options are — including, sometimes, that access may not be possible. Honest answers beat false hope."),
        ],
    },
    {
        "slug": "bitcoin-recovery-service-scams",
        "title": "Bitcoin Recovery Service Scams: 9 Red Flags Before You Pay Anyone",
        "description": "Searching 'bitcoin recovery service scam' before you pay? Good instinct. The 9 red flags every fake recovery service shows — and a checklist you can use on any service, including us.",
        "dek": "If you're reading this, there's a decent chance you're mid-conversation with someone who says they can get your Bitcoin back. Pause. Pausing is free, and it's the one move the scammers can't counter — everything on this page can be checked in ten minutes, before any money moves.",
        "body": """
<div class="notice"><p><b>Got a message you're unsure about right now?</b> Paste it into our <a href="/scam-check">free scam checker</a> — it scans for the patterns on this page automatically, in your browser, and nothing you paste is sent or stored.</p></div>
<h2>Why this scam works so well</h2>
<p>Losing Bitcoin hurts, and the fake-recovery industry knows it. The FBI has warned about crypto recovery scams that charge upfront fees for recoveries that never happen — and the cruellest version targets people <i>who were already scammed once</i>, promising to recover the stolen funds for one more "fee." Real help exists. It just never looks like this:</p>
<h2>The 9 red flags</h2>
<ul>
<li><b>They contacted you first.</b> A DM, a comment reply, an email out of nowhere. Legitimate services wait to be found; hunters go looking for the already-hurt.</li>
<li><b>They guarantee recovery.</b> Nobody can. Access depends on what survived — a file, an account, a record. A guarantee is a lie told to close a sale.</li>
<li><b>They ask for your seed phrase, private keys, or wallet password.</b> This is the whole scam in one step. With those, they don't recover your Bitcoin — they take it. No exceptions, no "we need it to verify."</li>
<li><b>There's an upfront "release," "activation," or "tax" fee</b> before funds you've never seen can be "unlocked." Classic advance-fee fraud. Real recovered money never needs a toll booth.</li>
<li><b>They want remote access to your computer</b> (AnyDesk, TeamViewer, "let me just do it for you"). That's not support; that's hands in your pockets.</li>
<li><b>They show you a "recovered balance."</b> A screenshot, a dashboard login they gave you, an address with money in it. Balances are <i>public</i> — anyone can show you an address. Showing isn't recovering.</li>
<li><b>Pressure and secrecy.</b> "Act today," "don't tell your bank," "your family won't understand." Urgency is the tool; isolation is the setup.</li>
<li><b>Payment only in crypto, gift cards, or wire to a person</b> — no real checkout, no receipt, no business you can look up. Money sent that way is gone by design.</li>
<li><b>They impersonate.</b> Fake exchange support, fake wallet companies, lookalike websites, "official" emails. Type addresses yourself; never arrive from a link someone sent you.</li>
</ul>
<h2>The verify-us checklist</h2>
<p>Don't trust a service's claims — run its tests. Here's ours, and you should apply it to anyone, <b>including us</b>:</p>
<ul>
<li><b>Type the address yourself</b> (lostbitcoin.org) instead of clicking links.</li>
<li><b>Prices in public, before signup:</b> free assessment; Investigation Report $9.99, only offered when a credible lead exists; Wallet Report $4.99.</li>
<li><b>Payment through a real card checkout</b> (Stripe) with receipts — never crypto-first, never person-to-person.</li>
<li><b>A written report</b> that separates what's <i>confirmed</i> from what's a <i>possible lead</i> from what's honestly <i>unknown</i>.</li>
<li><b>We refuse your seed phrase even if you offer it.</b> Our system actively rejects them. That's what a real service's "no" sounds like.</li>
</ul>
<h2>If you've already paid — or shared</h2>
<ul>
<li><b>Stop contact, and don't pay the second fee.</b> The "we found it, just one release payment" message is the second scam arriving.</li>
<li><b>If you shared a seed phrase:</b> treat that wallet as public. From a clean device, move anything remaining to a brand-new wallet.</li>
<li><b>Save everything</b> — chats, addresses, receipts — and report it: in Canada, the Canadian Anti-Fraud Centre; in the US, the FBI's IC3 and the FTC. Reporting rarely returns money, but it's how these operations get shut down.</li>
</ul>
""",
        "faq": [
            ("Is any Bitcoin recovery legitimate?",
             "Investigation is; magic isn't. A legitimate service documents what happened, checks evidence against the public blockchain, and guides your next steps. Whether access is possible depends on what survived — and honest services say so, in writing, before you pay."),
            ("A service says my Bitcoin is \"located\" and I owe a fee to release it. Real?",
             "No. Locating a public balance is free and instant — it proves nothing about access. The fee is the product they're selling."),
            ("Can a real service ever need my password?",
             "Your exchange account recovery goes through the exchange itself. Your wallet password is yours alone. Anyone asking for either is red flag #3 — walk away."),
        ],
    },
    {
        "slug": "did-i-ever-have-bitcoin",
        "title": "Did I Ever Have Bitcoin? How to Find Out for Sure",
        "description": "Wondering if you ever actually bought Bitcoin years ago? There's no registry to look you up in — but buying almost always left a trail. Here's how to check, step by step.",
        "dek": "Maybe you bought a little Bitcoin in 2015 and life moved on. Maybe a family member mentioned it, or you found something odd in old paperwork. The honest starting point: there is no list of Bitcoin owners anywhere, and nobody can look you up by name. But almost nobody bought Bitcoin without leaving evidence — and evidence can be checked.",
        "body": """
<h2>The short answer</h2>
<p>Bitcoin has no registry, no head office, and no account with your name on it. Coins are controlled by whoever holds the keys to an address — and addresses are public strings of characters, not names. So the question "did I ever have Bitcoin?" is never answered by a lookup. It's answered by a trail: the records of buying it, and the public blockchain record of where it went. Both can still exist years later — blockchain records are permanent, and email and bank records often outlast our memories.</p>
<h2>The five places the trail hides</h2>
<ul>
<li><b>Your old email.</b> Search every mailbox you've ever had for the names of exchanges (Coinbase, Kraken, QuadrigaCX, Coinsquare, Newton, Shakepay, Mt. Gox) and for words like "purchase confirmation," "withdrawal," and "deposit." A single confirmation email can date and place the whole story.</li>
<li><b>Bank and credit card statements.</b> Transfers to an exchange name the company and the exact dates. Even a small $50 or $100 transfer from years ago is a confirmed starting point.</li>
<li><b>Tax records.</b> If you (or your accountant) ever declared a purchase or a sale, it's written down. For executors, this is often the very first sign Bitcoin existed in an estate at all.</li>
<li><b>Old devices.</b> A retired laptop or phone may hold a wallet app, a browser still signed in somewhere, or backup files. Don't wipe, update, or "clean up" old devices before they're checked — tidying up is how trails get destroyed.</li>
<li><b>Paper and hardware.</b> A notebook, a printed page, a small USB-like device (a Ledger or Trezor). If you find 12–24 handwritten words, that's a seed phrase: never photograph it, never type it into a website, never send it to anyone. Store it like cash.</li>
</ul>
<h2>What the evidence can actually prove</h2>
<ul>
<li><b>An address tells its whole public story.</b> If you find a Bitcoin address anywhere in the trail, its complete history is public and checkable: when it was first and last used, how much it received and sent in total, and what it holds now. That's what a Wallet Report ($4.99) documents in plain English. One warning that matters: a balance proves the address holds Bitcoin — it never, by itself, proves the Bitcoin is yours or that you can still access it.</li>
<li><b>An exchange account is often recoverable</b> through the exchange's own sign-in and account-recovery process, using the original email. Exchanges that shut down are harder — some, like QuadrigaCX, went through court-supervised processes — but records of what you held can still matter.</li>
<li><b>Sometimes the honest answer is "unknown."</b> If every record is gone, a good investigation says so plainly instead of inventing hope. Knowing for sure — one way or the other — is worth something by itself, especially for taxes and estates.</li>
</ul>
<h2>Two traps to avoid while you check</h2>
<ul>
<li><b>Anyone claiming a name-based lookup is lying.</b> There is no database of Bitcoin owners to search — a service that says "we found your Bitcoin, pay a fee to release it" is running the oldest scam in this space. Locating a public balance is free and proves nothing.</li>
<li><b>Never "check" by entering secrets.</b> No website, app, or person needs your seed phrase or wallet password to tell you whether you had Bitcoin. The moment one asks, you're not being helped — you're being robbed.</li>
</ul>
<h2>A simple order of operations</h2>
<ul>
<li><b>First,</b> search old email and statements — an hour of searching beats a week of guessing.</li>
<li><b>Second,</b> preserve any old device or paper exactly as you found it.</li>
<li><b>Third,</b> if you find an address, check it before concluding anything — addresses that look empty sometimes aren't the whole story, and busy ones settle the question immediately.</li>
<li><b>Fourth,</b> if the trail points somewhere real, that's a credible lead — and that's the only point where a paid Investigation Report ($9.99) makes sense. If there's no lead, you shouldn't be charged, and we won't offer one.</li>
</ul>
""",
        "faq": [
            ("Can you look me up by name or email and tell me if I had Bitcoin?",
             "No — and neither can anyone else. No such registry exists. What an investigation does is follow your evidence: emails, statements, tax records, devices, and any addresses, and check them against the public blockchain."),
            ("I bought on an exchange that shut down years ago. Is there any point checking?",
             "Yes. Your own records (emails, statements) can still prove what you bought and when, and some defunct exchanges have claims or distribution processes where documentation matters. What can be recovered varies — an honest assessment separates what's confirmed from what's unknown."),
            ("What if the answer turns out to be that I never had any, or it's gone?",
             "Then that's the answer, and it comes from the free assessment — the paid report is only offered when a credible lead exists. For many people, especially executors settling an estate, a documented 'no' is genuinely valuable."),
        ],
    },
    {
        "slug": "old-laptop-lost-bitcoin",
        "title": "Lost Bitcoin on an Old Laptop? Don't Wipe It — Do This Instead",
        "description": "An old laptop might hold a wallet file, a wallet app, or the signed-in browser and email that unlock everything. Before you wipe, sell, or recycle it — read this.",
        "dek": "It's in a closet, a drawer, the corner of the office: a laptop from 2013 that takes ten minutes to boot. If you bought Bitcoin back then, that machine may be the single most valuable object in your house right now — not because of what's on the screen, but because of the files, sessions, and email it quietly kept.",
        "body": """
<h2>Why an old laptop matters so much</h2>
<p>Early Bitcoin lived on computers, not phones. An old laptop can hold a wallet program (Bitcoin Core, Electrum, Multibit) with its wallet file, a browser still signed in to an exchange, or the email account that every password reset in the world points to. Any one of those can be the thread that unravels the whole story. People rarely lose Bitcoin all at once — they lose it in the moment they wipe, reset, sell, or recycle the machine that held the only copy of the keys.</p>
<h2>What NOT to do</h2>
<ul>
<li><b>Don't wipe it, reset it, or reinstall the operating system.</b> A factory reset is designed to destroy exactly what you're looking for.</li>
<li><b>Don't run cleaners, updaters, or "helpful" recovery tools on it</b> before it's been looked at. Work should happen on copies, never on the only original.</li>
<li><b>Don't sell it, gift it, or take it to e-waste recycling yet.</b> There is no undo.</li>
<li><b>Don't let anyone remote into it.</b> No legitimate helper needs to drive your computer — and the ones who insist on it are after what's on it.</li>
<li><b>Don't guess wallet passwords on the original files.</b> Write guesses down on paper instead.</li>
</ul>
<h2>What to do instead</h2>
<ul>
<li><b>Charge it and turn it on — that's all.</b> Note what you see: wallet programs, browser bookmarks, email accounts. Take photos of the screen for your records (never of any 12–24 word seed phrase, if one appears — that stays off every camera and cloud).</li>
<li><b>Look for the landmarks:</b> a file called wallet.dat; folders named Bitcoin, Electrum, or Multibit; a browser with saved logins; an email app with old purchase confirmations.</li>
<li><b>Write down any Bitcoin address you find</b> — in an email, a text file, a wallet program's "receiving addresses." An address can be checked against the public blockchain immediately, safely, and without touching the laptop again.</li>
<li><b>Keep the laptop somewhere safe and unplugged from daily use.</b> Treat it the way you'd treat a safe deposit box key.</li>
</ul>
<h2>What a check can tell you</h2>
<p>If you find an address, a Wallet Report ($4.99) documents its full public history in plain English: whether it was ever used, what it received and sent, and what it holds now. If the laptop holds a wallet file but the password is gone, an investigation can identify the wallet type and era, inventory your records and password clues, and classify honestly what's confirmed and what's unknown. What nobody can honestly do is promise the laptop's Bitcoin can be recovered — that depends entirely on what survived on it.</p>
""",
        "faq": [
            ("The laptop won't turn on. Is it over?",
             "Usually not. A dead laptop's hard drive can often be read by a computer technician, and the wallet files copied off it. Never hand over passwords or seed phrases to anyone in the process — files can be copied without them."),
            ("I already wiped or reset the laptop. Hopeless?",
             "The wallet files are likely gone, but the trail may not be: exchange accounts, purchase emails, and bank records often survive elsewhere. That's what the free assessment checks."),
            ("Is the Bitcoin actually 'on' the laptop?",
             "The coins live on the public blockchain. The laptop holds the keys and records that control and prove them — which is why preserving it matters so much."),
        ],
    },
    {
        "slug": "bitcoin-address-balance-access",
        "title": "Your Bitcoin Address Shows a Balance — Can You Actually Access It?",
        "description": "Anyone can look up any Bitcoin address and see its balance — that part is free, public, and proves nothing about ownership. Here's the difference between seeing Bitcoin and being able to spend it.",
        "dek": "You found an address — in an old email, a screenshot, a notebook — and a website shows it holding Bitcoin. Real Bitcoin, right there on the screen. So is it yours? Can you get it? This is the exact moment where honest information matters most, because it's also the moment scammers wait for.",
        "body": """
<h2>Seeing is free. Seeing proves almost nothing.</h2>
<p>Bitcoin's blockchain is a public record. Every address, every transaction, every balance is visible to anyone, forever — no account, no permission, no fee. So when a website shows "your" address holding 0.5 BTC, it has shown you something anyone on Earth can see. It has <b>not</b> shown that the Bitcoin is yours, and it has not moved you one inch closer to spending it. Balance proves existence. It never proves ownership, and it never proves access.</p>
<h2>Access is a completely separate question</h2>
<p>Spending Bitcoin requires the private key for that address, and keys live in specific places. Which of these is true decides everything:</p>
<ul>
<li><b>The address belongs to a wallet you still have</b> — a wallet app, a wallet file, a hardware wallet, or a written seed phrase backup. Then access may be straightforward, and the wallet itself is the tool. (Never type a seed phrase into any website to "check" — that's how wallets get emptied.)</li>
<li><b>The address was yours, but the wallet is lost.</b> Then the question becomes what survived: a file, a device, a backup, password clues. That's an investigation, and the honest answer can range from "very promising" to "unknown."</li>
<li><b>The address belongs to an exchange.</b> Exchanges hold Bitcoin in their own addresses. If the address is an exchange's, your route is the exchange account itself — sign-in and account recovery with the exchange — not the address.</li>
<li><b>The address was never yours.</b> People save addresses for many reasons — a payment they made, a donation, an example from a forum. An address in your notes with a balance is a lead, not a conclusion.</li>
</ul>
<h2>What a Wallet Report actually does</h2>
<p>A Wallet Report ($4.99) documents the address's complete public story in plain English: when it was first and last used, how much it received and sent in total, what it holds now, and whether the activity pattern fits your story — bought in 2014 and untouched since, say. It's evidence you can act on and share with family or an executor. What it can't do is give you the keys: no report can, and anyone who says otherwise is selling the next step of a scam.</p>
<div class="warn"><p><b>The classic trap:</b> a "recovery service" shows you an address with a balance — free information — then charges a "release fee" to unlock it. There is nothing to release. Locating was never the hard part.</p></div>
<p>And if the address does hold coins you can't yet reach, you don't have to keep checking it by hand: the <a href="https://lostbitcoin.org/watch">watch-only monitor</a> ($50 CAD/year, up to 25 addresses) emails you if the coins move. It only needs the public address — never a seed phrase, private key, or password.</p>
""",
        "faq": [
            ("Someone showed me an address and said it's my recovered Bitcoin. Is it?",
             "They showed you a public web page. Until Bitcoin moves using keys you control, nothing has been recovered — and any 'release fee' they request is the actual product being sold."),
            ("The balance hasn't moved in years. Does that mean it's mine and waiting?",
             "It means the keys haven't been used. Millions of addresses sit untouched because their keys are lost, saved, or simply patient. Stillness tells you nothing about whose keys they are."),
            ("What do I need to actually spend Bitcoin from an address?",
             "The wallet or backup that holds its private keys — a wallet file and its password, a hardware wallet and its PIN, or a seed phrase kept offline. Those never get shared with anyone, including us: we investigate records and public evidence only."),
        ],
    },
    {
        "slug": "quadrigacx-lost-bitcoin",
        "title": "QuadrigaCX Took Your Bitcoin? What Happened — and What's Still Possible",
        "description": "QuadrigaCX collapsed in 2019 and Canadians lost millions. If you had Bitcoin there, here's what happened, what the bankruptcy process did, and what your own records can still do for you.",
        "dek": "If you bought Bitcoin in Canada in the 2010s, there's a good chance you used QuadrigaCX — for years it was the country's biggest exchange. Then, in early 2019, it vanished into one of the strangest collapses in finance. Here's the honest version of what happened to the money, and what may still be worth doing.",
        "body": """
<h2>What happened, briefly</h2>
<p>QuadrigaCX stopped withdrawals, its founder was reported dead, and the exchange entered court-supervised bankruptcy in 2019 with roughly 76,000 users owed money. The court-appointed trustee (EY) investigated, recovered what could be recovered, ran a claims process for users, and made partial distributions to creditors whose claims were accepted. For most users who filed claims, that process — not the full balance — was the recovery. This is general information, not legal advice; the trustee's published materials are the authority on the claims process itself.</p>
<h2>Update (November 2026): a second dividend is being paid</h2>
<p>On September 25, 2026, the trustee declared a <b>second interim dividend</b> of 3.214844 cents per dollar of proven claim, and payments began on <b>November 2, 2026</b>. Added to the first dividend paid in 2023 (13.094156 cents per dollar), creditors with accepted claims have now received <b>16.309 cents on every dollar</b> claimed — against 17,823 accepted claims totalling about $305 million. Each payment is reduced by the bankruptcy levy, and the trustee says a final distribution is still to come, with no amount or date set yet.</p>
<p>If your claim was already accepted, there is no new claim to file for this dividend — the trustee pays against the claim already on its register. If you are not sure whether your claim was accepted, or your mailing address has changed since 2019, the trustee's published case materials are the place to check; they are the authority on the claims process. And if someone contacts you offering to "release" your dividend for a fee, that is a scam — the trustee does not charge creditors to be paid.</p>
<h2>What your own records can still prove</h2>
<ul>
<li><b>QuadrigaCX emails</b> — account confirmations, deposit and withdrawal notices. Withdrawal emails matter most: they may contain the address your Bitcoin was sent to.</li>
<li><b>Bank records</b> — Interac e-transfers and wires to QuadrigaCX/Fortress establish amounts and dates.</li>
<li><b>Tax filings</b> — purchases or losses you declared create a dated paper trail.</li>
</ul>
<h2>What may still be possible</h2>
<ul>
<li><b>Bitcoin you withdrew before the collapse.</b> If you ever moved coins off QuadrigaCX to your own wallet, that Bitcoin was never the exchange's — it sits at the address you withdrew to, on the public blockchain, to this day. Finding that address (in a withdrawal email, an old wallet, a notebook) turns a QuadrigaCX story into a checkable one: a Wallet Report ($4.99) documents exactly what that address holds and what happened to it.</li>
<li><b>Other accounts from the same era.</b> Many QuadrigaCX users also bought or held elsewhere — another exchange, a wallet app. An investigation inventories the whole trail, not just the famous collapse.</li>
<li><b>A documented loss.</b> For tax and estate purposes, a written record of what was held, what was claimed, and what was received can matter. Your accountant is the right call on how to use it.</li>
</ul>
<div class="warn"><p><b>Beware the second wave:</b> "Quadriga recovery agents" charging fees to reopen claims or release funds are a known scam pattern. The only real process was the trustee's. Nobody legitimate charges you to recover QuadrigaCX money today.</p></div>
""",
        "faq": [
            ("Did QuadrigaCX users get anything back?",
             "Yes — two interim dividends so far. The first (2023) paid 13.094156 cents per dollar of proven claim; the second, declared September 25, 2026 with payments from November 2, 2026, adds 3.214844 cents, for a running total of 16.309 cents on the dollar. A final distribution is still to come. The trustee's process is the complete and only official channel."),
            ("I never filed a claim. Can someone reopen it for a fee?",
             "Claims deadlines passed years ago, and no third party can reopen them. Anyone charging a fee to do so is running a scam — keep your records, and don't pay."),
            ("I withdrew Bitcoin from QuadrigaCX to my own wallet before it collapsed. Where is it?",
             "At the address you withdrew to — withdrawals are permanent public records. Find the address in your withdrawal email or old wallet and it can be checked today. That's one of the most promising QuadrigaCX-era leads there is."),
        ],
    },
    {
        "slug": "when-we-refuse-your-money",
        "title": "When We Will Refuse Your Money",
        "description": "Lost Bitcoin will not sell you a report when there is nothing to report. Here is the full list of the situations where we refuse payment — and what you get instead, for free.",
        "dek": "Most businesses in this space take your money first and explain later. We do the opposite: the free assessment comes first, and a paid report is only offered when the assessment finds something real to report.",
        "body": """
<p>Here is the list, in plain English, so you can hold us to it.</p>
<h2>We will not sell you an Investigation Report when there is no credible lead</h2>
<p>A credible lead is something specific enough to investigate: an address with activity, a purchase record, a wallet file, an exchange account, a device that has not been searched. If the free assessment finds none of those, no $9.99 offer appears at all — and checkout will refuse one if it is attempted. You are not charged, and you are not left guessing: the assessment tells you what was checked and what would change the answer.</p>
<h2>We will not sell you the guided walkthrough when there is nothing to walk through</h2>
<p>The $6.99 AI-guided walkthrough is a guided tour of the next steps for a real lead. With no lead, there are no next steps to guide, so it is gated the same way as the report. The one exception is the Wallet Report path: there, an address you provide counts as the lead, so Wallet Report customers are unaffected.</p>
<h2>We will not charge you for an address that was never used — as an investigation</h2>
<p>If the only address you have has never had a single transaction, there is no investigation to sell you on it: the blockchain record is empty, and we will say so in the free assessment. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) can still document that empty record in writing if you want a dated record of it — for example, for an estate file — but we will not dress it up as a discovery, and we will never offer you the $9.99 Investigation Report on an address with nothing to investigate.</p>
<h2>We will not take your money for a report that says "nothing found"</h2>
<p>That is the situation the rule above exists to prevent. A paid report should contain findings — confirmed, strong possibility, or possible lead — and the next steps that follow from them. If the honest finding is "unknown," that finding comes from the free assessment, not from a $9.99 purchase.</p>
<h2>We will refuse your seed phrase, private key, and wallet password — even if you offer them</h2>
<p>Our system actively rejects seed phrases typed into the address box, and we never ask for or store them anywhere else. No legitimate service needs the thing that can spend your money in order to investigate what happened to it. Anyone who asks for it — including anyone using our name — is trying to steal your Bitcoin.</p>
<h2>We will not guarantee recovery, and we will not take a fee that pretends we can</h2>
<p>Recovery is never guaranteed, and no report we sell says otherwise. If the coins moved years ago to an address nobody can identify, or the only copy of the keys is provably destroyed, we will tell you that instead of selling you hope. The recovery industry's standard deal is 10–20% of the wallet, payable only if they succeed — and only if you hand them a wallet file. We do not crack passwords and we do not take a percentage of anything. Our flat prices are on the homepage, and they are the whole price.</p>
<h2>We will not contact you first, and we will not take payment anywhere but the site</h2>
<p>We will never DM you on Telegram, WhatsApp, Reddit, or anywhere else. We will never ask you to pay in Bitcoin, or to send money to a wallet address, or to pay a "release fee" or "tax" to unlock anything. The only way to start is the free assessment on lostbitcoin.org, and the only payment route is Stripe checkout on the site. If someone contacts you claiming to be us and asking for any of the above, it is not us.</p>
<h2>What you get instead, for free</h2>
<ul>
<li><b>The assessment itself.</b> What was checked, what was found, and what was not — classified honestly as confirmed, strong possibility, possible lead, or unknown.</li>
<li><b>What would change the answer.</b> For example: "if you find any email from an exchange dated 2015–2018, or a file named wallet.dat, this case reopens." A dead end with a door left open is worth more than a dead end dressed up as a report.</li>
<li><b>Nothing to buy, nothing to chase.</b> If there is no lead, there is no offer to decline. You can walk away knowing you checked, for free.</li>
</ul>
""",
        "faq": [
            ("Is this just marketing? How do I know you actually refuse payment?",
             "The rule is enforced by the site, not by a promise: the checkout step checks for a credible lead before it will take payment for the Investigation Report or the walkthrough. And the free assessment is genuinely free — no card is asked for before it."),
            ("I was told my Bitcoin is gone forever. Will you still charge me to check?",
             "No. The assessment is free, and if it confirms there is nothing to chase, that is the answer — free, in writing, with what would change it."),
            ("My address shows a balance. Does that mean you will sell me a report?",
             "A balance is a lead, so a Wallet Report ($4.99) can document exactly what that address shows. A balance alone does not prove the Bitcoin is yours or that you can access it — a report will say that plainly, and the Investigation Report is only offered when the assessment finds a credible lead to investigate further."),
            ("What if I disagree with a \"no lead\" finding?",
             "Bring the evidence: an old email, a statement, a device, a second address. New evidence reopens the case, and the assessment can be run again."),
        ],
    },
    {
        "slug": "restored-bitcoin-wallet-shows-zero",
        "title": "Restored Your Bitcoin Wallet and It Shows Zero? Read This Before You Panic",
        "description": "You restored your wallet from its seed phrase and the balance says zero. That usually means the wallet is looking in the wrong place — not that the Bitcoin is gone. The four causes, in order.",
        "dek": "You found your seed phrase, restored the wallet, it opened — and the balance is zero. This is one of the most common sights in Bitcoin, and one of the most misleading: a zero on screen usually means the wallet is looking at the wrong set of addresses, not that your coins are gone.",
        "body": """
<h2>First, check the address — not the app</h2>
<p>The blockchain is the ground truth, and the app is only a window. If you know any address you actually used back then (from an exchange withdrawal email, a statement, or a notebook), look it up on a public block explorer, or have it checked. If that address shows your balance, your Bitcoin exists — and everything below is about making a wallet look at the right place. If you have no address at all, that check is what an investigation starts with.</p>
<h2>Cause 1: the passphrase (the "25th word")</h2>
<p>Many wallets offer an optional passphrase on top of the 12 or 24 words. It is not a password for the same wallet — it creates a completely different wallet. Restore without it (or with a slightly different one — it is case-sensitive, and a typo counts) and you get a perfectly valid, perfectly empty wallet. If your original setup used a passphrase, the words alone will never show the balance. Think hard about whether you set one, and try the exact spellings you would have used — on the device or app itself, never on a website.</p>
<h2>Cause 2: the address type</h2>
<p>Bitcoin addresses come in generations: Legacy (starting with 1), SegWit (3), and Native SegWit (bc1). A wallet restored in an app that defaults to a newer type may show only new-style addresses — an empty set — while your coins sit on the older type from the same seed. Look in the app's restore or advanced settings for the address type or "script type," and check each type before concluding anything.</p>
<h2>Cause 3: the derivation path and accounts</h2>
<p>Under the hood, wallets find addresses by following a "derivation path," and different apps and eras used different ones (you may see numbers like m/44', m/49', m/84' — each points at a different address family). Some apps let you choose the path during restore. Also check for additional accounts: many wallets support Account 2, 3, and so on under the same seed, and an empty Account 1 says nothing about the others.</p>
<h2>Cause 4: the restore itself</h2>
<p>A wallet that is still syncing can show zero until it catches up — give it time on a good connection. And confirm you restored into the same kind of wallet you had: a seed restored into a different coin's wallet (Bitcoin Cash, for example) shows that coin's empty addresses, not your Bitcoin.</p>
<h2>What not to do at this moment</h2>
<ul>
<li><b>Never type your seed phrase into a website</b> — not a "validator," not a "sync tool," not a chat window. That is the exact moment scammers design for, and it is how restored wallets get emptied.</li>
<li><b>Don't pay anyone to "fix the sync" or "restore the balance."</b> There is no such service; the fix is a setting, not a payment.</li>
<li><b>Don't keep creating new wallets or moving files around.</b> Write down what you tried, in order. Methodical beats frantic, and your notes are evidence if you ask for help.</li>
</ul>
<h2>How an investigation helps here</h2>
<p>Before wrestling settings blindly, it helps to know the target: which of your addresses actually hold Bitcoin, and how much. If you have any address from the period, a Wallet Report ($4.99) documents exactly what the blockchain shows for it — so instead of guessing whether the coins exist, you know what the restored wallet needs to find. And the free assessment will say plainly if there is nothing on-chain to aim at.</p>
""",
        "faq": [
            ("My seed phrase is definitely correct. How can the balance be zero?",
             "Because the words are only part of the address calculation. A passphrase (25th word), a different address type, or a different derivation path all produce a different, empty set of addresses from the same correct words. Correct words plus the wrong settings equals a convincing zero."),
            ("Can I check whether my Bitcoin exists without fixing the wallet first?",
             "Yes — the blockchain record is public. Any address you used can be checked directly: if it shows a balance, the Bitcoin exists and the problem is the wallet's view, not the coins. That is exactly what a Wallet Report ($4.99) documents in plain English."),
            ("Someone offered to restore my balance if I share my screen or my seed phrase. Is that legitimate?",
             "No. Nobody legitimate needs your seed phrase or a screen share to help you, and no fee can 'restore' a balance. The real fixes are settings in your own wallet app. Anyone asking for the phrase is trying to take the Bitcoin, not recover it."),
        ],
    },
    {
        "slug": "shakepay-find-your-bitcoin-address",
        "title": "Bought Bitcoin on Shakepay? How to Find an Address That's Actually Yours",
        "description": "The address in Shakepay's 'Add Funds' screen belongs to Shakepay, not you — checking it shows their activity, not yours. Where your own address actually is: in a past send.",
        "dek": "You bought and sold Bitcoin on Shakepay over the years, and now you want to see your history. So you open the app, find a Bitcoin address, and check it — and it shows millions moving, or nothing at all. Neither result is about you. Here is why, and where your address really is.",
        "body": """
<h2>The trap: the deposit address is not yours</h2>
<p>The address Shakepay shows you for adding funds is a <b>deposit address</b>. It belongs to Shakepay. They issue addresses to receive customer deposits, they rotate them, and the Bitcoin that arrives is pooled with everyone else's. An old one still works — which makes it look like "your" address — but checking it on the blockchain shows Shakepay's treasury activity: enormous sums that have nothing to do with your account, or a long-drained address that shows nothing. Either way, it cannot tell you what you held. This is not a Shakepay trick; every exchange works this way, including Newton, Coinsquare, Kraken, and Coinbase.</p>
<h2>Where your address actually is: in a past send</h2>
<p>An address becomes personally yours the moment Bitcoin moves to a wallet you control. So the address worth checking is the <b>destination of a past send out of the exchange</b> — a withdrawal to your own wallet. That address received your coins, and its blockchain record is your history: what arrived, what later moved, what is still there.</p>
<h2>How to find it in Shakepay</h2>
<ol>
<li>Open the Shakepay <b>mobile app</b> — the desktop site shows less transaction detail.</li>
<li>Tap your Bitcoin balance to open the BTC transaction history.</li>
<li>Look for a past <b>send</b> to an external wallet (not a buy or a sell — those happened inside Shakepay and never touched the blockchain in your name).</li>
<li>Open that transaction and follow its transaction ID, or its "view on the blockchain" link. On the blockchain record, the <b>destination address</b> is the one your coins actually moved through.</li>
</ol>
<p>That address is safe to share and safe to check — it is public information by design. It is also the only thing you ever need: never a seed phrase, never a password.</p>
<h2>If you never sent Bitcoin out</h2>
<p>Plenty of people only ever bought and sold inside the exchange. If that is you, there is no personal address to find — your history lives in Shakepay's own records, and the honest move is to download your transaction history or statements from the app. No blockchain report can show activity that never left the exchange, and anyone who says otherwise is guessing. Those records still matter: purchase confirmations and statements are exactly the kind of evidence an investigation works from.</p>
<h2>What to do with the address once you have it</h2>
<p>Look it up on any public block explorer, or bring it to our free assessment. A Wallet Report ($4.99) then documents the address in plain English: everything it received and sent, what it holds now, and what that does and does not prove. People are often surprised in both directions — an address they forgot turns out to have a real history, or one they worried about turns out never to have been used at all. Either way, you end up knowing, instead of wondering.</p>
""",
        "faq": [
            ("Why does my Shakepay deposit address show millions of dollars?",
             "Because it is Shakepay's address, not yours. Deposit addresses receive funds from thousands of customers into the exchange's pooled wallets. The activity is real — it just isn't your activity."),
            ("I only bought and sold inside Shakepay. Is there an address with my history?",
             "No — buys and sells inside an exchange are bookkeeping entries on the exchange's own ledger, not blockchain transactions in your name. Your record is Shakepay's transaction history and statements, which you can download from the app."),
            ("Is it safe to paste my address into a checker or a report?",
             "Yes. A Bitcoin address is public — anyone can look it up, and looking changes nothing and risks nothing. What is never safe to share is a seed phrase, a private key, or a wallet password. We will never ask for those."),
        ],
    },
    {
        "slug": "bought-bitcoin-years-ago-where-to-start",
        "title": "Bought Bitcoin Years Ago and Don't Know Where to Start? Start Here",
        "description": "Bought Bitcoin years ago and don't know where to start? Nothing is urgent — and you don't need to know how Bitcoin works. The calm, plain-English first steps: old email, statements, and devices.",
        "dek": "You bought some Bitcoin years ago — on a computer that's long retired, or through a company you can barely remember — and now you're not sure where it went, or even whether you still have it. That lost feeling is completely normal, and nothing about this is urgent today. Here is the calm way to start.",
        "body": """
<h2>First: nothing is urgent today</h2>
<p>If you bought Bitcoin years ago and now feel lost, you are in good company — and you are not behind. Bitcoin has no expiry date, no deadline, and no account that closes because you took your time. Nothing on this page needs to happen today, and nothing needs to happen in a hurry. In fact, hurrying is the one thing to avoid: the people who want you to act fast are almost never trying to help you. Anyone who says "act now or it's gone forever" is trying to frighten you into a mistake. Take your time. A slow, careful search beats a fast, panicked one every time.</p>
<h2>The three evidence piles</h2>
<p>Almost every old Bitcoin purchase left a trail, and that trail lives in one of three places. You don't need to know how Bitcoin works to search them — you're just looking for paperwork.</p>
<ul>
<li><b>Your old email.</b> Search every mailbox you've ever had — including ones you rarely open — for the names of exchanges (Coinbase, Kraken, QuadrigaCX, Coinsquare, Newton, Shakepay) and for words like "purchase confirmation" and "withdrawal." One confirmation email can carry the date, the amount, and sometimes even the address.</li>
<li><b>Bank and credit card statements.</b> A transfer to an exchange names the company and the exact date, even years later. Even a small amount — $50 or $100 — is a confirmed starting point.</li>
<li><b>Old devices.</b> A retired laptop, an old phone, a drawer with a USB stick. A wallet app, a browser still signed in, or a file called wallet.dat may be sitting there. Look — but don't change anything yet.</li>
</ul>
<h2>Preserve everything before you tidy anything</h2>
<p>This is the rule that matters most: <b>don't wipe, reset, or throw away anything before it's been checked.</b> Don't delete old email, don't run a cleanup on an old laptop, and don't recycle a device that might hold a wallet. Tidying up is how trails get destroyed — and there is no undo. Family can absolutely help you search the records: a son, daughter, or grandchild can go through email and statements with you, and that's a fine way to start. But your seed phrase and your passwords are different — those stay private, even from family. Never photograph them, never email them, never type them into any website, and never read them out to anyone who calls or messages you. No legitimate helper will ever need them.</p>
<h2>What the free assessment does</h2>
<p>Think of our free assessment as the structured version of this very search: you tell us what you found — an old email, a statement, a device, an address — and we check it against the public blockchain record and tell you, in plain English, what is confirmed, what is a strong possibility, what is a possible lead, and what is honestly unknown. A full Investigation Report ($9.99) is only offered when a credible lead is found. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents what a single address shows. The $6.99 AI-guided walkthrough is a guided tour of your next steps — again, only when there is a real lead to walk through. Nothing here is guaranteed, and if the honest answer is "we can't find anything," that answer comes from the free assessment, not from a purchase.</p>
""",
        "faq": [
            ("I don't remember if I actually bought Bitcoin or only thought about it. Can anyone check?",
             "No one can look you up by name — there is no registry of Bitcoin owners. But a purchase almost always left a trail: an old email, a bank transfer, a tax record. The free assessment follows that trail, and if nothing turns up, it says so plainly. 'We checked, and there's nothing here' is a real answer."),
            ("My family wants to help me look. Is that safe?",
             "Yes — for records. A family member searching old email and statements with you is a good start, and two pairs of eyes find more than one. Just keep your seed phrase and passwords private, even from family. Those are never shared, photographed, or typed into a website — by anyone, for any reason."),
            ("I found an old laptop. Should I turn it on?",
             "Yes — just turn it on and look. Note what you see: wallet programs, email accounts, saved logins. Don't wipe it, update it, or run any cleanup first, and don't let anyone remote into it. If you find a Bitcoin address anywhere, write it down — it can be checked safely against the public blockchain without touching the laptop again."),
        ],
    },
    {
        "slug": "bitcoin-purchase-confirmation-email",
        "title": "That Old Purchase Confirmation Email Is Evidence — Keep It",
        "description": "An old Bitcoin purchase confirmation email can carry the exchange, the date, the amount — sometimes even the address your coins went to. How to search for it, save it, and use it as evidence.",
        "dek": "That email from years ago you never deleted — the one confirming you bought Bitcoin — is worth more than you think. It is not just a memory. It is dated, written evidence of what happened, and it is often the single piece of paper that gets an investigation started.",
        "body": """
<h2>What a purchase confirmation actually contains</h2>
<p>When you bought Bitcoin through an exchange, the exchange emailed you a receipt. That receipt usually names the <b>exchange</b>, the <b>date</b> and the <b>amount</b> you bought — and sometimes more: a transaction ID, an order number, or the address the coins were withdrawn to. Each of those details is a fact an investigation can check against the public blockchain record, instead of relying on memory. Even a small purchase matters: a $50 buy in 2017 is a confirmed starting point, and the date alone can narrow a search from "sometime years ago" to a single week.</p>
<h2>How to search your old mailboxes</h2>
<p>Search every mailbox you have ever had — including ones you rarely open, old work accounts, and the inbox you used before your current one. Try the exchange names first: <b>Coinbase, Kraken, QuadrigaCX, Coinsquare, Mt. Gox</b>. Then try the phrases exchanges used in their subject lines: <b>"purchase confirmation"</b>, <b>"withdrawal"</b>, <b>"deposit"</b>, and <b>"order complete"</b>. Search your bank statements for the same company names too — a transfer to an exchange confirms the date and the amount even when the email is gone. Go slowly, and check the spam and trash folders as well; old receipts often ended up there.</p>
<h2>Save it before you share it</h2>
<p>When you find one, <b>save or print a copy right away</b> — a PDF, a screenshot, a printout in a folder. Then leave the original where it is. Do not forward the original email to strangers, and never send it to anyone who messages you offering to "recover" your Bitcoin. Genuine helpers never need your email forwarded to them, and "recovery" accounts that slide into your DMs are almost always scams. An email is safe to show to a service you have chosen yourself, on a website you typed in yourself — and nothing more.</p>
<h2>What one email can — and can't — do</h2>
<p>One confirmation email anchors an investigation: it fixes the date, the exchange, and the amount, and sometimes it points straight at the address your coins moved to. From there, the public blockchain record can be checked — what arrived, what later moved, what is still there — and each finding is classified honestly: <b>CONFIRMED</b>, <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. What an email cannot do is give you access. It proves the story; it is not the keys, and it does not open a wallet. That is exactly why it is the starting point, not the ending — and why it is worth keeping. Bring what you found to our free assessment, and we will tell you, in plain English, what it proves and what the next step is. A full Investigation Report ($9.99) is only offered when a credible lead is found; a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents what a single address shows; and the $6.99 AI-guided walkthrough talks you through the next steps. Nothing here is guaranteed — but an email you already have is a better place to start than most people realise.</p>
""",
        "faq": [
            ("I deleted my old email account. Is the trail gone?",
             "Not necessarily. Your bank or credit card statements still show transfers to exchanges, and those confirm the date and the amount. The exchange itself may also still hold your account records — try logging in, or use its account-recovery process. And check any other mailbox you ever had: the confirmation may be sitting in an inbox you forgot about."),
            ("The email has a transaction ID. Does that mean I can get the Bitcoin back?",
             "No — a transaction ID proves the purchase happened and lets anyone check the public blockchain record to see where the coins went. But it is not a password and it does not unlock a wallet. It is evidence, and good evidence, but access still depends on having the wallet, the login, or the recovery words."),
            ("Someone messaged me saying they found my purchase and can recover it. Is that real?",
             "Almost certainly not. Nobody can find your purchase for you — there is no registry of Bitcoin owners — and no legitimate service contacts you out of the blue. Anyone who messages you first, asks you to forward the email, or asks for a seed phrase, a private key, or a wallet password is trying to take what you have left. Do not reply, and do not send them anything."),
        ],
    },
    {
        "slug": "found-hardware-wallet-pin",
        "title": "Found a Hardware Wallet? Don't Guess the PIN",
        "description": "Found a Ledger or Trezor in a drawer? Don't guess the PIN — a few wrong tries wipes the device. What to do instead, where the real backup is, and the scams to avoid.",
        "dek": "You found a small USB-like device in a drawer — probably a Ledger or a Trezor — and it might hold the keys to a Bitcoin wallet. The most important thing you can do right now is nothing: don't guess the PIN, don't plug it in anywhere, and don't let anyone 'help' you with it until you know what you're holding.",
        "body": """
<h2>What that small device actually is</h2>
<p>A Ledger or Trezor is a hardware wallet: a small device that holds the private keys to a Bitcoin wallet offline. The Bitcoin itself is not inside it — coins live on the blockchain. What the device holds, locked away, are the keys that control the wallet. If the keys are still inside and the backup words still exist, the Bitcoin is still reachable. If either is gone, the device is just a piece of plastic.</p>
<h2>Why guessing the PIN is the fastest way to lose it</h2>
<p>Do not guess the PIN. A hardware wallet is built to defend itself: after a few wrong attempts, the device wipes itself — keys and all — on purpose, so a thief cannot keep guessing. There is no safe number of tries and no way to undo a wipe. The most common way people turn a recoverable wallet into a lost one is an afternoon of guessing birthdays and old PINs. If you do not know the PIN, stop. Do not try another one.</p>
<h2>The paper recovery sheet is the real backup</h2>
<p>When a hardware wallet is first set up, it shows 12 or 24 words — the recovery phrase — to be written down on paper. That sheet is the real backup, and it matters more than the device. Look for it where the device was kept: the same drawer, the same safe, the same folder of important papers. It may be on the small card that came in the box, or any piece of paper with a numbered list of ordinary words. Keep it private and off screens: never photograph it, never type it into any website or app, and never read it out to anyone. The only place those words ever belong is the device manufacturer's own recovery flow, entered on the device itself.</p>
<h2>Preserve what you found, and don't plug it in anywhere</h2>
<p>Until you know what you have, leave it untouched. Do not plug the device into a random computer — unfamiliar software can try to talk to it the moment it is connected. Write down what you found: the device model, anything written on it, any papers or cards that came with it, and where it was kept. That record is evidence, and it is what an investigation starts from. If the device belonged to a family member who has died, the same rules apply — and only the executor should act.</p>
<h2>What an investigation can — and cannot — do</h2>
<p>An investigation can document what you found, identify the device and the wallet it likely controlled, check any addresses you can find against the public blockchain, and guide you through the safe next steps — each finding classified honestly as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. What it cannot do is bypass a PIN, and nobody can: the device is designed so that is impossible. Anyone who claims they can — for a fee, by remote access, or with a special tool — is a scammer. Bring what you found to our free assessment, and we will tell you, in plain English, what is known and what the next step is. A full Investigation Report ($9.99) is only offered when a credible lead is found; a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents what a single address shows; and the $6.99 AI-guided walkthrough talks you through the next steps. Nothing here is guaranteed — but a device left untouched is a far better starting point than a device that has been guessed at.</p>
""",
        "faq": [
            ("I already tried a few PIN guesses. Is it too late?",
             "Not necessarily — but stop now. Each wrong guess brings the device closer to wiping itself, and you cannot see how many tries are left. Write down the guesses you already tried so you don't repeat them, put the device away, and get guidance before you touch it again. The recovery words, if they exist, are what matter now — not the PIN."),
            ("I found the recovery words. Can I type them into a website to get the Bitcoin back?",
             "No — never type your recovery words into any website or app. The only safe place for them is the device manufacturer's own recovery flow, entered on the device itself (or on a brand-new device bought from the manufacturer). Any website, app, or person asking for the words is trying to steal the wallet. If you have the words, you have the key — protect them like cash."),
            ("Someone says they can unlock the device for a fee. Is that real?",
             "No. Nobody can bypass a hardware wallet PIN — the device is built so that after a few wrong attempts it erases itself, and there is no back door. Anyone who offers to unlock it for a fee, by remote access, or with special software is a scammer. The only real routes are the correct PIN or the recovery words, entered on the device itself."),
        ],
    },
    {
        "slug": "why-bitcoin-assessment-is-free",
        "title": "Why Our Bitcoin Assessment Is Free (and What It Actually Does)",
        "description": "Our Bitcoin investigation assessment is free because many people have no credible lead — and charging them to learn that would be wrong. Here's what the free step checks, and when the $9.99 report is offered.",
        "dek": "Most people who think they lost Bitcoin honestly don't know whether anything is recoverable. The free assessment exists to answer that first question — do you have a credible lead at all? — before anyone is asked to pay anything.",
        "body": """
<h2>What the free assessment actually does</h2>
<p>The assessment takes the details you remember — an old exchange, a device, a wallet file, an address, a date — and organizes them into one investigation record. If you have a Bitcoin address, it is checked against the public blockchain: has it ever been used, what moved through it, and does it hold a balance today? Everything found is classified honestly, in plain language: CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. A balance, on its own, never proves the Bitcoin is yours or that it can be recovered — the assessment says so when that's the case.</p>
<h2>Why it costs nothing</h2>
<p>Because in a great many cases, the honest answer is that there is no credible lead: the address was never used, the exchange is gone with no records, the trail simply ends. Charging someone $9.99 to hear "there's nothing here" would be wrong — and it's exactly what the scam services do in reverse, taking money first and inventing hope later. The free step is the filter that protects you: we only offer the paid Investigation Report ($9.99) when the assessment finds a credible lead worth documenting. If there's no lead, you pay nothing, and you still leave knowing where you stand.</p>
<h2>What the assessment never does</h2>
<p>It never asks for seed phrases, private keys, or wallet passwords — not in the form, not by email, not ever. Anyone who asks for those is trying to steal a wallet, full stop. It also never promises recovery. Lost Bitcoin sells investigation, evidence, and guidance: a written record of what the evidence shows and the clearest next step from where you are. Sometimes that next step leads to access; sometimes it honestly doesn't, and the report says that too.</p>
<h2>How the business makes money, in the open</h2>
<p>Small flat fees for documented work — that's the whole model. The Investigation Report is $9.99 when a credible lead exists. The AI Guided Next Steps walkthrough is $6.99. A Wallet Report — the public record of one address, written up plainly — is $4.99 for the first address and $1.99 for each additional one. No percentages of your Bitcoin, no "release fees," no payment in crypto, no charges you weren't shown up front. If we can't help, we tell you for free; if we can, the price is the price.</p>
""",
        "faq": [
            ("If the assessment is free, what's the catch?",
             "There isn't one. The free step costs us a little automated checking and organization; what it earns us is that the people who do pay are people we can genuinely help. If your assessment finds no credible lead, we'll tell you plainly and you owe nothing — that's published policy on our 'when we will refuse your money' page."),
            ("What counts as a credible lead?",
             "Evidence that something specific is worth investigating: an address that was actually used, records from an exchange you had an account with, a wallet file, a device, or documents tying you to a purchase. Hope alone isn't a lead, and neither is a balance on an address that was never yours — the assessment classifies what it finds as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN."),
            ("Why not just charge everyone a small fee for the assessment itself?",
             "Because most assessments end with 'no credible lead,' and charging for that answer would punish exactly the people who most need a straight one. Free also keeps us honest: our income depends on finding real leads and documenting them well, not on collecting fees from everyone who walks in worried."),
        ],
    },
    {
        "slug": "remember-exchange-try-logging-in",
        "title": "You Remember the Exchange — Have You Actually Tried Logging In?",
        "description": "Remember the exchange you bought Bitcoin on? The coins may still be sitting in that account. How to try logging in safely, fix a 2FA lockout, and what to do once you're in.",
        "dek": "You remember the exchange. Coinbase, Kraken, Shakepay, QuadrigaCX — the name is right there in your memory. So here's the question almost nobody asks first: have you actually tried logging in? A surprising share of 'lost' Bitcoin is sitting in an account its owner simply never tried to re-enter.",
        "body": """
<h2>The most overlooked step in the whole search</h2>
<p>When people say they "lost" their Bitcoin, they usually picture a missing wallet, a forgotten password, or a computer that's long gone. But often it's simpler: the Bitcoin is sitting in an exchange account the owner never tried to open again. The account still exists, the coins are still there — nobody has been back in years. Before digging through old devices, try the front door. It costs nothing, and it is the fastest answer in this whole space.</p>
<h2>Go to the real site — type the address yourself</h2>
<p>Never reach an exchange through a link in an email, a DM, a text, or an ad. That's where fake exchange sites live, and a fake login page will happily take your password and hand it to a thief. Type the exchange's address into your browser yourself — coinbase.com, kraken.com, shakepay.com — or open the official app from your phone's app store. If you're not sure of the address, search the exchange's name and check the result before clicking.</p>
<h2>Try the original email, then the password reset</h2>
<p>Sign in with the email you used when you bought — the one from that year, not necessarily your current one. If the password is gone, use the exchange's own "forgot password" link on the sign-in page. The reset goes to that original inbox, so if you no longer have access to it, recover the email account first. Write down what you try instead of hammering the same guesses over and over — most exchanges lock an account after repeated failures.</p>
<h2>Locked out by two-factor authentication? That's normal — and fixable</h2>
<p>Two-factor authentication (2FA) is the most common reason people give up: you changed phones, the authenticator app is gone, the backup codes are in a drawer you can't find. Every real exchange has a process for exactly this: identity-verification recovery, usually a photo ID and a selfie, sometimes with a waiting period. It is slow on purpose — that slowness is what stops a thief doing the same thing. Start it through the exchange's official support page, never through a person who messages you offering to "fix" it. The exchange's own process is free — anyone charging a fee to unlock your account is running a scam.</p>
<h2>If the exchange no longer exists</h2>
<p>Sometimes the front door is gone: exchanges shut down — QuadrigaCX is the famous Canadian example — and logging in is no longer an option. That is a different road: your own records — purchase emails, bank statements, tax filings — become the evidence, and the exchange's bankruptcy or claims process, if one exists, is the only official route. Our QuadrigaCX guide explains what happened there and what your records can still do: <a href="/guides/quadrigacx-lost-bitcoin">QuadrigaCX Took Your Bitcoin? What Happened — and What's Still Possible</a>.</p>
<h2>Once you're in: don't move anything yet</h2>
<p>If the login works and there is a balance, congratulations — and stop. Don't move anything in a panic. First, document what you see: write down the balances, transaction history, and dates, and download your statements. That record is evidence — for your taxes, your family, and any investigation that follows. Then decide what to do next, slowly — leaving it where it is while you think is almost always the safe choice. If the account shows nothing, that is also an answer: it tells the free assessment where the trail does not go, and the assessment classifies what you found — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — before any paid report is offered.</p>
""",
        "faq": [
            ("I tried logging in and the exchange says my account doesn't exist. What now?",
             "First, check the email — try every address you used around the time you bought, and check you're on the right exchange; similar names and old rebrands trip people up. If the exchange genuinely has no record of you, that is still useful information: it tells the free assessment to look elsewhere — old devices, wallet files, and bank statements — instead of chasing an account that was never there."),
            ("The exchange wants a photo ID and a selfie to restore my account. Is that safe?",
             "Yes — when you started the process yourself, on the exchange's real site or official app, and the request comes from the exchange's own support flow. Real exchanges verify identity this way because it is the only way to be sure the person asking is the account holder. Never send ID to a person who messages you, and never upload it through a link someone sent you — that is how identity theft starts."),
            ("I got in and there's a balance. Should I move it right away?",
             "No — document it first. Write down the balances, the transaction history, and the dates, and download your statements. That record is evidence for your taxes and your family, and it is what an investigation works from. Leaving the Bitcoin where it is while you think is almost always the safe choice; if you do move it, use the exchange's own withdrawal process, slowly, to a wallet you control. If you want the address's history documented in writing, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) does exactly that — and the $6.99 AI Guided Next Steps walkthrough talks you through what to do next, only when a real lead exists."),
        ],
    },
    {
        "slug": "bought-bitcoin-canada-2016-2017",
        "title": "Bought Bitcoin in Canada in 2016–2017? Where It Likely Went",
        "description": "If you bought Bitcoin in Canada in 2016–2017, a short list of exchanges, ATMs, and marketplaces handled almost everyone. Which still exist, which are gone, and the records that can still tell you where yours went.",
        "dek": "Canadians who bought Bitcoin in 2016 or 2017 almost all used the same handful of places. Which one you used decides everything about what to do next — and your bank records from that year can usually still tell you.",
        "body": """
<h2>The short list of where Canadians bought</h2>
<p>In 2016–2017, most Canadians bought Bitcoin in one of a few places. <b>QuadrigaCX</b> was the biggest Canadian exchange of the era. <b>Coinsquare</b> also operated then. <b>Einstein Exchange</b> served a lot of buyers in British Columbia. Beyond exchanges, <b>Bitcoin ATMs</b> were common in cities, and <b>LocalBitcoins</b> matched buyers with individual sellers. Some Canadians also used international platforms, but for most people the answer is one of those names.</p>
<h2>Why the name matters: still open, or gone</h2>
<p>If the place you used still operates, your road is account recovery: go to its real site by typing the address yourself, try your original email, and use its own password-reset and identity-verification process. If it no longer exists, that road is closed and the work changes completely: the investigation runs on records — and on whether you ever withdrew the Bitcoin to a wallet of your own. QuadrigaCX is the famous Canadian case: it collapsed in 2019, and there is a specific, honest picture of what that means for former customers — see <a href="https://lostbitcoin.org/guides/quadrigacx-lost-bitcoin">our QuadrigaCX guide</a>. Einstein Exchange is also gone. LocalBitcoins shut down in 2023. A Bitcoin ATM purchase usually sent coins straight to a wallet address you provided, which makes that address the whole trail.</p>
<h2>The records from that era that still survive</h2>
<p>You don't have to rely on memory. Your bank can usually show Interac e-transfer history and card charges from 2016–2017 — the recipient name on the transfer often <i>is</i> the exchange name. Old email accounts hold welcome messages, purchase confirmations, and withdrawal notices. Tax filings from those years sometimes name the platform. Even a rough date plus a dollar amount is a strong starting point, because it narrows the list to one or two names.</p>
<h2>The strongest lead from that era</h2>
<p>If you ever withdrew Bitcoin from an exchange to your own wallet — a paper wallet, a phone app, a desktop wallet — that withdrawal is the best news an investigation can get. The destination address is visible on the public blockchain today: whether it was used, what it holds, and where the coins moved. An investigation can classify that trail honestly — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — and a Wallet Report ($4.99 for the first address) documents an address's public record in plain English. What no one can do is recreate keys that are gone, so be wary of anyone who promises otherwise.</p>
""",
        "faq": [
            ("I think I used QuadrigaCX. Is there anything left to do?",
             "There is an honest, limited picture — not nothing, and not a promise. QuadrigaCX collapsed in 2019 and its court-supervised process has largely run its course for customer claims. What still matters is whether you ever withdrew Bitcoin to your own wallet: that wallet is outside the collapse entirely. Our QuadrigaCX guide lays out the full picture, and the free assessment sorts out which branch your case is in."),
            ("I bought from a Bitcoin ATM and only kept a paper receipt. Is that enough?",
             "Often, yes — a receipt usually shows the date, the amount, and sometimes the wallet address the Bitcoin was sent to. That address can be checked on the public blockchain today. Even without the address, the date and amount help pin down which wallet you were using at the time."),
            ("I can't remember if I ever withdrew anything. How would I know?",
             "Look for a withdrawal confirmation email from the exchange, or check whether you still have a wallet app, a paper wallet, or a hardware wallet from that time. If an address turns up anywhere in your records, the public blockchain shows whether coins ever arrived at it. That's exactly what the free assessment is built to sort out — and it never asks for seed phrases, private keys, or passwords."),
        ],
    },
    {
        "slug": "how-much-bitcoin-is-lost-forever",
        "title": "How Much Bitcoin Is Lost Forever? What the Estimates Actually Say",
        "description": "Estimates say millions of Bitcoin may be lost forever — but nobody can count them. What 'lost' really means, how the numbers are built, the famous cases, and why some 'lost' Bitcoin turns up.",
        "dek": "You've probably heard the number: millions of Bitcoin, gone forever. It's one of the most searched questions in crypto — and one of the most misunderstood. Here's what the estimates actually say, and what they can't.",
        "body": """
<h2>The headline number</h2>
<p>The most cited estimate comes from blockchain analysis firm Chainalysis, which has estimated that roughly <b>3.7 million Bitcoin</b> — somewhere around 17–20% of all the Bitcoin that will ever exist — may be lost or stranded. Other analysts land lower or higher depending on their assumptions. Every one of those numbers is an <i>estimate</i>, not a count, and the gap between them is the honest part of the story: nobody can know the true figure, because nobody can tell a lost key from a patient holder just by looking at the blockchain.</p>
<h2>How anyone estimates this at all</h2>
<p>The methods are indirect. Analysts look at coins that have not moved in many years — a decade of silence usually means the owner either lost access or is extraordinarily patient. They look at the earliest era of Bitcoin, when coins were worth almost nothing and were mined on home computers that were later wiped, sold, or thrown away. Roughly a million early coins attributed to Bitcoin's first miners have never moved at all. Layer statistical models of lost keys and dead hard drives on top of that, and you get a range — millions of coins, give or take a lot. Treat any single precise-sounding figure with suspicion.</p>
<h2>What "lost" actually means</h2>
<p>Here is the part that surprises people: lost Bitcoin never disappears. The coins sit on the public blockchain, visible to anyone, exactly where they were left. What is lost is the <b>private key</b> — the secret that proves ownership and allows the coins to move. Without it, no one can move them: not the owner, not a bank, not a court, not the person who wrote Bitcoin's code. That is not a bug or an oversight; it is the design. It also means every "lost Bitcoin" headline is really a story about a lost key, a lost password, or a lost device.</p>
<h2>The famous cases</h2>
<p>A Welsh man says a hard drive holding about 8,000 Bitcoin was thrown into a landfill in 2013, when the coins were worth far less; his efforts to excavate the site have been refused, and the drive — if it is there — has never been recovered. An engineer has described forgetting the password to an encrypted drive holding thousands of Bitcoin, with only a couple of guesses left before the device locks forever. Early miners wiped laptops that held coins worth cents at the time. These stories are real, and they are also the extreme end: most lost Bitcoin was lost quietly, in small amounts, by ordinary people who didn't keep records because there was no reason to.</p>
<h2>Why some "lost" Bitcoin isn't</h2>
<p>Not every dormant coin is lost, and not every lost wallet stays lost. Old devices surface in drawers. Exchange accounts get re-entered years later. Paper backups turn up in estate files. That is why an investigation starts with evidence — records, devices, addresses — and classifies what it finds honestly: CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. Some cases really are over, and an honest investigation says so. Others have a trail nobody had followed. The headline estimates can't tell you which kind yours is; only looking can. If you think you may have lost Bitcoin, start with <a href="https://lostbitcoin.org/guides/bought-bitcoin-years-ago-where-to-start">where to start</a> — and whatever you do, never share a seed phrase or password with anyone who offers to help.</p>
""",
        "faq": [
            ("Can lost Bitcoin ever be recovered?",
             "Only if a path to the keys survived: the wallet file, the backup words, the device itself, or an exchange account that can be re-entered. If the private key is truly gone, the coins are unreachable by anyone — that is how Bitcoin is designed. An investigation looks for what survived, and classifies what it finds as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. Anyone who guarantees recovery is not telling you the truth."),
            ("If millions of Bitcoin are lost, does that make the rest worth more?",
             "It reduces the number of coins actually available to trade, which is part of why these estimates get so much attention. Bitcoin's total supply is capped at 21 million either way; lost coins simply sit outside the market, possibly forever. Whether that matters for price is a market question — what matters here is that 'lost' is an estimate, and some of those coins may not be lost at all."),
            ("I think I lost Bitcoin years ago. Where do I start?",
             "With records, not guesses: bank statements, old emails, any device from that era, any address you wrote down. Our free assessment organizes what you remember and checks any address against the public blockchain, then tells you plainly whether there is a credible lead. It never asks for seed phrases, private keys, or wallet passwords — and neither should anyone else."),
        ],
    },
    {
        "slug": "bitcoin-recovery-guarantee-scam",
        "title": "Any Bitcoin 'Recovery' Service That Guarantees Results Is Lying to You",
        "description": "No one can guarantee Bitcoin recovery — access depends entirely on what survived, which nobody knows until they investigate. Why the guarantee is always a lie, what honest services say instead, and how it pairs with release-fee scams.",
        "dek": "If someone is promising you your Bitcoin back — guaranteed — they are lying to you. Not exaggerating. Not being optimistic. Lying. Here is why that promise can never be honest, and what an honest service says instead.",
        "body": """
<h2>Why a guarantee is impossible in principle</h2>
<p>Bitcoin has no reset button, no head office, and no support desk that can hand your coins back. Access depends entirely on what survived: a wallet file on an old laptop, an exchange account that can still be re-entered, a paper backup in a drawer, a device nobody wiped. If the keys survived, access may be straightforward. If the only copy is gone, the coins are unreachable by anyone — permanently, by design. And here is the point: nobody knows which of those is true until someone actually investigates. Not you, not an investigator, not the person who wrote Bitcoin's code. A guarantee offered before that work is done is a promise about facts the promiser does not have. It cannot be an honest promise, because the outcome is decided by evidence nobody has seen yet.</p>
<h2>What honest services say instead</h2>
<p>An honest service talks about evidence, not outcomes. It classifies what it finds, in writing, as <b>CONFIRMED</b>, <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b> — and it does that classifying before asking for money. That is why our assessment is free: it checks your records, your devices, and any address against the public blockchain, and tells you plainly whether a credible lead exists. A full Investigation Report ($9.99) is only offered when one does. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents what a single address shows. The AI Guided Next Steps walkthrough ($6.99) talks you through next steps — again, only when there is a real lead. Investigation, evidence, and guidance. Recovery is never guaranteed, and we never ask for seed phrases, private keys, or wallet passwords.</p>
<h2>Why the guarantee works — and what it pairs with</h2>
<p>The guarantee is not information. It is a sales weapon, aimed at hope and at grief — at the person who just lost money, or just lost a spouse, and wants one clear "yes." Once you believe the yes, the next step arrives: an upfront "release," "unlock," or "tax" fee to free the Bitcoin they claim to have found. Often they show you an address with a balance as proof. That proves nothing — balances are public, and anyone can display one. The full pattern, and how to test any service against it, is in our checklist: <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">Bitcoin Recovery Service Scams: 9 Red Flags Before You Pay Anyone</a>. If they contacted you first, guarantee results, ask for your seed phrase, or want remote access to your computer, you do not need a second opinion. Walk away.</p>
<h2>Our standard, as a worked example</h2>
<p>Hold us to the same test. We will refuse your money when there is no credible lead: no report is offered, and checkout refuses one if it is attempted. That rule is published, in full, on our <a href="/guides/when-we-refuse-your-money">when we will refuse your money</a> page — and it is enforced by the site, not just promised in words. Prices are public before signup, payment goes through a real card checkout, and every finding separates what is confirmed from what is honestly unknown. If a service will not show you that much, in writing, before you pay, its guarantee is worth exactly what it costs to make: nothing.</p>
""",
        "faq": [
            ("A service says it has a 100% success rate. Could that be true?",
             "No. Success depends entirely on what survived in each case — a file, an account, a backup — and no service controls that. A 100% claim means they are cherry-picking easy cases, defining 'success' creatively, or lying. An honest service shows you the evidence classification for your case, in writing, before you pay anything."),
            ("They only charge after recovery, so doesn't that make the guarantee safe?",
             "No. A percentage-on-success deal is the model some legitimate wallet-file specialists use, but even they cannot promise an outcome before examining what survived — and the deal usually requires handing over your wallet file, which is its own risk. And watch the switch: 'pay after' scammers routinely invent a release, tax, or verification fee you must pay first. Any upfront fee to unlock your own money is a scam, and any request for a seed phrase, private key, or wallet password is theft."),
            ("How do I find out whether my Bitcoin is reachable at all?",
             "Start with evidence: old emails, bank statements, devices from that era, and any Bitcoin address you can find. Our free assessment organizes what you remember, checks any address against the public blockchain, and classifies the result as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. If there is no credible lead, you pay nothing — and new evidence, if it turns up later, reopens the case."),
        ],
    },
    {
        "slug": "executor-finds-crypto-statements",
        "title": "You're the Executor and You Found Crypto on the Statements — First Steps",
        "description": "Executor found crypto purchases on the deceased's statements? Preserve email and devices first, learn what statements prove, and document a date-of-death value for the estate accountant.",
        "dek": "You're settling an estate and the statements show the deceased bought Bitcoin. Before you write it off — or rush — here are the calm first steps that protect the estate, the records, and the beneficiaries.",
        "body": """
<h2>Only the executor should act — a will grants authority, not access</h2>
<p>If you are the executor, you should act for the estate. Beneficiaries and family members should pass what they find to you, rather than opening accounts or trying passwords themselves.</p>
<p>A will grants legal authority. It does not grant technical access, contain passwords, or unlock a wallet. For an exchange account, the lawful route is the exchange's deceased-account process, usually with a death certificate and proof of authority — not logging in as the deceased. For a self-custody wallet, there is no company to call. Access depends on what survived: a device, a backup, or records pointing to one.</p>
<h2>Preserve everything first</h2>
<ul>
<li><b>Do not delete the deceased's email.</b> Purchase confirmations, withdrawal notices, statements, and account-recovery paths run through email.</li>
<li><b>Do not wipe or "clean up" devices.</b> An old laptop or phone may hold a wallet app, a wallet file, or the only backup. Tidying up too early is how trails disappear.</li>
<li><b>Do not guess a hardware-wallet PIN.</b> A Ledger or Trezor can wipe itself after a few wrong tries. Leave it untouched and note where it was found.</li>
<li><b>Keep paper as paper.</b> Statements, tax returns, and notebooks are evidence. If you find 12 to 24 words written down, do not photograph them, type them into a website, or send them to anyone. Store the paper securely, like cash. We never ask for seed phrases, private keys, or wallet passwords — from anyone, ever.</li>
</ul>
<h2>What statements prove — and what they don't</h2>
<p>Statements can prove <b>CONFIRMED</b> facts: which exchange was used, the dates, and the amounts bought, sold, or withdrawn. A withdrawal record may point to a Bitcoin address the estate can check on the public blockchain.</p>
<p>They do not prove current access. A purchase in 2017 does not prove the Bitcoin is still on that exchange, still in that wallet, or reachable today. It may have been moved, sold, or lost. An honest investigation keeps those categories separate — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — instead of turning an old statement into a promise. Recovery is never guaranteed.</p>
<h2>The Canada tax piece: date-of-death valuation</h2>
<p>In Canada, crypto is generally treated as property, deemed disposed of at fair market value immediately before death. The estate's accountant will usually need a defensible value at the date of death for any known holdings, plus records of what was held and where. This is general information, not tax or legal advice — the estate's accountant and lawyer make those calls.</p>
<p>If the papers include a Bitcoin address, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents that address's public history and balance in plain English, including its value on a chosen date. That gives the estate file a clear, dated record for the accountant — no password or seed phrase needed.</p>
<h2>Expect scam approaches aimed at estates</h2>
<p>Estates are targeted. Families who mention inherited crypto in public receive direct messages from fake "recovery" services within hours. Ignore all DMs. No legitimate service contacts you first, guarantees recovery, charges a "release" fee, or asks for a seed phrase, private key, or wallet password. For the fuller family walkthrough, read <a href="https://lostbitcoin.org/guides/spouse-parent-passed-away-bitcoin">Your Spouse or Parent Passed Away and Had Bitcoin: First Steps for Families and Executors</a>.</p>
<p>Start with our free assessment. It organizes what the statements show and classifies whether a credible lead exists. An Investigation Report ($9.99) is only offered when a credible lead exists; the AI Guided Next Steps walkthrough ($6.99) is likewise only for cases with a real lead. If there is no credible lead, you pay nothing — and the estate still has a clear record of what was checked.</p>
<p>Before any of that, the <a href="https://lostbitcoin.org/checklist">free executor checklist</a> lays out the first 72 hours, first week, and first month — what to preserve, what to document, and what can safely wait.</p>
""",
        "faq": [
            ("The statements prove Bitcoin was bought. Does that mean the estate can still access it?",
             "No. Statements confirm the purchase — exchange, dates, amounts. Current access is a separate question that depends on whether the account, wallet, device, or backup survived. An investigation classifies that honestly as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN, and never guarantees recovery."),
            ("I'm a beneficiary, not the executor. Should I investigate on my own?",
             "Pass what you find to the executor and let the executor act for the estate. A will grants the executor authority, not access, and exchanges expect to deal with the estate's lawful representative through their deceased-account process. Acting separately can complicate the estate file."),
            ("What should I give the estate's accountant?",
             "The statements, tax returns, and any known Bitcoin addresses, plus a dated record of each address's balance and value at the date of death. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents an address's public history and balance in plain English. This is general information, not tax advice — your accountant makes the tax calls."),
        ],
    },
    {
        "slug": "mt-gox-era-bitcoin",
        "title": "Had Bitcoin on Mt. Gox? What Happened — and What You Can Still Do",
        "description": "Mt. Gox collapsed in 2014 with about 850,000 Bitcoin missing, and its trustee is still repaying creditors — the current deadline is October 31, 2027. What happened, where repayments stand, and what former users and executors should do now.",
        "dek": "If you bought Bitcoin in the early 2010s, there's a real chance it sat on Mt. Gox — the Tokyo exchange that handled most of the world's Bitcoin trading before it collapsed in February 2014. More than a decade later, its court-appointed trustee is still paying creditors back. Here's the honest picture: what happened, where repayments stand, and what may still be worth doing.",
        "body": """
<h2>What happened, briefly</h2>
<p>Mt. Gox was a Tokyo-based exchange that, in 2013, handled most of the world's Bitcoin trading. In February 2014 it halted withdrawals and collapsed, reporting that about 850,000 BTC were missing; about 200,000 BTC were later found in an old wallet, leaving a shortfall of roughly 650,000 BTC. The case began as a bankruptcy and became a court-supervised <b>civil rehabilitation</b> in June 2018, which allowed creditors to be repaid in Bitcoin and Bitcoin Cash rather than only in cash. The rehabilitation trustee is Nobuaki Kobayashi, a Tokyo lawyer appointed by the court; creditors approved the rehabilitation plan in October 2021. This is general information, not legal advice — the trustee's published notices at mtgox.com are the authority on the process itself.</p>
<h2>Where repayments stand now</h2>
<p>Repayments in Bitcoin and Bitcoin Cash began in <b>July 2024</b>, paid through designated exchanges; by March 2025, more than 19,500 creditors had been repaid that way. The plan has three repayment types — a base repayment, an optional early lump-sum repayment, and an intermediate repayment. The deadline for those repayments has been extended several times with the court's permission; the trustee's notice of <b>October 16, 2026</b> moved it to <b>October 31, 2027</b> (Japan time), because many creditors still have not completed the procedures required to be paid, or ran into problems during the process. Wallets attributed to the estate still held roughly 34,400 BTC in October 2026.</p>
<p>One thing the extensions do not change: the window to file a claim closed years ago. The current process pays creditors whose claims were accepted and who complete the trustee's procedures. If your claim was accepted, the work left is procedural — complete it through the trustee's official channels only. If you are not sure whether a claim was ever filed, start with your own records (below) before trusting anyone's answer.</p>
<h2>What to do now</h2>
<ul>
<li><b>Find your old Mt. Gox emails.</b> Search every mailbox you have ever had for Mt. Gox account confirmations, deposit notices, and especially withdrawal notices — a withdrawal email may contain the address your Bitcoin was sent to, which is the single most useful record there is.</li>
<li><b>Work out whether a claim was filed.</b> The trustee ran an online claims system; old emails, screenshots, or paperwork from 2014–2018 may show whether you (or the person whose estate you are settling) registered. The trustee's own published materials are the place to verify — not a service offering to check for a fee.</li>
<li><b>If you are an executor:</b> preserve the deceased's email and devices before anything is tidied away, and act for the estate yourself rather than letting family members try passwords. An estate's Mt. Gox claim, if one exists, is an estate asset like any other — document it in the estate file.</li>
<li><b>Keep everything.</b> Bank records of transfers to Mt. Gox, tax filings that mention it, and any account statements create a dated paper trail even where the exchange's own records are gone.</li>
</ul>
<h2>What may still be possible</h2>
<ul>
<li><b>Bitcoin you withdrew before the collapse.</b> If you ever moved coins off Mt. Gox to your own wallet, that Bitcoin was never part of the estate — it sits at the address you withdrew to, on the public blockchain, to this day. Finding that address (in a withdrawal email, an old wallet, a notebook) turns a Mt. Gox story into a checkable one: a Wallet Report ($4.99) documents exactly what that address holds and what happened to it.</li>
<li><b>Other accounts from the same era.</b> Many Mt. Gox users also bought or held elsewhere — another exchange, a wallet app, a wallet file on an old computer. An investigation inventories the whole trail, not just the famous collapse, and classifies each finding honestly: CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN.</li>
<li><b>A documented record.</b> For tax and estate purposes, a written record of what was held, what was claimed, and what was repaid can matter. Your accountant is the right call on how to use it.</li>
</ul>
<div class="warn"><p><b>Beware fake "Mt. Gox repayment" services:</b> phishing emails and look-alike websites imitating the trustee and the claims system are a long-running scam pattern, as are "agents" offering to file, reopen, or "release" a claim for an upfront fee. The trustee does not charge creditors to be paid, and the only official source is mtgox.com — type the address yourself rather than following a link you were sent. Lost Bitcoin does not file claims for anyone, and recovery is never guaranteed.</p></div>
""",
        "faq": [
            ("Are Mt. Gox creditors actually getting Bitcoin back?",
             "Yes — repayments in Bitcoin and Bitcoin Cash have been paid since July 2024 to creditors with accepted claims who complete the trustee's procedures, through designated exchanges. The current deadline for the base, early lump-sum, and intermediate repayments is October 31, 2027. What any one creditor receives depends on their accepted claim and the plan; the trustee's notices at mtgox.com are the authority."),
            ("I never filed a claim. Can someone file or reopen one for me for a fee?",
             "The claims window closed years ago, and no third party can reopen it. Anyone charging a fee to file, reopen, or 'release' a Mt. Gox claim is running a scam — keep your records, and don't pay. What may still be worth checking is whether you withdrew Bitcoin to your own wallet before the collapse; that Bitcoin was never the exchange's."),
            ("I withdrew Bitcoin from Mt. Gox to my own wallet before it collapsed. Where is it?",
             "At the address you withdrew to — withdrawals are permanent public records. Find the address in your withdrawal email or old wallet and it can be checked today. That is one of the most promising Mt. Gox-era leads there is, and a Wallet Report ($4.99) documents exactly what the address shows."),
        ],
    },
    {
        "slug": "multibit-electrum-old-wallet-software",
        "title": "Old Wallet Software — MultiBit, Electrum, Bitcoin-Qt: What You Have and What to Preserve",
        "description": "Found MultiBit, Electrum, Bitcoin-Qt or Armory on an old computer? How to recognize which wallet you have, where its files live, what to copy before touching anything, and what is (and isn't) possible without the password or seed words.",
        "dek": "If you bought Bitcoin between 2011 and 2017, your wallet probably wasn't an app on your phone — it was a program on a desktop: MultiBit, Electrum, Bitcoin-Qt (later Bitcoin Core), Armory, or an early mobile wallet like Breadwallet. Most of that software is discontinued now, which sounds alarming and isn't. The coins were never in the program. Here's how to work out what you're looking at, and how to preserve it before anything else happens.",
        "body": """
<h2>First, the reassuring part</h2>
<p>Discontinued software does not mean lost Bitcoin. Coins live on the public blockchain; wallet software only held the keys. MultiBit's keys, Electrum's seed words, and a Bitcoin-Qt wallet.dat from 2013 are all still valid today — the question is never "does the old program still run?" but "do the keys, the seed words, or the wallet file still exist, and can they be opened?"</p>
<h2>Which wallet do you have? The files tell you</h2>
<ul>
<li><b>MultiBit Classic (2011–2017)</b> — files ending in <b>.wallet</b>, usually with <b>.key</b> backup files beside them (often named with a date, like multibit-20140512093015.key). Classic stored individual private keys — there is <b>no seed phrase</b> for a Classic wallet. The .wallet file (and its .key backups) <i>is</i> the wallet. Look in <b>%APPDATA%\\MultiBit</b> on Windows, <b>~/Library/Application Support/MultiBit</b> on a Mac, or a MultiBit folder in your home directory on Linux.</li>
<li><b>MultiBit HD (2014–2017)</b> — a file called <b>mbhd.wallet.aes</b>, inside a folder whose name starts with <b>mbhd-</b> followed by a long random ID. Look in <b>%APPDATA%\\MultiBitHD</b> on Windows or <b>~/Library/Application Support/MultiBitHD</b> on a Mac. HD wallets <i>did</i> have seed words (12, 18 or 24), and the words are the real backup — the .aes file is encrypted under the wallet password.</li>
<li><b>Electrum (2011–present)</b> — a file usually named <b>default_wallet</b> (no extension), in a <b>wallets</b> folder: <b>%APPDATA%\\Electrum\\wallets</b> on Windows, <b>~/.electrum/wallets</b> on Mac and Linux. Electrum is still maintained, and old wallet files generally open in current versions — but make a copy first (below) before letting any software touch the original. Electrum wallets are backed by seed words, though very old ones predate the modern word-list standard, which can make restoration fiddly.</li>
<li><b>Bitcoin-Qt / Bitcoin Core (2009–present)</b> — the famous <b>wallet.dat</b>. Look in <b>%APPDATA%\\Bitcoin</b> on Windows (very old installs keep it right there; newer ones use a <b>wallets</b> subfolder), <b>~/Library/Application Support/Bitcoin</b> on a Mac, <b>~/.bitcoin</b> on Linux. The earliest versions (Bitcoin-Qt, pre-2014) had no seed words at all — the file and its password were everything.</li>
<li><b>Armory (2012–2016 as a company product)</b> — files named like <b>armory_XXXXX_.wallet</b> in an <b>.armory</b> folder in your home directory. Armory Technologies stopped development in February 2016 and handed the project to a community maintainer; there has been no binary release since December 2018. Armory also offered paper backups and "fragmented" backups — if you find printed Armory backup sheets, treat them like cash.</li>
<li><b>Breadwallet / BRD (mobile, 2014–2023)</b> — no accessible file; the wallet lived inside the app. Coinbase acquired BRD in November 2021 and shut the app down by early 2023. The 12 seed words were the only backup — if you have them, they restore in a current wallet; if you don't, the app on an old phone may be the only copy of the keys, so don't wipe or factory-reset that phone.</li>
</ul>
<h2>Preserve first — before you open anything</h2>
<ul>
<li><b>Copy the whole wallet folder, twice</b> — one copy on a USB stick, one somewhere else safe. Copy the folder, not just the obvious file: MultiBit and Armory kept automatic backups (.key files, wallet-backup folders) that are sometimes the only surviving copy of the keys.</li>
<li><b>Never experiment on the only copy.</b> Don't run forum scripts, "recovery tools," or a freshly downloaded wallet program against the original files. Anything anyone does happens to a copy.</li>
<li><b>Don't install new software over the old installation</b> until the files are copied. A well-meaning reinstall or "upgrade" can overwrite the very data you're trying to save.</li>
<li><b>Note where you found it</b> — which computer, which folder, what else was nearby. Context is evidence, and it helps identify the wallet type and era.</li>
<li><b>Write down password fragments on paper</b> — patterns you used in that era, old email passwords, anything close. Guesses belong on paper, not typed into the only copy of a wallet.</li>
</ul>
<div class="warn"><p><b>Do not download "MultiBit" (or any discontinued wallet) from a search result.</b> The original multibit.org domain was repurposed after the 2017 shutdown and is not the project's archive; sites offering old wallet downloads are a known malware channel — fake wallet software that steals keys. The same goes for anyone who messages you offering to "open" your old wallet for a fee. <b>We never ask for seed phrases, private keys, or wallet passwords</b> — and you should never send wallet files to anyone who contacts you first.</p></div>
<h2>What can and can't be done without the password or seed words</h2>
<ul>
<li><b>File + password, or seed words:</b> the straightforward case. The keys can be imported into current wallet software and the coins moved. (This is a job to do carefully, on copies, with software from the project's real source — an investigation can lay out the exact steps.)</li>
<li><b>MultiBit Classic file, no password:</b> if a password was set, the .wallet and .key files are encrypted (AES-256) and there is no seed phrase to fall back on. Whether anything is possible depends entirely on what you remember about the password. Anyone who promises otherwise is lying.</li>
<li><b>MultiBit HD or Electrum file, no password, but seed words exist:</b> the words are enough — the password only locked that one file. This is the most common good-news case with old software.</li>
<li><b>Neither password nor words:</b> the file cannot be opened, and no honest service can change that. What <i>can</i> still be done is documentation: identify the wallet type and era, check any addresses you can find (in old emails, screenshots, or withdrawal records) against the public blockchain, and establish what the wallet likely held. A Wallet Report ($4.99) documents an address's full history either way.</li>
<li><b>Old phone with Breadwallet/BRD still installed:</b> do not wipe it, do not let the battery die for months, and don't "update" anything. An installed app with its data intact may still hold the keys even though the company is gone.</li>
</ul>
<h2>Where an investigation fits</h2>
<p>An investigation doesn't crack passwords and doesn't promise recovery. It identifies exactly which wallet and era you're dealing with, inventories every surviving file and backup (the automatic .key and wallet-backup copies people don't know they have), checks any addresses against the blockchain, and classifies each finding honestly — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — so you know whether you're holding a live lead or a museum piece before you spend anything.</p>
""",
        "faq": [
            ("MultiBit shut down in 2017. Is my Bitcoin gone?",
             "No — the shutdown ended the software, not the coins. MultiBit was discontinued in July 2017 after KeepKey acquired it, but the private keys in a Classic .wallet/.key file and the seed words from MultiBit HD are still valid Bitcoin keys today. What matters is whether the files or words survive."),
            ("How do I tell MultiBit Classic from MultiBit HD?",
             "By the files. A .wallet file (with .key backups) is Classic — individual keys, no seed phrase. A file called mbhd.wallet.aes inside an mbhd- folder is HD — and HD wallets had 12, 18 or 24 seed words, which are the real backup."),
            ("I have the wallet file but no password and no seed words. Is there any point?",
             "The file itself can't be opened, and nobody can honestly promise otherwise. But the case isn't necessarily closed: automatic backup files, old emails with addresses, and withdrawal records often survive separately, and any address you can find can be checked on the blockchain today. A free assessment will tell you honestly which of those leads you actually have."),
        ],
    },
    {
        "slug": "lost-bitcoin-tax-loss-documentation",
        "title": "Lost or Stolen Bitcoin: Documenting the Loss for Your Tax Records (Canada)",
        "description": "Lost access to Bitcoin, or had it stolen? The tax question isn't only whether a loss can be claimed — it's whether you can prove what you held, what it cost, and when it was lost. What documentation to gather (Canada-first), and the honest limits.",
        "dek": "When Bitcoin is stolen, scammed away, or locked in a wallet nobody can open, the tax question comes up fast: can this loss be claimed? The honest answer is 'sometimes — and it depends on your paperwork.' Tax authorities don't accept 'I had some Bitcoin once' as evidence. This guide is about the documentation: what to gather now, while records still exist, so an accountant can actually do something with your case. It is general information, not tax advice.",
        "body": """
<h2>How Canada treats Bitcoin, in one paragraph</h2>
<p>The Canada Revenue Agency treats cryptocurrency as a <b>commodity — property, not currency</b>. For most individuals who bought and held, that means capital property: gains and losses are capital gains and capital losses (reported on Schedule 3), calculated from your <b>adjusted cost base (ACB)</b> — what you paid, including fees — not from what the coins were worth on the day things went wrong. If your activity amounted to a trading business, the same loss may instead be a business loss. Which side of that line you're on is a question of fact, and it's exactly the kind of thing an accountant decides — but both routes run on the same fuel: records.</p>
<h2>When a loss can be claimed — and the catch</h2>
<p>Canadian tax law does recognize some crypto losses, but none of them are automatic:</p>
<ul>
<li><b>Theft:</b> CRA's guidance on losses from theft (Income Tax Folio S3-F9-C1) treats stolen capital property as disposed of on the date the loss was <i>discovered</i>, where no compensation is received. That can produce a capital loss — but you must be able to show the property was yours, that it was actually taken, and that recovery isn't realistically coming.</li>
<li><b>Scams:</b> money lost to a fraudulent "investment" platform may also be claimable as a capital loss (and in some exchange-collapse cases, a bad-debt election under paragraph 50(1)(a) is the route). Again: evidence first, claim second.</li>
<li><b>Lost access (forgotten password, lost seed words, dead hardware):</b> this is the murkiest category. CRA has not published a neat rule for "the coins exist but I can't reach them," and a loss generally has to be real and final in the year claimed. Documentation is what lets a professional argue your case at all — and it's also what proves the negative if the answer is no.</li>
<li><b>The limits:</b> an allowable capital loss is one-half of the actual loss, it only offsets capital gains (carry back three years, forward indefinitely), and losses on personal-use property aren't deductible at all. A loss on paper is not a refund in hand.</li>
</ul>
<h2>The evidence file: what to gather now</h2>
<ul>
<li><b>Proof you owned it:</b> exchange purchase confirmations, account statements, bank or card records showing transfers to an exchange, and withdrawal records showing coins sent to an address you controlled.</li>
<li><b>Your cost base:</b> dates, amounts, and prices paid, including fees — the ACB calculation your accountant will need. Old exchange CSV exports and confirmation emails are gold here.</li>
<li><b>The addresses and their blockchain history:</b> every address you can identify, with a dated record of what it held and what happened to it. The blockchain is a permanent public record, and a Wallet Report ($4.99 for the first address) documents an address's full history in writing — including, for estates, its balance and value on a specific date.</li>
<li><b>The loss event:</b> for theft or scams, a police report and a Canadian Anti-Fraud Centre report (keep the report numbers), plus emails, screenshots, and communications with the scammer or platform. For lost access, a dated note of when you discovered it and what you've tried.</li>
<li><b>Recovery efforts:</b> records of reasonable steps taken to recover the funds — CRA may ask. Even unsuccessful efforts, documented, strengthen the file.</li>
<li><b>Any compensation:</b> insurance, exchange reimbursements, or trustee distributions (QuadrigaCX and Mt. Gox creditors, for example) count as proceeds and change the calculation. Keep those records too.</li>
</ul>
<h2>Estates: the deemed disposition problem</h2>
<p>When a Canadian dies, subsection 70(5) of the Income Tax Act deems their capital property — including Bitcoin held as capital property — to have been disposed of at <b>fair market value immediately before death</b>, with any gain reported on the final return (a spousal rollover under subsection 70(6) can defer this where property passes to a surviving spouse). The estate or heir then takes that same value as their cost. Two consequences for executors: the estate needs a defensible <b>date-of-death valuation</b> for every holding it can identify, and inaccessible coins don't stop being a tax question just because nobody can move them. A documented inventory — what's confirmed on-chain, what's a lead, what's honestly unknown, valued as of the date of death — is what the estate's accountant needs. This is general information, not tax or legal advice; estates should work with their own accountant and lawyer.</p>
<h2>A brief note for US readers</h2>
<p>The IRS also treats cryptocurrency as property (Notice 2014-21). Personal theft and casualty losses were largely suspended for 2018–2025 under the Tax Cuts and Jobs Act (federally declared disasters aside), though theft from an investment-motivated holding may still be deductible under section 165(c)(2) — the IRS's 2025 guidance (CCA 202511015) applied that route to scam victims. Simply losing keys or access is generally not deductible, and under Revenue Ruling 2023-27 a theft is not a "sale or exchange" that produces a capital loss. The documentation list above serves a US file just as well — a US tax professional makes the call.</p>
<h2>Why document a loss you can't undo?</h2>
<p>Because the file outlives the coins. A documented loss can support a tax claim, answer an executor's or beneficiary's questions, satisfy a bank or insurer, and close the matter honestly instead of leaving it as family folklore. An investigation produces exactly that record — what was held, what the blockchain shows, what was tried, and what remains unknown — classified CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN, with no recovery promised. Whether any of it is deductible is your accountant's call; having nothing to show them guarantees the answer.</p>
""",
        "faq": [
            ("My Bitcoin was stolen. Can I claim the loss on my Canadian taxes?",
             "Possibly. CRA's theft guidance can treat stolen capital property as disposed of when the loss was discovered, producing a capital loss based on your adjusted cost base — but only with evidence of ownership, the theft, and no realistic recovery. Whether your case qualifies is a question for an accountant, and this guide is general information, not tax advice."),
            ("I didn't lose it to theft — I lost access (password/seed words). Is that claimable?",
             "That's the grey area. CRA has no published rule that neatly covers 'the coins exist but I can't reach them,' and a loss generally must be real and final in the year claimed. The stronger your documentation — what you held, what it cost, when access was lost, what you tried — the stronger any professional argument on your behalf."),
            ("What does an executor need for Bitcoin in an estate?",
             "A date-of-death inventory and valuation: subsection 70(5) deems capital property disposed of at fair market value immediately before death, so the estate needs to know what holdings existed and what they were worth that day — including holdings nobody can currently access. A Wallet Report with a valuation date documents an address's balance and value on a specific date; the estate's accountant handles the return."),
        ],
    },
    {
        "slug": "partial-seed-phrase-missing-words",
        "title": "Missing Words From Your Seed Phrase? What's Actually Possible",
        "description": "You have most of your 12- or 24-word seed phrase, but one or more words are missing, unreadable, or out of order. The honest arithmetic: what can be searched, what can't, why a known address matters — and why you must never share even a partial phrase.",
        "dek": "Most of the words survived — on paper, in a notebook, in a photo — but one is smudged, one is blank, or the order is uncertain. This is one of the few lost-Bitcoin situations where maths, not luck, decides the answer. Here is how that maths works, where the real limits are, and how to protect what you still have. This guide covers missing or unreadable words; it is not about torn or water-damaged paper as such, though the preservation steps overlap.",
        "body": """
<h2>First: protect what survives</h2>
<ul>
<li><b>Write down positions, not just words.</b> Which slots are known, which are blank, which are partly legible (first letters, word length, a fragment)? A known position and a readable fragment each shrink the search enormously — they are evidence, so record them exactly, on paper.</li>
<li><b>Never share even a partial phrase — with anyone, including us.</b> A partial phrase plus one of your addresses is exactly what brute-force tools need. Anyone who asks you to send, photograph, or type your words into a website is asking for the keys to the wallet. <b>We never ask for seed phrases, private keys, or wallet passwords</b> — and a partial phrase gets the same rule as a complete one.</li>
<li><b>Never type the words into an online "seed checker" or recovery website.</b> Anything typed into a website must be assumed stolen. Honest searches, where they are feasible at all, are done offline, on a machine you control, with reputable open-source software obtained from its official source.</li>
<li><b>Keep the original safe and work from a paper copy.</b> Note the wallet type and era (which app or device, roughly when) — older Electrum seeds predate the modern word-list standard, and a passphrase (sometimes called a 25th word) is a separate problem from missing words.</li>
</ul>
<h2>Why a gap can sometimes be filled</h2>
<p>Most modern wallets follow the BIP39 standard: every word comes from a fixed published list of <b>2,048 words</b>, and the phrase carries a built-in checksum — 4 checksum bits in a 12-word phrase, 8 in a 24-word phrase. That is the whole reason a missing word can be searched at all: each blank at a known position has only 2,048 candidates, and the checksum silently disqualifies most of them before any wallet is opened. For a missing final word, only about 128 of the 2,048 candidates pass the checksum on a 12-word phrase (about 8 on a 24-word phrase).</p>
<p>The checksum alone does not identify <i>your</i> wallet — every surviving candidate opens a different wallet. The second ingredient is a <b>known receiving address</b> from the wallet (from an old exchange withdrawal email, a screenshot, or your records). An address is public information and safe to check: candidates are tested against it until one matches. Without a known address, there is no reliable way to confirm a result. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents an address's public history and balance — the verification record a search needs, with no seed words involved.</p>
<h2>The maths, by number of missing words</h2>
<p>These figures assume BIP39 words missing at <b>known positions</b>. Unknown positions, uncertain order, or a forgotten passphrase multiply the search well beyond them.</p>
<ul>
<li><b>One word missing:</b> 2,048 candidates. Seconds on any laptop. The best position to be in.</li>
<li><b>Two words missing:</b> about 4.2 million combinations. Minutes to a few hours on a normal computer, with an address to test against.</li>
<li><b>Three words missing:</b> about 8.6 billion combinations. Hours to days, realistically with graphics-card (GPU) acceleration. Possible, but no longer casual.</li>
<li><b>Four words missing:</b> about 17.6 trillion combinations. The practical edge — serious hardware and time, and only with extra clues (a partly legible word, a known fragment) narrowing it down.</li>
<li><b>Five or more words missing — or half the phrase gone:</b> generally treated as infeasible with today's hardware. That is a maths limit, not a software limit, and no honest service can promise otherwise. Preserve the partial phrase anyway: hardware improves, and a case that is impractical today may not be in ten years.</li>
<li><b>Words present but order scrambled:</b> a fully shuffled 12-word phrase can sometimes be reordered in hours; a shuffled 24-word phrase generally cannot be estimated reliably. Swapped neighbours and single typos are the easy end of this family.</li>
</ul>
<h2>What an investigation can — and can't — do here</h2>
<p>Lost Bitcoin does not run seed-phrase searches and never receives your words. What an investigation does is classify the case honestly — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — by establishing the wallet type and era, which positions and fragments survive, whether a verification address can be found in your records, and whether the remaining search is in the feasible range at all. That tells you whether you are holding a live lead worth careful offline work, or a document-and-preserve case, before you spend anything. An Investigation Report ($9.99) is only offered when a credible lead exists; recovery is never guaranteed.</p>
<div class="warn"><p><b>Beware "seed recovery" offers that contact you first.</b> Fake recovery services target exactly this situation: they ask for the partial phrase "to check feasibility," then drain the wallet themselves — or charge a fee to "release" coins that were never theirs to release. No legitimate service needs your words to tell you the feasibility maths above. If a phrase has ever been typed into a website, photographed into cloud storage, or shared with anyone, treat it as exposed: if access is ever regained, the safe course is to move the coins to a brand-new wallet with a new phrase that has never been exposed.</p></div>
<h2>When the honest answer is "preserve and document"</h2>
<p>If five or more words are gone, half the backup is lost, or no verification address can be found, the useful work changes: preserve the partial phrase and every related record (wallet type, era, addresses, purchase and withdrawal emails), and document what the wallet likely held. That record matters for tax files and estates even where access is gone — and it keeps the door open if future hardware changes the maths. Our <a href="https://lostbitcoin.org/guides/restored-bitcoin-wallet-shows-zero">restored-wallet-shows-zero guide</a> covers the neighbouring case where the phrase is complete but the balance looks empty, and the <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> is the checklist to run before paying anyone in this space — including us.</p>
""",
        "faq": [
            ("I have 11 of my 12 words. Can the missing one be found?",
             "Usually, yes — if you know which position is blank and have one of the wallet's receiving addresses to verify against. There are 2,048 candidates for the blank, the checksum eliminates most of them (about 128 survive for a missing final word on a 12-word phrase), and the address identifies which survivor is yours. The search itself must be done offline with reputable tools — never by typing your words into a website, and never by sending them to anyone."),
            ("Should I send my partial phrase to a recovery service — or to Lost Bitcoin — so they can check it?",
             "No. Never. A partial phrase plus a known address is enough for a stranger to brute-force the rest and take the coins. Lost Bitcoin never asks for seed phrases, private keys, or wallet passwords — complete or partial — and does not run seed searches. Any service that asks for your words to 'assess feasibility' has already failed the only test that matters."),
            ("I have all the words but I'm not sure of the order. Is that fixable?",
             "Sometimes. Swapped neighbours and a shuffled 12-word phrase are often searchable in hours; a fully shuffled 24-word phrase generally is not practical to estimate. Positions you are sure about, and any partly legible fragments, shrink the search a great deal — write down exactly what you know before trying anything, and keep the words offline."),
        ],
    },
    {
        "slug": "sent-bitcoin-to-wrong-address",
        "title": "Sent Bitcoin to the Wrong Address? What Can (and Can't) Be Done",
        "description": "A confirmed Bitcoin transaction cannot be reversed by anyone — only the person who controls the receiving address can send it back. What to check first, the cases where a return is actually possible, and how to document where the coins went.",
        "dek": "You pasted an address, pressed send, and then saw it: one character different, an old address, the wrong person's address — or an address a scammer slipped into your clipboard. Take a breath. Bitcoin has no undo button and no support desk, but 'wrong address' covers several very different situations, and they do not all end the same way. Here is how to tell which one you are in.",
        "body": """
<h2>The hard rule first</h2>
<p>Once a Bitcoin transaction is <b>confirmed</b>, it cannot be reversed — not by the sender, not by an exchange, not by a wallet company, and not by us. As Bitcoin's own documentation puts it, a confirmed transaction can only be refunded by the person or entity controlling the receiving funds, in a new transaction they choose to make. There is no central Bitcoin company to appeal to. Anyone who offers to "recall," "reverse," or "intercept" a confirmed Bitcoin payment for a fee is running a scam — this exact panic is what fake reversal services feed on.</p>
<p>The one narrow exception is timing: a transaction that is still <b>unconfirmed</b> (sitting in the mempool, no block yet) can sometimes be replaced by the sender's own wallet using replace-by-fee, depending on the wallet and how the transaction was sent. That window is usually minutes. If your wallet shows confirmations, treat the payment as final and work through the cases below.</p>
<h2>Step one: establish what actually happened</h2>
<ul>
<li><b>Find the transaction ID (TXID)</b> in your wallet or exchange history and look it up in a public block explorer. Confirm the destination address, amount, and number of confirmations. Write all three down — every conversation after this point needs the TXID.</li>
<li><b>Compare the destination character by character</b> with the address you meant to use. A single different character means a completely different address — Bitcoin addresses have checksums, so a random typo usually produces an <i>invalid</i> address your wallet would have rejected. A valid-but-wrong address usually means a real address belonging to someone or something else (or to you).</li>
<li><b>Check whether the destination has ever moved funds.</b> An address with a history of sends is controlled by someone active; an address that has only ever received may be abandoned, a burn address with no keys, or a fresh address nobody controls. Either way, a balance sitting there does not mean the coins can be retrieved — as our <a href="https://lostbitcoin.org/guides/bitcoin-address-balance-access">address-shows-a-balance guide</a> explains, a balance never by itself proves ownership or recoverability.</li>
</ul>
<h2>Which case are you in?</h2>
<ul>
<li><b>You sent to another address you control</b> (an old wallet of yours, a previous address from the same wallet): usually fine. Bitcoin addresses do not expire, and coins at an old address still belong to whoever holds that wallet's keys. Open the wallet that owns the address and the balance should be there. This is the most common good-news case.</li>
<li><b>You sent to a person or business you know:</b> contact them promptly, explain the mistake, and give them the TXID, amount, and date. Only they can send it back, and most honest recipients will. Keep the conversation in writing.</li>
<li><b>You sent to an exchange address</b> (the wrong account, or an exchange deposit address): contact that exchange's support immediately with the TXID. Exchanges control their deposit addresses and can sometimes return a mistaken deposit manually — they are not obliged to, they may charge a fee or decline, and they will never ask for your seed phrase or wallet password to do it. Type the exchange's real website address yourself; fake "support" accounts swarm people who post about mistakes in public.</li>
<li><b>You sent to an unknown address, a burn address, or an address nobody controls:</b> the coins are, in practice, permanently inaccessible. No service can retrieve them, and waiting does not change it. What can still be done is documentation (below) — and refusing the second theft, the "recovery" offers that follow.</li>
<li><b>Your clipboard was swapped by malware, or you copied a look-alike address from your history</b> (address poisoning): treat the sending device as compromised. Do not send anything else from it until it has been checked, and verify every future address by comparing more than the first and last few characters — scammers deliberately generate addresses that match at both ends.</li>
</ul>
<h2>What documentation is worth having</h2>
<p>Whether or not a return is possible, a written record of the destination address — what it held before, when your coins arrived, whether they have moved since, and whether the address is otherwise active — is the evidence every next step runs on: an exchange support case, a police or Canadian Anti-Fraud Centre report, a tax file, or an estate file. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents exactly that public history in plain English. An investigation goes further — inventorying the full trail and classifying each finding CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — but it cannot reverse a confirmed transaction, and recovery is never guaranteed. An Investigation Report ($9.99) is only offered when a credible lead exists.</p>
<div class="warn"><p><b>Beware the second wave.</b> People who post publicly about a wrong-address send are contacted within hours by fake "recovery" services, fake law firms, and fake exchange support — all asking for upfront fees, "verification" payments, or seed phrases. The US Federal Trade Commission's standing advice applies directly: never pay upfront for help getting a refund. Run any such message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a> before replying, and remember: <b>we never ask for seed phrases, private keys, or wallet passwords</b> — anyone who does is the threat, not the solution.</p></div>
<h2>Before the next send</h2>
<ul>
<li>Verify the full address, not just the ends — especially addresses copied from transaction history or messages.</li>
<li>For a first payment to a new address, send a small test amount and confirm receipt before the rest.</li>
<li>Keep a dated note of the TXID for every significant send. It is the receipt Bitcoin gives you, and it is what every honest helper will ask for first.</li>
</ul>
""",
        "faq": [
            ("Can Lost Bitcoin — or anyone — reverse my confirmed transaction?",
             "No. Once confirmed, a Bitcoin transaction cannot be reversed by the sender, an exchange, a wallet company, or an investigation service. Only whoever controls the receiving address can send the coins back, in a new transaction. What we can do is document exactly where the coins went and whether the destination is active, so an exchange case, a police report, or a tax file runs on evidence instead of screenshots."),
            ("I sent Bitcoin to the wrong exchange account. What should I do?",
             "Contact that exchange's support immediately with the transaction ID (TXID), amount, and date — exchanges control their deposit addresses and can sometimes return mistaken deposits manually, though they are not obliged to and may decline or charge a fee. Reach support only through the exchange's real website, typed by you. A legitimate exchange will never ask for your seed phrase or wallet password."),
            ("The coins are still sitting at the wrong address. Doesn't that mean they can be recovered?",
             "No. A balance on the blockchain proves the coins exist at that address — it says nothing about whether anyone holds the keys, or whether the holder can be identified or persuaded to return them. Many wrong-address coins sit untouched forever. A Wallet Report documents the address's history either way, which is the honest starting point for deciding what, if anything, to do next."),
        ],
    },
    {
        "slug": "executor-bitcoin-first-steps",
        "title": "Executor's First Steps When an Estate Includes Bitcoin",
        "description": "You are settling an estate and Bitcoin may be part of it. The first-days order of operations: find it, secure it, value it at the date of death, and prove what existed — without destroying the trail or falling for recovery scams.",
        "dek": "Most executor guidance about crypto is written for people planning ahead. This guide is for the other side of that line: a death has occurred, you are the executor or the family member helping one, and there may be Bitcoin somewhere in the estate. Nothing here needs to happen in the first 48 hours — but the order you do things in the first weeks decides what is still findable later. General information, Canada-first; your estate lawyer and accountant handle the specifics of your case.",
        "body": """
<h2>Step 0: authority before access</h2>
<p>Only the executor (or the person the will or the court puts in charge) should act on estate assets, and a will grants <i>authority</i> — it never grants <i>access</i>. For accounts at exchanges, the lawful route is each exchange's own deceased-account process, typically a death certificate plus proof of your authority. Logging in as the deceased, or resetting their passwords as if you were them, can breach the exchange's terms and complicate the estate's position. For self-custody wallets (a hardware device, a wallet file, a written seed phrase), there is no company to apply to: whoever lawfully holds the keys controls the coins, which is why the steps below are about preservation first.</p>
<h2>Step 1: find out whether there is Bitcoin at all</h2>
<p>Most estates with Bitcoin leave a paper and email trail before they leave coins. Work through it before touching any device:</p>
<ul>
<li><b>Email first.</b> Exchange welcome emails, purchase confirmations, withdrawal notices, and password-reset messages name the exchanges and dates. Do not delete or "tidy" the deceased's email — it is the estate's map. Our <a href="https://lostbitcoin.org/guides/bitcoin-purchase-confirmation-email">purchase-confirmation guide</a> shows what these emails prove and what they don't.</li>
<li><b>Bank and card statements.</b> Recurring transfers to an exchange (in Canada, names like Shakepay, Newton, Bitbuy, NDAX, Coinbase, or Kraken) establish that buying happened, even if the account is long closed. Our <a href="https://lostbitcoin.org/guides/executor-finds-crypto-statements">executor statements guide</a> covers reading these as estate leads.</li>
<li><b>Tax records.</b> Prior returns and T-slips may report crypto dispositions — and, just as usefully, may show the estate's accountant already knows crypto exists.</li>
<li><b>Devices and paper.</b> A hardware wallet (a small device, often with a PIN), a notebook or metal plate with 12 or 24 words, wallet apps on a phone, or a wallet file on a computer. Note where each item was found; context is evidence.</li>
</ul>
<p>If the trail is thin, our <a href="https://lostbitcoin.org/guides/did-i-ever-have-bitcoin">did-they-ever-have-Bitcoin guide</a> walks through the same question from the family's side.</p>
<h2>Step 2: secure what you found — move nothing yet</h2>
<ul>
<li><b>Do not move coins, do not reset devices, do not "try" passwords.</b> A hardware wallet can wipe itself after too many wrong PIN attempts, and a seed phrase typed into a website must be assumed stolen. Preservation beats curiosity.</li>
<li><b>Treat any seed phrase or private key as the asset itself.</b> Whoever reads those words can take the coins, permanently and untraceably. Keep paper backups offline, in the executor's control, and never photograph them into cloud storage or send them to anyone — including us. <b>We never ask for seed phrases, private keys, or wallet passwords.</b></li>
<li><b>Copy files before opening them.</b> A wallet file on an old computer should be copied (twice, to separate media) before any software touches the original — the same rule as our <a href="https://lostbitcoin.org/guides/wallet-dat-forgot-password">wallet.dat guide</a>.</li>
<li><b>Addresses are safe to write down.</b> A Bitcoin address is public information. Recording addresses you find (from emails, screenshots, or a wallet's receive screen) lets the estate check balances on the public blockchain without exposing any keys.</li>
</ul>
<h2>Step 3: value it at the date of death</h2>
<p>In Canada, subsection 70(5) of the Income Tax Act generally deems capital property disposed of at fair market value immediately before death, so the estate needs a dated inventory: what holdings existed, and what they were worth that day — including holdings nobody can currently access. A Wallet Report with a valuation date documents an address's balance and its Canadian-dollar value on a specific date, which is the record the estate's accountant works from. What the estate must report, and how, is a question for that accountant; this guide is general information, not tax advice. Our <a href="https://lostbitcoin.org/guides/lost-bitcoin-tax-loss-documentation">tax documentation guide</a> covers the records side in more depth.</p>
<h2>Step 4: prove what existed — even if access is gone</h2>
<p>Some estates end with a hard truth: the Bitcoin existed, and the keys did not survive. That is still a fact the estate may need to document — for the final tax return, for beneficiaries asking what happened, and for the executor's own protection. An investigation classifies each finding honestly — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — from the records that remain: purchase and withdrawal emails, statements, addresses, and the public blockchain. A documented "existed, access lost, here is the evidence" closes questions that silence leaves open for years. An Investigation Report ($9.99) is only offered when a credible lead exists; recovery is never guaranteed.</p>
<div class="warn"><p><b>Expect scam contact, and ignore all of it.</b> Families and executors who mention inherited crypto anywhere public are targeted within hours by fake "recovery services," fake exchange support, and fake law firms — all asking for upfront fees, "release" payments, or seed phrases. No legitimate service contacts you first, guarantees recovery, or needs the deceased's keys to tell you what an address holds. Run any such message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a>, and read the <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> before paying anyone in this space — including us.</p></div>
<h2>The first-days order, in one list</h2>
<ul>
<li>Confirm who the executor is; only they act.</li>
<li>Preserve email, devices, and paper exactly as found.</li>
<li>Build the trail: emails → statements → tax records → devices.</li>
<li>Secure keys and files; copy before opening; move nothing.</li>
<li>Record every address you find; check balances publicly.</li>
<li>Value holdings at the date of death for the estate's records.</li>
<li>Document what existed — including what cannot be accessed — before memories fade and accounts are closed.</li>
</ul>
<p>If you are earlier in this than an executor's first week — a spouse or parent has just died — start with our gentler <a href="https://lostbitcoin.org/guides/spouse-parent-passed-away-bitcoin">first steps for families guide</a> instead. It can wait until you are ready.</p>
<p><b>Want this as a one-page printable?</b> Our <a href="https://lostbitcoin.org/checklist">free executor's checklist</a> turns the steps above into a single page you can print and tick off — first 72 hours, first week, first month, and the scams to expect. No email needed, no payment.</p>
""",
        "faq": [
            ("The will mentions Bitcoin but we can't find any. What now?",
             "Work the trail before concluding there is none: the deceased's email for exchange and purchase messages, bank statements for transfers to exchanges, prior tax returns, and devices or paper backups. Many holdings surface as an old exchange account or a hardware wallet in a drawer. If the trail shows purchases but no surviving access, documenting that — what was bought, where it went, and that the keys did not survive — is itself useful estate work."),
            ("Can the executor just log in to the deceased's exchange account?",
             "That is generally the wrong route. Exchanges run deceased-account processes — typically a death certificate plus proof of executor authority — and logging in as the deceased can breach their terms. Self-custody is different: there is no company to apply to, so lawful possession of the keys (a device, a file, a seed phrase) is what matters, which is why preservation comes before any attempt to use them."),
            ("What if we find a seed phrase? Should we check the balance?",
             "Handle it like the asset itself: keep it offline, in the executor's control, and never type it into a website or send it to anyone — including us; we never ask for seed phrases, private keys, or wallet passwords. Balances can be checked safely from a public address alone, with no keys involved. If access is ever used, the cautious course is to move coins to a new wallet controlled by the estate, since you cannot know who else may have seen the phrase."),
        ],
    },
    {
        "slug": "bitcoin-wallet-recovery-without-seed-phrase",
        "title": "Bitcoin Wallet Recovery Without a Seed Phrase — What's Actually Possible",
        "description": "No seed phrase does not always mean no Bitcoin — and sometimes it does. The honest sort: wallet files, hardware devices, exchange accounts, watch-only wallets, and the cases where nothing survives.",
        "dek": "You don't have the 12 or 24 words — maybe you never wrote them down, maybe the paper is gone, maybe there never was a phrase to begin with. This is the search where the scam market makes its money, because 'recovery without a seed phrase' sounds like a service. It isn't one thing. It is six different situations with six different answers, and only one of them is a hard no. Here is how to tell which one you are in — before you pay anyone, including us.",
        "body": """
<h2>The one idea that sorts every case</h2>
<p>A seed phrase is not your Bitcoin, and it is not the only way to hold the keys. Coins live on the public blockchain; what you need to move them is the <b>private key</b> for the address holding them. A seed phrase is one backup format for those keys. A wallet file on a computer is another. A hardware wallet device is another. An exchange account is different again — there, the exchange holds the keys and you hold a login. So "I have no seed phrase" answers nothing by itself. The real question is: <b>what else survived?</b> Work through the cases below in order. Most people find themselves in one of the first four.</p>
<h2>Case 1: You still have the wallet file — no seed phrase needed</h2>
<p>Older desktop wallets — Bitcoin-Qt / Bitcoin Core (<b>wallet.dat</b>), Electrum, MultiBit, Armory — stored the keys in a file on your computer, often protected by a password you chose. Many of these predate seed phrases entirely, or used them differently. If the file survives and the password can be remembered, the wallet opens without any seed phrase at all. If the password is forgotten, the file is still the lead: password clues from the era (patterns you used, old email passwords, anything close) are real evidence, and any testing happens on copies, never the original. Start with our <a href="https://lostbitcoin.org/guides/wallet-dat-forgot-password">wallet.dat guide</a> and, if you are not sure which program made the file, the <a href="https://lostbitcoin.org/guides/multibit-electrum-old-wallet-software">old wallet software guide</a>. Two rules before anything else: <b>copy the file twice before opening it</b>, and <b>never send the file or your password guesses to anyone</b> — including us.</p>
<h2>Case 2: You still have the hardware wallet</h2>
<p>A hardware wallet (Ledger, Trezor, and similar small devices) holds the keys inside the device itself. The seed phrase is the backup for if the device is lost — it is not needed to use a device you still have. What you need is the device plus its PIN (and, on some setups, an optional passphrase). If you have both, you have access, seed phrase or not. If the PIN is forgotten, go slowly: many devices wipe themselves after too many wrong attempts, and that wipe is final without the backup words. Our <a href="https://lostbitcoin.org/guides/found-hardware-wallet-pin">found hardware wallet guide</a> covers the careful order of operations. And if access is regained on a device whose backup words are lost, the cautious course is to move the coins to a brand-new wallet with a new backup you control — the old wallet is one device failure away from Case 6.</p>
<h2>Case 3: Your Bitcoin was on an exchange — there never was a seed phrase</h2>
<p>If you bought Bitcoin on an exchange and never withdrew it to your own wallet, there is no seed phrase and there never was one. The exchange holds the keys; your access is the account login, usually email plus password plus two-factor authentication. People lose years assuming they need words that don't exist. The route back is the account itself: old email accounts, password resets, and the exchange's own support process for locked or deceased accounts. Our <a href="https://lostbitcoin.org/guides/remember-exchange-try-logging-in">remember-the-exchange guide</a> walks through this, and for the common Canadian case, the <a href="https://lostbitcoin.org/guides/shakepay-find-your-bitcoin-address">Shakepay guide</a> shows how to find evidence of what you held. One honest limit: if the exchange itself is gone (QuadrigaCX, Mt. Gox, and others), access runs through records and claims processes, not a login page — which is still a real route, just a slower one.</p>
<h2>Case 4: You can see the Bitcoin but can't send it</h2>
<p>Sometimes a wallet app shows a balance but every send fails, or a restored wallet shows zero. Both usually mean the app is <b>watch-only</b> (it has an address or a public key, but no private key) or it is looking at the wrong addresses. Seeing a balance proves the coins exist at that address — it never proves you can move them. The fix, where one exists, is finding the thing that holds the key: the original file, the original device, or the original backup. Our <a href="https://lostbitcoin.org/guides/bitcoin-address-balance-access">address-shows-a-balance guide</a> explains what a balance does and doesn't prove, and the <a href="https://lostbitcoin.org/guides/restored-bitcoin-wallet-shows-zero">restored-wallet-shows-zero guide</a> covers the empty-looking restore. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents an address's public history in plain English — useful evidence in every version of this case, and it needs no keys and no seed words.</p>
<h2>Case 5: You have most of the words</h2>
<p>"No seed phrase" sometimes means "most of a seed phrase": one word smudged, two slots blank, a photo of half the card. That is a maths problem, not a dead end — at known positions, one or two missing words are usually searchable offline, three is hard, five or more is generally infeasible with today's hardware. The search needs a known receiving address from the wallet to verify against, and it must never involve typing your words into a website or sending them to anyone. Our <a href="https://lostbitcoin.org/guides/partial-seed-phrase-missing-words">missing-words guide</a> lays out the arithmetic honestly, including where it stops working.</p>
<h2>Case 6: Nothing survives — the honest no</h2>
<p>If there is no wallet file, no device, no exchange account, and no seed phrase — complete or partial — then the private keys are gone, and the coins at those addresses cannot be moved by anyone. Not by us, not by a recovery firm, not by the wallet company (there usually isn't one), and not by paying a fee. This is the case the scam market pretends doesn't exist, because "we can recover it anyway" is what they sell. What can still be done is real, just different: document what existed and what happened to it — purchase records, withdrawal emails, addresses, and the public blockchain trail — for tax files, estates, and your own peace of mind. A documented "existed, access lost, here is the evidence" is worth having. It is not recovery, and anyone who calls it that is misleading you.</p>
<h2>What to do first, whichever case you are in</h2>
<ul>
<li><b>Inventory what survived before trying anything:</b> files, devices, paper, old email accounts, exchange names, addresses from screenshots or withdrawal emails. Write it down; context is evidence.</li>
<li><b>Copy before you open.</b> Wallet files get copied twice, to separate media, before any software touches the original. Devices get noted, not reset.</li>
<li><b>Write password clues on paper,</b> not into the wallet. Guessing into the original helps no one and, on hardware wallets, can trigger a wipe.</li>
<li><b>Find one address if you can.</b> An address is public and safe to check. It lets anyone — you included — verify what a wallet held, with no keys involved.</li>
<li><b>Keep every key, file password, and word offline and unshared.</b> <b>We never ask for seed phrases, private keys, or wallet passwords</b> — and neither does any legitimate service.</li>
</ul>
<h2>What an investigation does here — and what it never does</h2>
<p>Lost Bitcoin does not crack passwords, run seed searches, or receive your keys, files, or words. What an investigation does is sort your case honestly — <b>CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN</b> — by identifying the wallet type and era, inventorying what survived, and checking the addresses in your records against the public blockchain. That tells you whether you are holding a live lead (a file worth careful offline work, an account worth recovering, a partial phrase in the feasible range) or a document-and-preserve case, before you spend anything. An Investigation Report ($9.99) is only offered when a credible lead exists. Recovery is never guaranteed — in Case 6, it is not possible at all, and we will tell you that for free.</p>
<div class="warn"><p><b>Beware anyone who promises recovery without a seed phrase, a file, a device, or an account.</b> That promise is the scam. Fake recovery services advertise exactly this search phrase, then ask for upfront "release" fees, "verification" payments, or your partial words "to check feasibility" — and drain whatever they can reach. No legitimate service contacts you first, guarantees results, or needs your keys to tell you which case above you are in. Run any such offer through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a>, read the <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a>, and check our <a href="https://lostbitcoin.org/guides/when-we-refuse-your-money">when-we-refuse-your-money page</a> before paying anyone in this space — including us.</p></div>
""",
        "faq": [
            ("I never wrote down a seed phrase. Is my Bitcoin gone?",
             "Not necessarily — it depends on what else survived. A wallet file with a remembered password, a hardware wallet with its PIN, or an exchange account you can still log in to all give access with no seed phrase involved. The phrase is one backup format for the keys, not the keys themselves. The hard case is when nothing survives: no file, no device, no account, and no words. Then the keys are gone and the coins cannot be moved by anyone."),
            ("A service says it can recover my wallet without the seed phrase, for a fee. Should I pay?",
             "Only after you know which case you are in — and never upfront. If you still have a wallet file, a device, or an exchange account, access may be possible without any service at all. If nothing survives, no fee changes that. Any service that guarantees recovery, asks for an upfront 'release' payment, or wants your words, file, or password to 'check feasibility' is the threat, not the solution. Lost Bitcoin never asks for seed phrases, private keys, or wallet passwords, and only offers a paid report when a credible lead exists."),
            ("My wallet app shows a balance but I can't send. What does that mean?",
             "Usually that the app is watch-only — it can see the address but does not hold the private key — or it is looking at different addresses than the ones holding your coins. A balance proves the Bitcoin exists; it never proves you can move it. The useful next step is finding what holds the key (the original file, device, or backup) and documenting the address's public history. A Wallet Report ($4.99) does the documentation part with no keys involved."),
        ],
    },
    {
        "slug": "deleted-bitcoin-wallet-file-hard-drive",
        "title": "Deleted Your Bitcoin Wallet File — or the Hard Drive Failed? Preserve First",
        "description": "Deleted wallet file, dead laptop, or a drive that won't spin up? Stop using the drive, image before repair, and learn what data recovery can and can't promise — before anyone touches the only copy.",
        "dek": "The wallet file is gone — deleted in a cleanup years ago, or sitting on a laptop that won't boot, or on a drive that clicks, grinds, or simply never appears. This is the one situation where what you do in the next ten minutes can decide whether anything is recoverable at all. The rule that runs through everything below: preserve first, experiment never — at least not on the original.",
        "body": """
<h2>The first rule: stop using the drive</h2>
<p>When a file is deleted, the data usually isn't erased instantly — the space is marked as available, and the file's contents often sit there until something new is written over them. Every boot, every download, every \"let me just try one more thing\" writes new data, and new data lands exactly where old data used to be. On a modern SSD, a feature called TRIM can clear deleted blocks much faster than on an old spinning hard drive, which is why speed matters more than it used to. So: <b>power the machine down and leave it down.</b> Don't boot it \"to check,\" don't install recovery software onto the same drive, and don't let a well-meaning friend \"have a quick look.\" The drive is now evidence, not a computer.</p>
<h2>Deleted file vs. failed drive — two different problems</h2>
<ul>
<li><b>Deleted (or formatted, or \"cleaned up\"):</b> the drive still works; the wallet file's directory entry is gone, and some or all of its data may remain in unallocated space. Recovery software works by scanning that space for file signatures — for a Bitcoin wallet, that means looking for the structure of a wallet.dat or an Electrum wallet file. Success depends on how much has been overwritten since, which is why the stop-using-it rule comes first.</li>
<li><b>Drive won't boot, clicks, or isn't recognised:</b> this may be a software problem (a corrupted system that a technician can work around) or a hardware problem (a failing motor, damaged read heads, dead electronics). Clicking or grinding usually means hardware — and hardware problems get <i>worse</i> with every power-on. Repeatedly trying to start a clicking drive is how a recoverable drive becomes an unrecoverable one.</li>
<li><b>Drive is fine, wallet software is gone:</b> the happiest case. The file may still be exactly where it always was, waiting for the right program to open it — see our <a href="https://lostbitcoin.org/guides/multibit-electrum-old-wallet-software">old wallet software guide</a> and <a href="https://lostbitcoin.org/guides/wallet-dat-forgot-password">wallet.dat guide</a>.</li>
</ul>
<h2>Image before repair — the order that protects you</h2>
<p>Professional data recovery follows one order for a reason: <b>make a bit-for-bit image (clone) of the drive first, then work only on the image.</b> The original gets touched once, read-only, and every experiment, scan, and repair attempt happens on the copy. If a shop's first move is to \"run some tools on it\" or reinstall an operating system over the top, that's the wrong shop. Questions worth asking any technician, before you hand anything over:</p>
<ul>
<li>Will you image the drive before attempting any repair or recovery?</li>
<li>Is the original drive returned to me untouched, whatever the outcome?</li>
<li>What does it cost if nothing is found — is there a no-data, no-fee policy, and is it in writing?</li>
<li>Can the wallet file, if found, be returned to me <i>as a file</i> — without anyone opening it, asking for its password, or \"checking the balance\" for me?</li>
</ul>
<p>That last question matters more with a wallet than with family photos. A recovered wallet file plus its password is the money. A legitimate technician needs neither your password nor your seed phrase to hand you back a file — and <b>we never ask for seed phrases, private keys, or wallet passwords</b> either.</p>
<h2>What data recovery can and can't promise</h2>
<ul>
<li><b>It can</b> often recover deleted files from a drive that hasn't been overwritten, and sometimes read data from a mechanically failing drive in a cleanroom — at real cost, and never with a guarantee.</li>
<li><b>It can't</b> recover data that has been overwritten, un-TRIM a cleared SSD block, or decrypt an encrypted wallet file. A recovered wallet.dat that you can't unlock is still only a lead — password clues from the era are the next evidence, tested on copies, never the original.</li>
<li><b>It can't</b> tell you whether the wallet held anything. Plenty of recovered wallets turn out empty — the coins were moved years ago and the file was a leftover. That's checkable without any keys: if you know an address the wallet used, its whole public history is on the blockchain. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents that history in plain English, which is how you learn whether a costly cleanroom quote is chasing real coins or a memory.</li>
</ul>
<h2>Before you spend anything: the free checks</h2>
<ul>
<li><b>Look for copies first.</b> Wallet files get backed up more often than people remember: a USB stick in a drawer, an old backup drive, a second computer, a cloud folder from an era when cloud backups were new. A copy beats a recovery every time — see our <a href="https://lostbitcoin.org/guides/old-laptop-lost-bitcoin">old laptop guide</a> for where these hide.</li>
<li><b>Check whether the coins were ever on that drive.</b> Purchase emails, exchange withdrawal notices, and bank statements establish what was bought and where it was sent. If the trail shows the Bitcoin stayed on an exchange, the dead drive may not matter at all — our <a href="https://lostbitcoin.org/guides/remember-exchange-try-logging-in">remember-the-exchange guide</a> covers that route.</li>
<li><b>Find one address, if any record holds one.</b> A withdrawal email or a screenshot with an address lets you verify, for free and with no keys, whether that address ever held Bitcoin and whether it still does. Evidence first, spending second.</li>
<li><b>Write down what you remember about the wallet</b> — which program, roughly when, any password patterns from the era. If a file is recovered, those notes are the difference between a lead and a locked box. Keep them on paper, offline.</li>
</ul>
<h2>What an investigation does here</h2>
<p>Lost Bitcoin does not perform data recovery, open drives, or receive your wallet files. What an investigation does is the work that should happen <i>before</i> a recovery quote is signed: identifying which wallet and era you're dealing with, inventorying the records and any surviving copies, checking known addresses against the public blockchain, and classifying what is CONFIRMED, what is a STRONG POSSIBILITY or POSSIBLE LEAD, and what is honestly UNKNOWN. That is how you learn whether the drive is worth a professional image, whether a copy already exists somewhere, or whether the trail points to an exchange account instead — before the expensive, irreversible steps. An Investigation Report ($9.99) is only offered when a credible lead exists. Recovery is never guaranteed, by us or by any honest data-recovery firm.</p>
<div class="warn"><p><b>Beware \"wallet recovery\" offers that skip the drive entirely.</b> The scam version of this search promises to recover deleted wallets remotely, asks you to install remote-access software, send the drive (or the file) to a stranger, or pay an upfront \"diagnostic\" or \"release\" fee — then asks for the password \"to verify.\" No legitimate service needs remote access to your computer, your wallet password, or your seed phrase to tell you what your options are. Run any such offer through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a>, read the <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a>, and check our <a href="https://lostbitcoin.org/guides/when-we-refuse-your-money">when-we-refuse-your-money page</a> before paying anyone in this space — including us.</p></div>
""",
        "faq": [
            ("I deleted my wallet file years ago and kept using the computer. Is it hopeless?",
             "Not automatically, but the odds fall with every year of use — new data overwrites the space the deleted file occupied, and SSDs clear deleted blocks faster than old hard drives. The honest first step costs nothing: check for copies (USB sticks, backup drives, a second computer, cloud folders), and check the records for an address you can verify on the public blockchain. If a copy exists, the deleted original stops mattering. If the drive is the only hope, stop using it now and have it imaged before anyone scans it."),
            ("My old laptop won't turn on. Should I take it to a repair shop?",
             "Take it to a data-recovery-minded technician, not a general repair counter — and ask the imaging question first: will they make a bit-for-bit image of the drive before any repair attempt, and return the original untouched? A shop whose first move is reinstalling the operating system can destroy the very file you came for. Also ask for the wallet file back as a file, unopened. Nobody needs your password or seed phrase to recover a file, and anyone who asks for them is the threat, not the solution."),
            ("A recovery company guarantees they can get my Bitcoin back. Should I pay?",
             "No — a guarantee is the tell. Data recovery can promise an attempt, an image, and an honest report; it cannot promise a file that may have been overwritten, and it can never promise access to coins, which depends on passwords and keys no recovery firm controls. Pay only under written terms (ideally no-data, no-fee), never pay a 'release' or 'verification' fee, and never hand over a wallet password or seed phrase. Lost Bitcoin never asks for seed phrases, private keys, or wallet passwords, and only offers a paid report when a credible lead exists."),
        ],
    },
    {
        "slug": "leave-bitcoin-instructions-for-family",
        "title": "Leaving Bitcoin Instructions for Your Family — Without Exposing Keys",
        "description": "Your family cannot inherit what they cannot find — and must never be handed your seed phrase in an email. How to leave a roadmap your executor can actually follow: what to list, what to seal, and what never to write down.",
        "dek": "Most lost-Bitcoin-in-an-estate cases were not lost by the person who died. They were lost in the gap between that person and their family: no one knew an exchange account existed, a hardware wallet sat in a drawer with no context, or the only instructions were a seed phrase in a place anyone could read. This guide is the planning-side fix — a roadmap your executor can follow that never exposes the keys themselves. General information, Canada-first; your wills-and-estates lawyer handles your specific case.",
        "body": """
<h2>The core distinction: roadmap vs. keys</h2>
<p>Everything your family needs after your death falls into two piles, and the whole plan is keeping them apart. <b>The roadmap</b> is information: which exchanges you used, what kind of wallets you hold, where devices and paper backups live, and who your executor, lawyer, and accountant are. A roadmap can be shared, copied, and stored with your will papers — if a stranger read it, they would learn that Bitcoin exists, but they could not take it. <b>The keys</b> — seed phrases, private keys, wallet passwords — are the asset itself. Whoever reads them can take the coins permanently. Keys never belong in an email, a cloud document, a photo, or (ask your lawyer about this one) the will itself, which may be seen by people beyond your executor during probate. <b>We never ask for seed phrases, private keys, or wallet passwords</b> — and your instructions should be built so nobody ever needs to hand them to a service, either.</p>
<h2>What the roadmap should list</h2>
<ul>
<li><b>Exchanges and accounts.</b> Name each exchange (in Canada, names like Shakepay, Newton, Bitbuy, NDAX, Coinbase, or Kraken), the email address the account uses, and roughly when you last used it. Do not include passwords — exchanges run deceased-account processes, typically a death certificate plus proof of executor authority, and your executor will use that route, not your login.</li>
<li><b>Self-custody wallets, described, not exposed.</b> For each wallet: what kind it is (hardware device, phone app, desktop program), where the device or file lives, and where its backup is stored — described by location (\u201csealed envelope in the fire safe\u201d), never by contents. If a wallet has a PIN or passphrase, the roadmap says that one exists and where its sealed record is; it does not print it.</li>
<li><b>Public addresses.</b> Bitcoin addresses are safe to write down and share — anyone can look at an address's public history, and nobody can spend from it without the keys. Listing the addresses each wallet uses lets your executor confirm balances and build the estate inventory without touching any keys. Our <a href=\"https://lostbitcoin.org/guides/bitcoin-address-balance-access\">address balance guide</a> explains what an address proves.</li>
<li><b>People and paper.</b> Your executor's name, your lawyer and accountant, where the will and tax records are, and a note that crypto exists at all — because the first question every executor faces is whether there is anything to look for. The <a href=\"https://lostbitcoin.org/guides/executor-finds-crypto-statements\">executor statements guide</a> shows the trail families otherwise have to reconstruct from bank statements.</li>
</ul>
<h2>Where the roadmap and the keys live</h2>
<ul>
<li><b>Roadmap:</b> with your will papers, plus a copy your executor knows about. Tell your executor it exists and where it is — an undiscovered roadmap is the same as no roadmap.</li>
<li><b>Keys:</b> offline, in sealed, tamper-evident storage your executor can lawfully reach — a fire safe, a safety deposit box (ask your bank and lawyer how access works after death), or a sealed envelope held by your lawyer. One location your family knows beats three clever ones nobody can find.</li>
<li><b>Never:</b> a seed phrase in an email draft, a cloud note, a phone photo, or a document titled \u201cpasswords.\u201d If it syncs, it can leak; if it can be forwarded, assume it eventually will be.</li>
<li><b>Advanced options exist</b> — split backups, passphrase-protected wallets, multi-signature setups — but each adds a failure mode if the family cannot operate it. Simpler and findable beats clever and locked, every time. Get advice before adding complexity.</li>
</ul>
<h2>Keep it current — and test it</h2>
<p>A roadmap from 2019 that names a closed exchange and a wallet you emptied in 2021 sends your family on a false trail. Review it whenever you move coins, open or close an account, or change devices — and once a year regardless. Then run the only test that matters: could your executor, starting from the roadmap alone and without asking you anything, find every account and device on the list? If a step needs knowledge that lives only in your head, that step is not written down yet. Families on the receiving end of a missing roadmap start from our <a href=\"https://lostbitcoin.org/guides/spouse-parent-passed-away-bitcoin\">first steps for families guide</a> and the <a href=\"https://lostbitcoin.org/guides/executor-bitcoin-first-steps\">executor's first steps guide</a> — the plan above is how you keep them from needing either.</p>
<h2>What your executor will need it for</h2>
<p>In Canada, subsection 70(5) of the Income Tax Act generally deems capital property disposed of at fair market value immediately before death, so the estate needs a dated inventory: what existed, and what it was worth that day. A roadmap with addresses makes that inventory buildable — balances are public, and a Wallet Report with a valuation date documents an address's balance and Canadian-dollar value on a specific date for the estate's accountant. What the estate must report is that accountant's call; this guide is general information, not tax or legal advice. Our <a href=\"https://lostbitcoin.org/guides/lost-bitcoin-tax-loss-documentation\">tax documentation guide</a> covers the records side.</p>
<div class=\"warn\"><p><b>Beware \u201cinheritance vault\u201d and \u201ccrypto estate\u201d services that ask for your seed phrase.</b> The planning-side scam asks you to \u201csecure\u201d your coins by sending a seed phrase, private key, or wallet file to a company that will \u201crelease\u201d them to your family later. That is not estate planning; that is handing a stranger the money. No legitimate service needs your keys to help you write a roadmap, and none should ever hold them for you outside a regulated arrangement your own lawyer has reviewed. Run any such pitch through our free <a href=\"https://lostbitcoin.org/scam-check\">scam checker</a>, read the <a href=\"https://lostbitcoin.org/guides/bitcoin-recovery-service-scams\">9 Red Flags guide</a>, and check our <a href=\"https://lostbitcoin.org/guides/when-we-refuse-your-money\">when-we-refuse-your-money page</a> before paying anyone in this space — including us. And if the planning never happened and a family is starting from zero, an investigation classifies what the records show — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — with an Investigation Report ($9.99) only offered when a credible lead exists. Recovery is never guaranteed.</p></div>
<p>One practical addition to the roadmap: list the public addresses your family should keep an eye on. A <a href="https://lostbitcoin.org/watch">watch-only monitor</a> ($50 CAD/year) can email them if coins move, using only public addresses — it gives your family an early warning without giving anyone the keys.</p>
""",
        "faq": [
            ("Should I put my seed phrase in my will?",
             "Generally no — ask your wills-and-estates lawyer, but the common advice is that a will may be seen by people beyond your executor during probate, and a seed phrase is the asset itself: anyone who reads it can take the coins. Put the roadmap in or with the will papers (accounts, devices, locations, addresses) and keep the keys themselves sealed, offline, and separately stored where your executor can lawfully reach them."),
            ("My spouse knows nothing about Bitcoin. Where do I start?",
             "Start with existence, not mechanics: one page that says Bitcoin exists, lists the exchanges and wallets by name, says where the devices and sealed backups are, and names the executor, lawyer, and accountant. Your spouse does not need to understand wallets — they need to know what to hand to the executor and what never to hand to anyone (seed phrases, private keys, passwords). We never ask for those, and your instructions should say so."),
            ("What if I already have no plan and something happens to me?",
             "Your family starts from the trail: exchange and purchase emails, bank statements showing transfers to exchanges, tax records, and devices or paper found at home. Balances can be checked from public addresses with no keys at all, and holdings can be valued at the date of death for the estate's records. The executor's first steps guide walks through that order. It is slower and less certain than a roadmap — which is the argument for writing one now."),
        ],
    },
    {
        "slug": "bitcoin-address-poisoning-dust-scam",
        "title": "Address Poisoning and Dust Scams: The Tiny Transfers That Set a Trap",
        "description": "A tiny amount of Bitcoin arrived that you never asked for — or an address in your history looks almost identical to one you trust. How dusting and address poisoning work, what they can and cannot do, and the pre-send check that stops them.",
        "dek": "Two related tricks start the same way: a transfer so small it looks like a mistake. One is trying to tag your wallet so your addresses can be linked together. The other is planting a look-alike address in your history, hoping you will copy it later. Neither one can take your Bitcoin by itself — the loss only happens at the next step, and that step is yours to refuse.",
        "body": """
<h2>Two tricks that look alike</h2>
<p><b>Dusting</b> is a tracking trick. A stranger sends a tiny amount of Bitcoin — dust, meaning an amount so small it can cost more in network fees to move than it is worth — to your address, and then watches. Your balance is not one number; it is a collection of separate pieces, and when you later spend, your wallet may combine several pieces into one transaction. If the dust gets spent together with your real funds, anyone watching the public blockchain can reasonably assume all of those addresses belong to the same person. That is the whole point: not theft, but linking your addresses together so your holdings and history can be mapped — and a mapped wallet is a target for phishing, extortion, and tailored scams. Dust cannot move your coins, change your keys, or empty your wallet. It only becomes useful to the sender if it gets spent alongside your other funds.</p>
<p><b>Address poisoning</b> is a copying trick. The attacker generates a new address that starts and ends with the same characters as an address you use — an exchange deposit address, or one of your own — because wallets and explorers usually display addresses shortened, showing only the beginning and the end. Then the attacker sends you a tiny (sometimes effectively zero-value) transfer from that look-alike, so it sits in your transaction history looking like the real thing. Nothing has been stolen yet. The trap closes later, if you copy the address from your history instead of from its true source and send real money to the twin. This pattern is documented most often where stablecoins move, but the habit it exploits — copying addresses from history — is the risk on any network, Bitcoin included.</p>
<h2>What to do when dust lands</h2>
<ul>
<li><b>Do nothing with it.</b> Do not send it back (that only confirms the address is active), and do not try to spend it away. Left alone, dust is inert.</li>
<li><b>If your wallet offers coin control, use it.</b> Many wallets let you label a suspicious incoming piece and freeze or exclude it from future spends. If yours does, mark the dust and leave it out — never co-spending it is what keeps the tag useless.</li>
<li><b>Ignore the follow-up.</b> Dust and poisoning are often followed by messages — fake support, fake airdrops, a stranger who noticed your wallet. Treat any unsolicited contact about your Bitcoin as hostile until proven otherwise, and never follow links or install software it suggests.</li>
<li><b>Check what actually arrived, safely.</b> An address's public history can be viewed with no keys at all; our <a href=\"https://lostbitcoin.org/guides/bitcoin-address-balance-access\">address balance guide</a> explains what that proves and what it does not.</li>
</ul>
<h2>The pre-send check that stops poisoning</h2>
<ul>
<li><b>Never copy a send address from your transaction history.</b> History is exactly where the planted twin lives. Get the address from the source: the recipient, the exchange's own deposit screen, or your own wallet's receive screen.</li>
<li><b>Verify the whole address, especially the middle.</b> Look-alikes are built to match the ends because that is what people check. Compare the middle characters too — or use your wallet's address book, which stores the verified address so there is nothing to re-copy.</li>
<li><b>Send a small test amount first</b> for any large or first-time payment, and confirm it arrived before sending the rest.</li>
<li><b>Heed wallet warnings.</b> Some wallets now warn when a destination closely resembles an address you have used before, or has never been used. Treat those warnings as a stop sign, not a nuisance.</li>
</ul>
<h2>If you already sent to a look-alike</h2>
<p>Take a breath, and be honest about the mechanics: a confirmed Bitcoin transfer to an address you do not control is final. There is no undo button and no support desk that reverses it — our <a href=\"https://lostbitcoin.org/guides/sent-bitcoin-to-wrong-address\">wrong-address guide</a> walks through the few situations where anything can still be done. What you can do now: preserve everything (transaction IDs, both addresses, dates, amounts, screenshots, and any messages), report it promptly to your local police and, in Canada, the Canadian Anti-Fraud Centre, and tell any exchange involved right away in case the funds move toward a regulated account where law enforcement may be able to act. Speed matters more than completeness in the first report; you can add records later.</p>
<p>What an investigation can do here is document, not reverse: a Wallet Report on the destination address records where the coins went and whether that address is active, and an investigation classifies what the records show — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — with an Investigation Report ($9.99) only offered when a credible lead exists. Recovery is never guaranteed, by us or by anyone honest.</p>
<div class=\"warn\"><p><b>Beware the second theft.</b> People who have just sent money to a look-alike address are prime targets for fake recovery and fake wallet-cleaning services — including pitches that offer to remove dust, clean a poisoned wallet, or retrieve the misdirected payment for an upfront fee. No legitimate service needs your seed phrase, private key, wallet password, or remote access to your computer to tell you your options, and none can reverse a confirmed transfer. <b>We never ask for seed phrases, private keys, or wallet passwords.</b> Run any such pitch through our free <a href=\"https://lostbitcoin.org/scam-check\">scam checker</a>, read the <a href=\"https://lostbitcoin.org/guides/bitcoin-recovery-service-scams\">9 Red Flags guide</a>, and check our <a href=\"https://lostbitcoin.org/guides/when-we-refuse-your-money\">when-we-refuse-your-money page</a> before paying anyone in this space — including us.</p></div>
""",
        "faq": [
            ("Can a dust transfer steal my Bitcoin by itself?",
             "No. Dust is just a tiny incoming amount; it cannot move your funds, change your keys, or give the sender any control. Its risk is privacy: if the dust is later spent together with your other funds, watchers can link those addresses as belonging to one wallet. Left unspent — or frozen with coin control if your wallet offers it — dust is inert."),
            ("Should I spend the dust, or send it back, to get rid of it?",
             "Neither. Sending it back confirms your address is active and watched. Spending it together with your real funds is exactly the link the sender is hoping for. The safe move is to leave it where it is, label it if your wallet allows, and ignore any messages that follow it. Nobody legitimate will contact you about dust in your wallet."),
            ("Two addresses in my history look identical. Which one is real?",
             "Do not choose from history at all — that is the trap. Go back to the source: the recipient, the exchange deposit screen, or your own receive screen, and compare the full address character by character, especially the middle, which is where look-alikes differ. Save the verified address in your wallet address book so future sends never depend on copying from history again."),
        ],
    },
    {
        "slug": "defunct-bitcoin-exchanges-claims-status",
        "title": "Your Bitcoin Exchange Is Gone: Where Claims Actually Stand (Checked December 2026)",
        "description": "Mt. Gox, QuadrigaCX, FTX, Cryptopia, Bittrex, BTC-e, Einstein Exchange, LocalBitcoins — which dead exchanges still have a claims or withdrawal route, which don't, and how to tell a real process from a scam.",
        "dek": "\"The exchange is gone\" is not one situation — it is four. Some dead exchanges have a trustee still paying people. Some have a liquidator and a shrinking window. One closed years ago but still lets old customers withdraw. And for some, no claims process exists at all, and anyone offering to get your coins back for a fee is lying. This page sorts the big names into those four boxes, checked December 2026, with the official channel for each.",
        "body": """
<h2>First: which of the four situations are you in?</h2>
<ul>
<li><b>A trustee or liquidator is paying</b> — Mt. Gox, QuadrigaCX, FTX, Cryptopia. There is a real process, with deadlines and paperwork. Your job is to be in it, through the official channel only.</li>
<li><b>A liquidator, with a shrinking window</b> — the Bittrex Global entities. Balances may still be withdrawable, but fees and closed windows mean waiting costs money.</li>
<li><b>Closed, but withdrawals still open</b> — LocalBitcoins. The business ended; leftover balances can still be withdrawn by old account holders.</li>
<li><b>No process exists</b> — BTC-e/WEX and Einstein Exchange. Preserve your records, document what happened, and treat every \"recovery\" offer as a scam, because there is nobody legitimate to recover from.</li>
</ul>
<h2>Mt. Gox (collapsed February 2014) — trustee paying, deadline moved to 2027</h2>
<p>The rehabilitation trustee (Nobuaki Kobayashi) has been repaying creditors in Bitcoin, Bitcoin Cash, and cash. In a notice dated 16 October 2026, with the court's permission, the deadline for the base, early lump-sum, and intermediate repayments moved from 31 October 2026 to <b>31 October 2027 (Japan time)</b>, because many creditors have not completed the required procedures and others ran into problems during repayment. The trustee says repayments are largely complete for creditors who finished the steps without problems. Official channel only: <b>mtgox.com</b> and <b>claims.mtgox.com</b> — the trustee has warned repeatedly about fake Mt. Gox sites and emails, so type the address yourself and never arrive from a link someone sent you. Our <a href="/guides/mt-gox-era-bitcoin">Mt. Gox era guide</a> covers the records side.</p>
<h2>QuadrigaCX (Canada, shut down 2019) — trustee paying</h2>
<p>Canada's best-known collapse is still paying out through the EY-monitored bankruptcy process: a second interim dividend was declared in September 2026, with payments starting 2 November 2026, bringing total distributions so far to about 16.3 cents on the dollar, with a final distribution still to come. If QuadrigaCX is your exchange, start with our dedicated <a href="/guides/quadrigacx-lost-bitcoin">QuadrigaCX guide</a> — it is kept current against EY's own notices.</p>
<h2>FTX (collapsed November 2022) — distributions ongoing, paid in 2022 dollars</h2>
<p>FTX's Chapter 11 plan has paid five distribution rounds through 31 July 2026. Two things people misunderstand: recoveries above 100% are percentages of allowed claims converted to US dollars at <b>11 November 2022 petition-date prices</b> (Bitcoin at $16,871.63 in the court table) — so \"105%\" is 2022 dollars, not your coins back. And there is a clock: FTX's own Distributions Dashboard FAQs state that a holder of an Allowed Claim who does not successfully onboard with a distribution service provider <b>within six months from the 31 July 2026 distribution date may forfeit</b> their distributions. FTX states no calendar date for that window; by count it lands around the end of January 2027. Official channels: <b>claims.ftx.com</b> and the Kroll case site. FTT token holders receive no recovery under the plan.</p>
<h2>Cryptopia (New Zealand, hacked January 2019) — distributions started, liquidation ongoing</h2>
<p>Cryptopia's liquidators (David Ruscoe and Malcolm Russell Moore of Grant Thornton New Zealand) began the first distributions in December 2024, returning Bitcoin and Dogecoin to more than 10,000 verified account holders. The liquidation is not finished: Grant Thornton's 15th liquidators' report (12 June 2026) and its May 2026 claimant update describe ongoing High Court applications about late and incomplete claims (the final cut-off was 30 September 2025), unclaimed trust assets, and how to complete distributions and wind the trusts up. Official channel: <b>Grant Thornton New Zealand's Cryptopia pages</b> — go there directly, not through anyone who contacts you.</p>
<h2>Bittrex — three separate estates; do not merge them</h2>
<ul>
<li><b>Bittrex Inc. (US)</b> went through Chapter 11 in Delaware (filed May 2023). The claims deadline was 31 August 2023, and the confirmed liquidation plan let customers with allowed claims withdraw crypto held at the filing date, subject to identity and legal checks. Notices run through the claims agent, Omni Agent Solutions.</li>
<li><b>Bittrex Global GmbH (Liechtenstein)</b> is in liquidation, and withdrawals were re-enabled by the liquidator — but since <b>1 September 2026, a monthly default fee of 5.5% per asset (minimum $175 per asset per month)</b> is deducted from remaining balances. If you still have a balance there, waiting is expensive. Official site: <b>bittrexglobal.com</b>.</li>
<li><b>Bittrex Global (Bermuda) Ltd.</b> — the final dividend window closed 7 April 2025, and in a 3 December 2026 update the company states it has <b>ceased operations and is no longer accepting support requests</b>; inquiries go to the Joint Liquidators through their creditor portal. The same official page warns: the real Bittrex never DMs first on Telegram and only emails from @bittrex.li, @bittrex.bm, @bittrexglobal.com, or @bittrex.com addresses.</li>
</ul>
<h2>LocalBitcoins (closed February 2023) — the happy case</h2>
<p>LocalBitcoins ended trading in February 2023, but its official site remains up for old accounts: the homepage confirms it has ceased all services and offers a \"log in to access your old account\" route. The operator's FAQ and fees pages (as described in October–November 2026) say old account holders can complete identity verification and withdraw their full balance to a personal wallet, with a standard network fee and no maintenance fee since 1 July 2025. Closed does not always mean gone — if you ever traded there, it is worth checking for a leftover balance, on the official site only: <b>localbitcoins.com</b>.</p>
<h2>BTC-e / WEX (seized July 2017) — no customer claims process</h2>
<p>US authorities seized BTC-e in July 2017. Its successor, WEX, promised repayment through tokens, froze withdrawals in July 2018, and closed later that year. No trustee or liquidator claims process for customers exists in any source we can find. A US civil forfeiture case filed in 2025 over BTC-e operating-wallet assets is the government seeking forfeiture — it is not a customer repayment scheme, and anyone presenting it as one is misleading you. Honest line: preserve your records, and treat any offer to recover BTC-e funds for a fee as a scam.</p>
<h2>Einstein Exchange (Vancouver, seized November 2019) — receiver found almost nothing</h2>
<p>Einstein Exchange is the Canadian cautionary tale. The BC Securities Commission had an interim receiver (Grant Thornton) appointed on 1 November 2019; the receiver reported the group held <b>less than $45,000 in cash and cryptocurrency</b> against customer liabilities reported at more than US$18 million, and the Einstein corporations were dissolved in 2020 with no assets. The BCSC later announced the sole director admitted responsibility for the companies' fraud and agreed to pay the BCSC $1 million — a regulatory penalty, not a customer repayment fund. No ongoing distribution process exists. For Einstein customers, the realistic work is documentation: records for tax and estate files, and an honest classification of what can still be proven.</p>
<h2>What to preserve, whichever box you are in</h2>
<ul>
<li>Account and purchase emails, deposit and withdrawal notices, and any claim IDs or creditor codes.</li>
<li>Bank and card statements showing transfers to the exchange — they name the company and the dates.</li>
<li>Screenshots of balances and account pages, if you have them, plus any tax slips or returns that mention the account.</li>
<li>For estates: keep the deceased's email and devices intact. Exchange accounts are usually found through email long before any trustee writes to the family.</li>
</ul>
<div class="warn"><p><b>Dead exchanges attract live scams.</b> Fake \"claims agents,\" look-alike trustee websites, and \"release fees\" target exactly the people on this page. Real processes never DM you first, never charge a fee to release your own distribution, and never ask for a seed phrase, private key, or wallet password. <b>We never ask for those either.</b> Run any pitch through our free <a href="/scam-check">scam checker</a> and read the <a href="/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> before paying anyone — including us. Our <a href="/guides/when-we-refuse-your-money">when-we-refuse-your-money page</a> explains what we will not take money for.</p></div>
<h2>Where Lost Bitcoin fits — and where it doesn't</h2>
<p>We do not file claims for anyone, and we cannot recover coins from a dead exchange. What an investigation does: work out from your records which exchange and era you are actually dealing with, document any public addresses and balances, and classify the lead honestly — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. An Investigation Report ($9.99) is only offered when a credible lead exists; a Wallet Report ($4.99) documents a single address. If your exchange is in the \"no process\" box, that written record is often the most useful thing left to have — for taxes, for an estate file, or simply for a straight answer.</p>
""",
        "faq": [
            ("My exchange shut down years ago. Is it automatically too late?",
             "No — it depends which exchange. Mt. Gox, QuadrigaCX, FTX, and Cryptopia all have live processes with deadlines; LocalBitcoins still allows old-account withdrawals. BTC-e/WEX and Einstein Exchange have no customer process at all. The exchange's name and era decide everything, which is why records come first."),
            ("Someone emailed me saying they can release my Mt. Gox / FTX / QuadrigaCX money for a fee. Real?",
             "No. Real trustees and liquidators do not charge release fees, do not DM or email you out of nowhere with offers, and publish everything on their official sites. Type the official address yourself (mtgox.com, claims.ftx.com, the EY QuadrigaCX page, Grant Thornton NZ) and ignore anyone who contacted you first."),
            ("I only remember buying Bitcoin \"somewhere\" around 2016. Where do I start?",
             "With the trail, not the exchange's website: old email (search for purchase confirmations and exchange names), bank statements showing transfers out, and tax records. Those records usually name the exchange and the dates — and the dates decide which claims process, if any, you belong in. That identification work is exactly what the free assessment is for."),
        ],
    },
    {
        "slug": "exchange-deceased-account-process-canada",
        "title": "Exchange Account After a Death: The Executor's Process, Exchange by Exchange (Canada)",
        "description": "The deceased held Bitcoin on an exchange — Shakepay, Bitbuy, Newton, NDAX, Wealthsimple, Coinbase, or Kraken. What each exchange asks for, how to start the claim, how long it takes, and what to do when the exchange publishes no process at all.",
        "dek": "When Bitcoin sits on an exchange, the exchange holds the keys — and that is good news for an executor. There is no password to guess and no seed phrase to find. There is a process: a death certificate, proof you are the executor, your ID, and a form or an email. This guide walks through it exchange by exchange, Canada-first, checked December 2026 — including the two big Canadian platforms that publish no process at all, and what to do about them. General information, not legal advice; your estate lawyer and accountant handle the specifics of your case.",
        "body": """
<h2>The one idea that changes everything</h2>
<p>Exchange-held Bitcoin is the easiest kind of crypto for an executor to deal with, because the exchange is a company with a process — the same way a bank is. The exchange holds the private keys; the estate holds the paperwork. So the work is not technical. It is: notify the exchange, prove the death, prove you are the executor, and follow their deceased-account process to a transfer or a liquidation. Do <b>not</b> log in as the deceased, reset their password, or move coins quietly. That breaches the exchange's terms, can freeze the account in a worse state, and can complicate the estate's position. Notify first, and let the process run. The account is normally frozen the moment the exchange is told — that is protection, not a problem.</p>
<h2>The document pack: assemble once, send everywhere</h2>
<p>Every exchange on this page asks for the same core documents, with small variations. Assemble the pack once and you can work through several exchanges without starting over:</p>
<ul>
<li><b>Death certificate</b> — a certified or notarized copy, not a funeral-home certificate (Kraken says so explicitly, and other exchanges apply the same standard). Get several copies: the CRA, the bank, the court, and each exchange all want one.</li>
<li><b>Proof of your authority</b> — the grant of probate, or in Ontario the Certificate of Appointment of Estate Trustee; in Quebec, the liquidator's appointment. If there is no will, the court-appointed administrator's letters serve the same role.</li>
<li><b>The will</b> — the document that names you executor, where one exists.</li>
<li><b>Your government-issued photo ID</b> — current, and matching the name on the authority document.</li>
<li><b>The account details, if you know them</b> — the email address the deceased used for the account, and any statements or purchase emails. Found in their email and bank records, never by logging in. Our <a href="https://lostbitcoin.org/guides/executor-finds-crypto-statements">executor statements guide</a> covers reading those records as leads.</li>
<li><b>Your own account at the same exchange</b> — Coinbase requires the claim to be filed from the claimant's own Coinbase account, so you may need to open one.</li>
</ul>
<p>A death certificate alone is almost never enough. Authority is the gate: the exchange needs a court-backed reason to believe you — not just a relative — are the person entitled to act. And be ready for the slow part to be probate, not the exchange: the court document can take months to obtain, and no exchange process starts properly without it.</p>
<h2>Bitbuy — publishes the process, by email</h2>
<p>Bitbuy's support page ("What happens if I pass away?") is the clearest of the Canadian exchanges. The executor emails <b>service@bitbuy.zendesk.com</b> with three attachments: proof of executor (letters probate or certificate of appointment), a notarized death certificate, and a picture of the executor's Canadian photo ID. Bitbuy says it may ask for additional KYC or supporting documents after review. The exchange supports both cash distribution to the estate bank account and, on a documented executor request, an in-kind transfer to an estate-controlled wallet — which matters if the beneficiaries want to hold the coins rather than sell them.</p>
<h2>Coinsquare — same three documents, by support ticket</h2>
<p>Coinsquare's support page ("What happens if I pass away?") asks for the identical pack: proof of executor (letters probate or certificate of appointment), a notarized death certificate, and a picture of the executor's Canadian photo ID — submitted by opening a ticket with their support team. As with Bitbuy, expect a request for additional KYC or supporting documentation after the first review.</p>
<h2>Wealthsimple Crypto — one bereavement intake, cash out</h2>
<p>Wealthsimple's Help Centre ("What happens to a deceased person's account?") runs a single bereavement intake covering Cash, Trade, Managed, and Crypto together. It requires a notarized death certificate, the grant of probate where applicable, and the will appointing the executor. One difference to plan around: as documented in 2026, the workflow liquidates the crypto positions and distributes cash to the estate — no in-kind transfer of coins to an estate wallet is documented. If the beneficiaries wanted to keep the Bitcoin itself, that is a conversation to have with the estate's lawyer before the liquidation happens, because it cannot easily be undone.</p>
<h2>Newton — death certificate, probate, executor documents</h2>
<p>Newton (Newton Crypto Ltd., a CSA-registered restricted dealer) accepts a death certificate, probate where the will is non-holograph or contested, and executor authority documents. The pattern matches the other Canadian platforms: notify support, submit the pack, the account is disabled on receipt of the documents, and the estate-administration team handles the disposition.</p>
<h2>Shakepay — no published process; go through support chat</h2>
<p>Shakepay publishes no deceased-account page we could find, and that is itself the information: there is no form to fill in, so the route is Shakepay's support chat (in the app, or on their Help Centre website). Have the standard pack ready — death certificate, probate, and your ID — because the same documents other Canadian exchanges ask for are what their team will need to verify. Two warnings specific to Shakepay: it offers <b>no phone support</b> — its own help page says so, and says it will never ask you to call. Search results full of "Shakepay support" phone numbers are not Shakepay. Never call a number from a search result, and never hand documents to anyone who contacted you first.</p>
<h2>NDAX — no published process; one useful exception</h2>
<p>NDAX likewise publishes no deceased-account page. For an individual account, contact support and ask for the estate process, with the standard pack ready. But NDAX's User Agreement contains one genuine exception worth knowing: <b>joint accounts carry a right of survivorship</b> — on one joint holder's death, the balance passes to the surviving joint holder, and NDAX's obligations continue to them. If the deceased held a joint NDAX account, the surviving holder is the route, not the estate process. (No other exchange on this page offers a beneficiary designation — Coinbase and Kraken both say so explicitly — so a joint account is the closest thing to a built-in transfer that exists here.)</p>
<h2>Coinbase — Executor Services form, from your own account</h2>
<p>Coinbase runs the most documented process of the international exchanges, through its <b>Executor Services</b> form. The claimant signs in to — or creates — their own Coinbase account and files from there, never from the deceased's account. Coinbase asks for: the death certificate; probate documents (letters testamentary, letters of administration, or a small-estate affidavit where applicable); a current government-issued photo ID for each person named in those documents; and a signed letter directing Coinbase where to transfer the assets, naming the destination Coinbase account and its email address. Coinbase says it does not currently support naming a beneficiary on individual accounts — ownership transfer is governed by estate documents and inheritance law instead. Expect about <b>four to eight weeks</b> from complete documents to completed transfer, longer if anything has to be corrected and resubmitted.</p>
<h2>Kraken — deceased-client claims, Compliance team</h2>
<p>Kraken's deceased-client claims page (updated 17 March 2026) also says it does not currently offer a way to add a beneficiary to an account — there is only the after-the-fact claim process. It asks for: a complete colour image of the <b>official</b> death certificate (certificates issued by funeral homes are not accepted); legal documentation confirming your appointment as legal representative, such as probate or letters of administration; a current colour copy of government-issued photo ID; and a signed, dated letter confirming the account holder is deceased and identifying you as the legal representative. Kraken's Compliance team reviews the claim and may ask for more documents. One quirk to know in advance: Kraken's security rules do not allow a withdrawal to a bank account whose holder's name differs from the name on the Kraken account, so the destination account needs planning, not improvisation.</p>
<h2>What to expect after you file</h2>
<ul>
<li><b>The account freezes on notification.</b> Expect it. Nothing moves until the documents are reviewed, and that protects the estate.</li>
<li><b>Timelines run two to six weeks</b> for the exchange's part once the documents are complete — Coinbase's four-to-eight-week figure is the published example. Foreign-based exchanges tend to be slower than Canadian ones, and anything that has to be corrected and resubmitted restarts the clock.</li>
<li><b>Cash or coins?</b> Some exchanges liquidate and pay cash to the estate bank account; others will transfer the coins in-kind to an estate-controlled wallet on a documented request. Decide with the estate's lawyer and accountant <i>before</i> the transfer, because the choice has tax consequences.</li>
<li><b>The exchange's records are the tax starting point.</b> In Canada, death generally triggers a deemed disposition at fair market value immediately before death (subsection 70(5) of the Income Tax Act), so the estate needs a dated valuation. The exchange's own records give the cost basis, and custodial holdings typically produce a T5008 at year-end. A Wallet Report with a valuation date documents an address's balance and its Canadian-dollar value on a specific date — the record the estate's accountant works from. What the estate must report is a question for that accountant; this guide is general information, not tax advice.</li>
<li><b>Crypto is not covered like a brokerage account.</b> CIPF coverage does not attach to cryptocurrency held at CSA-registered restricted dealers — so do not assume the estate has the same protections a securities account would. And there is no Ontario statute written squarely for crypto-exchange estates: an executor's authority comes from general estate law (the Trustee Act and Estates Act in Ontario; the Wills, Estates and Succession Act in B.C.), which is why each exchange sets its own process and why they vary.</li>
</ul>
<h2>If the exchange itself is gone</h2>
<p>Then there is no deceased-account process to file — there is a trustee or liquidator process, or nothing at all. QuadrigaCX is still paying through its EY-monitored bankruptcy (a second interim dividend started 2 November 2026), and Mt. Gox repayments run to 31 October 2027. Our <a href="https://lostbitcoin.org/guides/defunct-bitcoin-exchanges-claims-status">defunct exchanges guide</a> sorts every major dead exchange into what still has a route and what does not, and the <a href="https://lostbitcoin.org/guides/quadrigacx-lost-bitcoin">QuadrigaCX guide</a> is kept current against EY's own notices.</p>
<h2>If there is no exchange account at all</h2>
<p>Then the Bitcoin, if it exists, is self-custodied — a hardware device, a wallet file, a written seed phrase — and there is no company to apply to. That is a different road, and it starts with preservation, not access: our <a href="https://lostbitcoin.org/guides/executor-bitcoin-first-steps">executor's first steps guide</a> covers the order of operations, and the <a href="https://lostbitcoin.org/guides/wallet-dat-forgot-password">wallet file guide</a> and <a href="https://lostbitcoin.org/guides/found-hardware-wallet-pin">hardware wallet guide</a> cover the two most common finds. Never type a found seed phrase into a website or send it to anyone — including us. <b>We never ask for seed phrases, private keys, or wallet passwords.</b></p>
<div class="warn"><p><b>Expect scam contact, and ignore all of it.</b> Executors who mention inherited crypto anywhere public are targeted within hours by fake "recovery services," fake exchange support, and fake law firms — all asking for upfront fees, "release" payments, or seed phrases. No legitimate exchange contacts you first, charges a fee to release your own distribution, or needs the deceased's keys to tell you what an account holds. A phone number from a search result claiming to be Shakepay (or any exchange) support is not that exchange. Run any such message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a>, and read the <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> before paying anyone in this space — including us.</p></div>
<h2>The executor's checklist for exchange accounts</h2>
<ul>
<li>Confirm who the executor (or, in Quebec, the liquidator) is; only they act.</li>
<li>Assemble the document pack once: death certificate (several copies), probate or certificate of appointment, will, your photo ID.</li>
<li>Find the exchanges first — email and bank statements name them. Do not log in as the deceased.</li>
<li>Notify each exchange through its own process (form, email, or support chat) and let the account freeze.</li>
<li>Decide cash vs. in-kind with the lawyer and accountant before the transfer.</li>
<li>Record the date-of-death value for the estate's tax file, from the exchange's records or a dated Wallet Report.</li>
<li>If an exchange is gone, switch to its trustee/liquidator process — never to a "recovery" offer.</li>
<li>Document what existed — including accounts with nothing left in them — before memories fade and accounts are closed.</li>
</ul>
<p>If you are earlier in this than an executor's paperwork stage — a spouse or parent has just died — start with our gentler <a href="https://lostbitcoin.org/guides/spouse-parent-passed-away-bitcoin">first steps for families guide</a> instead. It can wait until you are ready. And if the estate includes crypto more broadly, our <a href="https://lostbitcoin.org/guides/leave-bitcoin-instructions-for-family">leaving instructions for family guide</a> and the <a href="https://lostbitcoin.org/guides/executor-bitcoin-first-steps">executor's first steps guide</a> sit alongside this one.</p>
<p>And for the whole sequence in one printable page, start with our <a href="https://lostbitcoin.org/checklist">free executor checklist</a> — first 72 hours, first week, first month.</p>
""",
        "faq": [
            ("Do I need probate, or is the will enough?",
             "It depends on the exchange and the province. Some exchanges accept the will plus a death certificate for small or straightforward estates; most want the grant of probate or certificate of appointment before they release anything. The exchange's own process decides, and your estate lawyer can advise on whether a small-estate procedure applies in your province. Plan on probate being the slow part — the court document can take months, and the exchange process cannot properly start without it."),
            ("Can I just log in with the deceased's password and move the coins myself?",
             "No — that is the one shortcut that makes things worse. Logging in as the deceased breaches the exchange's terms, can trigger a freeze that is harder to clear than a normal claim, and puts the executor in the position of having moved estate assets outside the documented process. The lawful route is the exchange's deceased-account process, even when it is slower. If you already have login access, tell the exchange and your lawyer rather than using it."),
            ("We don't know which exchange they used. Where do we start?",
             "With the trail, not the exchanges' websites: the deceased's email (search for purchase confirmations, withdrawal notices, and exchange names), bank and card statements showing transfers to an exchange, and prior tax returns (a T5008 or Schedule 3 entry names the platform). Those records usually name the exchange and the dates. Our executor statements guide and the did-they-ever-have-Bitcoin guide walk through that search from the family's side — and if the trail points to an exchange that no longer exists, the defunct exchanges guide picks it up from there."),
        ],
    },
    {
        "slug": "satoshi-era-bitcoin-2009-2010",
        "title": "Satoshi-Era Bitcoin (2009–2010): What It Is, Who Holds It, and Why Old Coins Keep Moving",
        "description": "Bitcoin mined in 2009 and 2010 — the Satoshi era. How much Satoshi is estimated to hold, how to tell if coins are from that era, why dormant wallets move after 15 years, and what the December 2026 wave of moving 50 BTC rewards actually means.",
        "dek": "Every few months a headline says Satoshi's Bitcoin moved — and the market jumps. Almost every time, it didn't. This guide explains what Satoshi-era Bitcoin actually is, where the famous 1.1 million figure comes from and what it does not prove, how to check whether coins are genuinely from 2009–2010, and why early coins are moving again in December 2026. Checked December 2026.",
        "body": """
<h2>What \"Satoshi-era\" means</h2>
<p>\"Satoshi-era\" usually means Bitcoin mined or received in <b>2009 and 2010</b>, the network's first two years — sometimes stretched to early 2011, when Satoshi was last heard from. The coins have a distinctive shape: each block paid its miner <b>50 BTC</b> (the reward did not halve to 25 until 28 November 2012), mining ran on ordinary CPUs, and rewards sat in <b>pay-to-public-key (P2PK)</b> outputs tied to old-style addresses starting with <b>1</b>. There were no exchanges as we know them, no hardware wallets, and no seed phrases — the original software kept keys in a <b>wallet.dat</b> file on the miner's computer.</p>
<p>The timeline that matters:</p>
<ul>
<li><b>3 January 2009</b> — the genesis block is mined. Its 50 BTC reward can never be spent, by design.</li>
<li><b>12 January 2009</b> — the first Bitcoin transaction: Satoshi sends 10 BTC to Hal Finney (block 170 spends the block 9 reward).</li>
<li><b>22 May 2010</b> — \"Bitcoin Pizza Day\": 10,000 BTC buys two pizzas, the first known real-world purchase.</li>
<li><b>December 2010</b> — Satoshi's last public forum post. <b>April 2011</b> — his last known private emails. Then silence.</li>
<li><b>July 2011</b> — MyBitcoin, one of the first wallet services, collapses after a hack.</li>
</ul>
<p>Most Satoshi-era coins that still exist have not moved since they were mined. That stillness is the whole story — and the reason every movement makes news.</p>
<h2>The 1.1 million: where the number comes from, and what it does not prove</h2>
<p>The most quoted figure in Bitcoin is that Satoshi holds about <b>1.1 million BTC</b>, roughly 5% of all Bitcoin that will ever exist, worth tens of billions of dollars. It is a forensic estimate, not a counted balance. Nobody has published an official figure, and no address is proven to be Satoshi's.</p>
<p>The estimate comes from researcher <b>Sergio Demian Lerner</b>. In 2013 he noticed a fingerprint in the earliest blocks — the <b>Patoshi pattern</b>, a distinctive behaviour in the ExtraNonce field of the coinbase transaction that let him link blocks to a single dominant miner. His 2019 refinement attributed about <b>22,000 blocks</b> from January 2009 to April 2010 to that miner: 22,000 × 50 BTC ≈ 1.1 million BTC, almost none of it ever spent. The pattern stops around block 54,000, in mid-2010 — consistent with Satoshi stepping away.</p>
<p>What the number does <b>not</b> prove:</p>
<ul>
<li><b>It identifies a mining pattern, not a person.</b> The evidence that the Patoshi miner <i>is</i> Satoshi is circumstantial — strong, but circumstantial. Lerner himself says there is no mathematical proof. Cryptographer Adam Back has rejected the pattern as proof of identity.</li>
<li><b>The total depends on how strictly the fingerprint is applied.</b> A 2026 rebuild by Bitquery put the range at roughly 0.9 to 1.17 million BTC depending on the strictness of the test, with the widely published 1.0–1.13 million figures sitting inside that range.</li>
<li><b>\"Satoshi's coins never moved\" is about the Patoshi set.</b> Bitquery's 2026 study found no coin in its Patoshi set had moved between December 2017 and 1 September 2026. Other early miners' coins move regularly — which is exactly where the false alarms come from.</li>
</ul>
<p>So the honest sentence is: <i>one dominant early miner accumulated roughly a million Bitcoin in 2009–2010, almost certainly Satoshi, and those coins have not moved.</i> Anything stronger than that is overclaiming.</p>
<h2>How to tell if coins are genuinely Satoshi-era</h2>
<p>Age is a fact on the blockchain, not a claim in a headline. Anyone can check it in a minute, free, with no account:</p>
<ul>
<li><b>Find the coinbase.</b> Every block's first transaction pays the miner. On mempool.space, search the block number, open its first transaction, and look at the date and the output: a 50 BTC reward from a 2009 or 2010 block is Satoshi-era by definition.</li>
<li><b>Check whether it is spent.</b> The same page shows \"unspent\" or a link to the transaction that spent it. The genesis block's reward and the rewards of blocks 1–3 are still unspent — a headline claiming otherwise is wrong on its face.</li>
<li><b>Look at the address type.</b> Satoshi-era rewards sit in P2PK outputs with old \"1\" addresses. A coin that arrived in a SegWit (\"bc1q\") or Taproot (\"bc1p\") address is not a 2009 reward — though it may be a later hop of one.</li>
<li><b>Trace, don't trust a label.</b> Analytics firms tag early wallets \"Satoshi\" as a heuristic. Arkham Intelligence, which tracks about 1.1 million BTC to its Satoshi entity, has had to correct its own tags more than once. A label is a guess; the block height is a fact.</li>
</ul>
<p>And the limit that matters most: <b>age proves when coins were created, never who owns them.</b> An early miner, an early buyer, a thief, and Satoshi all hold coins that look identical on-chain.</p>
<h2>Why old coins move after 15 years</h2>
<p>When a wallet that has sat still since 2009 or 2011 suddenly moves, there are only a few plausible reasons — and \"Satoshi is back\" is the least likely of them:</p>
<ul>
<li><b>An early miner is consolidating or migrating.</b> The commonest real explanation. Someone who mined hundreds of 50 BTC rewards on a laptop in 2009 moves them into modern wallets, often in identical batches. In May 2020 a 50 BTC reward mined in February 2009 moved for the first time; it was attributed to an early miner, not Satoshi.</li>
<li><b>Estate planning.</b> The largest known example: in July 2025 Galaxy Digital sold more than 80,000 BTC — over $9 billion — for a client it called a \"Satoshi-era investor,\" as part of the client's estate-planning strategy. The coins had been dormant since April 2011. Analysts noted the wallets overlapped with the collapsed MyBitcoin service, and the true origin remains disputed — Galaxy has not endorsed the hack theory. The lesson is the opposite of the headlines: even an $9 billion move can have an unresolved origin.</li>
<li><b>Security migration.</b> P2PK outputs publish the full public key on-chain — the exact input a future quantum computer would need to derive a private key. Moving old coins to a newer address type hides the key until the coins are spent. That is prudent housekeeping, not a hack, and it is one reason developers made post-quantum signatures a top priority in late 2026.</li>
<li><b>The keys were lost.</b> This is the fate of most Satoshi-era coins, and why they never move at all. Our <a href=\"https://lostbitcoin.org/guides/how-much-bitcoin-is-lost-forever\">lost-forever guide</a> covers the scale of it: millions of Bitcoin are estimated permanently inaccessible, and early coins are a large share.</li>
</ul>
<h2>December 2026: the wave of moving 50 BTC rewards — what actually happened</h2>
<p>Between 3 and 6 December 2026, more than 130 dormant 50 BTC block rewards mined in 2009 and 2010 moved for the first time — at least 6,500 BTC in total, mostly in identical transactions. One move, a reward from block 30,178 (December 2009), was briefly tagged \"Satoshi Nakamoto\" by Arkham's explorer, and the market sold off sharply on the scare before Arkham clarified the transfer was likely an early miner, not Satoshi — the same entity behind the other recent moves of old rewards. Claims that the reward from block 1 had been spent were checked against the chain and debunked the same day: it has not moved.</p>
<p>Three lessons from that week, worth keeping:</p>
<ul>
<li><b>Check the explorer before believing the headline.</b> mempool.space shows spent-or-unspent for any early reward in seconds. The chain is public and everyone sees the same data.</li>
<li><b>A Patoshi-pattern tag is not an identity.</b> The fingerprint links blocks to one dominant miner; it does not prove who holds the keys today.</li>
<li><b>Old coins moving is normal now.</b> Early holders are ageing, estates are being settled, and security migration is rational. Expect more of these moves, not fewer — and expect most of them to be someone other than Satoshi.</li>
</ul>
<h2>If you think you hold Satoshi-era Bitcoin</h2>
<p>It happens more often than you would think: an old hard drive, a laptop from 2010, a wallet.dat file found in a backup, an account at an exchange that no longer exists. If that is your situation:</p>
<ul>
<li><b>Preserve first, access second.</b> Stop using the drive. Image it before any repair attempt. Our <a href=\"https://lostbitcoin.org/guides/old-laptop-lost-bitcoin\">old-laptop guide</a> and <a href=\"https://lostbitcoin.org/guides/deleted-bitcoin-wallet-file-hard-drive\">deleted-wallet-file guide</a> walk through the order of operations, and the <a href=\"https://lostbitcoin.org/guides/wallet-dat-forgot-password\">wallet-file guide</a> covers the forgotten-password case.</li>
<li><b>Check the address before you celebrate.</b> Paste the address into a block explorer (or run it through our free assessment). If the coins arrived in 2009–2010 and are still unspent, you have something real to investigate. If the address has never held Bitcoin, the search moves to finding an address that actually did — our <a href=\"https://lostbitcoin.org/guides/did-i-ever-have-bitcoin\">did-I-ever-have-Bitcoin guide</a> covers that honestly, including the case where no personal address exists.</li>
<li><b>Remember the date-of-death and tax angles.</b> Early coins in an estate need a valuation on the date of death, not today's price — our <a href=\"https://lostbitcoin.org/guides/executor-bitcoin-first-steps\">executor's first steps guide</a> covers that, and a Wallet Report with a valuation date documents it.</li>
<li><b>Do not announce it.</b> Anyone who says publicly they hold early Bitcoin is targeted within hours by fake \"recovery\" services, fake buyers, and fake exchange support. Keep it private, and verify every helper through our <a href=\"https://lostbitcoin.org/guides/bitcoin-recovery-service-scams\">9 Red Flags guide</a> before paying anyone — including us.</li>
</ul>
<div class=\"warn\"><p><b>\"Satoshi's wallet\" is a scam magnet.</b> No legitimate service can unlock Satoshi's coins, recover them for a fee, or sell you access to them. Anyone offering to do so — or claiming a quantum computer has cracked them and you must \"migrate\" your coins through their link — is running a scam. The December 2026 scare showed how the quantum story is already being used to frighten holders. We never ask for seed phrases, private keys, or wallet passwords, and neither should anyone else. Run any such message through our free <a href=\"https://lostbitcoin.org/scam-check\">scam checker</a> first.</p></div>
<h2>The short version</h2>
<ul>
<li>Satoshi-era means mined or received in 2009–2010: 50 BTC rewards, CPU mining, P2PK addresses starting with 1.</li>
<li>About 1.1 million BTC is attributed to one dominant early miner — almost certainly Satoshi — via the Patoshi pattern. It is a forensic estimate (range roughly 0.9–1.17M), not a proven balance, and those coins have not moved.</li>
<li>Other early coins move regularly, for ordinary reasons: consolidation, estate planning, security migration. Age proves when coins were created, never who owns them.</li>
<li>When a headline says Satoshi moved, check the block on mempool.space first. In December 2026 the scare was an early miner, not Satoshi — and the market's reaction was the real story.</li>
</ul>
<p>If you have an old wallet, an old drive, or an old address and you want to know what is actually there, our <a href=\"https://lostbitcoin.org/\">free assessment</a> is the place to start — it works from evidence, and it will tell you plainly when the answer is \"nothing can be recovered.\"</p>
""",
        "faq": [
            ("How much Bitcoin does Satoshi actually own?",
             "The best estimate is about 1.1 million BTC, from Sergio Demian Lerner's Patoshi-pattern analysis of the earliest blocks — roughly 22,000 blocks mined by one dominant miner in 2009–2010. It is a forensic estimate, not a counted balance: depending on how strictly the fingerprint is applied, later rebuilds put the range at roughly 0.9 to 1.17 million BTC. No address is proven to be Satoshi's, and almost none of the attributed coins have ever moved."),
            ("Did Satoshi's Bitcoin move in December 2026?",
             "No — as far as the chain shows. Between 3 and 6 December 2026, more than 130 dormant 50 BTC rewards from 2009 and 2010 moved, and one was briefly tagged as Satoshi's by an analytics firm's explorer. The firm clarified the move was likely an early miner, not Satoshi, and the earliest block rewards (blocks 0–3) remain unspent. The episode is a reminder to check the explorer before believing a headline."),
            ("I mined Bitcoin in 2009–2010 and lost the wallet. Can it be recovered?",
             "It depends entirely on what survives: a wallet.dat file, a hard drive that can be imaged, a written seed phrase (early software did not use them), or an address you can prove is yours. If the drive or file still exists, recovery is often possible — our old-laptop and deleted-wallet-file guides cover the steps. If nothing survives except a memory of mining, there is no way back: without the keys, the coins are unspendable, and anyone promising otherwise is a scammer."),
            ("Why would someone move Bitcoin that sat still for 15 years?",
             "The usual reasons are consolidation into modern wallets, estate planning (the July 2025 Galaxy sale of 80,000 BTC dormant since 2011 was disclosed as estate planning), and security migration away from old P2PK outputs, which expose the public key on-chain. A move proves someone holds the keys and chose to act — it proves nothing about who they are."),
        ],
    },
    {
        "slug": "found-paper-wallet-private-key",
        "title": "Found a Paper Wallet or a Written-Down Private Key?",
        "description": "A piece of paper with a long string of letters and numbers — a private key, a WIF key, or a BIP38-encrypted key — may control Bitcoin. How to check the balance without exposing the key, how to sweep it safely, and the scams to avoid.",
        "dek": "A paper wallet is just a private key printed on paper — and whoever holds the key controls the coins. This guide explains how to tell what kind of key you have, how to check whether it holds anything without putting the key at risk, and how to move the coins to a safe wallet. The golden rule throughout: the key itself never goes into a website.",
        "body": """
<h2>What you might be holding</h2>
<p>A paper wallet is usually one or two long strings of letters and numbers, often with a QR code beside each. What matters is which kind of string it is:</p>
<ul>
<li><b>A private key (WIF).</b> The most common form. About 51 characters starting with <b>5</b>, or 52 characters starting with <b>K</b> or <b>L</b>. Whoever holds this string can spend the Bitcoin at its address. It is the key itself — treat it like cash.</li>
<li><b>A BIP38-encrypted key.</b> Starts with <b>6P</b>. The key is locked with a passphrase, so the paper alone is not enough — you also need the passphrase that was chosen when the paper wallet was made. Without it, the coins are locked.</li>
<li><b>A Casascius coin.</b> A physical metal coin with a private key hidden under a tamper-evident hologram on the back. These were sold between 2011 and 2013 in denominations from 0.1 to 1,000 BTC. The hologram must be peeled to read the key — and peeling it is a one-way step, so only do it when you are ready to move the coins.</li>
<li><b>A mini private key.</b> A shorter format, 22 characters starting with <b>S</b>, used by some early paper wallets. It works the same way as a WIF key.</li>
<li><b>A public address.</b> Usually printed next to the key, starting with <b>1</b>, <b>3</b>, or <b>bc1q</b>. The address is safe to share — it can only receive Bitcoin, never spend it. If the paper has an address but no private key, it is a receipt, not a wallet: it proves nothing on its own.</li>
</ul>
<p>If the paper has only a seed phrase — 12 or 24 ordinary words — that is a different thing: a recovery phrase for a wallet, not a paper wallet. Our <a href="https://lostbitcoin.org/guides/partial-seed-phrase-missing-words">partial seed phrase guide</a> covers that case.</p>
<h2>Step 1: check the balance without touching the key</h2>
<p>Do this before you do anything else, and do it in a way that never exposes the private key:</p>
<ul>
<li><b>If the paper shows a public address, paste only the address</b> into a block explorer such as mempool.space. You will see the balance and the full transaction history in seconds, free, with no account. That tells you whether there is anything to move.</li>
<li><b>If there is no public address, only a private key, do not paste the key anywhere online.</b> The safe way to find its address is to derive it offline: use a trusted offline tool on a computer disconnected from the internet (for example, a saved copy of a reputable paper-wallet generator run offline), then check the resulting address on an explorer. If that sounds beyond you, stop and get help from someone you trust — do not type the key into a website to find out.</li>
<li><b>Check the balance before you celebrate.</b> Many paper wallets were emptied years ago, or were never funded at all. A zero balance is a common, honest answer — and it is better to learn it from an explorer than from a scammer who charges you to find out.</li>
</ul>
<h2>Step 2: if there is a balance, sweep it — all of it, now</h2>
<p>A private key that has sat on paper for years may have been seen, photographed, or copied. Once you use it, assume it is no longer secret. So the move is a <b>sweep</b>, not an import:</p>
<ul>
<li><b>Set up a new wallet first</b> — a reputable wallet downloaded from its official site, with a fresh seed phrase you write down and store safely. This is where the coins are going.</li>
<li><b>Sweep, don't import.</b> Sweeping sends the entire balance from the old key to your new wallet in one transaction. Importing would leave the coins sitting under the old key, which may no longer be secret. Electrum, BlueWallet, and Sparrow all have a sweep function; use a wallet you downloaded from the official source, never a link someone sent you.</li>
<li><b>Move everything at once.</b> Do not sweep half and leave the rest \"for later\" — the moment the key has been typed into a device, the remaining balance is at risk. One sweep, whole balance, done.</li>
<li><b>For a BIP38 key, decrypt it first</b> with its passphrase, using a trusted offline tool. If the passphrase is lost, the coins are locked: no service can decrypt a BIP38 key without it, and anyone who says they can is a scammer.</li>
<li><b>For a Casascius coin, peel the hologram only when you are ready to sweep immediately.</b> The coin also has a collector's value above the Bitcoin it holds — check with a reputable coin dealer before peeling, because peeling removes the premium. Never peel it just to look.</li>
</ul>
<h2>The scams built around paper wallets</h2>
<p>Paper wallets are a favourite target because the victim arrives holding the key and looking for a tool. The traps:</p>
<ul>
<li><b>\"Check your balance\" websites that ask for the private key.</b> A balance check needs only the public address. Any site asking for the key is stealing it.</li>
<li><b>Fake sweep tools and fake wallet downloads.</b> Search results and ads are full of lookalike wallet sites. Download wallets only from the official site, and check the address bar yourself.</li>
<li><b>Fake support.</b> Someone in a forum or chat offers to sweep the coins for you, or asks you to send the key \"to verify it.\" There is no verification that needs your key. Our <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> covers the pattern.</li>
<li><b>Clipboard malware.</b> Malicious software watches for copied private keys and swaps receiving addresses. Type keys by hand where possible, and sweep on a clean device.</li>
</ul>
<div class="warn"><p><b>Never type a private key into a website.</b> No legitimate service — including us — ever needs your private key, seed phrase, or wallet password. A balance check needs only the public address. If a site, an app, or a person asks for the key, stop: that is the scam, not the help. Run the message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a> first.</p></div>
<h2>The short version</h2>
<ul>
<li>A WIF key (51 characters starting with 5, or 52 starting with K or L) controls the coins at its address. A 6P key is encrypted and needs its passphrase. A Casascius coin hides its key under a hologram.</li>
<li>Check the balance with the public address only, on a block explorer, free. Never paste the private key into a website.</li>
<li>If there is a balance, sweep all of it at once into a fresh wallet you control. The old key is compromised the moment it is used.</li>
<li>BIP38 without the passphrase, and a paper wallet with a zero balance, are honest dead ends — and anyone promising to fix either for a fee is a scammer.</li>
</ul>
<p>If you found a paper wallet and you want to know what is actually there — or what to do next — our <a href="https://lostbitcoin.org/">free assessment</a> is the place to start. It works from evidence, and it will tell you plainly when the answer is \"nothing can be recovered.\"</p>
""",
        "faq": [
            ("I found a piece of paper with a long string of characters. Is it a private key?",
             "Probably, if it is about 51 characters starting with 5, or 52 starting with K or L — that is a WIF private key. A string starting with 6P is an encrypted (BIP38) key and also needs a passphrase. A 22-character string starting with S is a mini private key. The public address, if printed alongside, starts with 1, 3, or bc1q. If you are unsure, do not type the string into any website — check it against the descriptions in this guide first."),
            ("Can I check the balance without risking the key?",
             "Yes — if the paper shows a public address, paste only the address into a block explorer such as mempool.space. That shows the balance and history without exposing anything. If there is no address, only a private key, the safe route is to derive the address offline with a trusted tool on a computer disconnected from the internet. Never paste a private key into a website to check a balance."),
            ("What is the difference between sweeping and importing a key?",
             "Sweeping sends the entire balance from the old key to a new wallet in one transaction. Importing leaves the coins under the old key, which may have been seen or copied over the years. Always sweep — all of it, at once — because the moment a paper-wallet key has been used, it should be treated as no longer secret."),
            ("My BIP38 paper wallet needs a passphrase I can't remember. Can it be recovered?",
             "No. BIP38 encryption is designed so the key cannot be used without its passphrase, and there is no back door and no reset. If the passphrase is truly lost, the coins are locked. Anyone offering to decrypt it for a fee is running a scam."),
        ],
    },
    {
        "slug": "bitcoin-fork-coins-bch-claim",
        "title": "Did Your Old Bitcoin Come With Free Fork Coins?",
        "description": "If you held Bitcoin in your own wallet on 1 August 2017, you also own Bitcoin Cash — and possibly other fork coins. How to check, the safe order for claiming them, and the scams built around free coins.",
        "dek": "Bitcoin split in August 2017, and everyone who held their own keys got an equal amount of a new coin, Bitcoin Cash. If your coins sat in your own wallet that day, the fork coins may still be waiting. This guide explains what you own, how to claim it without risking your Bitcoin, and why the claim sites asking for your seed phrase are scams.",
        "body": """
<h2>What a fork is, in plain English</h2>
<p>Bitcoin's rules are set by the software people run. When part of the community disagrees about a rule change and neither side backs down, the chain splits in two: from the split block onwards, there are two separate blockchains with a shared history. Your private keys control coins on <b>both</b> chains, because both chains share everything up to the split. That is why fork coins feel \"free\" — you did nothing, and a second balance appeared beside your Bitcoin.</p>
<p>The split that matters most:</p>
<ul>
<li><b>1 August 2017, block 478,558</b> — Bitcoin Cash (BCH) splits from Bitcoin (BTC). Everyone who held Bitcoin in their own wallet at that moment received an equal amount of BCH: 1 BTC became 1 BTC plus 1 BCH.</li>
<li><b>November 2018</b> — Bitcoin Cash itself splits, and Bitcoin SV (BSV) appears. If you held BCH at that split, you also hold BSV.</li>
<li><b>October 2017</b> — Bitcoin Gold (BTG) splits off. Several smaller forks followed. Most are worth very little, and several exist mainly as vehicles for scams.</li>
</ul>
<p>One condition decides everything: <b>the coins must have been in a wallet you controlled</b> — your own keys, your own wallet file, your own paper wallet. If your Bitcoin sat on an exchange at the split, the exchange decided whether to credit you, and many did not. Check with the exchange if that is your situation.</p>
<h2>How to check what you own</h2>
<ul>
<li><b>Find an address that held Bitcoin at the split.</b> An old address from 2017 or earlier is the starting point — our <a href="https://lostbitcoin.org/guides/did-i-ever-have-bitcoin">did-I-ever-have-Bitcoin guide</a> covers finding one honestly.</li>
<li><b>Look it up on a Bitcoin Cash explorer</b> (for example, blockchair.com/bitcoin-cash). If the address shows a BCH balance, the fork coins are still there. If it shows nothing, they were already claimed or spent — or the coins had already moved before the split.</li>
<li><b>Do the same for BSV</b> if you held BCH in November 2018, and for Bitcoin Gold if you want to be thorough — but check the value first. Most minor fork coins are worth a few dollars at most, and claiming them is rarely worth the risk or the effort.</li>
</ul>
<h2>The safe order for claiming — never skip step 1</h2>
<p>Claiming fork coins means using your old private keys on a second chain. Done wrong, that puts your real Bitcoin at risk. The order is the whole safety lesson:</p>
<ul>
<li><b>Step 1: move your Bitcoin to a brand-new wallet first.</b> Before your old keys touch any fork software, send your BTC to a fresh wallet with a new seed phrase. Once the BTC is safe somewhere new, the old keys are worth only the fork coins — nothing else can be stolen through them.</li>
<li><b>Step 2: only then sweep the old keys into a fork wallet.</b> For Bitcoin Cash, the standard wallet is <b>Electron Cash</b> — download it only from electroncash.org. Import or sweep the old keys, and the BCH appears. Never enter your seed phrase or private key on a website: claiming happens in a wallet you installed, not in a browser.</li>
<li><b>Step 3: decide whether it is worth it.</b> Bitcoin Cash trades at a small fraction of Bitcoin's price, and an old wallet that held a little BTC in 2017 holds a little BCH now. Check the current price before you spend an afternoon on it. If the amount is tiny, leaving it is a reasonable choice.</li>
</ul>
<h2>The scams built around \"free\" coins</h2>
<ul>
<li><b>Fake claim websites.</b> Sites promising to \"check your fork balance\" or \"claim your BCH\" that ask for your seed phrase or private key are stealing both. A balance check needs only a public address.</li>
<li><b>Fake wallet downloads.</b> Lookalike copies of Electron Cash and other fork wallets are a classic trap — they send your keys to the attacker. Download only from the official site, and check the address bar yourself.</li>
<li><b>Fake support and fake buyers.</b> Anyone offering to claim the coins for you, or to buy your fork coins at a generous price if you send them first, is running a confidence trick. Our <a href="https://lostbitcoin.org/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a> covers the pattern.</li>
</ul>
<div class="warn"><p><b>Move your Bitcoin first — always.</b> The single most common way people lose real Bitcoin while claiming fork coins is doing it in the wrong order: entering old keys into fork software while the Bitcoin is still sitting under those keys. New wallet first, fork wallet second. And never type a seed phrase or private key into a website: we never ask for them, and neither should anyone else. Run any such message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a> first.</p></div>
<h2>The short version</h2>
<ul>
<li>If you held your own keys on 1 August 2017, you also own Bitcoin Cash, 1:1. A further split in November 2018 means you may also own Bitcoin SV.</li>
<li>Check the old address on a Bitcoin Cash explorer — public address only, no keys needed.</li>
<li>Claim safely: move your BTC to a fresh wallet first, then sweep the old keys into Electron Cash (from electroncash.org only).</li>
<li>Check the value before you bother — BCH is worth a fraction of BTC, and most minor fork coins are worth almost nothing.</li>
</ul>
<p>If you have an old wallet or address and you want to know what is actually there — Bitcoin, fork coins, or nothing — our <a href="https://lostbitcoin.org/">free assessment</a> is the place to start. It works from evidence, and it will tell you plainly when the answer is \"nothing can be recovered.\"</p>
""",
        "faq": [
            ("I held Bitcoin on an exchange in August 2017. Do I have Bitcoin Cash?",
             "Maybe — it depends on the exchange. Some exchanges credited BCH to customers, some did not, and some only did so after pressure or a later policy change. Check the exchange's fork announcements, or ask their support. If the exchange no longer exists, the fork coins are almost certainly out of reach along with the Bitcoin itself."),
            ("Is Electron Cash safe to use?",
             "Electron Cash, downloaded from electroncash.org, is the long-standing standard wallet for Bitcoin Cash. The danger is not the real software but lookalike download sites, which are a classic scam. Download only from the official site, verify the address bar, and — critically — move your BTC to a fresh wallet before your old keys touch any fork software."),
            ("How much are my fork coins worth?",
             "Far less than the Bitcoin they came from. Bitcoin Cash has consistently traded at a small fraction of Bitcoin's price, and Bitcoin SV and Bitcoin Gold at less again. Check the current market price for the amount you hold before deciding whether claiming is worth your time — for small old balances, it often is not."),
            ("I already entered my seed phrase on a fork-claim website. What do I do?",
             "Act immediately: move your Bitcoin to a brand-new wallet with a fresh seed phrase, right now, before anything else. Your old keys are compromised. Do not wait to see whether anything happens — the theft, if it comes, comes fast. Then check the new wallet's balance on a block explorer and change the passwords on any account that shared credentials."),
        ],
    },
    {
        "slug": "broken-hardware-wallet-recovery",
        "title": "Your Hardware Wallet Broke or Was Lost — What Now?",
        "description": "A Ledger, Trezor, or Coldcard is replaceable. Your seed phrase is the wallet. How to restore on a new device, the PIN-wipe limits, the passphrase trap, and what to do when there is no seed at all.",
        "dek": "A hardware wallet is a locked box, not the money itself. The 12 or 24 words you wrote down when you set it up are the wallet — the device can break, get lost, or wipe itself and your Bitcoin is still recoverable. This guide explains how to restore it, the mistakes that lose coins, and the one situation where nothing can be done.",
        "body": """
<h2>The one idea that matters</h2>
<p>A hardware wallet — Ledger, Trezor, Coldcard, or any other — does not hold your Bitcoin. Bitcoin lives on the blockchain. The device holds your <b>private keys</b>, and those keys are derived from the <b>seed phrase</b>: the 12, 18, or 24 ordinary words the device showed you when you first set it up. Lose the device and the coins are fine. Lose the seed phrase and the device is a paperweight. That single fact decides almost every situation in this guide.</p>
<p>This is a different problem from forgetting the device's PIN. The PIN only unlocks the device in your hand — our <a href="https://lostbitcoin.org/guides/found-hardware-wallet-pin">found-hardware-wallet guide</a> covers the forgotten-PIN case. This guide is for when the device itself is broken, lost, or wiped.</p>
<h2>If you have the seed phrase: restore, and stop worrying</h2>
<ul>
<li><b>Check the balance first, free.</b> If you know a receiving address from the old device, paste it into a block explorer such as mempool.space. That confirms the coins are still there before you spend money on a replacement.</li>
<li><b>Get a replacement device — from the manufacturer only.</b> Order direct from Ledger, Trezor, or Coldcard. Never buy second-hand, and never buy from a marketplace or a reseller: a tampered device is a classic attack. Check the tamper-evident packaging when it arrives.</li>
<li><b>Choose \"restore\" during setup and enter your words.</b> The new device rebuilds the same keys, and your balances reappear. It does not matter that the brand or model is different — a seed phrase follows the open BIP39 standard, so a Ledger seed restores on a Trezor and vice versa.</li>
<li><b>As a last resort, a reputable software wallet can restore the same words</b> — Electrum, Sparrow, or BlueWallet, downloaded from the official site. Understand the trade-off first: typing your seed into a computer exposes it to anything running on that computer. A new hardware device is the safer route; a software restore is for when you cannot wait.</li>
<li><b>Test before you trust it.</b> After restoring, check the balance on the device against the block explorer. If the numbers match, you are done. Then write the seed down again in a second safe place — the scare you just had is the argument for a backup.</li>
</ul>
<h2>The PIN-wipe limits — a wipe is not a loss</h2>
<p>Hardware wallets defend themselves against guessing by wiping after too many wrong PINs. The limits differ by maker:</p>
<ul>
<li><b>Ledger:</b> wipes itself after <b>3</b> wrong PIN attempts.</li>
<li><b>Trezor:</b> wipes itself after <b>16</b> wrong PIN attempts — <b>10</b> on the Safe 7.</li>
<li><b>Coldcard:</b> bricks itself after <b>13</b> wrong PIN attempts.</li>
</ul>
<p>A wipe sounds catastrophic and it is not: the device is blank, but your seed phrase restores everything onto it (or onto a replacement). The danger is the opposite — <b>do not keep guessing the PIN.</b> Three wrong guesses on a Ledger and the device is wiped; you will still recover from the seed, but you will have added a needless step. If you are unsure of the PIN, stop, find the seed phrase, and restore instead.</p>
<h2>The passphrase trap (the \"25th word\")</h2>
<p>Many hardware wallets offer an optional extra word — a <b>passphrase</b> — on top of the seed phrase. It creates a completely separate, hidden wallet. This is the single most common reason a restore \"shows zero\":</p>
<ul>
<li><b>A different passphrase opens a different wallet.</b> The same seed with no passphrase, with the right passphrase, and with a wrong passphrase each open a different, valid-looking, empty-or-not wallet. There is no error message — a wrong passphrase just shows the wrong wallet.</li>
<li><b>If your restored balance is zero, check the passphrase before panicking.</b> Try the exact passphrase you set — spelling, spacing, capitals — and try it empty. If the coins reappear under one of them, that was the problem.</li>
<li><b>If you never set a passphrase, restore with the passphrase field empty.</b> Entering anything there, even by accident, opens a different wallet.</li>
</ul>
<h2>If the device is broken but the seed is lost</h2>
<p>This is the hard case, and honesty matters more than comfort:</p>
<ul>
<li><b>If the device still powers on, even with a dead screen, the manufacturer may be able to help</b> — contact their support and describe the fault before you throw it away. Some failures are repairable, and a repaired device with a known PIN gives you your coins back.</li>
<li><b>If the device is dead and there is no seed phrase, the coins are gone.</b> There is no back door, no master key, and no service that can extract keys from a dead device. Anyone who says otherwise is a scammer. Our <a href="https://lostbitcoin.org/guides/bitcoin-wallet-recovery-without-seed-phrase">no-seed guide</a> covers the limits honestly, including the rare cases where something can still be done.</li>
<li><b>Before you give up, search properly.</b> Seed phrases turn up in desk drawers, safes, password managers, photos, and the boxes devices arrived in. Our <a href="https://lostbitcoin.org/guides/old-laptop-lost-bitcoin">old-laptop guide</a> has a room-by-room search order that has found more than one \"lost\" seed.</li>
</ul>
<h2>Buying a replacement without getting robbed</h2>
<ul>
<li><b>Only from the manufacturer.</b> No marketplaces, no auction sites, no \"new, sealed\" deals from strangers.</li>
<li><b>Check the packaging.</b> If the tamper-evident seal is broken or the box looks opened, do not use the device — return it.</li>
<li><b>Always generate a fresh seed — unless you are restoring.</b> A new device should show you new words. If a device arrives with a seed phrase already written down, or a card with words already filled in, it has been tampered with: do not use it, and do not send coins to it.</li>
<li><b>Never buy a device that someone else set up \"for your convenience.\"</b> If they set it up, they hold the keys.</li>
</ul>
<div class="warn"><p><b>No service can recover coins from a dead device with no seed — including us.</b> Anyone offering to do so for a fee, or asking you to send them the device, is running a scam. And no legitimate helper ever needs your seed phrase: if you restore onto a new device yourself, your words never leave your hands. Run any such offer through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a> first.</p></div>
<h2>The short version</h2>
<ul>
<li>The seed phrase is the wallet; the device is replaceable. With the seed, a broken or lost device is an inconvenience, not a loss.</li>
<li>A PIN wipe is not a loss either: Ledger wipes after 3 wrong PINs, Trezor after 16 (10 on the Safe 7), Coldcard bricks after 13. Restore from the seed.</li>
<li>If a restore shows zero, check the passphrase first — a wrong or missing passphrase opens a different, empty wallet.</li>
<li>Buy replacements only from the manufacturer, and never use a device that arrived with a seed already filled in.</li>
<li>Dead device plus no seed means the coins are gone. No service can change that.</li>
</ul>
<p>If you have a broken device, a seed phrase, or neither, and you want to know what is actually recoverable, our <a href="https://lostbitcoin.org/">free assessment</a> is the place to start. It works from evidence, and it will tell you plainly when the answer is \"nothing can be recovered.\"</p>
""",
        "faq": [
            ("My Ledger wiped itself after three wrong PINs. Are my coins gone?",
             "No. A wipe erases the keys from that device, but the seed phrase you wrote down when you set it up restores everything — on the same device or a replacement. Set the device up again, choose restore, enter the 24 words, and your balances reappear. The wipe is a security feature, not a loss."),
            ("Can I restore a Ledger seed phrase on a Trezor, or the other way round?",
             "Yes. Seed phrases follow the open BIP39 standard, so the same words restore the same keys on any compatible wallet, whatever the brand. The receiving addresses are derived from the words, not from the device — which is also why a restore into a software wallet works as a last resort, though typing your seed into a computer carries more risk than restoring onto new hardware."),
            ("I restored my seed and the balance is zero. What happened?",
             "The most likely cause is the passphrase — the optional extra word. A seed with no passphrase and the same seed with a passphrase open two different wallets, and a wrong passphrase opens a third, empty one, with no error message. Try the restore with the passphrase field empty, then with the exact passphrase you set, checking spelling, spacing, and capitals. If the coins appear under one of them, that was the problem."),
            ("Where should I buy a replacement hardware wallet?",
             "Only direct from the manufacturer. Never buy second-hand or from a marketplace: tampered devices are a well-known attack. Check the tamper-evident packaging when it arrives, and always generate a fresh seed — if a device arrives with a seed phrase already written down, it has been tampered with and must not be used."),
        ],
    },
    {
        "slug": "watch-only-bitcoin-monitor",
        "title": "Watch Your Bitcoin Addresses and Get an Email If Coins Move",
        "description": "Lost Bitcoin's watch-only monitor watches public Bitcoin addresses for you and emails you when coins move. No seed phrases, no keys, no passwords — $50 CAD a year, with a monthly snapshot of every address you watch.",
        "dek": "You don't have to check a block explorer every week to know whether coins moved. The watch-only monitor keeps an eye on the public addresses you give it, sends you a monthly snapshot, and emails you the moment anything changes. It never asks for anything secret — because watching a public address needs nothing secret.",
        "body": """
<h2>What \"watch-only\" means</h2>
<p>Every Bitcoin address is public. Anyone can look up its balance and its history on a block explorer, free, with no account — that is how the blockchain works. \"Watch-only\" means exactly that: you give us the <b>public addresses</b> you want watched, and we check them for you. There is nothing secret to give us, and we never ask for anything secret: <b>no seed phrases, no private keys, no wallet passwords.</b> A service that asks for any of those in the name of \"monitoring\" is a scam.</p>
<p>The monitor is for the addresses you already know about — an old address of your own, an address belonging to a late relative, an address named in estate papers. If you do not have an address yet, it cannot help you find one: our <a href="https://lostbitcoin.org/guides/did-i-ever-have-bitcoin">did-I-ever-have-Bitcoin guide</a> covers that search honestly, including the case where no personal address exists.</p>
<h2>What you get</h2>
<ul>
<li><b>A monthly snapshot of every address you watch.</b> Balance, value in Canadian dollars that day, and whether anything has changed since the last snapshot — written in plain English, not blockchain jargon. Even when nothing moves, you have a dated record.</li>
<li><b>An email the moment coins move.</b> If Bitcoin arrives at, or leaves, a watched address, you get an email saying what changed, the new balance, and what it is worth now. No daily noise: silence means nothing moved.</li>
<li><b>One price: $50 CAD a year.</b> That covers every address on your watch list, the monthly snapshots, and the alerts. The running cost of watching public addresses is tiny — the fee pays for the service, not for data.</li>
</ul>
<h2>What it does — and what it does not do</h2>
<ul>
<li><b>It does not prove the coins are yours.</b> A balance on a public address proves the coins exist, never who owns them. Ownership is a matter of who holds the keys, and watching cannot see that.</li>
<li><b>It cannot move, spend, or recover anything.</b> Watching is read-only. It cannot help you access coins you have lost the keys to — and it never claims to.</li>
<li><b>It cannot watch what you do not give it.</b> An address nobody knows about is invisible to the monitor, the same as it is to everyone else.</li>
<li><b>Figures are omitted, never estimated.</b> If a balance or a price cannot be fetched on a given day, that month's snapshot says so plainly instead of guessing.</li>
</ul>
<h2>Who it is for</h2>
<ul>
<li><b>Executors.</b> You found an address in the estate papers and need to know if anything moves while the estate is being settled — and you need a dated record of the balance. Pair it with our <a href="https://lostbitcoin.org/guides/executor-bitcoin-first-steps">executor's first steps guide</a> and, where a value on the date of death is needed for tax, a Wallet Report with a valuation date. The estate valuation pack turns the same watching into a formal date-of-death valuation for the estate's records. For the first-days order of operations on one printable page, see our <a href="https://lostbitcoin.org/checklist">free executor's checklist</a>.</li>
<li><b>Families settling an estate.</b> A late relative's known addresses, watched quietly while the paperwork runs its course. Our <a href="https://lostbitcoin.org/guides/leave-bitcoin-instructions-for-family">leaving-instructions guide</a> covers the other half of the job: making sure the next person can find the addresses at all.</li>
<li><b>Anyone with an old address they care about.</b> An address from years ago that you check \"just in case\" — the monitor does the checking for you.</li>
<li><b>Anyone keeping records for the estate kit.</b> The kit — our Canadian digital-estate and crypto-inheritance guide — tells you what to write down and where to keep it. The monitor watches what you wrote down.</li>
</ul>
<h2>How to start</h2>
<ul>
<li><b>Make a list of the addresses.</b> Public addresses only, starting with 1, 3, or bc1q. If you are not sure an address is yours to watch, remember: watching is public information, but the addresses you watch are your business — keep the list private.</li>
<li><b><a href="https://lostbitcoin.org/watch">Give us the addresses and an email on the watch page</a>.</b> The email is only for the snapshots and the alerts — nothing else.</li>
<li><b>That is all.</b> The first snapshot arrives with the next monthly run, and the alerts start the moment anything moves.</li>
</ul>
<p>One honest note: the watching, the monthly snapshots, and the email alerts are all live. Your watches run, your snapshots build, and the alert emails go out the moment anything moves.</p>
<div class="warn"><p><b>Watching never needs your keys.</b> If any service offering \"monitoring\" or \"protection\" asks for a seed phrase, a private key, or a wallet password, it is a scam — full stop. A balance check needs only the public address, and so does our monitor. Run any such message through our free <a href="https://lostbitcoin.org/scam-check">scam checker</a> first.</p></div>
<h2>The short version</h2>
<ul>
<li>Give us public Bitcoin addresses; we watch them and email you when coins move, plus a monthly snapshot of each one. $50 CAD a year.</li>
<li>Watch-only means nothing secret is ever asked for or stored — no seed phrases, no private keys, no passwords.</li>
<li>It proves the coins exist, never who owns them, and it cannot move or recover anything.</li>
<li>It is built for executors, families settling estates, and anyone with an old address worth keeping an eye on.</li>
</ul>
<p>If you have addresses you want watched, start on the <a href="https://lostbitcoin.org/watch">watch page</a> — $50 CAD covers a full year. And if you want to know whether monitoring would help your situation, or you are trying to find Bitcoin you have lost access to, our <a href="https://lostbitcoin.org/">free assessment</a> is the place to start — it works from evidence, and it will tell you plainly when the answer is \"nothing can be recovered.\"</p>
""",
        "faq": [
            ("What do you need from me to watch an address?",
             "Only the public address itself — the string starting with 1, 3, or bc1q — and an email address to send the snapshots and alerts to. Watching a public address uses only public blockchain data, so there is nothing secret to provide. We never ask for seed phrases, private keys, or wallet passwords, and any service that does is a scam."),
            ("Does the monitor prove the Bitcoin is mine?",
             "No. A balance on a public address proves the coins exist; it never proves who owns them. Ownership is a matter of who holds the private keys, and watching cannot see that. The monitor is a record-keeping and alerting tool — useful evidence for an executor or a family, not proof of ownership."),
            ("Can the monitor help me recover Bitcoin I lost access to?",
             "No. Watching is read-only: it cannot move, spend, or recover coins, and it cannot find addresses you do not already have. If you have lost access, the free assessment is the right starting point — it works from evidence and will tell you plainly when nothing can be recovered."),
            ("How does the $50 a year work?",
             "One payment of $50 CAD covers a full year: every address on your watch list, a monthly snapshot of each one, and an email alert whenever coins move in or out. There is no monthly billing and no per-address charge. The email alerts are live — your watches, snapshots, and alerts all run from day one."),
        ],
    },
    {
        "slug": "lost-bitcoin-wallet",
        "title": "Lost Bitcoin Wallet: How to Work Out What Happened — and What to Do Next",
        "description": "Lost your Bitcoin wallet? First work out which situation you're in — a wallet you can't open, a device that's gone, or coins that moved. The calm, plain-English paths to each answer, with links to the detailed guides.",
        "dek": "You typed \"lost bitcoin wallet\" into a search box, and here you are — probably worried, possibly in a hurry, and almost certainly unsure which of several very different problems you actually have. Slow down for one minute. \"Lost wallet\" covers at least four different situations, and each one has a different answer. This page sorts them out and points you at the right next step for yours — nothing here asks for a seed phrase, a private key, or a password, and nothing here is for sale until there is a real lead to investigate.",
        "body": """
<h2>First, the one idea that sorts everything out</h2>
<p>Bitcoin does not live inside a wallet. It lives on the public blockchain — a public record anyone can look at — and a wallet is simply the thing that holds the keys to move it. So when people say they "lost a Bitcoin wallet," they usually mean one of four very different things, and the answer depends entirely on which one you are in:</p>
<ul>
<li><b>You have the wallet but can't open it.</b> A wallet file on an old computer and a forgotten password, or a wallet app and a lost seed phrase.</li>
<li><b>The wallet itself is gone.</b> The laptop was wiped, sold, or recycled; the phone was lost; the file was deleted; the hardware wallet is broken.</li>
<li><b>The "wallet" was an exchange account.</b> The Bitcoin was never in a wallet you controlled — it sat on an exchange like Coinbase, Kraken, Shakepay, or QuadrigaCX.</li>
<li><b>You found an address with a balance, but no wallet.</b> An address in an old email, a screenshot, or a notebook — and no idea which wallet it belonged to.</li>
</ul>
<p>Work out which of those you are before doing anything else. The wrong first step in one situation is the right first step in another — and the most expensive mistakes happen when people act before they know which problem they have.</p>
<h2>If you have the wallet but can't open it</h2>
<p>This is the most common case, and the starting rule is the same in all its versions: <b>preserve the wallet before you experiment on it.</b> Copy any wallet file twice, to two separate places, and work on copies from then on. Write password guesses down on paper instead of typing them into the only copy. And never send the file — or your guesses — to anyone who offers to open it.</p>
<ul>
<li><b>Found a wallet.dat file but forgot the password:</b> our <a href="/guides/wallet-dat-forgot-password">wallet.dat guide</a> covers what to do — and what never to do — with the only copy.</li>
<li><b>Restored the wallet from its seed phrase and it shows zero:</b> that usually means the wallet is looking at the wrong addresses, not that the coins are gone. The four causes, in order, are in our <a href="/guides/restored-bitcoin-wallet-shows-zero">restored-wallet-shows-zero guide</a>.</li>
<li><b>No seed phrase at all:</b> that is not automatically the end — wallet files, hardware devices, and exchange accounts are separate routes. Our <a href="/guides/bitcoin-wallet-recovery-without-seed-phrase">recovery-without-a-seed-phrase guide</a> sorts the six situations honestly.</li>
<li><b>Most of the seed phrase survived, but a word or two is missing:</b> the maths decides this one, and it is sometimes good news. See our <a href="/guides/partial-seed-phrase-missing-words">missing-words guide</a>.</li>
<li><b>An old wallet program — MultiBit, Electrum, Bitcoin-Qt, Armory:</b> the files tell you which wallet you have and where its backups hide. Our <a href="/guides/multibit-electrum-old-wallet-software">old wallet software guide</a> walks through each one.</li>
</ul>
<h2>If the wallet or the device is gone</h2>
<p>When the wallet itself is missing, the question changes from "how do I open it?" to "what survived somewhere else?" — because the trail usually runs through records, not the device.</p>
<ul>
<li><b>An old laptop that might hold a wallet:</b> don't wipe it, reset it, or recycle it — read our <a href="/guides/old-laptop-lost-bitcoin">old laptop guide</a> first.</li>
<li><b>A wallet file that was deleted:</b> deletion is not always the end, but the next steps are time-sensitive. Our <a href="/guides/deleted-bitcoin-wallet-file-hard-drive">deleted wallet file guide</a> covers what can still be done.</li>
<li><b>A hardware wallet you found, with no PIN:</b> do not guess the PIN — a few wrong tries wipes the device. Our <a href="/guides/found-hardware-wallet-pin">found hardware wallet guide</a> explains why, and where the real backup is.</li>
<li><b>A hardware wallet that is broken:</b> a dead device is not necessarily a dead wallet. Our <a href="/guides/broken-hardware-wallet-recovery">broken hardware wallet guide</a> covers what to check before giving up.</li>
<li><b>A paper wallet — a printed private key or QR code:</b> that paper is the wallet, so handle it like cash and never photograph it. Our <a href="/guides/found-paper-wallet-private-key">paper wallet guide</a> covers what to do with it.</li>
</ul>
<h2>If it was on an exchange</h2>
<p>If the Bitcoin was bought on an exchange, there may never have been a wallet of yours at all — the exchange held the coins, and you held a login. That is often good news: logins can be recovered.</p>
<ul>
<li><b>You remember the exchange:</b> try logging in before anything else — the coins may simply be sitting there. Our <a href="/guides/remember-exchange-try-logging-in">exchange login guide</a> covers safe sign-in, password resets, and 2FA lockouts.</li>
<li><b>You bought on Shakepay:</b> the deposit address in the app is Shakepay's, not yours — the address that matters is in a past send. Our <a href="/guides/shakepay-find-your-bitcoin-address">Shakepay guide</a> shows where to find it.</li>
<li><b>You bought in Canada in 2016–2017:</b> a short list of exchanges, ATMs, and marketplaces handled almost everyone. Our <a href="/guides/bought-bitcoin-canada-2016-2017">Canada 2016–2017 guide</a> narrows it down.</li>
<li><b>The exchange is gone:</b> QuadrigaCX, Mt. Gox, Einstein, and others each have their own story — and their own honest limits. Our <a href="/guides/quadrigacx-lost-bitcoin">QuadrigaCX guide</a>, <a href="/guides/mt-gox-era-bitcoin">Mt. Gox guide</a>, and <a href="/guides/defunct-bitcoin-exchanges-claims-status">defunct exchanges guide</a> cover them.</li>
</ul>
<h2>If you found an address with a balance</h2>
<p>An address with a balance is a lead, not a conclusion. A balance on the public blockchain proves the coins exist at that address — it never proves they are yours, and it never proves you can access them. Before you conclude anything, read our <a href="/guides/bitcoin-address-balance-access">address-shows-a-balance guide</a>: it explains the difference between seeing Bitcoin and being able to spend it, and the trap of "recovery" services that show you a public balance and charge a fee to "release" it. If the address turns out to matter to you, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents its full public history in plain English — and our <a href="/guides/watch-only-bitcoin-monitor">watch-only monitor</a> ($50 CAD a year) will email you if the coins ever move.</p>
<h2>What never to do, in any of these situations</h2>
<ul>
<li><b>Never share a seed phrase, private key, or wallet password with anyone</b> — not a "recovery service," not a support agent, not us. We will never ask for them, and anyone who does is trying to steal the wallet.</li>
<li><b>Never type a seed phrase into a website</b> — no "validator," no "sync tool," no chat window. Anything typed into a website must be assumed stolen.</li>
<li><b>Never pay an upfront "release," "unlock," or "tax" fee</b> to free Bitcoin someone claims to have found. There is nothing to release; the fee is the scam.</li>
<li><b>Never let anyone remote into your computer</b> to "fix" a wallet. No legitimate helper needs to drive your machine.</li>
<li><b>Never experiment on the only copy</b> of a wallet file or device. Copies first, always.</li>
<li><b>Never act on a DM.</b> No legitimate service contacts you first about your Bitcoin — if they did, they found you because you posted about losing it, and that is exactly who scammers look for.</li>
</ul>
<p>If a message you received trips any of those, paste it into our free <a href="/scam-check">scam checker</a> before replying — it runs in your browser and nothing you paste is sent or stored.</p>
<h2>What a check can honestly tell you</h2>
<p>Start with our free assessment: it organizes what you remember — an old exchange, a device, a wallet file, an address, a date — and checks any address against the public blockchain, then tells you in plain English what is CONFIRMED, what is a STRONG POSSIBILITY, what is a POSSIBLE LEAD, and what is honestly UNKNOWN. A full Investigation Report ($9.99) is only offered when a credible lead is found. A Wallet Report ($4.99) documents what a single address shows. The $6.99 AI-guided walkthrough talks you through the next steps — again, only when there is a real lead. Recovery is never guaranteed, and if the honest answer is "we can't find anything," that answer comes from the free assessment, not from a purchase. Our <a href="/guides/when-we-refuse-your-money">when we will refuse your money</a> page lists every situation where we will not take your money at all.</p>
""",
        "faq": [
            ("I lost my Bitcoin wallet. Is the Bitcoin gone forever?",
             "Not necessarily — and not knowing is not the same as gone. Whether anything is reachable depends on what survived: a wallet file, a backup, a device, an exchange account, or an address in your records. Coins live on the public blockchain, not in the wallet, so the question is always what else exists. An honest check classifies each finding as CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — and if the keys really are gone, it says so instead of selling hope."),
            ("I don't remember which wallet I used. Where do I start?",
             "With records, not guesses. Search old email for exchange names and purchase confirmations, check bank statements for transfers to exchanges, and look at any old device before wiping it. One confirmation email or one address found in your records can identify the wallet type and era — and that is usually enough to know which guide on this page is yours."),
            ("Someone is offering to recover my wallet for a fee. Should I pay?",
             "No — not before you have checked them against the red flags. No legitimate service contacts you first, guarantees recovery, asks for a seed phrase or wallet file, or charges an upfront 'release' fee. Run their message through our free scam checker and read the 9 Red Flags guide before paying anyone in this space — including us."),
        ],
    },
    {
        "slug": "lost-bitcoin-free",
        "title": "Free Ways to Check for Lost Bitcoin — What's Actually Free, and What Isn't",
        "description": "Looking for a free way to check for lost Bitcoin? Every genuinely free option: the free assessment, the free scam checker, the free executor checklist, and checking an address yourself — plus what the paid reports add, in the open.",
        "dek": "You searched for a free way to check for lost Bitcoin, and the honest answer is that the most useful checks really are free — and the ones that aren't are clearly priced before you pay anything. This page lists every genuinely free option we offer, what each one can and can't tell you, and exactly where the paid reports begin, so you can check as much as possible without spending a cent.",
        "body": """
<h2>Free check 1: the free assessment</h2>
<p>The most useful free check is the one on this site. Our <a href="https://lostbitcoin.org/">free assessment</a> takes what you remember — an old exchange, a device, a wallet file, an address, a date — organizes it into one investigation record, and checks any address against the public blockchain: has it ever been used, what moved through it, and does it hold a balance today? Everything found is classified honestly, in plain language: CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. There is no card, no signup wall, and no charge at any point — a paid report is only offered afterwards, and only when the assessment finds a credible lead. If there is no lead, you pay nothing and still leave knowing where you stand. Read why it is free, in full, in our <a href="/guides/why-bitcoin-assessment-is-free">why the assessment is free guide</a>.</p>
<h2>Free check 2: look an address up yourself</h2>
<p>A Bitcoin address is public information, and checking one is free — no account, no permission, no fee. Paste the address (a string starting with 1, 3, or bc1q) into any public block explorer and you will see its complete history: when it was first and last used, how much it received and sent in total, and what it holds now. That is the same public record every service in this space starts from — including us. Two honest limits: a balance proves the coins exist, never who owns them; and an address can only be checked if you have one. If you do not have an address yet, the search for one starts in your own records — see free check 5 below. And never "check" by typing a seed phrase or password into any website: that is not a check, it is how wallets get emptied.</p>
<h2>Free check 3: the scam checker</h2>
<p>If someone is already offering to recover your Bitcoin — by DM, email, or a website — paste their message into our free <a href="/scam-check">scam checker</a> before you reply. It scans for the classic recovery-scam patterns (seed-phrase asks, release fees, guaranteed recovery, fake official authority) and tells you what was flagged and why. It runs entirely in your browser, and what you paste is never sent or stored anywhere. One critical flag — a seed-phrase ask, a private-key ask, a "release fee" — is enough on its own: stop, do not pay, do not reply. The full breakdown is in our <a href="/guides/bitcoin-recovery-service-scams">9 Red Flags guide</a>.</p>
<h2>Free check 4: the executor's checklist</h2>
<p>If you are settling an estate that may include Bitcoin, our <a href="https://lostbitcoin.org/checklist">free executor's checklist</a> is a one-page printable: first 72 hours, first week, first month, and the scams to expect. No email needed, no payment, no account. It is deliberately short — the detailed steps are in our <a href="/guides/executor-bitcoin-first-steps">executor's first steps guide</a> — and it points onward to the monitor and the valuation help an estate's accountant usually needs.</p>
<h2>Free check 5: search your own records</h2>
<p>The search itself costs nothing but time, and it is where most leads actually come from. Search every old mailbox for exchange names (Coinbase, Kraken, QuadrigaCX, Coinsquare, Newton, Shakepay) and for "purchase confirmation" and "withdrawal." Check bank and card statements for transfers to an exchange — a transfer names the company and the date, even years later. Look at old devices before wiping them. Our <a href="/guides/did-i-ever-have-bitcoin">did-I-ever-have-Bitcoin guide</a> and <a href="/guides/bought-bitcoin-years-ago-where-to-start">where to start guide</a> walk through this search step by step, and our <a href="/guides/bitcoin-purchase-confirmation-email">purchase-confirmation-email guide</a> explains what a single old email can prove.</p>
<h2>What the paid reports add — and what they don't</h2>
<p>Free checks can tell you whether a lead exists and what an address holds. The paid reports exist for the next step: documentation and guidance, in writing, when there is something real to document.</p>
<ul>
<li><b>Investigation Report — $9.99.</b> A written investigation of a credible lead: records, devices, and blockchain evidence, classified CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN, with the next steps that follow. Only offered when the free assessment finds a credible lead — if there is none, no offer appears at all, and checkout refuses one if it is attempted.</li>
<li><b>Wallet Report — $4.99 for the first address, $1.99 for each additional address.</b> One address's complete public history, written up in plain English — including, if you choose a date, its balance and Canadian-dollar value on that date, which estates use for date-of-death records.</li>
<li><b>AI Guided Next Steps — $6.99.</b> A guided walkthrough of the next steps for a real lead. Like the Investigation Report, it is gated to cases with a lead.</li>
<li><b>Watch-only monitor — $50 CAD a year.</b> Watches the public addresses you give it, sends a monthly snapshot of each one, and emails you the moment coins move. No seed phrases, no keys, no passwords — watching a public address needs nothing secret.</li>
</ul>
<p>What none of them can do is open a wallet, reset a password, or move coins — and none of them guarantees recovery. The full list of situations where we will not take your money at all is published on our <a href="/guides/when-we-refuse-your-money">when we will refuse your money</a> page, and it is enforced by the site, not just promised in words.</p>
<div class="warn"><p><b>Beware "free recovery" that isn't.</b> The most common trap aimed at people searching for a free check is the service that finds your Bitcoin for free — then charges a "release," "unlock," or "tax" fee to hand it over, or asks for your seed phrase to "verify" it. There is nothing to release, and no legitimate service needs your keys to tell you what an address holds. Free means free: no fee at the end, no keys asked for, no DM that found you first.</p></div>
<h2>The honest limit of "free"</h2>
<p>Free checks can tell you whether a lead exists, what an address holds, and whether a message is a scam. They cannot open a wallet, reset a password, or move coins — and if the keys are truly gone, no free tool, and no paid one, changes that. What you get for free is the truth about where you stand, which is the thing most worth having before you spend anything at all.</p>
""",
        "faq": [
            ("Is the free assessment really free, or is there a catch?",
             "It is free. No card is asked for before it, and if it finds no credible lead, no paid report is offered at all — checkout refuses one if it is attempted. The reason is published in full on our why-the-assessment-is-free page: charging someone to hear 'there is nothing here' would be wrong, and it is exactly what the scam services do in reverse."),
            ("Can I check a Bitcoin address for free without signing up anywhere?",
             "Yes. A Bitcoin address is public — paste it into any public block explorer and you will see its full history and balance, with no account and no fee. An address is safe to share and safe to check. What is never safe to share is a seed phrase, a private key, or a wallet password — and no website needs those to check an address."),
            ("A 'free recovery service' found my Bitcoin and wants a fee to release it. Is that real?",
             "No. Locating a public balance is free and instant — anyone can do it — and it proves nothing about access. The fee is the product being sold. Real recovered money never needs a toll booth, and no legitimate service asks for a seed phrase or charges a 'release,' 'unlock,' or 'tax' fee. Paste their message into our free scam checker before replying."),
        ],
    },
    {
        "slug": "backup-drive-bitcoin-wallet",
        "title": "Found a Backup Drive in a Drawer? It Might Hold a Bitcoin Wallet",
        "description": "An old external drive or USB stick from your Bitcoin days can hold a wallet backup, an exported file, or a whole old wallet folder. What to look for, what never to do, and why a backup drive is one of the strongest leads there is.",
        "dek": "Sorting a drawer, you find an old backup drive or USB stick from the years you bought Bitcoin. It looks like junk. It might be the only surviving copy of your wallet",
        "body": """
<h2>Why an old drive matters so much</h2>
<p>Years ago, many buyers did what the wallet software told them: they made a backup, onto whatever was handy — an external drive, a USB stick, a folder copied off a dying laptop. The computer got replaced and the password faded, but the drive went into a drawer and survived. It can hold a wallet backup, an exported file, or a full old wallet folder. If the right file is there, it is not a hint about your Bitcoin. It may be the wallet itself.</p>
<h2>First: do not format it, clean it up, or experiment on it</h2>
<p>The biggest risk to an old drive is not age — it is a well-meaning tidy-up. Do not format it, delete apparent duplicates, or plug it into random "wallet recovery" software: tools that ask you to upload a wallet file or type in secrets are how people lose Bitcoin they had already found. If it clicks, errors, or will not mount, stop powering it on; a failing drive can worsen each time. Preserve exactly what is on it until you know what you have.</p>
<h2>What to look for</h2>
<p>When you look — copy the contents first and browse the copy — these names matter:</p>
<ul>
<li><b>wallet.dat</b> — the classic Bitcoin Core wallet file. Finding one is a STRONG POSSIBILITY at minimum; it is the file the whole search usually revolves around.</li>
<li><b>Folders named Bitcoin, Electrum, MultiBit, Armory, or Exodus</b> — a copied wallet folder can hold the wallet file, backups, and settings together.</li>
<li><b>Files ending in .wallet, .key, .aes, or .json</b> — exported wallet files and keystore files from various wallet apps.</li>
<li><b>Anything labelled backup, keys, seed, or a date from your buying years</b> — people named these files for their future selves, and the labels are often honest.</li>
<li><b>Text files, screenshots, or photos of words</b> — handle these with extreme care, never photograph or upload them, and never type them into a website.</li>
</ul>
<p>Note file names, sizes, and dates before opening anything — that list alone is real evidence.</p>
<h2>What a drive backup can and cannot prove</h2>
<p>A wallet file proves a wallet existed on that device — that can be CONFIRMED. Whether it holds your coins, whether it is encrypted, and whether its password can be remembered are separate questions, classified STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN until the evidence says more. A forgotten password is not always a dead end, but nobody can promise that outcome. The drive turns "I think I had Bitcoin somewhere" into a specific, examinable lead.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href="https://lostbitcoin.org/">free assessment</a>: describe the drive and what you found (file names only — never the files, seed phrases, private keys, or wallet passwords). If that shows a credible lead, the Investigation Report is $9.99 and lays out what the evidence supports and the safest next steps; AI Guided Next Steps is $6.99, and a Wallet Report on a specific address is $4.99 for the first address and $1.99 for each additional address. If there is no credible lead, no paid report is offered at all. We never ask for seed phrases, private keys, or wallet passwords, and recovery is never guaranteed — what we sell is investigation, evidence, and guidance.</p>
<div class="warn"><p><b>Never upload a wallet file to a website.</b> No legitimate service needs your wallet.dat, your seed phrase, or your password to tell you whether you have a lead. File names and dates are enough to start. Anyone asking for the file itself is asking for the money.</p></div>
""",
        "faq": [
            ("I found an old USB stick but I am afraid to plug it in. What should I do?",
             "That caution is well placed. Do not format it or run cleanup or recovery software on it. If you look, copy the contents first and browse the copy, and write down file names, sizes, and dates. If the drive clicks, errors, or will not mount, stop powering it on and get advice before trying again — a failing drive can get worse with each attempt."),
            ("What file names suggest a Bitcoin wallet is on the drive?",
             "The big one is wallet.dat, the Bitcoin Core wallet file. Also look for folders named Bitcoin, Electrum, MultiBit, Armory, or Exodus, files ending in .wallet, .key, .aes, or .json, and anything labelled backup, keys, or seed. Note the names only — never upload the files or type any words you find into a website."),
            ("Does finding a wallet file mean my Bitcoin is recovered?",
             "No, and anyone who promises that is not being honest. A wallet file proves a wallet existed and is one of the strongest leads there is, but whether it holds your coins and whether its password can be remembered are separate questions. That is what an investigation classifies — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — before you spend anything beyond the free assessment."),
        ],
    },
    {
        "slug": "bank-statement-exchange-charge-bitcoin",
        "title": "That Old Bank Statement Charge Might Be Your Bitcoin Trail",
        "description": "An old Interac e-transfer or card charge to a Bitcoin exchange proves a purchase happened, names the exchange, and dates it. How to read that charge — and what it decides next.",
        "dek": "You cannot remember which exchange you used, or even whether you really bought Bitcoin. Your bank may remember for you: one old statement line can name the exchange, the date, and the amount.",
        "body": """
<h2>Why one statement line matters so much</h2>
<p>Buying Bitcoin almost always started with ordinary money leaving an ordinary account. In Canada that was often an Interac e-transfer to an exchange; elsewhere it might be a card charge, a wire, or a bank transfer. Years later, that line is evidence: money went to a named exchange on a specific date, turning \u201cI think I bought some Bitcoin once\u201d into a confirmed starting point with a company name attached.</p>
<p>That name decides the next step. If the exchange still operates, the route is usually account recovery through its own sign-in process, using the email you had then. If it shut down, the route is records: statements, purchase emails, tax filings, and any withdrawal address. Guessing wastes weeks; a statement charge ends the guessing.</p>
<h2>Where to look</h2>
<ul>
<li><b>Online banking first.</b> Most banks keep several years of statements and transaction history online. Search for exchange names you half-remember, and for words like \u201cInterac e-transfer\u201d around the years you think you bought.</li>
<li><b>Credit card statements too.</b> Some early purchases went on a card, and the charge may show a parent company or payment processor name rather than the exchange brand you remember.</li>
<li><b>Ask the bank for older records.</b> Banks can usually retrieve archived statements for a fee — a normal request for your own records.</li>
<li><b>Check the other side of the paper trail.</b> Tax returns, an accountant's file, and old email confirmations often date the same purchase and can confirm which exchange the charge belonged to.</li>
</ul>
<p>Write down the date, amount, and name exactly as they appear — the exact name identifies the company, including ones that later rebranded or closed.</p>
<h2>What the charge proves — and what it does not</h2>
<p>A statement charge can be <b>CONFIRMED</b> evidence that money went to that exchange on that date. It does not by itself prove how much Bitcoin you bought, whether you later sold it, or whether it is still in an account. Those are separate questions, and an honest investigation classifies each one: <b>CONFIRMED</b>, <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. A charge plus a matching purchase-confirmation email is a strong trail. A charge alone is still a real lead — it names where to look next.</p>
<p>If the trail turns up a Bitcoin address — in a withdrawal email, for example — that address can be checked against the public blockchain. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents what it received, what it sent, and what it holds now, in plain English. A balance alone never proves ownership or access.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href=\"https://lostbitcoin.org/\">free assessment</a> and bring what the statement shows: the exchange name, dates, and amounts — never seed phrases, private keys, or wallet passwords, which we never ask for. If that shows a credible lead, the Investigation Report is $9.99 and lays out what the evidence supports and the safest next steps; AI Guided Next Steps is $6.99. If there is no credible lead, no paid report is offered at all. Lost Bitcoin sells investigation, evidence, and guidance — recovery is never guaranteed.</p>
<div class=\"warn\"><p><b>One warning:</b> a statement charge is your evidence, for your eyes. Never send full bank statements to anyone who messages you offering to \u201ctrace\u201d your Bitcoin, and never pay a fee to \u201crelease\u201d funds someone claims to have found. Legitimate help starts with the free assessment and never needs your banking login.</p></div>
""",
        "faq": [
            ("The charge name does not match any exchange I remember. Is it still useful?",
             "Yes. Exchanges often billed through a parent company or payment processor, so the statement name can look unfamiliar while still identifying the company. Note it exactly as it appears, with the date and amount — matching that name to the right exchange is part of the investigation."),
            ("My bank only shows a few years online. Can I get older statements?",
             "Usually, yes. Banks keep archived records beyond what online banking displays and can retrieve older statements, sometimes for a fee. Credit card statements, tax returns, and old purchase-confirmation emails can fill the same gap."),
            ("Does a statement charge prove my Bitcoin is still there?",
             "No. It confirms money went to a named exchange on a date — a genuine, dated lead. Whether Bitcoin was bought, sold, withdrawn, or is still in an account are separate questions, classified CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN as the evidence comes in. Recovery is never guaranteed."),
        ],
    },
    {
        "slug": "bitcoin-marketplace-shut-down",
        "title": "Bought Bitcoin on a Marketplace That's Gone? Your Options",
        "description": "Peer-to-peer marketplaces like LocalBitcoins have closed, but the trail survives: trade emails, payment records, and any withdrawal to your own wallet address. What to look for and what each record proves.",
        "dek": "The marketplace where you bought Bitcoin years ago no longer exists. That closes a website, not your history — the records of those trades usually survive somewhere else.",
        "body": """
<h2>The marketplace closed. The records didn't.</h2>
<p>Plenty of early Bitcoin changed hands on peer-to-peer marketplaces — LocalBitcoins, which closed in 2023, was the best known — where buyers and sellers found each other and traded directly. If that is how you bought, there may be no company left to email and no account to sign back into. Usually it is not a dead end: a peer-to-peer trade left records in your inbox, your bank, and the blockchain itself.</p>
<h2>What survives a marketplace shutdown</h2>
<ul>
<li><b>Trade and notification emails.</b> Marketplaces emailed confirmations for trades, deposits, and withdrawals. Search every old inbox you still control for the marketplace name, and for words like \u201ctrade complete,\u201d \u201cwithdrawal,\u201d and \u201cdeposit.\u201d A single confirmation can date the purchase and name the amount.</li>
<li><b>Payment records.</b> On a peer-to-peer marketplace you paid the seller directly — by bank transfer, Interac e-transfer, cash deposit, or another method. Your bank statements from those years can show who you paid, when, and how much, </li>
<li><b>Chat logs and screenshots.</b> Trade conversations, saved usernames, and screenshots of your balance or trade history are all evidence. Check old phones and photo backups.</li>
<li><b>Tax records.</b> If you reported a purchase or a sale, your tax file or your accountant's copy may hold dates and amounts.</li>
</ul>
<h2>The record that matters most: a withdrawal to your own wallet</h2>
<p>Many marketplace buyers moved their Bitcoin off the platform into a wallet they controlled. If you did, the withdrawal confirmation — or any note where you wrote down the destination — names a Bitcoin address. That address is a live lead: it can be checked against the public blockchain to see what it received, what it sent, and what it holds today. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents that history in plain English. An address does not prove access, but it turns \u201cI bought some Bitcoin somewhere\u201d into a specific, examinable trail.</p>
<p>If you never withdrew and left a balance on the marketplace, the honest answer is harder: when a platform closes, balances left on it are usually gone with it, and no investigation can reopen the company. Even then, records are worth gathering first — some people who believe they left coins on a platform actually withdrew them and forgot.</p>
<h2>What the evidence can and cannot prove</h2>
<p>An honest investigation classifies each finding: <b>CONFIRMED</b> (a record or the blockchain shows it directly), <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. A trade email can confirm a purchase happened. A withdrawal address can confirm where coins went. Whether the wallet that received them can still be opened is a separate question, and nobody can promise that outcome.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href=\"https://lostbitcoin.org/\">free assessment</a> and bring what survives: the marketplace name, approximate years, and any emails, payment records, or addresses you find. If that shows a credible lead, the Investigation Report is $9.99 — offered only when a credible lead exists — and AI Guided Next Steps is $6.99. If there is no credible lead, no paid report is offered at all. We never ask for seed phrases, private keys, or wallet passwords. Lost Bitcoin sells investigation, evidence, and guidance — recovery is never guaranteed.</p>
<div class=\"warn\"><p><b>Beware anyone claiming to reopen a closed marketplace.</b> Scammers impersonate defunct platforms and offer to \u201crelease\u201d old balances for a fee, or ask for a seed phrase to \u201cverify\u201d your account. A closed marketplace has no staff emailing former users. Never pay a release fee, and never share a seed phrase, private key, or wallet password with anyone.</p></div>
""",
        "faq": [
            ("LocalBitcoins closed. Is my Bitcoin gone?",
             "It depends where the Bitcoin was when it closed. If you withdrew it to a wallet you controlled, the marketplace closing does not affect it — the withdrawal address is a live lead that can be checked on the public blockchain. If a balance was left on the platform, it is usually gone with the company. Records come first: many people who think they left coins behind actually withdrew them."),
            ("What records should I look for first?",
             "Search old inboxes for the marketplace name and for trade, deposit, and withdrawal confirmations. Check bank statements from your buying years for payments to sellers. Look for chat logs, screenshots, and tax records. The single most valuable find is a withdrawal confirmation naming the wallet address your Bitcoin went to."),
            ("Can you get my balance back from a closed marketplace?",
             "No one can promise that, and anyone who does is not being honest. A closed company cannot be reopened by an investigation. What an investigation can do is establish what the surviving records prove — classified CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — including whether you withdrew the coins to your own wallet, which is where a real lead usually lives."),
        ],
    },
    {
        "slug": "cant-remember-which-exchange-bitcoin",
        "title": "Can't Remember Which Exchange You Used? Location and Records Can Tell You",
        "description": "You bought Bitcoin years ago but cannot remember which exchange. Where you lived and when you bought narrows the list fast, and bank records and old emails can name it. Here is how that narrowing works.",
        "dek": "You know roughly when you bought Bitcoin, and where you were living — but the exchange name is gone. That is more to work with than you think: place and year cut the possibilities down to a short list.",
        "body": """
<h2>Start with where and when, not with the name</h2>
<p>Most people try to remember the exchange name directly, and draw a blank. Work backwards instead. In any given country and year, only a handful of exchanges were realistically available to an ordinary buyer — they needed local bank transfers, local currency, and a way for you to sign up. Buying in Canada around 2017 gives a very different short list from the United States in 2013. Place and year usually narrow dozens of possibilities to three or four names — exactly how the exchange suggestions in our free assessment work.</p>
<h2>Records that can name the exchange</h2>
<ul>
<li><b>Bank and card statements.</b> Buying started with ordinary money leaving an ordinary account — an Interac e-transfer, a card charge, a wire. The statement line names the company, the date, and the amount, even if it billed through a parent company or payment processor.</li>
<li><b>Old emails.</b> Search every inbox you still control for words like \u201cwelcome,\u201d \u201cverify your account,\u201d \u201cdeposit,\u201d and \u201cpurchase confirmation,\u201d plus the names on your short list. A single confirmation email can settle the question outright.</li>
<li><b>Tax records.</b> If you reported a purchase or a sale, your tax file or your accountant's copy may hold the exchange name, dates, and amounts.</li>
<li><b>Browser and app traces.</b> Old bookmarks, saved logins, authenticator entries, and phone backups sometimes preserve the name even when memory does not.</li>
</ul>
<h2>Once it is identified, the road is the exchange's own</h2>
<p>Knowing the exchange changes everything, because the next step is usually not an investigation trick — it is that exchange's own account-recovery process. If it still operates, sign-in usually starts with the email address you had then and a password reset, done only on the official site you type yourself, never through an old email link. If the exchange has shut down, the road runs through records and any claims process instead: statements, purchase emails, and any withdrawal address.</p>
<p>If your records turn up a Bitcoin address, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents its history on the public blockchain in plain English. A balance alone never proves ownership or access.</p>
<h2>What the evidence can and cannot prove</h2>
<p>An honest investigation classifies each finding: <b>CONFIRMED</b> (a record shows it directly), <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. A short list built from place and year is a POSSIBLE LEAD. A statement charge or confirmation email naming the exchange is CONFIRMED. Whether the account still holds anything, and whether you can get back into it, are separate questions — and nobody can promise that outcome.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href=\"https://lostbitcoin.org/\">free assessment</a> and bring what you remember: the country, the approximate years, and any statement lines or emails you find. If that shows a credible lead, the Investigation Report is $9.99 — offered only when a credible lead exists — and AI Guided Next Steps is $6.99. If there is no credible lead, no paid report is offered at all. We never ask for seed phrases, private keys, or wallet passwords. Lost Bitcoin sells investigation, evidence, and guidance — recovery is never guaranteed.</p>
<div class=\"warn\"><p><b>Beware anyone who claims they can check \u201call exchanges\u201d for you.</b> There is no master list an agent can search, and no legitimate service needs a fee, a seed phrase, or your banking login to tell you which exchange you used. The short list comes from your place, your years, and your own records — anyone selling a shortcut around that is selling a scam.</p></div>
""",
        "faq": [
            ("I only remember the year and the country. Is that enough to start?",
             "Yes — that is exactly how the narrowing works. In a given country and year, only a handful of exchanges were realistically available to an ordinary buyer, so place and era cut the possibilities to a short list. Bank statements and old emails then confirm which name on that list was yours."),
            ("What records are most likely to name the exchange?",
             "Bank or card statements from your buying years, showing an e-transfer, charge, or wire to the exchange, and old emails — welcome messages, verification notices, deposit and purchase confirmations. Tax records and old bookmarks or authenticator entries can help too. Note names and dates exactly as they appear."),
            ("Once I know the exchange, can you get me back into my account?",
             "No one can promise that. If the exchange still operates, account recovery runs through its own process, starting with the email you had then, on the official site only. If it shut down, the path is records and any claims process. An investigation classifies what the evidence proves — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — before you spend anything beyond the free assessment."),
        ],
    },
    {
        "slug": "mined-bitcoin-old-computer",
        "title": "Mined Bitcoin on an Old Computer? Where Those Coins Live",
        "description": "You mined Bitcoin years ago on a home computer. Those coins were paid into a wallet on that same machine — so the computer or its drive may be the wallet. Here is what to look for without risking the file.",
        "dek": "If you mined Bitcoin at home when it was worth almost nothing, there was usually no exchange account and no company holding your coins. The reward was paid to a wallet on that same computer — which means the machine in the closet may matter far more than it looks.",
        "body": """
<h2>Early mining paid the machine, not an account</h2>
<p>In the early years, most people mined with the original Bitcoin software — today called Bitcoin Core — on an ordinary home computer. Mining rewards were paid to an address controlled by the wallet inside that software. There was no sign-up, no account number, and nobody to email for a password reset. The keys lived in a file on that computer, most often called <b>wallet.dat</b>. The coins sit on the public blockchain, but moving them depends on whether that file, or a backup, survived.</p>
<h2>The computer — or its drive — is the wallet</h2>
<p>Treat the machine as evidence, not junk. <b>Do not wipe it, recycle it, or let anyone “clean it up” or reinstall the operating system</b> — any of those can erase the one file that matters. The same goes for a loose hard drive from that era: it may be the only place the wallet still exists. And a computer that will not turn on is not the end: a dead power supply does not mean the drive inside is dead.</p>
<h2>What to look for, without risking the file</h2>
<ul>
<li><b>Look, don't tinker.</b> Note what you have — computer, loose drives, USB sticks, backup discs — and roughly when you mined. Photograph labels.</li>
<li><b>Don't run “recovery tools” or forum scripts</b> against the original drive. Work happens on copies, never the only original.</li>
<li><b>Search your records too.</b> Old emails, forum posts, and screenshots sometimes preserve a mining address or pool account name. An address alone can be checked on the public blockchain.</li>
<li><b>Write password memories on paper.</b> Fragments you remember are real leads — on paper, not typed repeatedly into the original wallet, and never shared.</li>
</ul>
<h2>What the evidence can and cannot prove</h2>
<p>An honest investigation classifies each finding: <b>CONFIRMED</b> (a record shows it directly), <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. Remembering that you mined in 2011 is a POSSIBLE LEAD. Finding the wallet file on the surviving drive is much stronger. An address from your records showing an untouched balance is CONFIRMED as a balance — but a balance alone never proves ownership or that the coins can be moved. If an address turns up, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents its history in plain English.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href="https://lostbitcoin.org/">free assessment</a> and bring what you remember: when you mined, what machine you used, and whether the computer or drive still exists. If that shows a credible lead, the Investigation Report is $9.99 — offered only when a credible lead exists — and AI Guided Next Steps is $6.99. If there is no credible lead, no paid report is offered at all. We never ask for seed phrases, private keys, or wallet passwords. Lost Bitcoin sells investigation, evidence, and guidance — recovery is never guaranteed.</p>
<div class="warn"><p><b>Beware anyone who offers to “extract” your mined coins for a fee.</b> The moment you post about an old mining computer, “recovery experts” appear asking for the wallet file, your password, or remote access to your screen. Handing over any of those hands over everything. A legitimate investigation starts with records and evidence — never with your keys.</p></div>
""",
        "faq": [
            ("Where exactly would my mined Bitcoin be?",
             "The coins sit on the public blockchain, paid to an address controlled by the wallet on your mining computer — usually Bitcoin Core's wallet.dat file. There was no exchange account. If that file or a backup of it survived, it may hold the keys; if it is gone, the balance can still be visible on the blockchain but nobody can move it."),
            ("The old computer won't turn on. Is it hopeless?",
             "Not necessarily. A computer that will not start can still contain a readable hard drive, and the drive is what matters. Do not wipe, recycle, or experiment on it. Note what you have, keep it somewhere safe and dry, and get the evidence assessed before anyone tries to read the drive."),
            ("I found the wallet file but forgot the password. Now what?",
             "Do not keep guessing into the original file, and do not send the file or your password guesses to anyone. Make copies, write down every fragment you remember, and have the situation assessed first. An investigation classifies what the evidence proves — CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN — and recovery is never guaranteed."),
        ],
    },
    {
        "slug": "someone-sent-me-bitcoin-email",
        "title": "Someone Sent You Bitcoin Years Ago? That Email Is a Lead",
        "description": "A years-old 'you received Bitcoin' email or message often names the service, the address, or the transaction. Here is how to find that email first, and what the trail can and cannot show.",
        "dek": "Years ago, someone sent you Bitcoin — a friend repaying a debt, a relative, a customer — and a notification landed in your inbox. You may never have done anything with it. That old email could be the strongest lead you have, because it often names exactly where the Bitcoin went.",
        "body": """
<h2>Find the email before you do anything else</h2>
<p>Start with the inbox you used back then, if you can still open it. Search for words like <b>Bitcoin</b>, <b>BTC</b>, <b>received</b>, <b>deposit</b>, and the name of anyone who might have sent it. Check old folders, archived mail, and any second email account from that era. A text or screenshot works too. When you find it, <b>do not delete it, and do not click old links in it</b>. Screenshot it, forward a copy to yourself, and write down the date, the sender, and the service named in it.</p>
<h2>What that email can tell us</h2>
<p>A “you received Bitcoin” notification usually contains at least one of three things, and each one opens a different door:</p>
<ul>
<li><b>The service name.</b> If the email came from an exchange or wallet company, it tells us where an account in your name may exist. That gives you a specific place to check — on the official site, typed in yourself.</li>
<li><b>A Bitcoin address.</b> An address is public information, safe to share and safe to look up. It identifies where the coins landed, and the blockchain shows whether they are still there or moved on.</li>
<li><b>A transaction ID.</b> This is the receipt number for that one transfer. It leads to the same public record: the date, the amount, and the addresses involved.</li>
</ul>
<h2>What the trail can and cannot show</h2>
<p>The blockchain keeps the rest of the story: whether the coins still sit at that address, when they moved, and where they went next. What it cannot show is who controlled the address, or whether that person was you. An honest investigation classifies each finding: <b>CONFIRMED</b> (a record shows it directly), <b>STRONG POSSIBILITY</b>, <b>POSSIBLE LEAD</b>, or <b>UNKNOWN</b>. The email confirming a deposit to a named service is CONFIRMED evidence of that deposit. What controlled the receiving address is the investigation that follows. A balance alone never proves ownership, and it never proves the coins can be moved.</p>
<h2>If the email is gone</h2>
<p>No email does not mean no trail. The person who sent the Bitcoin may still have their own record — a transaction ID or the address they sent to. Bank and card statements from that period can show a related purchase. And if you remember roughly when it happened and who sent it, that memory itself is a POSSIBLE LEAD worth writing down before it fades further.</p>
<h2>How we can help, and what it costs</h2>
<p>Start with the <a href="https://lostbitcoin.org/">free assessment</a> and bring what the email shows: the service, the date, and any address or transaction ID — never any password. If an address turns up, a Wallet Report ($4.99 for the first address, $1.99 for each additional address) documents its history in plain English. If the assessment shows a credible lead, the Investigation Report is $9.99 — offered only when a credible lead exists — and AI Guided Next Steps is $6.99. We never ask for seed phrases, private keys, or wallet passwords. Lost Bitcoin sells investigation, evidence, and guidance — recovery is never guaranteed.</p>
<div class="warn"><p><b>Beware “you received Bitcoin” messages that arrive today.</b> A fresh message claiming Bitcoin is waiting for you, with a link to claim it, is a classic scam — especially if it asks for a fee or a seed phrase. The email in this guide is the opposite: an old record from when the transfer actually happened. When in doubt, do not click; check the service by typing its address yourself.</p></div>
""",
        "faq": [
            ("The email names a service I don't remember joining. Is that normal?",
             "Yes. Someone sending you Bitcoin years ago may have used a service that created an account for you, or you may have signed up to receive it and forgotten. The email naming the service is CONFIRMED evidence of where to look first — check that service on its official site, typed in yourself, never through a link in an old message."),
            ("Can I share the address or transaction ID from the email?",
             "Yes — addresses and transaction IDs are public blockchain information, and sharing them cannot move your coins. What you must never share is a seed phrase, a private key, or a wallet password. A Wallet Report ($4.99 for the first address, $1.99 for each additional address) can document what that address shows."),
            ("The coins moved years ago. Does that mean they're gone?",
             "Not necessarily — it means the trail continues. Coins often moved because you transferred them to another wallet or service of your own. The blockchain shows where they went next, and an investigation classifies what that proves: CONFIRMED, STRONG POSSIBILITY, POSSIBLE LEAD, or UNKNOWN. Recovery is never guaranteed, but a moved balance is a lead, not a dead end."),
        ],
    },
]


def render_index():
    cards = "\n".join(
        f'<a class="guide-link" href="/guides/{g["slug"]}"><b>{html.escape(g["title"])}</b>'
        f'<span>{html.escape(g["dek"])}</span></a>'
        for g in GUIDES
    )
    body = f"""<h1>Guides: finding lost Bitcoin, step by step</h1>
<p class="dek">Calm, plain-English guides for the situations we investigate —
written from the questions real people ask. No hype, no recovery
promises, and one rule that never changes: <b>never share your seed
phrase with anyone.</b></p>
{cards}
{_CTA}"""
    return _page("Guides | Lost Bitcoin",
                 "Plain-English guides for finding lost Bitcoin: old wallets, forgotten passwords, defunct exchanges, and Bitcoin in estates.",
                 "/guides", body)


def render_post(slug):
    for i, g in enumerate(GUIDES):
        if g["slug"] == slug:
            related = [GUIDES[(i + k) % len(GUIDES)] for k in (1, 2, 3)]
            rel = ('<h2>Keep reading</h2><ul>' + "".join(
                f'<li><a href="/guides/{r["slug"]}">{html.escape(r["title"])}</a></li>'
                for r in related) + '</ul>')
            sticky = ('<div class="guide-sticky"><p><b>Lost Bitcoin?</b> '
                      'Free 2-minute clue check.</p>'
                      f'<a class="gbutton" href="/?guide_bridge=1&utm_source=guide&utm_medium=sticky&utm_campaign={slug}">Check my clues — free →</a></div>')
            body = (f"<h1>{html.escape(g['title'])}</h1>\n"
                    f'<p class="dek">{html.escape(g["dek"])}</p>\n'
                    + _bridge(slug)
                    + _with_mid_bridge(g["body"], slug)
                    + _faq_html(g["faq"]) + rel + _CTA
                    + '<p><a href="/guides">← All guides</a></p>' + sticky)
            return _page(g["title"], g["description"],
                         f"/guides/{slug}", body,
                         extra_head=_faq_ld(g["faq"]))
    return None


_SCAM_CHECK_BODY = """
<h1>Is This a Bitcoin Recovery Scam? Free Checker</h1>
<p class="dek">Someone offering to get your Bitcoin back? Paste their message below. This checker scans it for the patterns that appear in almost every recovery scam — it runs entirely in your browser, and what you paste is never sent or stored anywhere.</p>
<textarea id="scamText" rows="9" style="width:100%;box-sizing:border-box" placeholder="Paste the message, email, or chat you received here..."></textarea>
<p><button class="button" onclick="checkScam()">CHECK THIS MESSAGE →</button></p>
<div id="scamResult"></div>
<h2>How to read the result</h2>
<p>One critical flag — a seed-phrase ask, a private-key ask, a "release fee" — is enough on its own: stop, do not pay, do not reply. Several smaller flags together paint the same picture. And no flags is <b>not</b> proof a service is honest — new scripts appear constantly. Whoever you deal with, these never change: never share a seed phrase, private key, or wallet password; never pay a fee to "unlock" your own money; type the website address yourself instead of following a link you were sent.</p>
<p>Read the full breakdown: <a href="/guides/bitcoin-recovery-service-scams">Bitcoin Recovery Service Scams: 9 Red Flags Before You Pay Anyone</a> — and here is <a href="/guides/when-we-refuse-your-money">when we will refuse your money</a>, so you can hold us to the same standard.</p>
<script>
var RULES = [
 {re:/seed phrase|recovery phrase|mnemonic|12[- ]word|24[- ]word/i, sev:3, t:"Asks for your seed / recovery phrase", w:"No legitimate service ever needs it. Whoever holds it can take everything, instantly and irreversibly. This alone settles it."},
 {re:/private key/i, sev:3, t:"Asks for your private key", w:"A private key is the money itself. Never share it with anyone, for any reason."},
 {re:/release fee|unlock(ing)? fee|clearance fee|liberation fee/i, sev:3, t:"Wants a 'release' or 'unlock' fee", w:"There is no such thing. Bitcoin has no gate and no gatekeeper. This is the classic second theft, aimed at people who have already lost money once."},
 {re:/(pay|send|deposit)[^.\\n]{0,60}(tax|verification|validation|processing fee)|(tax|verification|validation) (fee|payment|deposit)/i, sev:3, t:"Wants an upfront 'tax' or 'verification' payment", w:"Taxes are paid to a government — never to a recovery agent, and never as a condition of getting your own money back."},
 {re:/guarantee[ds]?[^.\\n]{0,40}(recover|success|return)|100\\s?%[^.\\n]{0,30}(recover|success|guaranteed)/i, sev:2, t:"Guarantees recovery", w:"Nobody can. Whether Bitcoin is reachable depends entirely on what survived — a file, an account, a backup. A guarantee is a sales weapon, not a fact."},
 {re:/wallet\\.dat|upload your wallet|send (us )?your wallet file|share your screen|anydesk|teamviewer|remote access/i, sev:2, t:"Wants your wallet file or screen access", w:"Handing over a wallet file or your screen gives a stranger everything they need. Legitimate help never starts this way."},
 {re:/telegram|whatsapp|signal app|dm me|message me on/i, sev:1, t:"Operates through chat apps and DMs", w:"Legitimate firms have a real website, a business identity, and paperwork. Recovery scammers live in DMs because the accounts are disposable."},
 {re:/act now|urgent(ly)?|immediately|within (24|48) hours|offer expires|last chance/i, sev:1, t:"Pressure and urgency", w:"Urgency exists to stop you checking. A real investigation takes the same steps next week as today."},
 {re:/\\b(1|3|bc1)[a-zA-HJ-NP-Za-km-z0-9]{25,39}\\b/, sev:1, t:"Includes a raw Bitcoin address to pay", w:"Payment to a raw address has no refunds and no way back. Our only payment route is card checkout on lostbitcoin.org — anyone asking you to pay in Bitcoin is not us."},
 {re:/fbi|interpol|europol|police|government (agent|agency)|official recovery (team|unit)/i, sev:1, t:"Claims official authority", w:"Law enforcement does not message people offering recovery, and never charges a fee to return property."},
 {re:/double your|guaranteed profit|investment opportunit|returns of \\d+\\s?%/i, sev:1, t:"Promises investment returns", w:"That is not recovery at all — it is an investment scam wearing a recovery costume."}
];
function checkScam(){
  var text = document.getElementById('scamText').value || '';
  var out = document.getElementById('scamResult');
  if(text.trim().length < 10){ out.innerHTML = '<div class="warn"><p>Paste the full message first — a few words is not enough to check.</p></div>'; return; }
  var hits = [], score = 0, critical = false;
  for(var i=0;i<RULES.length;i++){ if(RULES[i].re.test(text)){ hits.push(RULES[i]); score += RULES[i].sev; if(RULES[i].sev>=3) critical = true; } }
  var html = '';
  if(critical || score >= 4){
    html = '<div class="warn"><p><b>This carries the marks of a recovery scam.</b> Do not pay anything, do not share any keys or phrases, and do not reply — engagement only invites the next script. If you already paid, our <a href="/guides/bitcoin-recovery-service-scams">red-flags guide</a> has a section on what to do next.</p></div>';
  } else if(score >= 1){
    html = '<div class="warn"><p><b>Caution — patterns worth a hard second look.</b> None of these alone proves a scam, but together they are how the scripts usually start. Verify the business independently before sending anything.</p></div>';
  } else {
    html = '<div class="notice"><p><b>None of the classic patterns found.</b> That is not proof a service is honest — new scripts appear constantly. Still verify them independently, and never share a seed phrase, private key, or wallet password with anyone, whatever this checker says.</p></div>';
  }
  if(hits.length){
    html += '<h2>What was flagged</h2><ul>';
    for(var j=0;j<hits.length;j++){ html += '<li><b>' + hits[j].t + '.</b> ' + hits[j].w + '</li>'; }
    html += '</ul>';
  }
  out.innerHTML = html;
}
</script>
"""


def render_scam_check():
    return _page(
        "Is This a Bitcoin Recovery Scam? Free Checker",
        "Paste a message from anyone offering to recover your Bitcoin. Free checker scans for the classic recovery-scam patterns — seed-phrase asks, release fees, guaranteed recovery. Runs in your browser; nothing is sent or stored.",
        "/scam-check", _SCAM_CHECK_BODY + _CTA)
