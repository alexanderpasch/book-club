"""Tests for voter name matching (`names.py`).

The bug that prompted these: the results page asked who still had to vote by
comparing lowercased first names, so a ballot signed "Matthew" left "Matt"
listed as missing and let the same person vote twice.

Run with:  python3 -m unittest test_names -v
"""

import os
import tempfile
import unittest

# database.py builds its engine at import time, so point it at a temp file first.
_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_names.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402
import names  # noqa: E402


class NameKeyTest(unittest.TestCase):
    def test_nickname_matches_full_name(self):
        self.assertTrue(names.same_person("Matthew", "Matt"))
        self.assertTrue(names.same_person("matthew", "MATT"))
        self.assertTrue(names.same_person("Christopher", "Chris"))
        self.assertTrue(names.same_person("Alex", "Alexander"))

    def test_last_name_ignored(self):
        self.assertTrue(names.same_person("Matthew Smith", "Matt"))
        self.assertTrue(names.same_person("Matt P.", "matthew"))

    def test_accents_and_punctuation_ignored(self):
        self.assertTrue(names.same_person("Matías", "Matias"))
        self.assertTrue(names.same_person("Scott!", "scott"))

    def test_different_people_stay_different(self):
        # Matias is not Matt, however similar the spelling looks.
        self.assertFalse(names.same_person("Matias", "Matt"))
        self.assertFalse(names.same_person("Matias", "Matthew"))
        self.assertFalse(names.same_person("Leah", "Henry"))

    def test_blank_name_matches_nothing(self):
        self.assertEqual(names.name_key(""), "")
        self.assertEqual(names.name_key("   "), "")
        self.assertFalse(names.same_person("", ""))

    def test_awaiting_counts_a_nickname_as_that_person(self):
        awaiting = names.awaiting_voters(["Matthew", "Christopher Lee", "Alex"])
        self.assertNotIn("Matt", awaiting)
        self.assertNotIn("Chris", awaiting)
        self.assertNotIn("Alexander", awaiting)
        self.assertIn("Matias", awaiting)


class VoteResultsAwaitingTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def _vote(self, voter, rank1):
        database.upsert_book_vote(voter, {
            "rank1": rank1, "rank2": None, "rank3": None, "rank4": None, "veto": None,
        })

    def test_full_name_ballot_clears_the_nickname(self):
        self._vote("Matthew", "Book A")
        results = database.get_vote_results()
        self.assertNotIn("Matt", results["awaiting"])
        self.assertIn("Leah", results["awaiting"])
        self.assertEqual(len(results["expected_voters"]), len(names.EXPECTED_VOTERS))

    def test_nickname_updates_the_existing_ballot(self):
        self._vote("Matt", "Book A")
        self._vote("Matthew", "Book B")
        results = database.get_vote_results()
        self.assertEqual(results["total_ballots"], 1)
        ballots = database.get_all_ballots()
        self.assertEqual([b["rank1"] for b in ballots], ["Book B"])

    def test_separate_people_keep_separate_ballots(self):
        self._vote("Matt", "Book A")
        self._vote("Matias", "Book B")
        self.assertEqual(database.get_vote_results()["total_ballots"], 2)


if __name__ == "__main__":
    unittest.main()
