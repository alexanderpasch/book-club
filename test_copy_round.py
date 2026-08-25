"""Tests for copying an archived round's books back onto the ballot.

Run with:  python3 -m unittest test_copy_round -v
Uses a throwaway SQLite file, so it never touches the real database.
"""

import os
import tempfile
import unittest

# database.py builds its engine at import time, so point it at a temp file first.
_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_book_club.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402


class CopyRoundBooksTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def _archive_round(self, titles, winner_votes_for):
        """Build a round from `titles`, cast one ballot, and archive it."""
        for i, t in enumerate(titles):
            database.add_book(title=t, author=f"Author {i}", pages=100 + i,
                              description=f"desc {i}", url=f"https://example.com/{i}")
        ranked = ([winner_votes_for] + [t for t in titles if t != winner_votes_for])[:4]
        while len(ranked) < 4:
            ranked.append(ranked[-1])
        database.upsert_book_vote("Ann", {
            "rank1": ranked[0], "rank2": ranked[1], "rank3": ranked[2],
            "rank4": ranked[3], "veto": None,
        })
        database.reset_round(label="Round 1", archive=True)
        return database.get_rounds()[0]["id"]

    def test_copies_books_but_not_the_winner(self):
        titles = ["Alpha", "Beta", "Gamma", "Delta", "Epsilon"]
        round_id = self._archive_round(titles, "Alpha")

        result = database.copy_round_books(round_id)

        self.assertTrue(result["success"])
        self.assertNotIn("Alpha", result["copied"])
        self.assertIn({"title": "Alpha", "reason": "winner"}, result["skipped"])
        ballot = {b["title"] for b in database.get_books("active")}
        self.assertEqual(ballot, set(titles) - {"Alpha"})

    def test_include_winner_puts_the_winner_back_too(self):
        round_id = self._archive_round(["Alpha", "Beta", "Gamma"], "Alpha")

        result = database.copy_round_books(round_id, include_winner=True)

        self.assertIn("Alpha", result["copied"])
        self.assertIn("Alpha", {b["title"] for b in database.get_books("active")})

    def test_book_details_carry_over(self):
        round_id = self._archive_round(["Alpha", "Beta"], "Alpha")

        database.copy_round_books(round_id)

        beta = [b for b in database.get_books("active") if b["title"] == "Beta"][0]
        self.assertEqual(beta["author"], "Author 1")
        self.assertEqual(beta["pages"], 101)
        self.assertEqual(beta["desc"], "desc 1")
        self.assertEqual(beta["url"], "https://example.com/1")

    def test_skips_titles_already_on_the_ballot_or_suggested(self):
        round_id = self._archive_round(["Alpha", "Beta", "Gamma"], "Alpha")
        database.add_book(title="Beta", author="Someone", status="active")
        database.add_book(title="gamma", author="Someone", status="suggested")

        result = database.copy_round_books(round_id)

        self.assertEqual(result["copied"], [])
        reasons = {s["title"]: s["reason"] for s in result["skipped"]}
        self.assertEqual(reasons["Beta"], "duplicate")
        self.assertEqual(reasons["Gamma"], "duplicate")

    def test_copying_twice_adds_nothing_the_second_time(self):
        round_id = self._archive_round(["Alpha", "Beta", "Gamma"], "Alpha")

        first = database.copy_round_books(round_id)
        second = database.copy_round_books(round_id)

        self.assertEqual(len(first["copied"]), 2)
        self.assertEqual(second["copied"], [])
        self.assertEqual(len(database.get_books("active")), 2)

    def test_leaves_votes_and_history_alone(self):
        round_id = self._archive_round(["Alpha", "Beta", "Gamma"], "Alpha")

        database.copy_round_books(round_id)

        self.assertEqual(database.get_all_ballots(), [])
        self.assertEqual(len(database.get_rounds()), 1)

    def test_missing_round(self):
        self.assertEqual(
            database.copy_round_books(9999),
            {"success": False, "reason": "not_found"},
        )

    def test_round_with_no_saved_books(self):
        database.add_book(title="Alpha", author="A")
        database.upsert_book_vote("Ann", {"rank1": "Alpha", "rank2": "Alpha",
                                          "rank3": "Alpha", "rank4": "Alpha", "veto": None})
        database.reset_round(archive=True)
        round_id = database.get_rounds()[0]["id"]
        db = database.SessionLocal()
        row = db.query(database.VoteRound).filter(database.VoteRound.id == round_id).first()
        row.snapshot = '{"label": null, "books": [], "winner": "Alpha"}'
        db.commit()
        db.close()

        self.assertEqual(
            database.copy_round_books(round_id),
            {"success": False, "reason": "no_books"},
        )


if __name__ == "__main__":
    unittest.main()
