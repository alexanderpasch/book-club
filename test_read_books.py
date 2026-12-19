"""The History bookcase ("books we have read") is edited from the Admin tab.

Run with:  python3 -m unittest test_read_books -v
Alexander, 2026-12-19: let the admin page edit the books and dates in the book
history, and fix six dates. Uses a throwaway SQLite file, never the real one.
"""

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request

_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_read_books.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PASSWORD = "read-test-pw"


class CorrectedDatesTest(unittest.TestCase):
    def test_the_six_dates_alexander_gave(self):
        when = {b["title"]: " ".join(b["reading"]) for b in database.READ_BOOKS}
        self.assertEqual(when["The Metaphysical Club"], "November \u2013 December 2026")
        self.assertEqual(when["Americanos"], "October 2026")
        self.assertEqual(when["Everything Is Tuberculosis"], "September 2026")
        self.assertEqual(when["The Radicalism of the American Revolution"], "June \u2013 August 2026")
        self.assertEqual(when["Orbital"], "May 2026")
        self.assertEqual(when["Sapiens"], "January \u2013 April 2026")

    def test_each_month_matches_its_dates(self):
        for b in database.READ_BOOKS:
            if b.get("month"):
                self.assertEqual(database.reading_month(b["reading"]), b["month"], b["title"])


class ReadingTextTest(unittest.TestCase):
    def test_lines(self):
        self.assertEqual(database.reading_lines("June-August 2026"), ["June \u2013", "August 2026"])
        self.assertEqual(database.reading_lines(" June \u2014 August  2026 "), ["June \u2013", "August 2026"])
        self.assertEqual(database.reading_lines("Fall 2024 \u2013 Spring 2025"), ["Fall 2024 \u2013", "Spring 2025"])
        self.assertEqual(database.reading_lines("May 2026"), ["May", "2026"])
        self.assertEqual(database.reading_lines("2026"), ["2026"])
        self.assertEqual(database.reading_lines(""), [])

    def test_month(self):
        self.assertEqual(database.reading_month(["June \u2013", "August 2026"]), "2026-06")
        self.assertEqual(database.reading_month(["Dec 2025 \u2013", "Jan 2026"]), "2025-12")
        self.assertIsNone(database.reading_month(["Fall 2024 \u2013", "Spring 2025"]))
        self.assertIsNone(database.reading_month(["May"]))


class ReadListRouteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["BALLOT_PASSWORD"] = PASSWORD
        import importlib
        import main
        cls.main = importlib.reload(main)
        from fastapi.testclient import TestClient
        cls.client = TestClient(cls.main.app)

    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def _read(self):
        return self.client.get("/vote/history").json()["read"]

    def test_starts_from_the_built_in_list(self):
        self.assertEqual([b["title"] for b in self._read()], [b["title"] for b in database.READ_BOOKS])

    def test_admin_saves_titles_dates_and_order(self):
        read = self._read()
        books = [dict(b, reading=" ".join(b["reading"])) for b in read]
        books[0]["reading"] = "Spring - Summer 2024"
        books.reverse()
        books.append({"title": "  A New   Book ", "author": "Someone", "reading": "January-February 2027", "year": "2020", "pages": "300"})
        r = self.client.put("/vote/read-books", params={"password": PASSWORD}, json={"books": books})
        self.assertEqual(r.status_code, 200)
        after = self._read()
        self.assertEqual(after[0]["title"], "The Metaphysical Club")
        self.assertEqual(after[-2]["title"], "The Power Broker")
        self.assertEqual(after[-2]["reading"], ["Spring \u2013", "Summer 2024"])
        self.assertEqual(after[-2]["spine"]["bg"], "#f4efe6", "the spine look is kept")
        new = after[-1]
        self.assertEqual((new["title"], new["year"], new["pages"], new["month"]), ("A New Book", 2020, 300, "2027-01"))

    def test_removing_a_book_and_skipping_blank_rows(self):
        books = [b for b in self._read() if b["title"] != "Working"] + [{"title": "", "author": ""}]
        self.client.put("/vote/read-books", params={"password": PASSWORD}, json={"books": books})
        titles = [b["title"] for b in self._read()]
        self.assertNotIn("Working", titles)
        self.assertEqual(len(titles), len(database.READ_BOOKS) - 1)

    def test_wrong_password_changes_nothing(self):
        r = self.client.put("/vote/read-books", params={"password": "nope"}, json={"books": []})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(len(self._read()), len(database.READ_BOOKS))

    def test_spine_colours_must_be_hex(self):
        books = [{"title": "X", "spine": {"bg": "red;background:url(x)", "ink": "#fff", "type": "serif"}}]
        self.client.put("/vote/read-books", params={"password": PASSWORD}, json={"books": books})
        self.assertEqual(self._read()[0]["spine"], {"ink": "#fff", "type": "serif"})

    def test_edited_month_dates_old_rounds(self):
        db = database.SessionLocal()
        db.add(database.VoteRound(winner="Orbital (2023)", total_ballots=5, snapshot="{}"))
        db.commit(); db.close()
        books = [dict(b, reading=" ".join(b["reading"])) for b in self._read()]
        for b in books:
            if b["title"] == "Orbital":
                b["reading"] = "July 2026"
        self.client.put("/vote/read-books", params={"password": PASSWORD}, json={"books": books})
        self.assertEqual(database.get_rounds()[0]["month"], "2026-07")


