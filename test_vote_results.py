"""Tests for the ranked-choice count in `get_vote_results`.

Run with:  python3 -m unittest test_vote_results -v
Uses a throwaway SQLite file, so it never touches the real database.

Covers the two ordering bugs found during the August 2026 round:

1. Books nobody ranked first were dropped into one pile and ordered by title,
   so the runner-up shown on the page was whichever losing book sorted last in
   the alphabet, not the one voters actually placed second.
2. Tie-breaks read a voter's 2nd/3rd/4th choice straight off the original
   ballot, so a ballot could still be counted as backing a book that had been
   eliminated several rounds earlier.
"""

import os
import tempfile
import unittest

# database.py builds its engine at import time, so point it at a temp file first.
_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_vote_results.db")
os.environ.pop("DATABASE_URL", None)

import database  # noqa: E402


class VoteResultsTest(unittest.TestCase):
    def setUp(self):
        database.Base.metadata.drop_all(bind=database.engine)
        database.init_db()

    def _vote(self, voter, rank1, rank2=None, rank3=None, rank4=None, veto=None):
        database.upsert_book_vote(voter, {
            "rank1": rank1, "rank2": rank2, "rank3": rank3, "rank4": rank4,
            "veto": veto,
        })

    @staticmethod
    def _displayed(results):
        """The page reverses `ranking`, so this is the order people see."""
        return list(reversed(results["ranking"]))


class ZeroFirstVoteOrderingTest(VoteResultsTest):
    """Books with no first-place votes are ranked by backup support."""

    def test_runner_up_is_the_popular_second_choice_not_the_last_alphabetically(self):
        # Everyone puts Tuberculosis first, so every other book has zero
        # first-place votes. All three voters put "Material World" second --
        # the book that sorts *first* alphabetically, and so used to be shown
        # last.
        for voter in ("Ann", "Ben", "Cal"):
            self._vote(voter, "Everything is Tuberculosis", "Material World",
                       "One Man's Meat", "The Metaphysical Club")

        displayed = self._displayed(database.get_vote_results())

        self.assertEqual(displayed[0], "Everything is Tuberculosis")
        self.assertEqual(displayed[1], "Material World")
        self.assertEqual(displayed[2], "One Man's Meat")
        self.assertEqual(displayed[3], "The Metaphysical Club")

    def test_third_place_breaks_a_tie_on_second_place_votes(self):
        # All three losers draw exactly one second-place vote, so second place
        # settles nothing and third place decides the order.
        self._vote("Ann", "Winner", "Alpha", "Gamma", "Beta")
        self._vote("Ben", "Winner", "Beta", "Alpha", "Gamma")
        self._vote("Cal", "Winner", "Gamma", "Alpha", "Beta")

        displayed = self._displayed(database.get_vote_results())

        self.assertEqual(displayed[0], "Winner")
        self.assertEqual(displayed[1], "Alpha")   # one 2nd, two 3rd
        self.assertEqual(displayed[2], "Gamma")   # one 2nd, one 3rd
        self.assertEqual(displayed[3], "Beta")    # one 2nd, no 3rd

    def test_books_with_identical_support_fall_back_to_the_title(self):
        # Nothing separates Alpha and Beta, so the order must at least be
        # stable rather than depending on set iteration order.
        self._vote("Ann", "Winner", "Alpha", "Beta")
        self._vote("Ben", "Winner", "Beta", "Alpha")

        first = self._displayed(database.get_vote_results())
        second = self._displayed(database.get_vote_results())

        self.assertEqual(first, second)
        self.assertEqual(first, ["Winner", "Alpha", "Beta"])


