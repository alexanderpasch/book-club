"""Admin security batch (Dec 29, 2026): the published default password is
gone, the voted-on-book deletion guard understands score ballots, the
public settings endpoint returns only the public keys, the one-shot seed
endpoint is deleted, note deletion accepts the admin password, book links
are scheme-checked, responses carry security headers, and failed admin
attempts are throttled.

Run with:  python3 -m unittest test_admin_security -v
Uses a throwaway SQLite file, so it never touches the real database.
"""

import importlib
import os
import tempfile
import unittest

_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_admin_security.db")
os.environ.pop("DATABASE_URL", None)
os.environ["BALLOT_PASSWORD"] = "test-admin-pw"

import database  # noqa: E402

PW = "test-admin-pw"
TITLES = ["Alpha", "Beta", "Gamma"]


def _fresh_main():
    import main
    return importlib.reload(main)


def _reset_db():
    database.Base.metadata.drop_all(bind=database.engine)
    database.init_db()


class _ClientCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["BALLOT_PASSWORD"] = PW
        cls.main = _fresh_main()
        from fastapi.testclient import TestClient
        cls.client = TestClient(cls.main.app)

    def setUp(self):
        _reset_db()
        self.main._admin_failures.clear()


class PasswordGateTest(_ClientCase):
    def test_wrong_password_is_refused(self):
        r = self.client.post("/vote/admin/check", params={"password": "wrong"})
        self.assertEqual(r.status_code, 403)

    def test_right_password_is_accepted(self):
        r = self.client.post("/vote/admin/check", params={"password": PW})
        self.assertEqual(r.status_code, 200)

    def test_ballot_export_uses_the_same_gate(self):
        r = self.client.post("/vote/ballots", params={"password": "wrong"})
        self.assertEqual(r.status_code, 403)
        r = self.client.post("/vote/ballots", params={"password": PW})
        self.assertEqual(r.status_code, 200)


class UnsetPasswordTest(unittest.TestCase):
    """No BALLOT_PASSWORD in the environment: admin fails closed, the
    public site keeps working (the app must not crash at startup)."""

    @classmethod
    def setUpClass(cls):
        os.environ.pop("BALLOT_PASSWORD", None)
        cls.main = _fresh_main()
        from fastapi.testclient import TestClient
        cls.client = TestClient(cls.main.app)

    @classmethod
    def tearDownClass(cls):
        os.environ["BALLOT_PASSWORD"] = PW
        _fresh_main()

    def setUp(self):
        _reset_db()
        self.main._admin_failures.clear()

    def test_no_password_is_configured(self):
        self.assertEqual(self.main.BALLOT_PASSWORD, "")

    def test_admin_check_is_refused(self):
        r = self.client.post("/vote/admin/check", params={"password": "anything"})
        self.assertEqual(r.status_code, 403)

    def test_admin_book_create_is_refused(self):
        r = self.client.post(
            "/vote/books", params={"password": "anything"},
            json={"title": "Nope", "author": "Nobody"},
        )
        self.assertEqual(r.status_code, 403)

    def test_public_pages_still_work(self):
        self.assertEqual(self.client.get("/vote").status_code, 200)
        self.assertEqual(self.client.get("/vote/books").status_code, 200)
        self.assertEqual(self.client.get("/vote/settings").status_code, 200)
        self.assertEqual(self.client.get("/health").status_code, 200)


class DeletionGuardTest(_ClientCase):
    def setUp(self):
        super().setUp()
        self.books = {}
        for t in TITLES:
            res = database.add_book(t, "Author")
            self.books[t] = res["book"]["id"]

    def test_score_ballot_blocks_delete(self):
        database.upsert_book_vote("Ann", {"scores": {"Alpha": 2, "Beta": 0, "Gamma": -1}})
        self.assertTrue(database.book_has_ballots(self.books["Alpha"]))
        self.assertEqual(database.delete_book(self.books["Alpha"]), "blocked")
        r = self.client.delete(f"/vote/books/{self.books['Alpha']}", params={"password": PW})
        self.assertEqual(r.status_code, 409)

    def test_unscored_book_can_be_deleted(self):
        database.upsert_book_vote("Ann", {"scores": {"Alpha": 2, "Beta": 0, "Gamma": -1}})
        res = database.add_book("Delta", "Author")
        self.assertFalse(database.book_has_ballots(res["book"]["id"]))
        self.assertEqual(database.delete_book(res["book"]["id"]), "ok")

    def test_legacy_rank_ballot_still_blocks(self):
        database.upsert_book_vote("Bob", {"rank1": "Beta", "rank2": "Alpha"})
        self.assertTrue(database.book_has_ballots(self.books["Beta"]))
        self.assertEqual(database.delete_book(self.books["Beta"]), "blocked")


