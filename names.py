"""Voter name matching.

One place decides whether two typed names are the same person. The page asks for
a name in a free-text box, so the same person shows up as "Matt", "Matthew",
"matt p", or "Matías" depending on the day and the keyboard. Everything that
compares voter names goes through `name_key()`.

Matching rules, in order:
  1. Only the first word counts   — "Matt Smith" and "Matt" are the same person.
  2. Accents and punctuation drop  — "Matías" matches "Matias".
  3. Case is ignored              — "matt" matches "Matt".
  4. Nicknames fold into one name — "Matthew" matches "Matt".
"""

from __future__ import annotations

import unicodedata
from typing import List

# The club. Used to work out who still has not voted.
EXPECTED_VOTERS = [
    "Gloria", "Sheila", "Matias", "Henry", "Matt", "Leah", "Chris", "Scott", "Alexander",
]

# Names that mean the same person. First entry of each group is the canonical
# form. Matias is deliberately its own group — he is not Matt.
_NICKNAME_GROUPS = [
    ("matt", ["matthew", "mathew", "matty", "mattie"]),
    ("matias", ["mathias", "matthias"]),
    ("chris", ["christopher", "kris", "kristopher", "christy"]),
    ("alexander", ["alex", "alexandre", "xander", "sasha"]),
    ("henry", ["hank", "henri"]),
    ("leah", ["lea", "leia"]),
    ("scott", ["scotty", "scottie"]),
    ("sheila", ["shelia", "sheilah", "shiela"]),
    ("gloria", ["glori", "glo"]),
]

_ALIASES = {}
for _canonical, _variants in _NICKNAME_GROUPS:
    _ALIASES[_canonical] = _canonical
    for _variant in _variants:
        _ALIASES[_variant] = _canonical


def name_key(name: str) -> str:
    """Fold a typed name down to one comparable key. Empty string if unusable."""
    first = (name or "").strip().split()
    if not first:
        return ""
    # Strip accents: "Matías" -> "Matias"
    plain = unicodedata.normalize("NFKD", first[0])
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    # Drop anything that is not a letter: "matt." / "matt-p" -> "matt" / "mattp"
    plain = "".join(c for c in plain.lower() if c.isalpha())
    return _ALIASES.get(plain, plain)


def same_person(a: str, b: str) -> bool:
    """True when two typed names belong to the same voter."""
    key = name_key(a)
    return bool(key) and key == name_key(b)


def awaiting_voters(voted_names: List[str]) -> List[str]:
    """Expected voters who have not turned in a ballot yet."""
    voted = {name_key(n) for n in voted_names}
    return [n for n in EXPECTED_VOTERS if name_key(n) not in voted]
