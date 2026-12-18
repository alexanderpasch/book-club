"""Tests for the bookshop ballot: book details, notices, covers.

Run with:  python3 -m unittest test_bookshop -v
Uses a throwaway SQLite file, so it never touches the real database.
"""

import asyncio
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta
from unittest import mock

_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_bookshop.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402
import covers  # noqa: E402
import notices  # noqa: E402
import sample_books  # noqa: E402

LIVE_TITLES = [
    "The Land and Its People (2026)",
    "Land is a Big Deal: Why rent is too high, wages too low, and what we can do about it (2022)",
    "The Inheritors (1955)",
    "Hot Seat \u2014 Hot City: The Austin Mayor's Story (2026)",
    "The Metaphysical Club (2001)",
]


class ShopCssTest(unittest.TestCase):
    def _css(self):
        from _vote_body import _BOOK_VOTE_BODY as body
        return body, body.split("<style>", 1)[1].split("</style>", 1)[0]

    def test_only_the_current_screen_shows(self):
        """A screen's own rule must not set display, or it beats .bs-screen's
        display:none and stays on the page (the old door did, on Dec 17)."""
        body, css = self._css()
        for sid in re.findall(r'<section class="bs-screen" id="(\w+)"', body):
            rule = re.search(r"#%s\s*\{([^}]*)\}" % sid, css)
            if rule:
                self.assertNotIn("display", rule.group(1), sid)
        self.assertNotIn("bsDoor", body)

    def test_header_is_compact_and_holds_the_tabs(self):
        body, css = self._css()
        self.assertNotIn("vote-hero", body)
        mast = body.split('<header class="tc">', 1)[1].split("</header>", 1)[0]
        self.assertIn("Tiny Type Big Book Club", re.sub(r"<[^>]+>", "", mast))
        self.assertNotIn("Vote for our next read", mast, "no page title (Alexander, 2026-12-18)")
        self.assertIn('data-tab="vote"', mast)
        self.assertNotRegex(css, r"(^|\n)\s*h1\s*\{")

    def test_plain_voting_words(self):
        body, _ = self._css()
        for kitsch in ("Look around the shop", "The shelf", "Bookseller", "Ring up", "the till", "Vote cast"):
            self.assertNotIn(kitsch, body)
        for plain in ("Next book", "Compare all books", "Review scores", "Submit scores"):
            self.assertIn(plain, body)

    def test_no_preview_mode(self):
        body, _ = self._css()
        self.assertNotIn("preview=1", body)
        self.assertNotIn("PREVIEW", body)

    def test_spine_text_is_fitted_not_cut(self):
        body, css = self._css()
        rule = re.search(r"\.sh-t\s*\{([^}]*)\}", css).group(1)
        self.assertNotIn("anywhere", rule, "never break a word in the middle")
        self.assertNotIn("ellipsis", rule)
        self.assertIn("function fitSpines(sel)", body)
        self.assertIn("flex-wrap: wrap", re.search(r"\.sh-tx\s*\{([^}]*)\}", css).group(1))


class CleanNoticesTest(unittest.TestCase):
    def test_keeps_good_notices_and_drops_bad_ones(self):
        raw = [
            {"side": "for", "q": "  Hugely   ambitious. ", "who": "Janet Maslin", "url": "https://nyt.com/a"},
            {"side": "AGAINST", "q": "Drags.", "who": "A Critic", "url": "javascript:alert(1)", "para": 1},
            {"side": "sideways", "q": "x", "who": "y"},
            {"side": "for", "q": "", "who": "Nobody"},
            "not a dict",
        ]
        out = database.clean_notices(raw)
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0], {"side": "for", "q": "Hugely ambitious.", "who": "Janet Maslin",
                                  "url": "https://nyt.com/a", "para": False})
        self.assertEqual(out[1]["side"], "against")
        self.assertEqual(out[1]["url"], "")
        self.assertTrue(out[1]["para"])

    def test_accepts_json_text_and_caps_the_count(self):
        raw = json.dumps([{"side": "for", "q": f"quote {i}", "who": "W"} for i in range(20)])
        self.assertEqual(len(database.clean_notices(raw)), database.MAX_NOTICES)
        self.assertEqual(database.clean_notices("not json"), [])
        self.assertEqual(database.clean_notices(None), [])


class BookDetailsStorageTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def test_add_and_update_round_trip(self):
        details = {
            "year": "2001", "kind": " Intellectual history ", "cover_url": "",
            "notices": [{"side": "for", "q": "Brilliant.", "who": "Critic"}],
            "note": "Reads fast.", "good_if": "you like ideas", "skip_if": "you want short",
        }
        res = database.add_book("The Metaphysical Club", "Louis Menand", pages=560, details=details)
        self.assertTrue(res["success"])
        book = res["book"]
        self.assertEqual(book["year"], 2001)
        self.assertEqual(book["kind"], "Intellectual history")
        self.assertEqual(book["notices"][0]["q"], "Brilliant.")
        self.assertEqual(book["good_if"], "you like ideas")

        updated = database.update_book(book["id"], {"kind": "History", "year": None})
        self.assertEqual(updated["kind"], "History")
        self.assertEqual(updated["year"], 2001, "None leaves a field as it is")
        cleared = database.update_book(book["id"], {"year": ""})
        self.assertIsNone(cleared["year"], "an empty year clears it")
        bad = database.update_book(book["id"], {"year": "soon"})
        self.assertIsNone(bad["year"])

    def test_plain_book_has_empty_details(self):
        book = database.add_book("Plain", "Author")["book"]
        self.assertEqual(book["notices"], [])
        self.assertIsNone(book["year"])

    def test_details_survive_archive_and_copy(self):
        titles = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
        for i, t in enumerate(titles):
            database.add_book(t, f"Author {i}", details={
                "kind": "Novel", "notices": [{"side": "against", "q": f"Meh {i}.", "who": "C"}]})
        database.upsert_book_vote("Ann", {"rank1": "Alpha", "rank2": "Beta", "rank3": "Gamma",
                                          "rank4": "Delta", "veto": None})
        database.reset_round(label="Round 1", archive=True)

        latest = database.latest_round_books()
        self.assertEqual(latest["label"], "Round 1")
        self.assertEqual(len(latest["books"]), 5)
        self.assertEqual(latest["books"][0]["kind"], "Novel")

        round_id = database.get_rounds()[0]["id"]
        database.copy_round_books(round_id)
        copied = {b["title"]: b for b in database.get_books("active")}
        self.assertEqual(copied["Beta"]["notices"][0]["q"], "Meh 1.")

    def test_latest_round_books_when_none(self):
        self.assertEqual(database.latest_round_books(), {"label": "", "books": []})

    def test_cover_cache(self):
        key = database.cover_cache_key("The  Inheritors", "William Golding")
        self.assertEqual(key, "the inheritors|william golding")
        self.assertIsNone(database.get_cached_cover(key))
        database.set_cached_cover(key, "")
        self.assertEqual(database.get_cached_cover(key)["url"], "")
        database.set_cached_cover(key, "https://covers.openlibrary.org/b/id/1-L.jpg")
        self.assertTrue(database.get_cached_cover(key)["url"].startswith("https://"))


class ColumnMigrationTest(unittest.TestCase):
    def test_old_books_table_gets_new_columns(self):
        path = os.path.join(_TMPDIR, "old.db")
        con = sqlite3.connect(path)
        con.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title VARCHAR, author VARCHAR,"
                    " pages INTEGER, description TEXT, url VARCHAR, status VARCHAR,"
                    " suggested_by VARCHAR, created_at DATETIME)")
        con.execute("INSERT INTO books (title, author, status) VALUES ('Old', 'Writer', 'active')")
        con.commit()
        con.close()
        from sqlalchemy import create_engine, inspect
        old_engine = create_engine(f"sqlite:///{path}")
        with mock.patch.object(database, "engine", old_engine):
            added = database._add_missing_book_columns()
            self.assertEqual(set(added), set(database._BOOK_EXTRA_COLUMNS))
            self.assertEqual(database._add_missing_book_columns(), [], "second run adds nothing")
        cols = {c["name"] for c in inspect(old_engine).get_columns("books")}
        self.assertTrue(set(database._BOOK_EXTRA_COLUMNS) <= cols)
        with old_engine.connect() as c:
            from sqlalchemy import text
            self.assertEqual(c.execute(text("SELECT title FROM books")).scalar(), "Old")