class SettingsFilterTest(_ClientCase):
    def test_public_settings_returns_only_public_keys(self):
        database.set_setting("blurbs_v1", "1")
        database.set_setting("read_books", "[]")
        body = self.client.get("/vote/settings").json()
        self.assertEqual(set(body.keys()), {"voting_open", "suggestions_open"})
        self.assertEqual(body["voting_open"], "1")
        self.assertEqual(body["suggestions_open"], "1")


class SeedEndpointTest(_ClientCase):
    def test_seed_endpoint_is_gone(self):
        r = self.client.post("/_admin/seed", params={"token": "x"}, json={"ballots": [], "cards": []})
        self.assertEqual(r.status_code, 404)


class CardAdminDeleteTest(_ClientCase):
    def test_admin_password_removes_a_note_wrong_password_does_not(self):
        card = self.client.post("/vote/cards", json={"author": "Ann", "text": "Hi"}).json()["card"]
        r = self.client.delete(f"/vote/cards/{card['id']}", params={"password": "wrong"})
        self.assertEqual(r.status_code, 403)
        r = self.client.delete(f"/vote/cards/{card['id']}", params={"password": PW})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.client.get("/vote/cards").json()["cards"], [])


class LinkSchemeTest(_ClientCase):
    def test_clean_book_url(self):
        self.assertEqual(database.clean_book_url("javascript:alert(1)"), "")
        self.assertEqual(database.clean_book_url("JaVaScRiPt:alert(1)"), "")
        self.assertEqual(database.clean_book_url("data:text/html;base64,x"), "")
        self.assertEqual(database.clean_book_url("https://example.com/x"), "https://example.com/x")
        self.assertEqual(database.clean_book_url("http://example.com"), "http://example.com")
        self.assertEqual(database.clean_book_url(""), "")
        self.assertEqual(database.clean_book_url(None), "")

    def test_suggestion_with_script_url_is_stored_blank(self):
        r = self.client.post("/vote/suggest", json={
            "title": "Sneaky", "author": "Eve", "url": "javascript:alert(1)",
        })
        self.assertEqual(r.status_code, 200)
        book = [b for b in database.get_books("suggested") if b["title"] == "Sneaky"][0]
        self.assertFalse(book["url"])

    def test_admin_create_and_edit_with_script_url_are_stored_blank(self):
        r = self.client.post("/vote/books", params={"password": PW}, json={
            "title": "Sneaky Two", "author": "Eve", "url": "javascript:alert(1)",
        })
        self.assertEqual(r.status_code, 200)
        book = [b for b in database.get_books("active") if b["title"] == "Sneaky Two"][0]
        self.assertFalse(book["url"])
        r = self.client.put(f"/vote/books/{book['id']}", params={"password": PW},
                            json={"url": "vbscript:msgbox"})
        self.assertEqual(r.status_code, 200)
        book = [b for b in database.get_books("active") if b["title"] == "Sneaky Two"][0]
        self.assertFalse(book["url"])

    def test_page_filters_link_schemes_when_rendering(self):
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "_vote_body.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn("function _safeUrl", src)
        self.assertIn("_safeUrl(b.url)", src)
        self.assertIn("_safeUrl(s.url)", src)


class SecurityHeadersTest(_ClientCase):
    def test_headers_on_page_and_api(self):
        for path in ("/vote", "/health", "/vote/settings"):
            r = self.client.get(path)
            self.assertIn("default-src 'self'", r.headers.get("content-security-policy", ""), path)
            self.assertEqual(r.headers.get("x-content-type-options"), "nosniff", path)
            self.assertEqual(r.headers.get("referrer-policy"), "same-origin", path)


class ThrottleTest(_ClientCase):
    def tearDown(self):
        self.main._admin_failures.clear()

    def test_repeated_failures_throttle_even_the_right_password(self):
        for _ in range(self.main._ADMIN_FAIL_LIMIT):
            r = self.client.post("/vote/admin/check", params={"password": "wrong"})
            self.assertEqual(r.status_code, 403)
        r = self.client.post("/vote/admin/check", params={"password": PW})
        self.assertEqual(r.status_code, 429)
        self.main._admin_failures.clear()
        r = self.client.post("/vote/admin/check", params={"password": PW})
        self.assertEqual(r.status_code, 200)


if __name__ == "__main__":
    unittest.main()
