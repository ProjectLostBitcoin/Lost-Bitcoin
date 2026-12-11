"""Watch-only monitor tests — fictional data only, no network.

All blockchain/price lookups are stubbed through the injected
fetchers; the module under test never touches the network. The
store uses a throwaway temp database per test.
Run: python3 -m unittest discover -s tests
"""
import os
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["LOST_BITCOIN_SECRET"] = "test-secret"

import blockchain_provider
import master_investigation_record as record
import watch_monitor as wm

GENESIS = "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
LEGACY = "1BoatSLRHtKNngkdXEeobR76b53LETtpyT"
BECH32 = "bc1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4"
SEED_PHRASE = ("abandon abandon abandon abandon abandon abandon abandon "
               "abandon abandon abandon abandon about")
EMAIL = "watcher@example.com"


def _info(balance_sats, tx_count=3, latest_ts=None):
    return {
        "address": GENESIS,
        "tx_count": tx_count,
        "received_satoshis": balance_sats + 100_000_000,
        "sent_satoshis": 100_000_000,
        "balance_satoshis": balance_sats,
        "unconfirmed_satoshis": 0,
        "latest_confirmed_timestamp": latest_ts,
        "source": "blockstream.info",
    }


class WatchDbTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        record.set_database_path(Path(self.tmp.name) / "watch.db")
        record.initialize_database()

    def tearDown(self):
        self.tmp.cleanup()


class TestAddWatch(WatchDbTestCase):
    def test_add_and_list(self):
        w = wm.add_watch(EMAIL, GENESIS, "Dad's wallet")
        self.assertTrue(w["active"])
        self.assertFalse(w["already_watching"])
        self.assertEqual(w["label"], "Dad's wallet")
        watches = wm.list_watches(EMAIL)
        self.assertEqual(len(watches), 1)
        self.assertEqual(watches[0]["address"], GENESIS)

    def test_add_is_idempotent(self):
        wm.add_watch(EMAIL, GENESIS)
        again = wm.add_watch(EMAIL, GENESIS)
        self.assertTrue(again["already_watching"])
        self.assertEqual(len(wm.list_watches(EMAIL)), 1)

    def test_rejects_seed_phrase_with_protective_message(self):
        with self.assertRaises(ValueError) as ctx:
            wm.add_watch(EMAIL, SEED_PHRASE)
        self.assertIn("seed phrase", str(ctx.exception))
        self.assertIn("never asks", str(ctx.exception))
        self.assertEqual(wm.list_watches(EMAIL), [])

    def test_rejects_bad_email_and_bad_address(self):
        with self.assertRaises(ValueError):
            wm.add_watch("not-an-email", GENESIS)
        with self.assertRaises(ValueError):
            wm.add_watch(EMAIL, "not-an-address")
        with self.assertRaises(ValueError):
            wm.add_watch(EMAIL, "")

    def test_watch_limit(self):
        wm.MAX_WATCHES_PER_SUBSCRIBER = 2
        try:
            wm.add_watch(EMAIL, GENESIS)
            wm.add_watch(EMAIL, LEGACY)
            with self.assertRaises(ValueError):
                wm.add_watch(EMAIL, BECH32)
        finally:
            wm.MAX_WATCHES_PER_SUBSCRIBER = 25

    def test_remove_watch(self):
        wm.add_watch(EMAIL, GENESIS)
        self.assertTrue(wm.remove_watch(EMAIL, GENESIS))
        self.assertEqual(wm.list_watches(EMAIL), [])
        self.assertFalse(wm.remove_watch(EMAIL, GENESIS))

    def test_rewatch_after_remove(self):
        wm.add_watch(EMAIL, GENESIS)
        wm.remove_watch(EMAIL, GENESIS)
        again = wm.add_watch(EMAIL, GENESIS, "back again")
        self.assertFalse(again["already_watching"])
        self.assertEqual(len(wm.list_watches(EMAIL)), 1)


class TestPrice(WatchDbTestCase):
    def test_price_constants_unconfirmed(self):
        # $50/year CAD, confirmed by Mark 2026-12-08.
        self.assertEqual(wm.MONITOR_PRICE_CENTS, 5000)
        self.assertEqual(wm.MONITOR_CURRENCY, "cad")
        self.assertEqual(wm.price_label(), "$50 CAD per year")


