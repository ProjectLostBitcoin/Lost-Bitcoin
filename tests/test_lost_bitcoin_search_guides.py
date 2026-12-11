"""Tests for the two "lost bitcoin" search-targeted guides — fictional
data only, no network.

Covers guides.py entries `lost-bitcoin-wallet` (hub for the "lost
bitcoin wallet" query) and `lost-bitcoin-free` (free ways to check,
for the "lost bitcoin free" query): both render and appear in the
index, every internal guide link they cite resolves to a real guide,
the honesty lines hold (no recovery promises, never a seed-phrase
ask), and the free guide names the genuinely free options alongside
the paid prices, with no fake-free framing.
"""
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["LOST_BITCOIN_DB"] = str(Path(tempfile.mkdtemp()) / "search_guides_test.db")
os.environ["LOST_BITCOIN_SECRET"] = "test-secret"

import guides  # noqa: E402

NEW_SLUGS = ("lost-bitcoin-wallet", "lost-bitcoin-free")
LINK_RE = re.compile(r'href="/guides/([a-z0-9-]+)"')


class SearchGuideTests(unittest.TestCase):
    def test_both_guides_render_and_appear_in_index(self):
        index = guides.render_index()
        for slug in NEW_SLUGS:
            page = guides.render_post(slug)
            self.assertIsNotNone(page, slug)
            self.assertIn(slug, index, slug)
        self.assertIn("Lost Bitcoin Wallet", guides.render_post("lost-bitcoin-wallet"))
        self.assertIn("Free Ways to Check for Lost Bitcoin",
                      guides.render_post("lost-bitcoin-free"))

    def test_no_duplicate_slugs(self):
        slugs = [g["slug"] for g in guides.GUIDES]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_internal_guide_links_all_resolve(self):
        known = {g["slug"] for g in guides.GUIDES}
        for slug in NEW_SLUGS:
            entry = next(g for g in guides.GUIDES if g["slug"] == slug)
            for target in LINK_RE.findall(entry["body"]):
                self.assertIn(target, known,
                              f"{slug} links to missing guide {target}")
                self.assertIsNotNone(guides.render_post(target), target)

    def test_wallet_hub_links_the_key_situations(self):
        entry = next(g for g in guides.GUIDES
                     if g["slug"] == "lost-bitcoin-wallet")
        body = entry["body"]
        for target in ("wallet-dat-forgot-password",
                       "restored-bitcoin-wallet-shows-zero",
                       "bitcoin-wallet-recovery-without-seed-phrase",
                       "old-laptop-lost-bitcoin",
                       "remember-exchange-try-logging-in",
                       "bitcoin-address-balance-access",
                       "watch-only-bitcoin-monitor",
                       "when-we-refuse-your-money"):
            self.assertIn(f'href="/guides/{target}"', body, target)

    def test_honesty_lines(self):
        wallet = guides.render_post("lost-bitcoin-wallet")
        free = guides.render_post("lost-bitcoin-free")
        for page in (wallet, free):
            self.assertIn("seed phrase", page)
            self.assertIn("never ask", page.lower())
        # No recovery promises anywhere in either guide.
        self.assertIn("Recovery is never guaranteed", wallet)
        self.assertIn("none of them guarantees recovery", free)
        # "guaranteed recovery" as a promise never appears in the hub
        # guide (the FAQ's "guarantees recovery" is in a "no legitimate
        # service does this" sentence).
        self.assertNotIn("guaranteed recovery", wallet.lower())

    def test_free_guide_names_free_options_and_paid_prices(self):
        page = guides.render_post("lost-bitcoin-free")
        for free_option in ('href="/scam-check"',
                            'href="https://lostbitcoin.org/checklist"',
                            "free assessment",
                            "look an address up yourself"):
            self.assertIn(free_option, page, free_option)
        # Paid prices are named honestly, not hidden behind "free".
        for price in ("$9.99", "$4.99", "$1.99", "$6.99", "$50 CAD"):
            self.assertIn(price, page, price)
        self.assertIn("when-we-refuse-your-money", page)


if __name__ == "__main__":
    unittest.main()