class BackupCountsIgnoreEliminatedBooksTest(VoteResultsTest):
    """2nd/3rd/4th place counts are read after eliminated books are dropped."""

    def test_second_place_counts_skip_a_knocked_out_book(self):
        # "Dead" gets one first-place vote and is eliminated first. Ann's
        # ballot ranked Dead second, so before the fix her ballot kept feeding
        # a second-place vote to a book that was already out, and her real
        # surviving backup (Beta) was never counted.
        self._vote("Ann", "Alpha", "Dead", "Beta", "Gamma")
        self._vote("Ben", "Alpha", "Beta", "Gamma", "Dead")
        self._vote("Cal", "Beta", "Gamma", "Alpha", "Dead")
        self._vote("Dee", "Gamma", "Beta", "Alpha", "Dead")
        self._vote("Eve", "Dead", "Gamma", "Beta", "Alpha")

        rounds = database.get_vote_results()["rounds"]

        # Round 1 counts every book still standing, Dead included.
        self.assertEqual(rounds[0]["counts_2nd"].get("Dead"), 1)

        # Once Dead is eliminated it stops collecting backup votes, and the
        # ballots that ranked it promote their next surviving choice: Ann's
        # second slot becomes Beta, and Eve's whole ballot shifts up. Beta goes
        # from two second-place votes to four.
        later = rounds[1]
        self.assertNotIn("Dead", later["counts_2nd"])
        self.assertEqual(later["counts_2nd"].get("Beta"), 4)

    def test_a_dead_backup_no_longer_decides_who_is_eliminated(self):
        # Beta and Gamma tie for last once "Dead" is out, and the tie is broken
        # on second choices. Three ballots ranked Dead second and Beta third,
        # so their real surviving second choice is Beta.
        #
        # Counting off the original ballot, Beta scores 0 second-place votes
        # against Gamma's 1 and Beta is cut. Counting off the surviving books,
        # Beta scores 3 against Gamma's 1 and Gamma is cut instead. Opposite
        # outcomes from the same ballots.
        self._vote("Ann", "Alpha", "Dead", "Beta", "Gamma")
        self._vote("Ben", "Alpha", "Dead", "Beta", "Gamma")
        self._vote("Cal", "Alpha", "Gamma", "Beta", "Dead")
        self._vote("Dee", "Beta", "Alpha", "Gamma", "Dead")
        self._vote("Eve", "Beta", "Alpha", "Gamma", "Dead")
        self._vote("Fay", "Gamma", "Alpha", "Beta", "Dead")
        self._vote("Gus", "Gamma", "Alpha", "Beta", "Dead")
        self._vote("Hal", "Dead", "Alpha", "Beta", "Gamma")

        results = database.get_vote_results()
        rounds = results["rounds"]

        self.assertEqual(rounds[0].get("eliminated"), "Dead")
        self.assertEqual(rounds[1].get("eliminated"), "Gamma")

        # And the page ranks the book with real backup support above the one
        # without it.
        displayed = self._displayed(results)
        self.assertEqual(displayed[0], "Alpha")
        self.assertLess(displayed.index("Beta"), displayed.index("Gamma"))


class UnchangedBehaviorTest(VoteResultsTest):
    """The winner itself is decided the same way as before."""

    def test_a_majority_first_choice_wins_outright(self):
        self._vote("Ann", "Alpha", "Beta")
        self._vote("Ben", "Alpha", "Gamma")
        self._vote("Cal", "Beta", "Alpha")

        results = database.get_vote_results()

        self.assertEqual(results["rounds"][-1].get("winner"), "Alpha")
        self.assertEqual(self._displayed(results)[0], "Alpha")

    def test_a_compromise_book_can_win_on_transfers(self):
        # Alpha leads on first choices but never reaches a majority; Beta
        # collects the transfers once Gamma is out.
        self._vote("Ann", "Alpha", "Gamma", "Beta")
        self._vote("Ben", "Alpha", "Gamma", "Beta")
        self._vote("Cal", "Beta", "Gamma", "Alpha")
        self._vote("Dee", "Beta", "Gamma", "Alpha")
        self._vote("Eve", "Gamma", "Beta", "Alpha")

        results = database.get_vote_results()

        self.assertEqual(results["rounds"][-1].get("winner"), "Beta")

    def test_a_vetoed_book_is_dropped_from_every_ballot(self):
        self._vote("Ann", "Alpha", "Beta", veto="Gamma")
        self._vote("Ben", "Gamma", "Alpha")
        self._vote("Cal", "Beta", "Alpha")

        results = database.get_vote_results()

        self.assertEqual(results["vetoed"], ["Gamma"])
        self.assertNotIn("Gamma", results["ranking"])


if __name__ == "__main__":
    unittest.main()
