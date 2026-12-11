# Changelog

## 2026-12-11 — Two new guides for the "lost bitcoin" related searches (code side only, NOT deployed)

- New guide `lost-bitcoin-wallet` ("Lost Bitcoin Wallet: How to Work
  Out What Happened — and What to Do Next"): hub page for the
  "lost bitcoin wallet" query. Sorts the four situations the phrase
  covers (wallet you can't open / wallet or device gone / exchange
  account / found address with a balance) and links each one to the
  existing specific guide (wallet.dat, restored-shows-zero,
  no-seed-phrase, missing words, old software, old laptop, deleted
  file, hardware wallet, paper wallet, exchange login, Shakepay,
  Canada 2016–2017, QuadrigaCX / Mt. Gox / defunct exchanges,
  address-balance, watch-only monitor). Ends with the "what never
  to do" list and the free-assessment honesty lines.
- New guide `lost-bitcoin-free` ("Free Ways to Check for Lost
  Bitcoin — What's Actually Free, and What Isn't"): every genuinely
  free option — the free assessment, checking an address yourself
  on a block explorer, the free /scam-check tool, the free
  executor's checklist at /checklist, and searching your own
  records — then the paid reports named honestly with their prices
  (Investigation $9.99, Wallet $4.99/$1.99, AI Guided Next Steps
  $6.99, monitor $50 CAD/year) and the "free recovery" release-fee
  trap. No fake-free framing.
- Targeting note: built for the two real related searches from
  Google ("lost bitcoin wallet", "lost bitcoin free"). The other
  related searches (game, Steam, trainer, cracked, factory setup)
  are a video game of the same name — wrong audience, deliberately
  not targeted.
- Tests: `tests/test_lost_bitcoin_search_guides.py` (6 new) — both
  render and appear in the index, no duplicate slugs, every
  internal guide link resolves, honesty lines, free guide names
  the free options and the paid prices.

## 2026-12-11 — Free executor checklist gets its own page (code side only, NOT deployed)

- New `executor_checklist.py`: `/checklist` renders the approved
  one-page checklist in the site's midnight-navy/gold style —
  plain-English intro, a clear download button, and one line
  pointing onward to the watch-only monitor at `/watch`. Free, no
  email gate, no payment, no recovery promises, and never a seed
  phrase / private key / password ask. The approved PDF is served
  as a plain public file at `/checklist/download`
  (`checklist/free-executor-checklist.pdf`, byte-identical to the
  founder-approved render in the goal workspace).
- `app.py`: `/checklist` and `/checklist/download` routes; the
  checklist is a free public resource, so it IS in the sitemap
  and llms.txt (like `/scam-check`), unlike the unlaunched `/kit`
  and `/watch` pages.
- `guides.py`: the executor's first steps guide and the
  watch-only monitor guide now link to `/checklist`.
- Copy was approved as-is by Mark on 2026-12-11 ("this checklist
  is really good") and he chose its own page on lostbitcoin.org.
- Tests: `tests/test_executor_checklist.py` (7 new) — page content
  and honesty lines, PDF byte-identical to the approved render,
  live routes, download headers, sitemap/llms listing, guide
  links.

## 2026-12-11 — Resend wired into the watch-only monitor (code side only, NOT deployed)

- `watch_monitor.py`: new Resend sender `send_alert_email_resend`
  (email, subject, body) — reads `RESEND_API_KEY` from the
  environment, posts to `https://api.resend.com/emails` from
  `hello@lostbitcoin.org`, returns the Resend message id, and raises
  a plain-English RuntimeError when the key is missing or Resend
  refuses the email. New production entry point
  `send_queued_alerts_resend()` wires the sender into the existing
  `send_queued_alerts` hook: with no key set, nothing is sent and
  the alerts stay queued, so a missing key never crashes the
  monthly check and never loses an alert. The sender identifies as
  a browser user-agent — Resend sits behind Cloudflare, which
  blocks bare Python clients ("error code: 1010"). No seed phrases,
  private keys, or passwords anywhere; no recovery promised.
- Proof the key works: one test email sent through the
  `custom.resend` connector to the founder (jmwflooring@gmail.com),
  subject "Lost Bitcoin monitor — test alert", HTTP 200, message id
  `01a2675b-f0b5-7611-bf96-ec64d07a1496`. The key is "Sending
  access" only — a harmless `GET /domains` read correctly returns
  401 "This API key is restricted to only send emails". The
  connector helper is
  `~/workspace/custom-connectors/custom.resend/bin/resend.py`
  (`send` / `list-domains`); the key lives in the vault, never in a
  file. The first API key was shown once and could not be
  retrieved; the founder created a second key and re-saved it into
  the vault, so the stored credential now matches the key that
  goes into Railway.
- Tests: 160/160 pass (7 new in `tests/test_watch_monitor.py`:
  sender needs a key, payload shape, key from environment,
  refusal raises, missing message id raises, wrapper sends queued
  alerts, wrapper without a key keeps them queued). All stubbed,
  no network.
- Still blocking the monitor going live: the founder pastes
  `RESEND_API_KEY` into Railway env vars, the deploy (GitHub is
  unblocked since the Dec 11 deploy landed), and Mark's go-live
  word. No deploy, no Railway change, and no live-site change in
  this pass.

## 2026-12-08 — Watch-only monitor wired into the site in dev (NOT deployed, nothing on sale)

- New module `watch_site.py` (mirrors the estate-kit sales path):
  `GET /watch` product page in navy/gold (buy box above the fold,
  email only), `POST /api/watch/checkout` (one-time $50 CAD annual
  payment via Stripe hosted Checkout, per-email idempotency),
  `POST /api/watch/demo-pay`, `GET /api/watch/status` (paid-return
  poll — only a webhook-recorded purchase activates watching, never
  the redirect alone), `POST /api/watch/add`, `GET /api/watch/list`,
  `POST /api/watch/remove`. A paid purchase activates one year of
  watching; an unpaid visitor can read the page but gets a 402 when
  trying to start a watch.
- `payments.py`: `watch_monitor` product (price resolved from
  `watch_monitor.MONITOR_PRICE_CENTS`, single source of truth),
  `build_watch_session_form` / `create_watch_checkout` /
  `watch_idempotency_key`, and a `watch_monitor` branch in
  `handle_stripe_event` (duplicate deliveries rejected via the
  UNIQUE session reference). Investigation and kit webhook
  behaviour unchanged — regression-tested.
- Homepage: modest "Want to keep an eye on an address?" card below
  the FAQ, linking to `/watch`. The `/watch` page links to the
  guide `/guides/watch-only-bitcoin-monitor`. The guide itself does
  not yet link back to `/watch` (that needs a guides.py edit).
- Launch guardrail, same as the kit: `/watch` is NOT in the sitemap
  or llms.txt, and is not linked from anywhere except the homepage
  card and the guide. Still blocking launch: Resend setup, Mark's
  go-live, deploy (blocked on the rejected GitHub login).
- Tests: 153/153 pass (20 new in `tests/test_watch_site.py`).
  Live dev-server smoke: /watch 200, valid JS, demo checkout →
  demo-pay → add → list all 200.

## 2026-12-08 — Watch-only wallet monitor built in dev (NOT deployed, nothing on sale)

- New module `watch_monitor.py` (other half of income-idea #5):
  a customer registers an email + public Bitcoin addresses to
  watch; `run_monthly_check` takes one valuation snapshot per
  address per month (reusing `estate_valuation.build_valuation_pack`),
  diffs it against the previous month, and queues a plain-English
  email alert on coins in / coins out / activity with no net
  change, plus a "watching started" confirmation on the first
  snapshot. No alert when nothing changed; re-running the same
  month takes no duplicate snapshot or alert.
- Watch-only: addresses validated with the existing validator
  (seed phrases / private keys refused with the protective
  message); nothing secret is ever asked for or stored.
- Alerts sit in a `watch_alerts` outbox (status "queued"). Email
  sending is NOT set up — `send_queued_alerts()` with no argument
  sends nothing; pass a `send_fn(email, subject, body)` to wire
  Resend later. That one call site is the whole integration.
  No Resend key exists and no real email service was called.
- Price is a single constant pair in `watch_monitor.py`:
  `MONITOR_PRICE_CENTS = 5000`, `MONITOR_CURRENCY = "cad"`
  ($50 CAD per year, annual payment — confirmed by Mark
  2026-12-08).
- Snapshot figures are honest: if the balance-on-date cannot be
  worked out (busy history), the snapshot still records the
  current balance and values it at today's published price; if
  the balance or price cannot be fetched at all, the figure is
  left out, never estimated.
- Live smoke (real Blockstream/Coinbase): quiet bech32 address
  snapshots and queues a watch-started alert; the genesis address
  (67,790 txs) snapshots with balance now + CAD value via the
  direct-price fallback. Tests: 133/133 pass (22 new, stubbed,
  no network).
- Still blocking launch: Resend setup (founder-side), Mark's
  $14/month price confirmation, the one-line route wiring noted
  in the module docstring (left unwired), and deploy — GitHub
  deploy is currently blocked on a rejected saved login.
- Also fixed in this pass: `send_queued_alerts` now counts
  failed sends as still queued (was undercounting).

## 2026-12-08 — Estate-kit sales path built in dev (NOT deployed, nothing on sale)

- Standalone checkout for the Canadian Digital-Estate &
  Crypto-Inheritance Kit, per `sales-path-build-plan.md`: new module
  `estate_kit.py`, kit additions to `payments.py`, and routes in
  `app.py` (`/kit`, `POST /api/kit/checkout`, `POST /api/kit/demo-pay`,
  `GET /api/kit/status`, `GET /api/kit/download`). The investigation
  checkout and its credible-lead gating are untouched.
- Price is a single constant pair in `payments.py`:
  `ESTATE_KIT_PRICE_CENTS = 3500`, `ESTATE_KIT_CURRENCY = "cad"`
  ($35 CAD, the currency brief's recommendation). Mark has NOT
  confirmed price or currency yet — change those two lines when he
  does. `STRIPE_TAX_ENABLED` stays OFF (small supplier, no GST).
- Delivery only on a verified `checkout.session.completed` webhook
  (kit branch in `handle_stripe_event`, keyed by `customer_email`
  metadata — no investigation/customer id exists for kit buyers);
  the webhook records the purchase and the paid-return page polls
  `/api/kit/status` to mint a single-use, 72-hour download token.
  The PDF (`kit/kit.pdf`, the 2026-11-26 draft render, 17 pages) is
  served only through the token endpoint — no public URL — and each
  token works once. Demo mode mirrors the investigation flow when
  no Stripe key is configured.
- Launch guardrails: `/kit` is NOT in the sitemap or llms.txt and is
  NOT linked from the homepage; `/api/stats` gains a separate
  `kit_purchases_total` (kit sales are not mixed into investigation
  purchase counts). Tests cover all of the above.
- Still blocking any sale: the lawyer review (not started — Mark
  sends the enquiry), Mark's price/currency confirmation, the final
  PDF re-render after his full customer pass, and his go-live word.

## 2026-11-15 — Webhook accepts Stripe 'thin' payloads (the real cause of the undelivered $4.99)

- Diagnosis completed 2026-11-15: the live account has TWO webhook
  destinations for the same URL. The one actually delivering
  (brilliant-jubilee, we_1UbjP0KDeQh0sYp00gYVYiDL) had a 100% error
  rate because Railway held the OTHER destination's signing secret;
  after the secret was swapped (Mark, dashboard-to-dashboard), its
  deliveries returned 200 — but still recorded nothing.
- Root cause of the silent 200s: that destination sends Stripe's
  short 'thin' payload style (only the session ID, no payment_status
  or metadata), and `handle_stripe_event` treated the missing fields
  as "not paid" and returned without recording.
- Fix (`payments.py` only): `_session_from_event` detects an
  incomplete session object and fetches the full Checkout Session
  from Stripe's API server-side (`_fetch_checkout_session`); a failed
  fetch raises, so the webhook answers 500 and Stripe retries instead
  of the payment being dropped. A paid session whose metadata lacks
  our customer/product is now acknowledged without recording (it is
  not one of our sales) instead of raising KeyError → 500.
- Tests: 3 new unit tests (snapshot needs no fetch; both thin shapes
  fetch; no key = stays partial) + 1 API test (signed thin event
  records exactly one wallet_report purchase). Suite: 58/58 pass.
- Follow-ups: Mark resends the event once → purchase should record on
  his old lost_bitcoin record; then disable/delete the unused
  duplicate destination (brilliant-splendor).

## 2026-11-14 (evening) — One active investigation per starting point per email (DEPLOYED + VERIFIED LIVE)

- Root cause of the paid-but-undelivered $4.99 Wallet Report: an email
  with an existing lost-Bitcoin investigation was silently resumed into
  that old record when starting the bitcoin_address flow, so the
  purchase and the record the customer saw never matched.
- Deployed 2026-11-14 ~19:02 PT as GitHub commit 00f1882 (master_investigation_record.py + app.py, one commit). Verified live ~19:07 PT with a fresh fictional email: lost_bitcoin start → new record; bitcoin_address start with the same email → a different investigation_id, same customer_id, resumed=false; lost_bitcoin again → resumed=true on the original record.
- Fix: `create_customer` now starts a fresh
  investigation for an existing customer when the requested
  starting_point differs (same starting point + active record still
  raises, caller resumes it); `resume_customer_investigation` accepts
  an optional starting_point filter; `/api/start` resumes the
  matching-type record and `/api/resume` accepts starting_point.
- Tests: 4 new (3 record-level, 1 API-level replaying Mark's exact
  two-flow sequence); full suite 54/54 pass.
- Does NOT fix the separate webhook issue: Stripe showed zero event
  deliveries for the live $4.99 payment, so the purchase still needs
  the webhook destination's event subscription / enabled state and the
  payment's Metadata confirmed before the smoke test can pass.

## 2026-11-12 (evening) — Free SEO foundation (YouTube + search strategy)

- Founder strategy: the business is to be driven by YouTube content
  and SEO, free options only. Site side shipped (commit 6d1ff62,
  verified live): keyword title + meta description, canonical URL,
  Open Graph/Twitter cards, JSON-LD structured data (Organization +
  FAQPage), a visible trust strip, a "Common situations we
  investigate" section, and a six-question FAQ on the homepage
  (find lost Bitcoin, address reports, defunct exchanges, deceased
  spouse/parent estates, scam/seed-phrase safety, no-guarantee).
- New routes: /robots.txt (with sitemap reference) and /sitemap.xml.
  47/47 tests pass. Remaining free-SEO steps for the founder: Google
  Search Console verification via Namecheap DNS TXT + sitemap submit;
  Bing Webmaster import.
- Content side (goal files): 30 purchase-intent Shorts scripts mapped
  to site scenarios (core, seniors, deceased spouse/estate/executor/
  beneficiary) + a 6-video trust series ("we never ask for seed
  phrases or passwords" is now the standard end-card line), an SEO /
  posting pack (channel setup, description + hashtag templates,
  cadence, analytics loop), a reusable video producer, and two pilot
  videos rendered (old laptop, seed-phrase trust).

## 2026-11-12 (evening) — Rebuild the final-page full-report offer

- Founder feedback: the final page still was not compelling enough to
  purchase. Audit found the free summary and generic sales copy blurred
  together, the fictional sample was not connected to the customer's own
  case, and a stale upgrade page still described the $6.99 walkthrough
  as a prototype "coming soon" with payments not connected.
- The credible-lead result now opens a personalized offer panel: the
  customer's actual lead cards (device/backup, records, named exchange,
  account access, address), a free-vs-full comparison, a four-part
  "Inside your report" preview, the unknowns still to resolve, a clear
  $9.99 one-time price box, and the $6.99 walkthrough as a secondary
  add-on. The fictional sample remains available, collapsed, for anyone
  who wants it. The stale upgrade page was removed.
- The paid report itself was strengthened to match the offer:
  report_generator.py now adds a plain-English classification guide and
  detailed action checklists for every recommendation (device
  preservation steps, exact email search terms, official account
  recovery checks, address-control steps, and safety warnings).
- Verified: 46/46 tests pass; the dynamic offer was rendered in a JS
  harness with a fictional QuadrigaCX/2016–2017/device/records case and
  produced all personalized sections and the unlock CTA.

## 2026-11-12 (evening) — Location-aware exchange suggestions in the questionnaire

- Founder direction: "location matters." The exchange question now helps
  customers who can't remember where they bought. New module
  exchange_guide.py: a curated dataset of exchanges by country (plus an
  EU bucket and region-specific entries, e.g. Einstein Exchange for
  British Columbia) with the years each operated; defunct exchanges
  (QuadrigaCX, Mt. Gox, LocalBitcoins, …) are first-class suggestions
  with a one-line fate note, because the exchange being gone is often
  the customer's actual story.
- New endpoint GET /api/exchange-suggestions?era=: detects country/region
  from the caller's IP (ipapi.co, 3s timeout, fail-silent, IP never
  stored, in-memory cache) and returns era-filtered suggestions —
  explicitly labelled possible leads, never findings.
- Questionnaire: the "when did you acquire it" question now comes BEFORE
  the exchange question so suggestions can be era-matched; suggestion
  chips render under the exchange text input; tapping one fills and
  submits it as the customer's own answer (the investigation controller's
  exchange_named lead then fires as before). Privacy draft gained a line
  disclosing the country/region detection.
- Bug fix found in passing: the front-end saved every questionnaire
  answer twice (duplicate saveAnswerToServer call in answer()), which
  would have duplicated answers in generated reports. Fixed.
- Tests: 46 passing (8 new guide tests, 2 new API tests incl. the
  LOST_BITCOIN_TEST_GEO seam returning CA/BC).

## 2026-11-12 (evening) — Revamp: midnight navy + Bitcoin gold dark theme

- Founder direction: colour scheme midnight navy and Bitcoin gold,
  emulating binance.com's vibe (dark surfaces, one bold accent, extra-bold
  white headlines, muted blue-gray body text, gold primary buttons with
  dark text, border-defined cards). Full reskin of index.html, privacy.html
  and terms.html: navy gradient background (#0A1526 → #060B16) with a faint
  gold hero glow, gold #F0B90B accents, dark slate secondary buttons.
  All flows, copy, prices and functionality unchanged; 36/36 tests pass.
  Deployed via GitHub commit 95a2ecd; verified live on lostbitcoin.org.
  The previous Cloud Dancer / Transformative Teal palette is fully retired.

## 2026-11-12 (evening) — Sample report preview at the purchase moment

- Founder feedback after walking the live flow: the post-investigation
  purchase moment was underwhelming — customers were asked for $9.99
  without ever seeing what the report gives them. index.html now shows a
  clearly-labeled fictional SAMPLE report (confirmed findings, possible
  leads, and prioritized "Recommended next actions" using the
  investigation engine's real recommendation wording) immediately before
  the buy buttons, in both the lost-Bitcoin assessment results and the
  Wallet Report section. Deployed via GitHub commit 9facf52; verified
  live on lostbitcoin.org.

## 2026-11-12 (afternoon) — First Railway build failed; Dockerfile fixed

- First deploy attempt failed at "Build image" with "The Dockerfile
  failed validation." Cause: the `VOLUME ["/data"]` instruction —
  Railway's builder rejects Dockerfile-declared volumes; volumes are
  attached in the Railway dashboard instead. Removed the instruction
  (comment in the Dockerfile explains), deploy bundle rebuilt and
  verified to contain no VOLUME instruction. Founder applies the same
  one-line deletion in GitHub to trigger the rebuild.

## 2026-11-12 (afternoon) — Railway chosen; deploy bundle built

- Founder decision: **Railway** for hosting (Fly.io remains the checked
  fallback; decision + conditions logged in FOUNDER_DECISIONS.md).
- Generated the production `LOST_BITCOIN_SECRET` and stored it in the
  goal's hidden files (0600) — it gets entered only as a Railway env
  var at deploy time, never via chat.
- Built `lost-bitcoin-railway-deploy-2026-11-12.zip` (36 files: app,
  site, Dockerfile, railway.json, scripts; no tests/caches/data) in the
  goal's files, and smoke-tested the bundle itself: boots with deploy
  env vars, health endpoint OK, homepage serves.

## 2026-11-12 (afternoon) — Stripe connected; catalogue products created

- Founder connected Stripe to Muse (OAuth). The connected account is
  his sandbox, "Project Lost Bitcoin sandbox" (livemode: false) — the
  right environment for test-mode checkout verification.
- Created the three catalogue products in the sandbox:
  Investigation Report `prod_VcLHCFWh1IubZv` ($9.99),
  AI Guided Next Steps `prod_VcLHV3tsGVLWEa` ($6.99),
  Wallet Report `prod_VcLH73zkbFZcag` ($4.99 first / $1.99 extra address).
  No tax code set — GST/HST treatment stays an open founder/accountant
  question, deliberately untouched.
- `payments.py`: checkout now attaches to the catalogue product when
  `STRIPE_PRODUCT_*` env vars are set (per environment), instead of
  creating a throwaway product per sale; inline product name remains
  the fallback. New test covers both paths — 36/36 tests pass.

## 2026-11-12 (afternoon) — Deployment preparation

- Founder completed Stripe setup (account activated, bank linked); chose
  prebuilt hosted Checkout, full-page mode — matches the built integration.
- `app.py`: bind address now from `HOST` env (default 127.0.0.1 for local
  review; hosts set 0.0.0.0), reports dir overridable via
  `LOST_BITCOIN_REPORTS_DIR`, created at startup if missing.
- Added `Dockerfile`, `.dockerignore`, `railway.json` (health check
  `/api/health`), `fly.toml` (fallback host, /data volume, yyz),
  `scripts/backup_db.sh` (SQLite online backup, keeps 14), `DEPLOY.md`
  (env-var checklist, Namecheap DNS steps, test-mode go-live sequence).
- Verified: 35/35 unit/API tests pass; deploy-config smoke test booted
  with HOST/PORT/DB/reports env vars against a scratch volume — health
  and pricing endpoints correct, backup script produced a valid copy.
- Domain check: lostbitcoin.org DNS is at Namecheap (registrar-servers
  nameservers), currently on Namecheap's parking page; DNS records for
  the chosen host get added there at deploy time.

## 2026-11-12 — Audit + Priority 1 fixes + Priority 2 controller (Muse, technical lead)

### Audit findings
- All main scripts pass Python syntax. Three old pre-repair backup snapshots in the ZIP fail syntax (IndentationError/SyntaxError) — expected, they predate their fixes; moved to `backups_archive/`, preserved.
- `master_investigation_record.py` (1,286 lines) is sound overall: 10 tables, FK integrity, email/duplicate/ownership validations as described in the handover.
- Issues found in the master record:
  1. `save_answer`, `save_discovery`, `save_report` did not verify the investigation exists (inconsistent raw FK errors instead of a clear ValueError).
  2. `save_evidence` only validated the investigation indirectly via a discovery.
  3. `save_purchase` did not verify the customer exists when no investigation was attached, and had no duplicate protection on `payment_provider_reference` (needed for safe Stripe webhook handling).
  4. `save_bitcoin_address` accepted any non-empty string — no format/checksum validation.
  5. No guard against a customer pasting a seed phrase/private key into an answer field.
  6. `rows_to_dictionaries` defined twice; `import uuid` mid-file; DB path hard-coded (untestable); no WAL/busy timeout.
- Five CLI tools duplicate the same Blockstream API calls; all are interactive `input()` scripts, none return structured data — unsuitable as-is for a backend.
- `index.html` showed a stale **$6.99** price conflicting with approved $9.99 pricing.

### Fixes applied to `master_investigation_record.py` (original preserved in ../backups/)
- Investigation-existence validation in save_answer / save_discovery / save_evidence / save_report; customer-existence + duplicate-payment-reference validation in save_purchase.
- Real Bitcoin address format validation on save (new `bitcoin_address_validation.py`).
- Seed-phrase / WIF private-key refusal in save_answer (`contains_sensitive_secret`).
- Duplicate function removed, imports tidied, DB path configurable (`LOST_BITCOIN_DB` / `set_database_path`), WAL + busy_timeout enabled.

### New modules
- `blockchain_provider.py`, `investigation_controller.py`, `report_generator.py` (see README).
- `tests/test_all.py` — 21 tests, all passing. Live smoke test against Blockstream for the Genesis address passed end-to-end (real balance/tx count returned, Genesis unspendable warning recorded as CONFIRMED evidence).

### Website
- `index.html` prototype price corrected to $9.99 with approved product wording.

### Not done yet (next priorities)
- Priority 3: backend + website connection, passwordless email sign-in, customer resume in the UI.
- Priority 4: Stripe test-mode checkout + webhook verification.
- Priority 6: terms/privacy/refund policy, private beta.

## 2026-11-12 (later) — Pricing correction from Mark
Mark clarified there are THREE products, and the website's $6.99 was never stale:
- Investigation Report: $9.99 (free initial assessment first; charged when a credible lead is found)
- AI Guided Next Steps (AI chat bot walkthrough of proposed next steps): $6.99
- Wallet Report: $4.99 first address + $1.99 each additional
The earlier dev-copy change of index.html $6.99 → $9.99 was wrong and has been reverted; the page now labels all three products distinctly. Controller now exposes `investigation_report_offer_cents` (999) and `ai_walkthrough_offer_cents` (699) alongside the wallet-report pricing. Tests updated (22 passing).

## 2026-11-12 — Priority 3: website connected to backend
- Full backup before changes: `../backups/full-backup-20261112_074012.zip` (77 files, sha256 2b3adbb4…).
- `AUDIT.md`: file-by-file verdicts for every Python file and the website (keep / absorb / retire / park).
- `PLAN.md`: prioritized plan — P4 Stripe test mode, P5 report delivery + AI walkthrough, P6 launch prep; three founder decisions listed, none blocking.
- NEW `app.py`: zero-dependency (stdlib) web backend. Endpoints: /api/start, /api/resume, /api/answer, /api/address, /api/run, /api/investigation, /api/report, /api/pricing, /api/health. Signed expiring resume tokens with per-customer ownership checks (403 for someone else's investigation), body-size limit, throttling on identity endpoints, security headers. Production note in code: tokens must move to emailed magic links once an email provider is chosen.
- `index.html` connected: two starting points on the homepage, name/email start form, questionnaire answers save to the server as they're given (seed-phrase refusal surfaces to the customer), full Bitcoin-address flow with live results and correct Wallet Report pricing, resume-by-email restoring saved answers, preliminary assessment + the $9.99 / $6.99 offers shown from the server's own assessment. Opening the file without the server still works in a clearly-labelled unsaved demo mode.
- Tests: 29 passing (22 unit/controller + 7 API), including auth/ownership, duplicate-start resume, address validation and seed-phrase refusal through the real HTTP API.

## 2026-11-12 — Finish-line session (while Mark at work)
### Testing at scale (new)
- NEW `tests/e2e_random_customers.py`: randomized full-journey tester (random emails/names/answers, both starting points, resume, cross-customer attacks, seed phrases, XSS payloads, duplicate/invalid addresses, double runs, checkout, walkthrough). Baseline run: 78 failures — found real bugs below.
- BUG FIXED (all journeys): investigation runs were not idempotent — every re-run duplicated discoveries/evidence/recommendations in the customer's record. Controller now dedupes by existing content; re-runs refresh the view without duplicating the record.
- BUG FIXED: adding the same address twice returned HTTP 500. Now a friendly "already saved" 400 (record-level check + API backstop).
- BUG FOUND BY SCALE + FIXED: identity rate limit (30/hr per IP) locked out legitimate customers sharing one NAT IP and broke journeys at ~#38. Raised to 120/hr (env-configurable).
- SECURITY FIXED: questionnaire answers were rendered into the report page unescaped (stored-XSS via a crafted text answer). All user-derived rendering now escaped, including walkthrough chat.
- UX FIXED: resume dumped completed-or-not customers onto the report page; now resumes at the first unanswered question. Enter key now submits text answers / resume / address / walkthrough inputs; inputs autofocus.
### Colours (Mark disliked the old cold blue-grey)
- Researched 2026 trends (Pantone COTY Cloud Dancer warm off-white #F0EEE9; WGSN/Coloro COTY Transformative Teal #0F5C63; fintech guidance: deep anchor + gold accent sparingly, never gold text on white).
- New palette: Cloud Dancer page base, warm-white cards, deep teal header/buttons (white text, ~7.5:1), solar amber #E8A838 reserved for logo/progress/badges with dark text. Favicon added.
### Priority 4 — Payments (prepared + reviewable)
- NEW `payments.py`: Stripe Checkout Session creation when STRIPE_SECRET_KEY is set; webhook signature verification (stdlib HMAC) with duplicate-delivery safety via the record's payment-reference protection; reports gated server-side (HTTP 402 until purchased). Without a Stripe key, a clearly-labelled DEMO checkout exercises the identical flow and disables itself once Stripe is configured. Founder action remaining: create Stripe account + paste keys.
### Priority 5 — AI Guided Next Steps ($6.99)
- NEW `walkthrough.py` + chat UI: deterministic, record-grounded walkthrough (next-step coaching, step lists, confirmed-evidence summaries, pricing, honest no-guarantee answers, seed-phrase refusal + safety warning, customer updates saved as discoveries). Gated behind the $6.99 purchase.
### Priority 6 — drafts
- `privacy.html` / `terms.html`: plain-English drafts (products/prices, no-guarantee, refund policy, never-collect-secrets) linked from the footer, banner-marked DRAFT — not legal advice.
### Final verification
- Unit/API: 31/31 passing. E2E: 3 final clean runs × 60 journeys = 180 journeys, 3,286 checks, 0 failures (results in tests/e2e_results_run{1,2,3}.json).
- Live smoke test (real Blockstream, real server): address → run → $4.99 demo checkout → paid report generated containing the Genesis unspendable warning; new palette and legal pages served correctly.

## 2026-11-12 — Stripe setup started (Mark: "starting with the first step")
- Stripe connector (official MCP, OAuth) checked: not yet connected; connect link given to Mark. No API keys in chat — ever.
- `STRIPE_PLAN.md`: tailored integration plan for the business + review of the existing integration.
- payments.py best-practice fixes: deterministic Idempotency-Key on Checkout creation; customer email prefilled (passed from the record via app.py); success_url now carries {CHECKOUT_SESSION_ID}; metadata mirrored onto the PaymentIntent; session-form building extracted to a pure, tested function. Tests: 35/35 unit+API, plus a 30-journey E2E regression.

## 2026-11-13 — Guides section built (local, not yet deployed)
- New guides.py: public /guides index + article pages (navy/gold), Article+FAQ JSON-LD, CTA funnel, seeded with the two drafted guides (wallet.dat password; deceased spouse/parent for executors).
- app.py routes /guides and /guides/<slug> (404 for unknown), sitemap includes /guides + posts; homepage footer links Guides.
- 48/48 tests pass (new test_guides_routes). Awaiting Mark approval of the blog direction before deploy.
