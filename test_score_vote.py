from pathlib import Path
"""Tests for score voting (-1 to +2 per book) and the art route.

Run with:  python3 -m unittest test_score_vote -v
Uses a throwaway SQLite file, so it never touches the real database.
"""

import os
import tempfile
import unittest

_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_score_vote.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402

TITLES = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]


class ScoreTallyTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()
        for t in TITLES:
            database.add_book(t, "Author")

    def _vote(self, name, **scores):
        database.upsert_book_vote(name, {"scores": {k.capitalize(): v for k, v in scores.items()}})

    def test_highest_total_wins_with_spread(self):
        self._vote("Ann", alpha=2, beta=0, gamma=-1, delta=1, epsilon=0)
        self._vote("Bob", alpha=1, beta=2, gamma=-1, delta=1, epsilon=0)
        res = database.get_vote_results()
        self.assertEqual(res["method"], "score")
        self.assertEqual(res["total_ballots"], 2)
        top = res["books"][0]
        self.assertEqual((top["title"], top["total"]), ("Alpha", 3))
        self.assertEqual(top["spread"], {"-1": 0, "0": 0, "1": 1, "2": 1})
        self.assertEqual(res["ranking"][-1], "Alpha", "winner is last, as reset_round expects")
        self.assertIsNone(res["tiebreak"])

    def test_tie_goes_to_fewest_minus_ones(self):
        self._vote("Ann", alpha=2, beta=1, gamma=0, delta=0, epsilon=0)
        self._vote("Bob", alpha=-1, beta=0, gamma=0, delta=0, epsilon=0)  # Alpha 1, Beta 1
        res = database.get_vote_results()
        self.assertEqual(res["books"][0]["title"], "Beta")
        self.assertEqual(res["tiebreak"], "fewest_lows")

    def test_then_most_plus_twos(self):
        self._vote("Ann", alpha=2, beta=1, gamma=0, delta=0, epsilon=0)
        self._vote("Bob", alpha=0, beta=1, gamma=0, delta=0, epsilon=0)  # both 2, no -1s
        res = database.get_vote_results()
        self.assertEqual(res["books"][0]["title"], "Alpha")
        self.assertEqual(res["tiebreak"], "most_highs")

    def test_dead_heat_is_reported(self):
        self._vote("Ann", alpha=2, beta=2, gamma=0, delta=0, epsilon=0)
        res = database.get_vote_results()
        self.assertEqual(res["tied_winners"], ["Alpha", "Beta"])

    def test_unscored_books_still_listed(self):
        res = database.get_vote_results()
        self.assertEqual(sorted(b["title"] for b in res["books"]), sorted(TITLES))
        self.assertEqual(res["total_ballots"], 0)
        self.assertEqual(res["ranking"], [])

    def test_old_ranked_ballots_still_count_the_old_way(self):
        database.upsert_book_vote("Ann", {"rank1": "Alpha", "rank2": "Beta", "rank3": "Gamma", "rank4": "Delta", "veto": None})
        self.assertEqual(database.get_vote_results()["method"], "ranked")

    def test_clean_scores(self):
        self.assertEqual(database.clean_scores({"A": 2, "B": -1, "C": 1.0}), {"A": 2, "B": -1, "C": 1})
        self.assertEqual(database.clean_scores({"A": 3, "B": -2, "C": 1.5, "D": True, "E": "2", "": 1}), {},
                         "the scale is -1 to +2")
        self.assertEqual(database.clean_scores({"A": 3, "B": -2}, -2, 3), {"A": 3, "B": -2}, "past rounds keep their range")
        self.assertEqual(database.clean_scores(None), {})

    def test_ballots_listing_shows_scores(self):
        self._vote("Ann", alpha=3, beta=0, gamma=-2, delta=1, epsilon=0)
        self.assertEqual(database.get_all_ballots()[0]["scores"]["Gamma"], -2)


class SpineTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def test_clean_spine(self):
        self.assertEqual(database.clean_spine({"bg": "#AABBCC", "ink": "#ffffff", "type": "bold"}),
                         {"bg": "#aabbcc", "ink": "#ffffff", "type": "bold"})
        self.assertEqual(database.clean_spine({"bg": "red", "ink": "#fff"}), {})
        self.assertEqual(database.clean_spine({"bg": "#000000", "ink": "#ffffff", "type": "comic"}), {"bg": "#000000", "ink": "#ffffff"})
        self.assertEqual(database.clean_spine("not json"), {})

    def test_known_spines_match_live_titles(self):
        self.assertEqual(database.known_spine_for("Regeneration (1991)")["type"], "spaced")
        self.assertEqual(database.known_spine_for("James (2024)")["type"], "condensed")
        self.assertEqual(database.known_spine_for("The Wilderness Warrior Theodore Roosevelt and the Crusade for America (2009)")["bg"], "#2f3a2e")
        self.assertEqual(database.known_spine_for("Land is a Big Deal: Why rent is too high (2022)")["bg"], "#1d4382")
        self.assertIsNone(database.known_spine_for("Jameson Raid"))
        self.assertIsNone(database.known_spine_for("Regenerations"))

    def test_short_spine_title_reaches_an_already_seeded_book(self):
        b = database.add_book("The Wilderness Warrior Theodore Roosevelt and the Crusade for America (2009)", "Douglas Brinkley",
                              details={"spine": {"bg": "#2f3a2e", "ink": "#c98d4b", "ink2": "#e8dcc0", "type": "serif"}})["book"]
        database.seed_known_spines()
        got = [x for x in database.get_books() if x["id"] == b["id"]][0]["spine"]
        self.assertEqual(got["short"], "The Wilderness Warrior")
        self.assertEqual(database.seed_known_spines(), 0, "runs once")

    def test_critics_years_and_prizes_filled_once_never_over_hand_edits(self):
        land = database.add_book("Land is a Big Deal: Why rent is too high", "Lars Doucet")["book"]
        hand = database.add_book("Headshot (2024)", "Rita Bullwinkel",
                                 details={"notices": [{"side": "for", "q": "Mine.", "who": "A friend"}]})["book"]
        self.assertEqual(database.seed_known_notices(), 1)
        books = {b["id"]: b for b in database.get_books()}
        self.assertEqual(books[land["id"]]["year"], 2022)
        self.assertIn("Tom MacWright", [n["who"] for n in books[land["id"]]["notices"]])
        self.assertTrue(all(n["url"].startswith("https://") for n in books[land["id"]]["notices"]))
        self.assertEqual(books[hand["id"]]["notices"][0]["q"], "Mine.", "notices set by hand are kept")
        self.assertIn("Booker Prize longlist 2024", books[hand["id"]]["prizes"])
        self.assertEqual(database.seed_known_notices(), 0, "runs once")

    def test_james_moves_from_old_navy_to_chosen_orange(self):
        b = database.add_book("James (2024)", "Percival Everett",
                              details={"spine": {"bg": "#141c24", "ink": "#f2a81d", "ink2": "#f4f1ea", "type": "condensed"}})["book"]
        self.assertEqual(database.seed_known_spines(), 1)
        got = [x for x in database.get_books() if x["id"] == b["id"]][0]["spine"]
        self.assertEqual((got["bg"], got["ink"]), ("#e8530e", "#141414"))
        self.assertEqual(database.seed_known_spines(), 0, "runs once")

    def test_james_description_drops_the_prize_line_but_keeps_hand_edits(self):
        old = database.KNOWN_BLURBS["james"] + " Winner of the 2025 Pulitzer Prize for Fiction."
        b = database.add_book("James (2024)", "Percival Everett", description=old)["book"]
        h = database.add_book("Headshot", "Rita Bullwinkel", description="Written by hand.")["book"]
        database.set_setting(database.BLURBS_SETTING, "1")
        database.seed_known_blurbs()
        got = {x["id"]: x["desc"] for x in database.get_books()}
        self.assertNotIn("Pulitzer", got[b["id"]])
        self.assertEqual(got[h["id"]], "Written by hand.")

    def test_known_spines_fill_only_unset(self):
        a = database.add_book("Headshot", "Rita Bullwinkel")["book"]
        b = database.add_book("James", "Percival Everett", details={"spine": {"bg": "#111111", "ink": "#eeeeee"}})["book"]
        c = database.add_book("Something Else", "Someone")["book"]
        self.assertEqual(database.seed_known_spines(), 1)
        books = {x["title"]: x for x in database.get_books()}
        self.assertEqual(books["Headshot"]["spine"]["bg"], "#f2d9cf")
        self.assertEqual(books["James"]["spine"]["bg"], "#111111", "a spine set by hand is kept")
        self.assertEqual(books["Something Else"]["spine"], {})
        self.assertEqual(database.seed_known_spines(), 0)
        hand = database.add_book("Regeneration (1991)", "Pat Barker", details={"spine": {"bg": "#000000", "ink": "#ffffff"}})["book"]
        database.seed_known_spines()
        self.assertEqual([x for x in database.get_books() if x["id"] == hand["id"]][0]["spine"]["bg"], "#000000")


class SubmitRouteTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()
        for t in TITLES:
            database.add_book(t, "Author")
        database.set_setting("voting_open", "1")
        from fastapi.testclient import TestClient
        import main
        self.client = TestClient(main.app)

    def _post(self, scores, name="Ann"):
        return self.client.post("/vote/submit", json={"display_name": name, "scores": scores})

    def test_full_ballot_is_saved(self):
        r = self._post({t: 1 for t in TITLES})
        self.assertEqual(r.status_code, 200, r.text)
        self.assertEqual(database.get_vote_results()["books"][0]["total"], 1)
        r2 = self._post({t: 2 for t in TITLES}, name="ann")
        self.assertTrue(r2.json()["updated"], "same person, scores replaced")

    def test_missing_book_is_refused(self):
        r = self._post({t: 1 for t in TITLES[:4]})
        self.assertEqual(r.status_code, 400)
        self.assertIn("Epsilon", r.json()["detail"])

    def test_out_of_range_is_refused(self):
        bad = {t: 1 for t in TITLES}
        bad["Alpha"] = 5
        self.assertEqual(self._post(bad).status_code, 400)

    def test_unknown_title_is_refused(self):
        extra = {t: 1 for t in TITLES}
        extra["Zeta"] = 1
        self.assertEqual(self._post(extra).status_code, 400)

    def test_old_ranked_page_is_told_to_reload(self):
        r = self.client.post("/vote/submit", json={"display_name": "Ann", "rank1": "Alpha", "rank2": "Beta", "rank3": "Gamma", "rank4": "Delta"})
        self.assertEqual(r.status_code, 400)
        self.assertIn("reload", r.json()["detail"])

    def test_closed_voting_is_refused(self):
        database.set_setting("voting_open", "0")
        self.assertEqual(self._post({t: 1 for t in TITLES}).status_code, 403)

    def test_art_route_serves_only_its_files(self):
        self.assertEqual(self.client.get("/vote/art/bookcase.jpg").status_code, 200)
        self.assertEqual(self.client.get("/vote/art/bookcase.webp").headers["content-type"], "image/webp")
        self.assertEqual(self.client.get("/vote/art/shop-sign.webp").headers["content-type"], "image/webp")
        self.assertEqual(self.client.get("/vote/art/floor.webp").headers["content-type"], "image/webp")
        self.assertEqual(self.client.get("/vote/art/flowers.png").headers["content-type"], "image/png")
        for name in ("main.py", "..%2Fmain.py", "book_club.db", "CLAUDE.md"):
            self.assertEqual(self.client.get("/vote/art/" + name).status_code, 404, name)

    def test_chosen_cover_wins(self):
        r = self.client.get("/vote/cover/img", params={"title": "James (2024)", "author": "Percival Everett", "v": "2"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.content, (Path(__file__).parent / "art" / "cover-james.jpg").read_bytes())

    def test_page_uses_scores_not_ranks(self):
        page = self.client.get("/vote").text
        self.assertIn("Review scores", page)
        self.assertIn("/vote/art/bookcase.webp", page)
        self.assertIn("/vote/art/shop-sign.webp", page)
        self.assertIn("/vote/art/floor.webp", page)
        self.assertNotIn("tc-oval", page)
        self.assertNotIn("Rank this book", page)



class SealedResultsTest(unittest.TestCase):
    def test_totals_hidden_while_people_are_still_voting(self):
        r = {"method": "score", "total_ballots": 2, "voters": ["A", "B"], "awaiting": ["C"], "expected_voters": ["A", "B", "C"],
             "books": [{"title": "Z", "total": 5, "spread": {}}, {"title": "Y", "total": 1, "spread": {}}]}
        import main
        out = main.seal_results(r, True)
        self.assertTrue(out["sealed"])
        self.assertEqual(out["books"], [{"title": "Y"}, {"title": "Z"}])
        self.assertNotIn("total", str(out["books"]))

    def test_totals_show_once_closed_or_everyone_is_in(self):
        import main
        r = {"method": "score", "total_ballots": 3, "awaiting": ["C"], "books": []}
        self.assertNotIn("sealed", main.seal_results(r, False))
        self.assertNotIn("sealed", main.seal_results(dict(r, awaiting=[]), True))


if __name__ == "__main__":
    unittest.main()


class NotesAndHistoryTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()
        from fastapi.testclient import TestClient
        import main
        self.client = TestClient(main.app)

    def test_only_the_writer_or_admin_removes_a_note(self):
        r = self.client.post("/vote/cards", json={"author": "Ann", "text": "Looking forward to it"}).json()["card"]
        self.assertTrue(r["owner_key"])
        self.assertNotIn("owner_key", self.client.get("/vote/cards").json()["cards"][0], "keys never go to other readers")
        self.assertEqual(self.client.delete(f"/vote/cards/{r['id']}").status_code, 403)
        self.assertEqual(self.client.delete(f"/vote/cards/{r['id']}?key=wrong").status_code, 403)
        self.assertEqual(self.client.delete(f"/vote/cards/{r['id']}?key={r['owner_key']}").status_code, 200)
        r2 = self.client.post("/vote/cards", json={"author": "Bob", "text": "Hi"}).json()["card"]
        from main import BALLOT_PASSWORD
        self.assertEqual(self.client.delete(f"/vote/cards/{r2['id']}?password={BALLOT_PASSWORD}").status_code, 200)
        self.assertEqual(self.client.get("/vote/cards").json()["cards"], [])

    def test_read_shelf_links_round_winners_and_adds_new_ones(self):
        db = database.SessionLocal()
        db.add(database.VoteRound(winner="The Metaphysical Club (2001)", total_ballots=9, snapshot="{}"))
        db.add(database.VoteRound(winner="Some New Book (2026)", total_ballots=8, snapshot="{}"))
        db.commit(); db.close()
        read = self.client.get("/vote/history").json()["read"]
        titles = [b["title"] for b in read]
        self.assertEqual(titles[0], "The Power Broker")
        self.assertEqual(titles[9], "The Metaphysical Club")
        self.assertIsNotNone(read[9]["round_id"], "the winner links to its vote")
        self.assertEqual(titles[-1], "Some New Book", "a later winner joins the shelf")
        self.assertIsNone(read[0]["round_id"])

    def test_round_remembers_when_the_last_vote_came_in(self):
        for t in TITLES:
            database.add_book(t, "Author")
        database.upsert_book_vote("Ann", {"scores": {t: 0 for t in TITLES}})
        database.reset_round()
        r = self.client.get("/vote/history").json()["rounds"][0]
        self.assertTrue(r["last_vote_at"])
        self.assertTrue(r["last_vote_at"][:4].isdigit())


class PastRoundMonthsTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def test_old_rounds_take_their_meeting_month_new_ones_their_last_vote(self):
        db = database.SessionLocal()
        db.add(database.VoteRound(winner="The Metaphysical Club (2001)", total_ballots=9, snapshot="{}"))
        db.add(database.VoteRound(winner="Working", total_ballots=9, snapshot='{"last_vote_at": "2026-07-01T10:00:00"}'))
        db.commit(); db.close()
        rows = {r["winner"]: r for r in database.get_rounds()}
        self.assertEqual(rows["The Metaphysical Club (2001)"]["month"], "2026-11")
        self.assertNotIn("month", rows["Working"], "a recorded last vote wins")


class NoMonthWorryTest(unittest.TestCase):
    """Length is not a problem for this club (Alexander, 2026-12-18): the 'finish in a month' remarks go."""

    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()
        database.add_book("The Wilderness Warrior", "Douglas Brinkley")
        database.add_book("James", "Percival Everett")
        db = database.SessionLocal()
        for b in db.query(database.Book).all():
            if b.title == "James":
                b.good_if = "Funny, fast and harrowing, and short enough for one month"
            else:
                b.skip_if = "960 pages, about 24 hours of reading: hard to finish in a month. Reviewers found it heavy on detail"
        db.commit(); db.close()

    def test_phrases_removed_once(self):
        self.assertEqual(database.drop_month_worries(), 2)
        db = database.SessionLocal()
        text = {b.title: (b.good_if or "") + (b.skip_if or "") for b in db.query(database.Book).all()}
        db.close()
        self.assertEqual(text["The Wilderness Warrior"], "960 pages, about 24 hours of reading. Reviewers found it heavy on detail")
        self.assertEqual(text["James"], "Funny, fast and harrowing")
        self.assertEqual(database.drop_month_worries(), 0)

    def test_seed_text_has_no_month_worry(self):
        for good, skip in database.KNOWN_REASONS.values():
            self.assertNotIn("month", good + skip)