class TestSnapshot(WatchDbTestCase):
    def _fns(self, balance_sats, price_cad=60000.0):
        def info_fn(addr):
            return dict(_info(balance_sats), address=addr)

        return {
            "address_info_fn": info_fn,
            "balance_on_date_fn": lambda a, d: balance_sats,
            "price_fn": lambda d: {"cad": price_cad, "usd": 45000.0,
                                   "source": "test"},
        }

    def test_snapshot_uses_valuation_pack(self):
        snap = wm.snapshot_address(
            GENESIS, date(2026, 10, 31), **self._fns(200_000_000))
        self.assertEqual(snap["balance_satoshis"], 200_000_000)
        self.assertEqual(snap["cad_value"], 120000.0)
        self.assertEqual(snap["price_cad_per_btc"], 60000.0)
        self.assertEqual(snap["tx_count"], 3)
        self.assertEqual(snap["month"], "2026-10")
        self.assertIsNone(snap["note"])

    def test_snapshot_unreadable_leaves_figures_out(self):
        def info_fn(addr):
            raise blockchain_provider.BlockchainUnavailable("down")

        snap = wm.snapshot_address(
            GENESIS, date(2026, 10, 31), address_info_fn=info_fn,
            balance_on_date_fn=lambda a, d: 0,
            price_fn=lambda d: {"cad": 60000.0})
        self.assertIsNone(snap["balance_satoshis"])
        self.assertIsNone(snap["cad_value"])
        self.assertIsNotNone(snap["note"])
        self.assertIn("never estimated", snap["note"])

    def test_snapshot_prices_balance_when_date_value_missing(self):
        # Balance-on-date unreadable (busy history) but balance now
        # is known: the snapshot still values the current balance
        # at today's published price instead of leaving it blank.
        def info_fn(addr):
            return dict(_info(100_000_000), address=addr)

        def balance_fn(addr, day):
            raise blockchain_provider.BlockchainUnavailable("too long")

        snap = wm.snapshot_address(
            GENESIS, date(2026, 10, 31), address_info_fn=info_fn,
            balance_on_date_fn=balance_fn,
            price_fn=lambda d: {"cad": 60000.0})
        self.assertEqual(snap["balance_satoshis"], 100_000_000)
        self.assertEqual(snap["cad_value"], 60000.0)


class TestDiff(unittest.TestCase):
    def _snap(self, balance, tx_count=3):
        return {"balance_satoshis": balance, "tx_count": tx_count,
                "cad_value": None, "price_cad_per_btc": None,
                "latest_activity": None}

    def test_diff_kinds(self):
        self.assertEqual(wm.diff_snapshots(None, self._snap(1))[0],
                         "first_snapshot")
        self.assertEqual(
            wm.diff_snapshots(self._snap(100), self._snap(150))[0],
            "coins_in")
        self.assertEqual(
            wm.diff_snapshots(self._snap(100), self._snap(150))[1], 50)
        self.assertEqual(
            wm.diff_snapshots(self._snap(100), self._snap(50))[0],
            "coins_out")
        self.assertEqual(
            wm.diff_snapshots(self._snap(100), self._snap(100))[0],
            "no_change")
        self.assertEqual(
            wm.diff_snapshots(self._snap(100, 3), self._snap(100, 5))[0],
            "activity_no_net_change")
        self.assertEqual(
            wm.diff_snapshots(self._snap(100),
                              self._snap(None))[0], "unreadable")


