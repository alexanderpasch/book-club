"""Rendered-page check of the vote page, in Chromium at phone and desktop width.

Run with:  python3 -m unittest test_vote_ui -v
Skipped where Node or Playwright is not installed. Starts the app on a free
port against a throwaway database with the five December 2026 books.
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

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ui", "vote_page.js")

BOOKS = [
    ("The Wilderness Warrior: Theodore Roosevelt and the Crusade for America", "Douglas Brinkley", 960),
    ("Regeneration", "Pat Barker", 247),
    ("James", "Percival Everett", 258),
    ("Land is a Big Deal: Why rent is too high, wages too low, and what we can do about it (2022)", "Lars Doucet", 306),
    ("Headshot", "Rita Bullwinkel", 224),
]


def _playwright_ok() -> bool:
    if not shutil.which("node"):
        return False
    # Playwright can be installed without its browser; then skip rather than fail.
    probe = "require('fs').accessSync(require('playwright').chromium.executablePath())"
    return subprocess.run(["node", "-e", probe], capture_output=True).returncode == 0


@unittest.skipUnless(_playwright_ok(), "Node, Playwright and its Chromium are needed for the rendered-page check")
class VotePageInBrowserTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        env = dict(os.environ, BOOK_CLUB_DB_PATH=os.path.join(cls.tmp, "ui.db"))
        env.pop("DATABASE_URL", None)
        seed = (
            "import database, json\n"
            "database.init_db()\n"
            "for t,a,p in json.loads(%r):\n"
            "    database.add_book(t, a, pages=p, description='About ' + t, details={'cover_url': '/vote/art/bookcase.jpg'})\n"
            "database.set_setting('voting_open', '1')\n"
        ) % json.dumps(BOOKS)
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

    def test_a_before_any_vote_notes_and_history(self):
        """Runs first (by name), while no ballot exists yet."""
        out = subprocess.run(
            ["node", os.path.join(HERE, "ui", "notes_history.js"), f"http://127.0.0.1:{self.port}/vote", os.environ.get("VOTE_UI_SHOTS", "")],
            capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        report = json.loads(out.stdout.strip().splitlines()[-1])
        for width, r in report.items():
            with self.subTest(width=width):
                self.assertEqual(r["errors"], [])
                self.assertIn("AWAITING VOTES FROM", r["awaiting"].upper(), "an empty result names who is awaited")
                self.assertIn("Gloria", r["awaiting"])
                self.assertTrue(r["noteShown"], "a note can be left while waiting")
                self.assertEqual(r["removeButtons"], 1, "only your own note can be removed")
                self.assertTrue(r["noteGone"], "and removing it works")
                self.assertFalse(r["titleShown"], "no page title")
                self.assertEqual(r["readBooks"], 10, "every book read stands in the history bookcase")
                self.assertEqual(r["readTop"], "The Metaphysical Club", "the newest on top")
                self.assertEqual(r["readClipped"], [], "every spine's lettering fits")
                # History spines are as thick as the book is long, with no cap (Alexander, 2026-12-21),
                # in a full-size case; a narrower case (a phone) shrinks them all by the same share,
                # so long books don't look too wide on mobile (Alexander, 2026-12-21)
                read = json.load(urllib.request.urlopen(f"http://127.0.0.1:{self.port}/vote/history"))["read"]
                pages = {b["title"]: int(b["pages"]) for b in read}
                spines = {sp["title"]: sp["h"] for sp in r["readSpines"]}
                self.assertEqual(max(spines, key=spines.get), "The Power Broker", "the longest book is the thickest")
                scale = min(1.0, r["caseWidth"] / 640)
                if width == "desktop":
                    self.assertEqual(scale, 1.0, "a computer shows the full-size case")
                else:
                    self.assertLess(scale, 0.75, "a phone's case is narrower")
                grown = {sp["title"] for sp in r["readSpines"] if sp["grown"]}
                for t, h in spines.items():
                    if t in grown:
                        self.assertGreaterEqual(h, pages[t] * 0.2 * scale - 1, t + " only ever grows, to show its lettering")
                    elif pages[t] * 0.2 * scale >= 46:
                        self.assertAlmostEqual(h / pages[t], 0.2 * scale, delta=0.006, msg=t + " is in proportion to its length")
                    else:
                        self.assertAlmostEqual(h, 44, delta=1, msg=t + " is held at the thinnest spine")
                self.assertLess(spines["The Power Broker"], 0.65 * r["nicheWidth"], "the longest book stays narrower than the shelf is wide")
                self.assertLessEqual(r["scrollWidth"], r["viewport"], "no sideways scroll on History")
                # On a phone the books stand narrower than the case, not as bands across it (Alexander, 2026-12-22)
                widest = max(sp["w"] for sp in r["readSpines"])
                if width == "phone":
                    self.assertLess(widest, 0.8 * r["nicheWidth"], "phone spines leave clear room either side")
                self.assertGreater(spines["The Power Broker"], 2 * spines["The Metaphysical Club"],
                                   "1,336 pages stands well over twice as thick as 546")
                s = r["readSheet"]
                self.assertTrue(s["on"] and "The Power Broker" in s["text"], "tapping a read book opens it")
                self.assertGreaterEqual(s["top"], 0)
                self.assertLessEqual(s["bottom"], s["vh"])

    def test_page_at_phone_and_desktop_width(self):
        out = subprocess.run(
            ["node", SCRIPT, f"http://127.0.0.1:{self.port}/vote", os.environ.get("VOTE_UI_SHOTS", "")],
            capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(out.returncode, 0, out.stderr)
        report = json.loads(out.stdout.strip().splitlines()[-1])
        for width, r in report.items():
            with self.subTest(width=width):
                self.assertEqual(r["errors"], [], "no script errors")
                self.assertEqual(r["books"], 5)
                self.assertEqual(r["clipped"], [], "every title and author fits on its spine")
                self.assertEqual(r["clippedAfterScoring"], [], "still fits with a score label beside it")
                self.assertEqual(r["clippedAllScored"], [], "still fits with every book scored")
                self.assertLessEqual(r["scrollWidth"], r["viewport"], "no sideways scroll")
                self.assertEqual(r["labelsBefore"], 0, "no score shows before you vote")
                self.assertIn("a book to read about it and score it", r["hint"])
                self.assertTrue(r["hintAfter"], "the hint goes after the first score")
                self.assertEqual(r["slots"], 0, "no empty boxes on the spines (Alexander, 2026-12-18)")
                self.assertTrue(r["nudged"], "the top book slides out once on a first visit")
                self.assertTrue(r["sheetOpen"], "tapping a book opens it")
                self.assertEqual(r["labelsAfter"], ["+2"], "the scored book shows its score")
                self.assertTrue(r["labelInsideBook"], "the score label sits on its book")
                self.assertGreaterEqual(r["labelFontPx"], 18, "the score is easy to read")
                self.assertEqual(r["count"], "1 of 5 scored")
                self.assertEqual(r["startButton"], "Start voting", "one clear first step")
                self.assertEqual(r["reviewButton"], "Continue voting")
                self.assertTrue(r["continueOpensUnscored"], "the main button opens a book still to score")
                f = r["sheetFits"]
                self.assertGreaterEqual(f["top"], 0, "an open book never runs off the top of a short screen")
                self.assertLessEqual(f["bottom"], f["vh"], "nor off the bottom")
                self.assertTrue(f["scrolls"], "it scrolls inside instead")
                self.assertLess(r["howGap"], 40, "how the vote works sits right under the buttons")
                self.assertEqual(r["reviewRows"], 5)
                self.assertTrue(r["sent"], r.get("sendText"))
                self.assertEqual(r["topCards"], 0, "no running totals while people are still voting")
                self.assertTrue(r["sealedText"] and r["sealedText"][0].endswith("have voted"), r["sealedText"])
                self.assertEqual(r["nextButton"], "Next book \u203a")
                self.assertEqual(r["ticks"], ["-1", "0", "+1", "+2"], "the scale is -1 to +2")
                self.assertEqual(r["scoreWords"], "Would love to read")
                self.assertTrue(r["movedOn"], "the button opens another book")
                self.assertTrue(r["movedToUnscored"], "and it is one still to score")
                self.assertTrue(r["sameOrder"], "a returning visitor finds the books where they left them")
                self.assertGreater(r["thickest"], r["thinnest"] * 1.3, "longer books look thicker")
                self.assertLessEqual(r["thickest"], 72, "but never fat: the longest book is at most 72px")
                self.assertFalse(r["narration"], "no captions narrating the pictures")
                self.assertFalse(r["emptyCritics"], "no empty critics sections")
                self.assertIn("Ties go to", r["howText"], "the voting rules are explained")
                self.assertIn("Would love to read", r["howText"], "each score is spelled out")
                self.assertTrue(r["inBay"], "the books stand inside the bookcase's open bay")
                self.assertEqual(r["spinesGrew"], [], "no spine is thicker than its page count")
                c = r["compare"]
                self.assertEqual(c["button"], "Compare all books")
                self.assertFalse(c["spills"], "the comparison fits the screen")
                self.assertIn("Why this book", c["text"])
                self.assertIn("winner of the Pulitzer Prize and the National Book Award", c["text"], "reasons are filled in")
                self.assertNotIn("Not written yet", c["text"])
                self.assertGreaterEqual(r["bookLefts"], 3, "the books sit a little unevenly, like real ones")
                self.assertLessEqual(r["bookSpread"], 16, "but never far out of line")
                self.assertIn("Pulitzer Prize for Fiction 2025", c["text"], "prizes are filled in")
                self.assertNotIn("Not known", c["text"], "no gaps in the facts")
                if r["viewport"] >= 900:
                    self.assertTrue(c["tableOn"])
                    self.assertEqual(c["columns"], 5, "all five books side by side")
                else:
                    self.assertTrue(c["listOn"])
                    self.assertEqual(c["groups"][:4], ["Length", "Genre", "Published", "Awards"], "grouped by what is compared")
                    self.assertEqual(set(c["booksPerGroup"]), {5}, "every book in every group")
                    self.assertTrue(c["moreHidden"], "descriptions fold away")
                self.assertIn("bookcase.webp", r["caseArt"], "the oak bookcase is drawn round the books")
                self.assertIn("marbled.jpg", r["marble"], "the page sits on the marbled endpaper")
                sg = r["sign"]
                self.assertTrue(sg["loaded"], "the shop sign image loads")
                self.assertEqual(sg["text"], ["TTBB Club", "Book Shop"])
                self.assertTrue(sg["aboveCase"], "the sign hangs above the case")
                self.assertTrue(sg["hintBeside"], "the hint sits to the right of the sign")
                self.assertTrue(sg["textInOval"], "the sign's lettering sits inside the oval")
                if width == "desktop":
                    self.assertLess(r["shelfTop"], 700, "the bookcase starts on the first screen")
                    self.assertLessEqual(abs(r["sideAlign"]["top"]), 3, "side column starts at the case's top moulding")
                    self.assertLessEqual(abs(r["sideAlign"]["bottom"]), 6, "and the ticket ends at the case's feet")
                    self.assertGreater(r["hoverShift"], 4, "a book moves out under the pointer")
                    self.assertGreaterEqual(r["coverWidth"], 200, "a big cover")
                    self.assertTrue(r["aboutBesideCover"], "the description sits beside the cover")
                    self.assertGreaterEqual(r["aboutFontPx"], 19, "larger description text")
                else:
                    self.assertGreaterEqual(r["coverWidth"], 110)


if __name__ == "__main__":
    unittest.main()