class CoversTest(unittest.TestCase):
    def test_search_title_drops_year_and_subtitle(self):
        self.assertEqual(covers.search_title(LIVE_TITLES[3]), "Hot Seat \u2014 Hot City")
        self.assertEqual(covers.search_title("The Inheritors (1955)"), "The Inheritors")
        self.assertEqual(covers.search_title(LIVE_TITLES[1]), "Land is a Big Deal")

    def test_open_library_parser(self):
        self.assertEqual(
            covers.open_library_cover({"docs": [{"title": "x"}, {"cover_i": 123}]}),
            "https://covers.openlibrary.org/b/id/123-L.jpg?default=false")
        self.assertIsNone(covers.open_library_cover({"docs": [{"cover_i": -1}]}))
        self.assertIsNone(covers.open_library_cover({}))

    def test_google_books_parser(self):
        data = {"items": [{"volumeInfo": {"imageLinks": {
            "thumbnail": "http://books.google.com/books/content?id=a&zoom=1&edge=curl"}}}]}
        self.assertEqual(covers.google_books_cover(data),
                         "https://books.google.com/books/content?id=a&zoom=1")
        self.assertIsNone(covers.google_books_cover({"items": [{}]}))

    def test_miss_is_stale(self):
        self.assertTrue(covers.miss_is_stale(None))
        self.assertFalse(covers.miss_is_stale(datetime.utcnow()))
        self.assertTrue(covers.miss_is_stale(datetime.utcnow() - timedelta(days=8)))


class NoticesTest(unittest.TestCase):
    def test_parse_details(self):
        text = "Here you go:\n" + json.dumps({
            "year": 2001, "kind": "History", "pages": "560",
            "praise": [{"quote": "\u201cBrilliant.\u201d", "who": "A, NYT", "url": "https://nyt.com"}],
            "criticism": [{"quote": "Too long.", "who": "B", "url": "ftp://x"}, "junk"],
            "note": "Moves fast.", "good_if": "Pick it if you like ideas.", "skip_if": "Pass if busy.",
        })
        d = notices.parse_details(text)
        self.assertEqual(d["year"], 2001)
        self.assertEqual(d["pages"], 560)
        self.assertEqual(d["notices"][0], {"side": "for", "q": "Brilliant.", "who": "A, NYT",
                                           "url": "https://nyt.com"})
        self.assertEqual(d["notices"][1]["url"], "")
        self.assertEqual(d["good_if"], "you like ideas")
        self.assertEqual(d["skip_if"], "busy")
        self.assertIsNone(notices.parse_details("UNKNOWN"))
        self.assertIsNone(notices.parse_details("no json here"))

    def test_quote_on_page(self):
        page = notices.page_text("<p>It is <b>hugely ambitious</b>, unmistakably brilliant&nbsp;though"
                                 " sometimes elusive.</p><script>var x</script>")
        self.assertTrue(notices.quote_on_page("Hugely ambitious, unmistakably brilliant", page))
        self.assertTrue(notices.quote_on_page(
            "hugely ambitious unmistakably ... though sometimes elusive", page))
        self.assertFalse(notices.quote_on_page("a quote that is not there", page))
        self.assertFalse(notices.quote_on_page("too short", page))

    def test_private_hosts_refused(self):
        for host in ("127.0.0.1", "10.0.0.5", "169.254.169.254", "", "localhost"):
            self.assertFalse(notices.is_public_host(host), host)

    def test_check_quotes_without_urls_does_not_fetch(self):
        out = asyncio.run(notices.check_quotes([{"side": "for", "q": "Brilliant work here.",
                                                 "who": "A", "url": ""}]))
        self.assertEqual(out, [{"q": "Brilliant work here.", "who": "A", "found": None}])