class TestMonthlyCheck(WatchDbTestCase):
    def _run(self, month, check_day, balance_sats, tx_count=3,
             price_cad=60000.0):
        state = {"balance": balance_sats}

        def info_fn(addr):
            return dict(_info(state["balance"], tx_count), address=addr)

        summary = wm.run_monthly_check(
            month, check_day,
            address_info_fn=info_fn,
            balance_on_date_fn=lambda a, d: state["balance"],
            price_fn=lambda d: {"cad": price_cad, "usd": 45000.0,
                                "source": "test"})
        return summary

    def test_first_check_queues_watch_started(self):
        wm.add_watch(EMAIL, GENESIS, "Dad's wallet")
        summary = self._run("2026-10", date(2026, 10, 31), 100_000_000)
        self.assertEqual(summary["snapshots"], 1)
        self.assertEqual(summary["alerts_queued"], 1)
        queued = wm.list_queued_alerts()
        self.assertEqual(len(queued), 1)
        self.assertEqual(queued[0]["kind"], "watch_started")
        self.assertEqual(queued[0]["email"], EMAIL)
        self.assertIn("watching", queued[0]["subject"].lower())
        self.assertIn("never ask for seed phrases",
                      queued[0]["body"])

    def test_second_check_queues_coins_in_alert(self):
        wm.add_watch(EMAIL, GENESIS)
        self._run("2026-10", date(2026, 10, 31), 100_000_000)
        summary = self._run("2026-11", date(2026, 11, 30), 150_000_000)
        self.assertEqual(summary["alerts_queued"], 1)
        queued = wm.list_queued_alerts()
        kinds = [a["kind"] for a in queued]
        self.assertEqual(kinds, ["watch_started", "coins_in"])
        alert = queued[1]
        self.assertIn("0.5 BTC", alert["body"])
        self.assertIn("arrived", alert["body"])
        self.assertIn("does not say who moved", alert["body"])
        self.assertNotIn("guaranteed", alert["body"].lower())

    def test_coins_out_alert(self):
        wm.add_watch(EMAIL, GENESIS)
        self._run("2026-10", date(2026, 10, 31), 100_000_000)
        self._run("2026-11", date(2026, 11, 30), 20_000_000)
        kinds = [a["kind"] for a in wm.list_queued_alerts()]
        self.assertEqual(kinds, ["watch_started", "coins_out"])

    def test_no_alert_when_nothing_changed(self):
        wm.add_watch(EMAIL, GENESIS)
        self._run("2026-10", date(2026, 10, 31), 100_000_000)
        summary = self._run("2026-11", date(2026, 11, 30), 100_000_000)
        self.assertEqual(summary["alerts_queued"], 0)
        self.assertEqual(len(wm.list_queued_alerts()), 1)

    def test_monthly_check_is_idempotent(self):
        wm.add_watch(EMAIL, GENESIS)
        first = self._run("2026-10", date(2026, 10, 31), 100_000_000)
        second = self._run("2026-10", date(2026, 10, 31), 150_000_000)
        self.assertEqual(first["snapshots"], 1)
        self.assertEqual(second["snapshots"], 0)
        self.assertEqual(second["skipped"], 1)
        self.assertEqual(len(wm.list_queued_alerts()), 1)

    def test_unreadable_month_records_no_alert(self):
        wm.add_watch(EMAIL, GENESIS)
        self._run("2026-10", date(2026, 10, 31), 100_000_000)

        def info_fn(addr):
            raise blockchain_provider.BlockchainUnavailable("down")

        summary = wm.run_monthly_check(
            "2026-11", date(2026, 11, 30),
            address_info_fn=info_fn,
            balance_on_date_fn=lambda a, d: 0,
            price_fn=lambda d: {"cad": 60000.0})
        self.assertEqual(summary["unreadable"], 1)
        self.assertEqual(summary["alerts_queued"], 0)
        self.assertEqual(len(wm.list_queued_alerts()), 1)

    def test_removed_watch_is_not_checked(self):
        wm.add_watch(EMAIL, GENESIS)
        wm.remove_watch(EMAIL, GENESIS)
        summary = self._run("2026-10", date(2026, 10, 31), 100_000_000)
        self.assertEqual(summary["checked"], 0)
        self.assertEqual(summary["snapshots"], 0)


class TestSendHook(WatchDbTestCase):
    def _queue_one(self):
        wm.add_watch(EMAIL, GENESIS)
        state = {"balance": 100_000_000}

        def info_fn(addr):
            return dict(_info(state["balance"]), address=addr)

        wm.run_monthly_check(
            "2026-10", date(2026, 10, 31),
            address_info_fn=info_fn,
            balance_on_date_fn=lambda a, d: state["balance"],
            price_fn=lambda d: {"cad": 60000.0, "source": "test"})

    def test_no_sender_means_nothing_sent(self):
        self._queue_one()
        sent, failed, queued = wm.send_queued_alerts()
        self.assertEqual((sent, failed, queued), (0, 0, 1))
        self.assertEqual(len(wm.list_queued_alerts()), 1)

    def test_send_fn_marks_sent(self):
        self._queue_one()
        delivered = []

        def fake_send(email, subject, body):
            delivered.append((email, subject))

        sent, failed, queued = wm.send_queued_alerts(fake_send)
        self.assertEqual((sent, failed, queued), (1, 0, 0))
        self.assertEqual(len(delivered), 1)
        self.assertEqual(delivered[0][0], EMAIL)
        self.assertEqual(wm.list_queued_alerts(), [])

    def test_failed_send_stays_queued(self):
        self._queue_one()

        def failing_send(email, subject, body):
            raise RuntimeError("resend down")

        sent, failed, queued = wm.send_queued_alerts(failing_send)
        self.assertEqual((sent, failed, queued), (0, 1, 1))
        self.assertEqual(len(wm.list_queued_alerts()), 1)


