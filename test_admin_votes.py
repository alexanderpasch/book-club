"""Removing a vote from the Admin tab.

Run with:  python3 -m unittest test_admin_votes -v
The Dec 18 bookshop redesign dropped the Admin votes list and its delete
handler (and the Suggest tab's script with them), so the ✕ did nothing.
Uses a throwaway SQLite file, so it never touches the real database.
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
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_admin_votes.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TITLES = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
PASSWORD = "admin-test-pw"


def _scores(n):
    return {t: n for t in TITLES}


class DeleteBallotRouteTest(unittest.TestCase):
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
        for t in TITLES:
            database.add_book(t, "Author")
        database.upsert_book_vote("Ann", {"scores": _scores(1)})
        database.upsert_book_vote("Bob", {"scores": _scores(2)})

    def _voters(self):
        r = self.client.post("/vote/ballots", params={"password": PASSWORD})
        self.assertEqual(r.status_code, 200)
        return [b["voter"] for b in r.json()["ballots"]]

    def test_admin_removes_one_vote(self):
        r = self.client.delete("/vote/ballot/Ann", params={"password": PASSWORD})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self._voters(), ["Bob"])

    def test_wrong_password_keeps_the_vote(self):
        r = self.client.delete("/vote/ballot/Ann", params={"password": "nope"})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(self._voters(), ["Ann", "Bob"])

    def test_page_defines_what_the_admin_tab_calls(self):
        page = self.client.get("/vote").text
        for fn in ("function loadAdminBallots", "function loadSuggestions", ".ballot-delete-btn", "/vote/ballot/"):
            self.assertIn(fn, page)


def _playwright_ok() -> bool:
    if not shutil.which("node"):
        return False
    # Playwright can be installed without its browser; then skip rather than fail.
    probe = "require('fs').accessSync(require('playwright').chromium.executablePath())"
    return subprocess.run(["node", "-e", probe], capture_output=True).returncode == 0


@unittest.skipUnless(_playwright_ok(), "Node, Playwright and its Chromium are needed for the rendered-page check")
class AdminRemovesVoteInBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        env = dict(os.environ, BOOK_CLUB_DB_PATH=os.path.join(cls.tmp, "ui.db"), BALLOT_PASSWORD=PASSWORD)
        env.pop("DATABASE_URL", None)
        seed = (
            "import database, json\n"
            "database.init_db()\n"
            "titles = json.loads(%r)\n"
            "for t in titles: database.add_book(t, 'Author', description='About ' + t)\n"
            "database.upsert_book_vote('Ann', {'scores': {t: 1 for t in titles}})\n"
            "database.upsert_book_vote('Bob Remove-Me', {'scores': {t: 2 for t in titles}})\n"
        ) % json.dumps(TITLES)
        subprocess.run([sys.executable, "-c", seed], cwd=HERE, env=env, check=True, capture_output=True)
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            cls.port = s.getsockname()[1]
        cls.server = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "main:app", "--port", str(cls.port)],
            cwd=HERE, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{cls.port}/health", timeout=1)
                break
            except Exception:
                time.sleep(0.1)

    @classmethod
    def tearDownClass(cls):
        cls.server.terminate()
        cls.server.wait(timeout=10)

    def test_delete_button_removes_the_vote(self):
        out = subprocess.run(
            ["node", os.path.join(HERE, "ui", "admin_votes.js"), f"http://127.0.0.1:{self.port}/vote", PASSWORD, "Bob Remove-Me"],
            capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        r = json.loads(out.stdout.strip().splitlines()[-1])
        self.assertEqual(r["errors"], [], "no script errors on the Admin or Suggest tab")
        self.assertEqual(r["before"], ["Ann", "Bob Remove-Me"], "the Admin tab lists every vote")
        self.assertEqual(r["deleteButtons"], 2, "each vote has a remove button")
        self.assertTrue(any("Remove-Me" in d for d in r["dialogs"]), "it asks before removing")
        self.assertEqual(r["after"], ["Ann"], "and the vote is gone")


if __name__ == "__main__":
    unittest.main()
