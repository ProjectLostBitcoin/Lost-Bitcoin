"""Free executor checklist page tests — fictional data only, no network.

Covers the standalone /checklist page and /checklist/download
(executor_checklist.py + app.py routes): the approved PDF is served
as a plain public file with no email gate and no payment, the page
points onward to the watch-only monitor, and the executor guides
link to the page. The checklist is a free public resource, so —
unlike the unlaunched /kit and /watch pages — it IS in the sitemap
and llms.txt, like /scam-check.
"""
import hashlib
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["LOST_BITCOIN_DB"] = str(Path(tempfile.mkdtemp()) / "checklist_test.db")
os.environ["LOST_BITCOIN_SECRET"] = "test-secret"

import app  # noqa: E402
import executor_checklist  # noqa: E402
import guides  # noqa: E402
import master_investigation_record as record  # noqa: E402

APPROVED_PDF = (Path(__file__).resolve().parent.parent.parent
                / "goals" / "lost-bitcoin-mvp-launch-first-10-paying-customers"
                / "files" / "estate-kit" / "free-executor-checklist.pdf")


def call(base, method, path, body=None):
    req = urllib.request.Request(base + path, method=method)
    try:
        with urllib.request.urlopen(req, data=body, timeout=10) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read()


class ChecklistUnitTests(unittest.TestCase):
    def test_pdf_is_the_approved_copy(self):
        self.assertTrue(executor_checklist.CHECKLIST_PDF_PATH.exists())
        served = executor_checklist.CHECKLIST_PDF_PATH.read_bytes()
        self.assertTrue(served.startswith(b"%PDF"))
        if APPROVED_PDF.exists():
            approved = APPROVED_PDF.read_bytes()
            self.assertEqual(
                hashlib.md5(served).hexdigest(),
                hashlib.md5(approved).hexdigest(),
                "served PDF must be the founder-approved render")

    def test_page_content_and_honesty_lines(self):
        page = executor_checklist.render_page()
        self.assertIn("/checklist/download", page)
        self.assertIn('href="/watch"', page)
        self.assertIn("Download the checklist", page)
        self.assertIn("not legal or tax advice", page)
        self.assertIn("seed phrase", page)
        self.assertIn("Free", page)
        self.assertNotIn("guarantee", page.lower())  # no recovery promises
        self.assertNotIn("enter your email", page.lower())  # no email gate
        # Free — no checkout or payment flow for the checklist itself
        # (the "$50 CAD a year" line is the monitor's price, named in
        # the pointer onward to /watch, which is correct).
        self.assertNotIn("checkout", page.lower())
        self.assertNotIn("/api/", page)

    def test_executor_guides_link_to_checklist(self):
        for slug in ("executor-bitcoin-first-steps",
                     "watch-only-bitcoin-monitor"):
            page = guides.render_post(slug)
            self.assertIsNotNone(page, slug)
            self.assertIn('href="https://lostbitcoin.org/checklist"',
                          page, slug)


class ChecklistApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.record.set_database_path(Path(tempfile.mkdtemp()) / "checklist_api.db")
        app.record.initialize_database()
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def test_checklist_page_live(self):
        status, _, page = call(self.base, "GET", "/checklist")
        self.assertEqual(status, 200)
        text = page.decode()
        self.assertIn("Executor's Checklist", text)
        self.assertIn("/checklist/download", text)
        self.assertIn('href="/watch"', text)

    def test_checklist_download_serves_the_pdf(self):
        status, headers, body = call(self.base, "GET", "/checklist/download")
        self.assertEqual(status, 200)
        self.assertEqual(headers.get_content_type(), "application/pdf")
        self.assertIn("attachment", headers.get("Content-Disposition", ""))
        self.assertIn(executor_checklist.CHECKLIST_PDF_FILENAME,
                      headers.get("Content-Disposition", ""))
        self.assertEqual(body, executor_checklist.CHECKLIST_PDF_PATH.read_bytes())

    def test_checklist_in_sitemap_and_llms(self):
        _, _, sitemap = call(self.base, "GET", "/sitemap.xml")
        self.assertIn("<loc>https://lostbitcoin.org/checklist</loc>",
                      sitemap.decode())
        _, _, llms = call(self.base, "GET", "/llms.txt")
        self.assertIn("https://lostbitcoin.org/checklist", llms.decode())

    def test_guide_pages_link_to_checklist_live(self):
        for slug in ("executor-bitcoin-first-steps",
                     "watch-only-bitcoin-monitor"):
            status, _, page = call(self.base, "GET", f"/guides/{slug}")
            self.assertEqual(status, 200, slug)
            self.assertIn("https://lostbitcoin.org/checklist",
                          page.decode(), slug)


if __name__ == "__main__":
    unittest.main()