class TestResendSender(WatchDbTestCase):
    def _queue_one(self):
        wm.add_watch(EMAIL, GENESIS)
        state = {"balance": 100_000_000}

        def info_fn(addr):
            return dict(_info(state["balance"]), address=addr)

        wm.run_monthly_check(
            "2026-10", date(2026, 10, 31),
            address_info_fn=info_fn,
            balance_on_date_fn=lambda a, d: state["balance"],
            price_fn=lambda d: {"cad": 60000.0, "source": "test"})

    def _no_key(self):
        env = mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("RESEND_API_KEY", None)

    def test_sender_needs_api_key(self):
        self._no_key()
        calls = []

        def fake_post(url, payload, key):
            calls.append((url, payload, key))
            return 200, {"id": "re_never"}

        with self.assertRaisesRegex(RuntimeError, "RESEND_API_KEY"):
            wm.send_alert_email_resend(
                EMAIL, "Subject", "Body", _post=fake_post)
        self.assertEqual(calls, [])

    def test_sender_posts_expected_payload(self):
        calls = []

        def fake_post(url, payload, key):
            calls.append((url, payload, key))
            return 200, {"id": "re_msg_1"}

        message_id = wm.send_alert_email_resend(
            EMAIL, "Watching", "Something moved.",
            api_key="re_test_123", _post=fake_post)
        self.assertEqual(message_id, "re_msg_1")
        self.assertEqual(len(calls), 1)
        url, payload, key = calls[0]
        self.assertEqual(url, wm.RESEND_API_URL)
        self.assertEqual(payload["from"], "hello@lostbitcoin.org")
        self.assertEqual(payload["to"], [EMAIL])
        self.assertEqual(payload["subject"], "Watching")
        self.assertEqual(payload["text"], "Something moved.")
        self.assertEqual(key, "re_test_123")

    def test_sender_reads_key_from_environment(self):
        seen = {}

        def fake_post(url, payload, key):
            seen["key"] = key
            return 200, {"id": "re_env_1"}

        with mock.patch.dict(os.environ,
                             {"RESEND_API_KEY": "re_env_key"}):
            wm.send_alert_email_resend(
                EMAIL, "Subject", "Body", _post=fake_post)
        self.assertEqual(seen["key"], "re_env_key")

    def test_sender_refusal_raises(self):
        def fake_post(url, payload, key):
            return 403, {"message": "Forbidden"}

        with self.assertRaisesRegex(RuntimeError, "403"):
            wm.send_alert_email_resend(
                EMAIL, "Subject", "Body",
                api_key="re_test_123", _post=fake_post)

    def test_sender_without_message_id_raises(self):
        def fake_post(url, payload, key):
            return 200, {}

        with self.assertRaisesRegex(RuntimeError, "message id"):
            wm.send_alert_email_resend(
                EMAIL, "Subject", "Body",
                api_key="re_test_123", _post=fake_post)

    def test_wrapper_sends_queued_via_resend(self):
        self._queue_one()
        calls = []

        def fake_post(url, payload, key):
            calls.append(payload)
            return 200, {"id": "re_sent_1"}

        with mock.patch.dict(os.environ, {"RESEND_API_KEY": "re_test"}):
            with mock.patch.object(wm, "_default_resend_post",
                                   fake_post):
                sent, failed, queued = wm.send_queued_alerts_resend()
        self.assertEqual((sent, failed, queued), (1, 0, 0))
        self.assertEqual(wm.list_queued_alerts(), [])
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["to"], [EMAIL])

    def test_wrapper_without_key_keeps_queued(self):
        self._queue_one()
        self._no_key()
        sent, failed, queued = wm.send_queued_alerts_resend()
        self.assertEqual((sent, failed, queued), (0, 1, 1))
        self.assertEqual(len(wm.list_queued_alerts()), 1)


if __name__ == "__main__":
    unittest.main()