class SampleBooksTest(unittest.TestCase):
    def test_every_live_title_has_sample_details(self):
        for t in LIVE_TITLES:
            d = sample_books.details_for(t)
            self.assertTrue(d.get("notices"), t)
            self.assertTrue(d.get("note"), t)
            self.assertEqual(database.clean_notices(d["notices"]), [
                dict(n, url=n.get("url", ""), para=bool(n.get("para"))) for n in d["notices"]])

    def test_unknown_title(self):
        self.assertEqual(sample_books.details_for("Some Other Book"), {})


try:
    from fastapi.testclient import TestClient
    import main
except Exception:  # fastapi not installed where these tests run
    TestClient = None


@unittest.skipIf(TestClient is None, "fastapi is not installed")
class RoutesTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()
        self.client = TestClient(main.app)

    def test_page_has_the_shop_and_its_script_parses(self):
        page = self.client.get("/vote").text
        self.assertIn('id="bsShop"', page)
        self.assertIn("Tap a book to read about it and score it.", page, "one hint, hidden after the first score")
        node = shutil.which("node")
        if not node:
            self.skipTest("node is not installed")
        script = re.findall(r"<script[^>]*>(.*?)</script>", page, re.S)
        path = os.path.join(_TMPDIR, "vote.js")
        with open(path, "w") as f:
            f.write("\n;\n".join(script))
        r = subprocess.run([node, "--check", path], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_cover_redirects_and_caches(self):
        with mock.patch.object(covers, "find_cover", mock.AsyncMock(return_value="https://img/x.jpg")) as fc:
            r = self.client.get("/vote/cover", params={"title": "The Inheritors (1955)", "author": "Golding"},
                                follow_redirects=False)
            self.assertEqual(r.status_code, 302)
            self.assertEqual(r.headers["location"], "https://img/x.jpg")
            self.client.get("/vote/cover", params={"title": "The Inheritors (1955)", "author": "Golding"},
                            follow_redirects=False)
            self.assertEqual(fc.await_count, 1, "second request comes from the cache")
        with mock.patch.object(covers, "find_cover", mock.AsyncMock(return_value=None)):
            r = self.client.get("/vote/cover", params={"title": "Nothing", "author": "X"},
                                follow_redirects=False)
            self.assertEqual(r.status_code, 404)

    def test_details_draft_needs_the_password(self):
        r = self.client.post("/vote/books/details", params={"password": "wrong"},
                             json={"title": "A", "author": "B"})
        self.assertIn(r.status_code, (401, 403))

    def test_book_form_saves_details(self):
        pw = getattr(main, "BALLOT_PASSWORD", None)
        if not pw:
            self.skipTest("no admin password in this environment")
        r = self.client.post("/vote/books", params={"password": pw}, json={
            "title": "New Book", "author": "Writer", "year": 1999, "kind": "Novel",
            "notices": [{"side": "for", "q": "Good.", "who": "Critic"}], "note": "Nice."})
        self.assertEqual(r.status_code, 200, r.text)
        book = [b for b in database.get_books("active") if b["title"] == "New Book"][0]
        self.assertEqual(book["year"], 1999)
        r = self.client.put(f"/vote/books/{book['id']}", params={"password": pw},
                            json={"clear_year": True, "kind": "Memoir"})
        self.assertEqual(r.status_code, 200, r.text)
        book = [b for b in database.get_books("active") if b["title"] == "New Book"][0]
        self.assertIsNone(book["year"])
        self.assertEqual(book["kind"], "Memoir")


if __name__ == "__main__":
    unittest.main()
