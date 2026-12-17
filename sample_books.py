"""Bookstore details for the books of the round that closed on Dec 17, 2026.

Used only by the preview (/vote?preview=1), which shows the last round's books
in the new bookstore while the next ballot is being put together. Nothing here
is written to the database.

The quotes are real, copied from the reviews named in `who`. Where no review
said something, the line is a summary and marked para (shown without quote
marks). The notes, good_if and skip_if lines are Claude's own read, which the
preview says.
"""

import re

SAMPLE_DETAILS = {
    "the metaphysical club": {
        "year": 2001,
        "kind": "Intellectual history",
        "notices": [
            {"side": "for", "q": "Hugely ambitious, unmistakably brilliant though sometimes elusive.",
             "who": "Janet Maslin, The New York Times"},
            {"side": "for", "q": "The clarity and energy of his writing never fail.",
             "who": "Kenneth Baker, San Francisco Chronicle"},
            {"side": "against", "q": "The book suffers from hyperactive narrative.",
             "who": "Phyllis Rose, The Chronicle of Higher Education"},
            {"side": "against", "q": "Deeply flawed, largely because pragmatism itself is deeply flawed.",
             "who": "Kenan Malik, New Statesman"},
        ],
        "note": "The longest book here, but it reads as linked biographies, so it moves faster "
                "than the page count suggests.",
        "good_if": "you like big ideas told through people",
        "skip_if": "you want a short read this month",
    },
    "the inheritors": {
        "year": 1955,
        "kind": "Novel",
        "notices": [
            {"side": "for", "q": "A many-dimensional and astonishing book.",
             "who": "Isabel Quigly, The Spectator"},
            {"side": "for", "q": "One of the great achievements of the novel is the language in which it is rendered.",
             "who": "Ben Okri, The Irish Times (2021)"},
            {"side": "against", "para": True,
             "q": "Some early readers found it hard to follow, and The Times felt Neanderthals "
                  "belonged in history books, not fiction.",
             "who": "Early reception, as summarized on Wikipedia"},
        ],
        "note": "The shortest book here. Most of it is told through the narrow vocabulary of a "
                "Neanderthal mind, so expect a slow start that pays off at the end.",
        "good_if": "you want a short, strange novel to argue about",
        "skip_if": "you dislike puzzling prose",
    },
    "land is a big deal": {
        "year": 2022,
        "kind": "Economics",
        "notices": [
            {"side": "for", "q": "Convincingly argues for the benefits of LVT.",
             "who": "Jeremy Neiman, Memory Leak"},
            {"side": "against", "q": "It is crucial to acknowledge that its implementation faces real challenges.",
             "who": "Jeremy Neiman, Memory Leak"},
            {"side": "against", "q": "Doucet has skin in the game.",
             "who": "Jeremy Neiman, Memory Leak"},
        ],
        "note": "A clear case for a land value tax, written by an advocate. Good for a lively "
                "meeting, since most of us will have opinions on Austin housing.",
        "good_if": "you want a debate about housing and taxes",
        "skip_if": "you want a story rather than an argument",
    },
    "the land and its people": {
        "year": 2026,
        "kind": "Essays",
        "notices": [
            {"side": "for", "q": "Sedaris remains a national treasure.", "who": "Kirkus Reviews"},
            {"side": "for", "q": "A welcome return to form for the much-awarded and much-loved humorist.",
             "who": "Kirkus Reviews"},
            {"side": "against", "q": "Too rote adoption of the grumpy-old-man trope.",
             "who": "Emma Brockes, The Guardian"},
        ],
        "note": "New this year and the lightest pick on the shelf. Easy to read in short sittings.",
        "good_if": "you want to laugh this month",
        "skip_if": "you want something to dig into",
    },
    "hot seat \u2014 hot city": {
        "year": 2026,
        "kind": "Memoir",
        "notices": [
            {"side": "for", "q": "48 U.S. mayors have put their names behind it.",
             "who": "The publisher, Greenleaf Book Group"},
            {"side": "against", "para": True,
             "q": "No independent reviews yet. It is the author's own account of his record.",
             "who": "What we found"},
        ],
        "note": "Austin's former mayor on running the city through its hardest years. "
                "Local, and easy to connect to what we see every day.",
        "good_if": "you want to talk about Austin itself",
        "skip_if": "you want an outside view of the city",
    },
}


def _key(title: str) -> str:
    """Ballot titles carry a year and a subtitle: "Hot Seat \u2014 Hot City: The
    Austin Mayor's Story (2026)". Keep the main title only."""
    t = re.sub(r"\s*\(\d{4}\)\s*$", "", (title or "").lower())
    t = t.split(":")[0].replace(" - ", " \u2014 ")
    return " ".join(t.split())


def details_for(title: str) -> dict:
    """Sample details for a title, or {} when there are none."""
    return SAMPLE_DETAILS.get(_key(title), {})