def _playwright_ok() -> bool:
    if not shutil.which("node"):
        return False
    probe = "require('fs').accessSync(require('playwright').chromium.executablePath())"
    return subprocess.run(["node", "-e", probe], capture_output=True).returncode == 0


@unittest.skipUnless(_playwright_ok(), "Node, Playwright and its Chromium are needed for the rendered-page check")
class AdminEditsReadListInBrowserTest(unittest.TestCase):
    def _serve(self):
        tmp = tempfile.mkdtemp()
        env = dict(os.environ, BOOK_CLUB_DB_PATH=os.path.join(tmp, "ui.db"), BALLOT_PASSWORD=PASSWORD)
        env.pop("DATABASE_URL", None)
        subprocess.run([sys.executable, "-c", "import database; database.init_db()"], cwd=HERE, env=env, check=True, capture_output=True)
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        server = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "main:app", "--port", str(port)],
            cwd=HERE, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        self.addCleanup(lambda: (server.terminate(), server.wait(timeout=10)))
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=1)
                break
            except Exception:
                time.sleep(0.1)
        return port

    def _run(self, width):
        port = self._serve()
        out = subprocess.run(
            ["node", os.path.join(HERE, "ui", "admin_read.js"), f"http://127.0.0.1:{port}/vote", PASSWORD, str(width)],
            capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout.strip().splitlines()[-1])

    def _check(self, r):
        n = len(database.READ_BOOKS)
        self.assertEqual(r["errors"], [], "no script errors")
        self.assertEqual(r["rowsBefore"], n, "one row per read book")
        self.assertTrue(r["firstWhen"], "the dates are filled in")
        self.assertTrue(r["rowFitsScreen"], "the row stays inside the screen")
        self.assertTrue(all(w >= 60 for w in r["fieldWidths"]), r["fieldWidths"])
        self.assertEqual(r["topAfterMove"], "The Metaphysical Club", "the arrows move a book")
        self.assertEqual(r["status"], "Saved")
        self.assertEqual(r["rowsAfter"], n + 1)
        # The bookcase shows newest on top: the added book, then the rest reversed.
        self.assertEqual(r["shelfTitles"][0], "A Newly Added Book")
        self.assertEqual(r["shelfTitles"][-1], "The Metaphysical Club", "moved to oldest")
        self.assertEqual(r["shelfWhen"][0], "January 2027")
        self.assertEqual(r["shelfWhen"][-1], "November \u2013 December 2026")

    def test_desktop(self):
        self._check(self._run(1366))

    def test_phone(self):
        self._check(self._run(390))


if __name__ == "__main__":
    unittest.main()
