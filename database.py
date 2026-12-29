"""
Book Club database — ranked-choice ballots + waiting-room cards.

Self-contained. Uses SQLite locally, picks up DATABASE_URL if set (Railway
can mount a volume at /app/data or provision Postgres later).
"""

from __future__ import annotations

import json as _json
import logging
import re
import os
from datetime import datetime
from typing import Dict, List, Optional

from sqlalchemy import Column, DateTime, Integer, LargeBinary, String, Text, create_engine, inspect, text
from sqlalchemy.orm import declarative_base, sessionmaker

from names import EXPECTED_VOTERS, awaiting_voters, name_key

logger = logging.getLogger("book-club.db")

# Default to data/book_club.db on a Railway volume mount or locally under ./data
DEFAULT_DB_PATH = os.getenv("BOOK_CLUB_DB_PATH") or os.path.join(
    os.getenv("RAILWAY_VOLUME_MOUNT_PATH", "./data"), "book_club.db"
)
os.makedirs(os.path.dirname(DEFAULT_DB_PATH), exist_ok=True)

DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DEFAULT_DB_PATH}")

# SQLAlchemy needs check_same_thread=False for SQLite under FastAPI's async routes
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class BookVote(Base):
    __tablename__ = "book_votes"

    id = Column(Integer, primary_key=True)
    voter_name = Column(String, nullable=False, unique=True, index=True)
    vote_data = Column(Text, nullable=False)  # JSON: {rank1, rank2, rank3, rank4, veto}
    ip_address = Column(String, nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class VoteCard(Base):
    """User-submitted cards shown while waiting for all votes."""

    __tablename__ = "vote_cards"

    id = Column(Integer, primary_key=True)
    author = Column(String, nullable=False)
    text = Column(Text, nullable=False)
    # A secret handed to the writer's browser, so only they can remove the note.
    owner_key = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class Book(Base):
    """Ballot candidates. status: 'active' (votable), 'suggested' (awaiting
    admin approval), 'archived' (retired when a round is reset)."""

    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    pages = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    url = Column(String, nullable=True)
    status = Column(String, nullable=False, default="active", index=True)
    suggested_by = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    # Bookstore details, all optional and edited by the admin. Added Dec 2026;
    # init_db() adds the columns to an older database.
    year = Column(Integer, nullable=True)        # first published
    kind = Column(String, nullable=True)         # "Novel", "Intellectual history"...
    cover_url = Column(String, nullable=True)    # admin override; else looked up
    notices = Column(Text, nullable=True)        # JSON list, see clean_notices()
    note = Column(Text, nullable=True)           # the bookseller's note (club's take)
    good_if = Column(String, nullable=True)      # "Why this book"
    skip_if = Column(String, nullable=True)      # "Why not"
    spine = Column(Text, nullable=True)          # JSON {bg, ink, ink2, type}: the real cover's look


class CoverCache(Base):
    """Cover image looked up for a title + author, so each book is looked up
    once. url is empty when nothing was found (retried after a week)."""

    __tablename__ = "cover_cache"

    key = Column(String, primary_key=True)
    url = Column(String, nullable=False, default="")
    checked_at = Column(DateTime, default=datetime.utcnow)


class CoverImage(Base):
    """The cover picture itself, kept so the page serves it from our domain."""

    __tablename__ = "cover_images"

    key = Column(String, primary_key=True)
    mime = Column(String, nullable=False, default="image/jpeg")
    data = Column(LargeBinary, nullable=False)
    fetched_at = Column(DateTime, default=datetime.utcnow)


class VoteRound(Base):
    """Frozen snapshot of a completed voting round, written on admin reset.

    snapshot JSON: {label, books, ballots, results, cards, winner}
    winner/total_ballots duplicated as columns for cheap history listings."""

    __tablename__ = "vote_rounds"

    id = Column(Integer, primary_key=True)
    label = Column(String, nullable=True)
    winner = Column(String, nullable=True)
    total_ballots = Column(Integer, nullable=False, default=0)
    snapshot = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Setting(Base):
    """Simple key/value store for admin-controlled site state, e.g.
    voting_open and suggestions_open ("1"/"0")."""

    __tablename__ = "settings"

    key = Column(String, primary_key=True)
    value = Column(String, nullable=False)


# Defaults applied when a setting has never been written.
_SETTING_DEFAULTS = {"voting_open": "1", "suggestions_open": "1"}


# Columns added to `books` after the table first shipped. create_all() never
# alters an existing table, so init_db() adds whichever ones are missing.
_BOOK_EXTRA_COLUMNS = {
    "year": "INTEGER",
    "kind": "VARCHAR",
    "cover_url": "VARCHAR",
    "notices": "TEXT",
    "note": "TEXT",
    "good_if": "VARCHAR",
    "skip_if": "VARCHAR",
    "spine": "TEXT",
}


def _add_missing_book_columns() -> List[str]:
    existing = {c["name"] for c in inspect(engine).get_columns("books")}
    added = []
    with engine.begin() as conn:
        for name, sql_type in _BOOK_EXTRA_COLUMNS.items():
            if name not in existing:
                conn.execute(text(f"ALTER TABLE books ADD COLUMN {name} {sql_type}"))
                added.append(name)
    if added:
        logger.info(f"Added book columns: {', '.join(added)}")
    return added


def _add_missing_card_columns() -> None:
    existing = {c["name"] for c in inspect(engine).get_columns("vote_cards")}
    if "owner_key" not in existing:
        with engine.begin() as conn:
            conn.execute(text("ALTER TABLE vote_cards ADD COLUMN owner_key VARCHAR"))


def init_db() -> None:
    """Create tables on startup and add any new book columns. Idempotent."""
    Base.metadata.create_all(bind=engine)
    _add_missing_book_columns()
    _add_missing_card_columns()


# ---------------------------------------------------------------------------
# Notices: what critics said, for and against. Stored on Book.notices as JSON.

MAX_NOTICES = 8
_NOTICE_LIMITS = {"q": 600, "who": 200, "url": 500}


def clean_notices(raw) -> List[Dict]:
    """Normalize a list of notices into [{side, q, who, url, para}].

    side is "for" or "against". q is the quote (or a summary when para is
    true, shown without quote marks). who names the critic and publication.
    url is optional and must be http(s). Anything malformed is dropped."""
    if isinstance(raw, str):
        try:
            raw = _json.loads(raw)
        except Exception:
            return []
    if not isinstance(raw, list):
        return []
    out: List[Dict] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        side = str(item.get("side") or "").strip().lower()
        if side not in ("for", "against"):
            continue
        q = " ".join(str(item.get("q") or "").split())[: _NOTICE_LIMITS["q"]]
        who = " ".join(str(item.get("who") or "").split())[: _NOTICE_LIMITS["who"]]
        if not q or not who:
            continue
        url = str(item.get("url") or "").strip()[: _NOTICE_LIMITS["url"]]
        if url and not (url.startswith("https://") or url.startswith("http://")):
            url = ""
        out.append({"side": side, "q": q, "who": who, "url": url,
                    "para": bool(item.get("para"))})
        if len(out) >= MAX_NOTICES:
            break
    return out


def clean_book_url(raw) -> str:
    """A book's link, kept only when it is http(s). Anything else (notably a
    javascript: address) becomes blank, the same rule clean_notices applies
    to critic links: escaping alone does not stop a javascript: scheme, and
    book addresses are rendered as links on the public page."""
    url = str(raw or "").strip()
    if url and not (url.startswith("https://") or url.startswith("http://")):
        return ""
    return url


# ---------------------------------------------------------------------------
# Cover cache


def cover_cache_key(title: str, author: str) -> str:
    return (" ".join((title or "").lower().split()) + "|"
            + " ".join((author or "").lower().split()))[:400]


def get_cached_cover(key: str) -> Optional[Dict]:
    """{url, checked_at} or None when this book was never looked up."""
    db = SessionLocal()
    try:
        row = db.query(CoverCache).filter(CoverCache.key == key).first()
        if not row:
            return None
        return {"url": row.url or "", "checked_at": row.checked_at}
    finally:
        db.close()


def get_cover_image(key: str) -> Optional[Dict]:
    db = SessionLocal()
    try:
        row = db.query(CoverImage).filter(CoverImage.key == key).first()
        return {"mime": row.mime, "data": row.data} if row else None
    finally:
        db.close()


def set_cover_image(key: str, data: bytes, mime: str) -> None:
    db = SessionLocal()
    try:
        row = db.query(CoverImage).filter(CoverImage.key == key).first()
        if row:
            row.data, row.mime, row.fetched_at = data, mime, datetime.utcnow()
        else:
            db.add(CoverImage(key=key, data=data, mime=mime, fetched_at=datetime.utcnow()))
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"set_cover_image failed: {e}")
    finally:
        db.close()


def set_cached_cover(key: str, url: str) -> None:
    db = SessionLocal()
    try:
        row = db.query(CoverCache).filter(CoverCache.key == key).first()
        if row:
            row.url = url or ""
            row.checked_at = datetime.utcnow()
        else:
            db.add(CoverCache(key=key, url=url or "", checked_at=datetime.utcnow()))
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"set_cached_cover failed: {e}")
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Helpers — copied from Life's backend/database.py, unchanged behavior.


def upsert_book_vote(voter_name: str, vote_data: dict, ip_address: str = None) -> Dict:
    """Insert or update a vote, matching the voter by name (see `names.name_key`)."""
    db = SessionLocal()
    try:
        key = name_key(voter_name)
        rows = db.query(BookVote).all()
        row = None
        for r in rows:
            if name_key(r.voter_name) == key:
                row = r
                break

        updated = row is not None
        if row:
            row.voter_name = voter_name
            row.vote_data = _json.dumps(vote_data)
            row.updated_at = datetime.utcnow()
        else:
            db.add(BookVote(voter_name=voter_name, vote_data=_json.dumps(vote_data)))
        db.commit()
        return {"success": True, "updated": updated}
    except Exception as e:
        logger.error(f"Error upserting book vote: {e}")
        db.rollback()
        return {"success": False, "reason": "error"}
    finally:
        db.close()


# Score voting (from December 2026): each voter gives every book a whole score
# from -1 (would rather not) to +2 (would love to read). Highest total wins;
# ties go to the book with fewer -1s, then more +2s. Ballots are stored as
# {"scores": {title: score}}. The first ballots used -2 to +3; past rounds are
# read with that wider range so nothing already cast is lost.
SCORE_MIN = -1
SCORE_MAX = 2
PAST_SCORE_MIN, PAST_SCORE_MAX = -2, 3
SCORE_VALUES = list(range(SCORE_MIN, SCORE_MAX + 1))


def clean_scores(raw, lo: int = SCORE_MIN, hi: int = SCORE_MAX) -> Dict[str, int]:
    """Keep only whole scores in range, keyed by non-empty titles."""
    out: Dict[str, int] = {}
    if not isinstance(raw, dict):
        return out
    for title, value in raw.items():
        if not isinstance(title, str) or not title.strip():
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            continue
        if isinstance(value, float) and not value.is_integer():
            continue
        n = int(value)
        if lo <= n <= hi:
            out[title.strip()] = n
    return out


def score_tally(ballots: List[Dict[str, int]], titles: Optional[List[str]] = None) -> List[Dict]:
    """Best first: total, then fewest lowest scores, then most top scores, then title.

    `titles` adds books nobody scored yet, so every book on the ballot shows.
    Each entry carries the spread: how many voters gave each score.
    """
    books = {}
    for t in (titles or []):
        books.setdefault(t, {v: 0 for v in SCORE_VALUES})
    for scores in ballots:
        for t, v in scores.items():
            books.setdefault(t, {v2: 0 for v2 in SCORE_VALUES})[v] += 1
    rows = []
    for t, spread in books.items():
        total = sum(v * n for v, n in spread.items())
        rows.append({
            "title": t,
            "total": total,
            "voters": sum(spread.values()),
            "spread": {str(v): spread[v] for v in SCORE_VALUES},
            "lows": spread[SCORE_MIN],
            "highs": spread[SCORE_MAX],
        })
    rows.sort(key=lambda r: (-r["total"], r["lows"], -r["highs"], r["title"]))
    return rows


def _same_place(a: Dict, b: Dict) -> bool:
    return (a["total"], a["lows"], a["highs"]) == (b["total"], b["lows"], b["highs"])


def get_vote_results() -> Dict:
    """Score results, or the old ranked-choice count for a round that still
    holds ranked ballots (anything cast before score voting shipped)."""
    db = SessionLocal()
    try:
        rows = db.query(BookVote).all()
        parsed = []
        for row in rows:
            try:
                parsed.append((row.voter_name, _json.loads(row.vote_data)))
            except Exception:
                continue
        active_titles = [b.title for b in db.query(Book).filter(Book.status == "active").all()]
    finally:
        db.close()
    has_scores = any(isinstance(d, dict) and "scores" in d for _, d in parsed)
    if parsed and not has_scores:
        return get_ranked_results()
    ballots = [clean_scores(d.get("scores")) for _, d in parsed if isinstance(d, dict) and "scores" in d]
    tally = score_tally(ballots, active_titles)
    tiebreak = None
    tied = []
    if len(tally) >= 2 and tally[0]["total"] == tally[1]["total"]:
        if _same_place(tally[0], tally[1]):
            tied = [r["title"] for r in tally if _same_place(r, tally[0])]
        elif tally[0]["lows"] != tally[1]["lows"]:
            tiebreak = "fewest_lows"
        else:
            tiebreak = "most_highs"
    voter_names = [n for n, d in parsed if isinstance(d, dict) and "scores" in d]
    return {
        "method": "score",
        "books": tally,
        "tiebreak": tiebreak,
        "tied_winners": tied,
        # Worst to best, like the ranked count, so reset_round and History
        # read the winner from the end of the list either way.
        "ranking": [r["title"] for r in reversed(tally)] if ballots else [],
        "rounds": [],
        "vetoed": [],
        "total_ballots": len(ballots),
        "voters": voter_names,
        "awaiting": awaiting_voters(voter_names),
        "expected_voters": list(EXPECTED_VOTERS),
    }


def get_ranked_results() -> Dict:
    """Ranked choice voting (instant runoff) with veto elimination.

    Used until December 2026; kept so a round with ranked ballots still counts."""
    db = SessionLocal()
    try:
        rows = db.query(BookVote).all()
        ballots = []
        vetoed = set()
        for row in rows:
            try:
                ballot = _json.loads(row.vote_data)
            except Exception:
                continue
            prefs = [ballot.get("rank1"), ballot.get("rank2"), ballot.get("rank3"), ballot.get("rank4")]
            prefs = [b for b in prefs if b]
            ballots.append(prefs)
            v = ballot.get("veto")
            if v:
                vetoed.add(v)

        if vetoed:
            ballots = [[b for b in prefs if b not in vetoed] for prefs in ballots]

        candidates = set()
        for prefs in ballots:
            candidates.update(prefs)

        all_first_choices: Dict[str, int] = {c: 0 for c in candidates}
        for prefs in ballots:
            for b in prefs:
                if b in candidates:
                    all_first_choices[b] += 1
                    break
        all_candidates = set(candidates)
        zero_vote_books = {b for b, c in all_first_choices.items() if c == 0}
        candidates -= zero_vote_books
        ranking: List[str] = []

        rounds = []

        def _nth_place_counts(books, rank_pos, active=None):
            """How many ballots put each book at `rank_pos` (0-indexed) once
            the ballot is narrowed to the books still standing.

            `active` is the set of books still in the running. Eliminated books
            are dropped from the ballot before positions are read, so a voter's
            backup choice is their best surviving choice rather than one that
            was knocked out rounds ago. Defaults to every book on the ballot.
            """
            pc = {b: 0 for b in books}
            for prefs in ballots:
                live = prefs if active is None else [b for b in prefs if b in active]
                if rank_pos < len(live) and live[rank_pos] in pc:
                    pc[live[rank_pos]] += 1
            return pc

        def _order_best_first(books, first_counts, active):
            """Best to worst: first-place votes, then 2nd, 3rd and 4th place
            support among the books still standing. Falls back to the title so
            the order never depends on set iteration order."""
            s2 = _nth_place_counts(books, 1, active)
            s3 = _nth_place_counts(books, 2, active)
            s4 = _nth_place_counts(books, 3, active)
            return sorted(
                books,
                key=lambda b: (
                    -first_counts.get(b, 0),
                    -s2.get(b, 0),
                    -s3.get(b, 0),
                    -s4.get(b, 0),
                    b,
                ),
            )

        # Books nobody ranked first are out before counting starts, but they are
        # not interchangeable: order them by how much backup support they drew,
        # so the runner-up on the page is the book voters actually placed second
        # rather than whichever title happens to sort last. `ranking` runs worst
        # to best; the page reverses it.
        eliminated_order = list(
            reversed(_order_best_first(zero_vote_books, all_first_choices, all_candidates))
        )

        while candidates:
            counts: Dict[str, int] = {c: 0 for c in candidates}
            active_ballots = 0
            for prefs in ballots:
                for b in prefs:
                    if b in candidates:
                        counts[b] += 1
                        active_ballots += 1
                        break

            # Title as the last key: books sitting on equal counts must not be
            # ordered by set iteration order, which can change between runs.
            sorted_counts = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

            # Display only, and deliberately NOT narrowed to the surviving
            # books: the page labels these "2nd/3rd/4th", so they have to be
            # the positions people actually wrote on their ballots. The
            # tie-breaks below narrow first, which is a different question.
            second_counts = _nth_place_counts(candidates, 1)
            third_counts = _nth_place_counts(candidates, 2)
            fourth_counts = _nth_place_counts(candidates, 3)

            round_info = {
                "counts": {b: c for b, c in sorted_counts},
                "counts_2nd": {b: second_counts.get(b, 0) for b, _ in sorted_counts},
                "counts_3rd": {b: third_counts.get(b, 0) for b, _ in sorted_counts},
                "counts_4th": {b: fourth_counts.get(b, 0) for b, _ in sorted_counts},
                "active_ballots": active_ballots,
            }

            if sorted_counts and active_ballots > 0:
                top_book, top_votes = sorted_counts[0]
                if top_votes > active_ballots / 2 or len(candidates) <= 2:
                    if len(candidates) == 2 and len(sorted_counts) == 2:
                        b1, v1 = sorted_counts[0]
                        b2, v2 = sorted_counts[1]
                        if v1 == v2:
                            resolved = False
                            for rp in [1, 2, 3]:
                                pc = _nth_place_counts({b1, b2}, rp, candidates)
                                if pc[b1] != pc[b2]:
                                    top_book = b1 if pc[b1] > pc[b2] else b2
                                    round_info["tiebreak_used"] = rp + 1
                                    resolved = True
                                    break
                            if not resolved:
                                round_info["tied_winners"] = [b1, b2]
                                rounds.append(round_info)
                                # Tied down to the 4th choice — nothing left to
                                # separate them, so order by title for a stable
                                # page rather than by set iteration order.
                                ranking = eliminated_order + sorted([b1, b2], reverse=True)
                                break
                    round_info["winner"] = top_book
                    rounds.append(round_info)
                    remaining = list(
                        reversed(
                            _order_best_first(
                                [b for b, _ in sorted_counts if b != top_book],
                                counts,
                                candidates,
                            )
                        )
                    )
                    ranking = eliminated_order + remaining + [top_book]
                    break

            if sorted_counts:
                min_votes = sorted_counts[-1][1]
                tied_last = [b for b, c in sorted_counts if c == min_votes]

                if len(tied_last) > 1:
                    for rank_pos in [1, 2, 3]:
                        pos_counts = _nth_place_counts(tied_last, rank_pos, candidates)
                        min_pos = min(pos_counts.values())
                        still_tied = [b for b, c in pos_counts.items() if c == min_pos]
                        if len(still_tied) < len(tied_last):
                            tied_last = still_tied
                            round_info["tiebreak_used"] = rank_pos + 1
                            if len(tied_last) == 1:
                                break

                remaining_after = len(candidates) - len(tied_last)
                if remaining_after < 2 and len(tied_last) > 1 and len(candidates) > 2:
                    num_to_elim = len(candidates) - 2
                    backup_scores = {}
                    for b in tied_last:
                        score = sum(
                            _nth_place_counts([b], rp, candidates).get(b, 0)
                            for rp in [1, 2, 3]
                        )
                        backup_scores[b] = score
                    sorted_by_backup = sorted(tied_last, key=lambda b: (backup_scores[b], b))
                    tied_last = sorted_by_backup[:num_to_elim]
                    if not round_info.get("tiebreak_used"):
                        round_info["tiebreak_used"] = "backup"

                if len(tied_last) == len(candidates):
                    round_info["tied_winners"] = sorted(candidates)
                    rounds.append(round_info)
                    ranking = eliminated_order + list(
                        reversed(
                            _order_best_first(
                                [b for b, _ in sorted_counts], counts, candidates
                            )
                        )
                    )
                    break

                round_info["eliminated"] = tied_last[0] if len(tied_last) == 1 else tied_last
                for b in (tied_last if isinstance(tied_last, list) else [tied_last]):
                    candidates.discard(b)
                    eliminated_order.append(b)
            else:
                break

            rounds.append(round_info)

        voter_names = [row.voter_name for row in rows]
        return {
            "method": "ranked",
            "vetoed": sorted(vetoed),
            "rounds": rounds,
            "ranking": ranking,
            "total_ballots": len(ballots),
            "voters": voter_names,
            # Who is still missing. Worked out here so nickname matching lives
            # in one place instead of being re-implemented in the page's JS.
            "awaiting": awaiting_voters(voter_names),
            "expected_voters": list(EXPECTED_VOTERS),
        }
    finally:
        db.close()


def get_all_ballots() -> List[Dict]:
    """Return every ballot with voter name and choices."""
    db = SessionLocal()
    try:
        rows = db.query(BookVote).order_by(BookVote.created_at).all()
        results = []
        for row in rows:
            try:
                ballot = _json.loads(row.vote_data)
            except Exception:
                continue
            if isinstance(ballot, dict) and "scores" in ballot:
                results.append({"voter": row.voter_name, "scores": clean_scores(ballot.get("scores"), PAST_SCORE_MIN, PAST_SCORE_MAX)})
                continue
            results.append({
                "voter": row.voter_name,
                "rank1": ballot.get("rank1"),
                "rank2": ballot.get("rank2"),
                "rank3": ballot.get("rank3"),
                "rank4": ballot.get("rank4"),
                "veto": ballot.get("veto"),
            })
        return results
    finally:
        db.close()


def delete_ballot_by_name(voter_name: str) -> bool:
    db = SessionLocal()
    try:
        row = db.query(BookVote).filter(BookVote.voter_name == voter_name).first()
        if not row:
            return False
        db.delete(row)
        db.commit()
        return True
    finally:
        db.close()


def get_vote_cards() -> List[Dict]:
    db = SessionLocal()
    try:
        rows = db.query(VoteCard).order_by(VoteCard.created_at.desc()).all()
        return [
            {
                "id": r.id,
                "author": r.author,
                "text": r.text,
                "created_at": r.created_at.isoformat(),
            }
            for r in rows
        ]
    finally:
        db.close()


def add_vote_card(author: str, text: str) -> Dict:
    """Save a note. The returned owner_key goes only to the writer's browser."""
    import secrets
    db = SessionLocal()
    try:
        card = VoteCard(author=author, text=text, owner_key=secrets.token_urlsafe(24))
        db.add(card)
        db.commit()
        db.refresh(card)
        return {
            "id": card.id,
            "author": card.author,
            "text": card.text,
            "created_at": card.created_at.isoformat(),
            "owner_key": card.owner_key,
        }
    finally:
        db.close()


def delete_vote_card(card_id: int, owner_key: Optional[str] = None, admin: bool = False) -> Optional[bool]:
    """Remove a note: its writer (by owner_key) or the admin. None when the key is wrong."""
    import hmac
    db = SessionLocal()
    try:
        card = db.query(VoteCard).filter(VoteCard.id == card_id).first()
        if not card:
            return False
        if not admin and not (card.owner_key and owner_key and hmac.compare_digest(card.owner_key, owner_key)):
            return None
        db.delete(card)
        db.commit()
        return True
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Books — ballot candidates, suggestions, and round history.

# The list that was hardcoded in the frontend before books moved to the DB.
# Seeded once so the round in progress at deploy time keeps working.
LEGACY_BOOKS = [
    {"title": "America's Constitution: A Biography", "author": "Akhil Reed Amar", "pages": 657, "description": "A comprehensive, entertaining account of what the Constitution says and why it says it, by one of the era's leading constitutional law scholars.", "url": "https://www.goodreads.com/book/show/843764.America_s_Constitution"},
    {"title": "Americanos", "author": "John Charles Chasteen", "pages": 206, "description": "A vivid, cinematic history of Latin America's wars of independence, from Bolivar and San Martin to lesser-known patriots who shaped nineteen new republics.", "url": "https://www.goodreads.com/book/show/2433911.Americanos"},
    {"title": "A Sand County Almanac", "author": "Aldo Leopold", "pages": 228, "description": "A landmark of the conservation movement, these essays advocate a 'land ethic' -- a responsible relationship between people and the land they inhabit.", "url": "https://www.goodreads.com/book/show/210404.A_Sand_County_Almanac_and_Sketches_Here_and_There"},
    {"title": "Whale", "author": "Cheon Myeong-kwan", "pages": 320, "description": "A magical realist Korean novel following three extraordinary women -- one who chases whales, her elephant-whispering daughter, and a one-eyed beekeeper. Shortlisted for the International Booker Prize.", "url": "https://www.goodreads.com/book/show/29382499-whale"},
    {"title": "Caste", "author": "Isabel Wilkerson", "pages": 496, "description": "Examines American racism as a caste system, drawing parallels with India and Nazi Germany to reveal how hierarchy, exclusion, and purity shape societies.", "url": "https://www.goodreads.com/book/show/51152447-caste"},
    {"title": "Frederick Douglass: Prophet of Freedom", "author": "David W. Blight", "pages": 912, "description": "The definitive biography of the abolitionist, writer, and orator, drawing on new sources to capture Douglass's extraordinary life. Winner of the 2019 Pulitzer Prize for History.", "url": "https://www.goodreads.com/book/show/38530663-frederick-douglass"},
    {"title": "The Radicalism of the American Revolution", "author": "Gordon S. Wood", "pages": 447, "description": "Argues the Revolution was far more radical than previously understood, fundamentally transforming American society from monarchy to democracy. Winner of the 1993 Pulitzer Prize.", "url": "https://www.goodreads.com/book/show/6956.The_Radicalism_of_the_American_Revolution"},
    {"title": "Black Reconstruction in America", "author": "W. E. B. Du Bois", "pages": 746, "description": "A groundbreaking 1935 history that challenged prevailing narratives by centering Black agency during the Civil War and Reconstruction, revealing the era's democratic promise.", "url": "https://www.goodreads.com/book/show/184612.Black_Reconstruction_in_America_1860_1880"},
    {"title": "Parting the Waters", "author": "Taylor Branch", "pages": 1064, "description": "The first volume of Branch's epic trilogy on MLK and the Civil Rights movement, covering the Montgomery boycott through the 1963 March on Washington. Pulitzer Prize winner.", "url": "https://www.goodreads.com/book/show/99199.Parting_the_Waters"},
    {"title": "A Clearing in the Distance", "author": "Witold Rybczynski", "pages": 352, "description": "Biography of Frederick Law Olmsted, designer of Central Park and Boston's Emerald Necklace, who was also a journalist whose dispatches on slavery became essential American documents.", "url": "https://www.goodreads.com/book/show/344846.A_Clearing_in_the_Distance"},
    {"title": "The Great Leveler", "author": "Walter Scheidel", "pages": 504, "description": "Argues that throughout history, only catastrophic violence -- mass warfare, revolution, state collapse, and plague -- has significantly reduced economic inequality.", "url": "https://www.goodreads.com/book/show/31951505-the-great-leveler"},
    {"title": "Material World", "author": "Ed Conway", "pages": 512, "description": "A vivid account of the six raw materials — sand, salt, iron, copper, oil, and lithium — that underpin modern civilization, tracing them from mine to the products we can't live without.", "url": "https://www.goodreads.com/book/show/125937631-material-world"},
]


def _book_to_dict(b: Book) -> Dict:
    return {
        "id": b.id,
        "title": b.title,
        "author": b.author,
        "pages": b.pages,
        "desc": b.description or "",
        "url": b.url or "",
        "status": b.status,
        "suggested_by": b.suggested_by,
        "created_at": b.created_at.isoformat() if b.created_at else None,
        "year": b.year,
        "kind": b.kind or "",
        "cover_url": b.cover_url or "",
        "notices": clean_notices(b.notices),
        "note": b.note or "",
        "good_if": b.good_if or "",
        "skip_if": b.skip_if or "",
        "spine": clean_spine(b.spine),
        "prizes": known_prizes_for(b.title),
    }


# Bookstore fields a caller may set on a book, besides title/author/pages/
# description/url/status. Shared by add_book, update_book and copy_round_books.
BOOK_DETAIL_FIELDS = ("year", "kind", "cover_url", "notices", "note", "good_if", "skip_if", "spine")


def _detail_values(fields: Dict) -> Dict:
    """Pick the bookstore fields out of `fields`, ready for the Book model."""
    out: Dict = {}
    for attr in BOOK_DETAIL_FIELDS:
        if attr not in fields or fields[attr] is None:
            continue
        value = fields[attr]
        if attr == "notices":
            value = _json.dumps(clean_notices(value))
        elif attr == "cover_url":
            value = clean_book_url(value)
        elif attr == "spine":
            value = _json.dumps(clean_spine(value)) if clean_spine(value) else None
        elif attr == "year":
            if value == "":
                value = None  # cleared in the admin form
            else:
                try:
                    value = int(value)
                except (TypeError, ValueError):
                    continue
        elif isinstance(value, str):
            value = value.strip()
        out[attr] = value
    return out


# How a book's spine looks on the shelf, taken from its real cover:
# background, title ink, author ink, and one of four type styles.
SPINE_TYPES = ("serif", "spaced", "condensed", "bold")
_HEX = __import__("re").compile(r"^#[0-9a-fA-F]{6}$")


def clean_spine(raw) -> Dict:
    if isinstance(raw, str):
        try:
            raw = _json.loads(raw) if raw.strip() else {}
        except Exception:
            return {}
    if not isinstance(raw, dict):
        return {}
    out = {}
    for k in ("bg", "ink", "ink2"):
        v = raw.get(k)
        if isinstance(v, str) and _HEX.match(v.strip()):
            out[k] = v.strip().lower()
    if raw.get("type") in SPINE_TYPES:
        out["type"] = raw["type"]
    short = raw.get("short")
    if isinstance(short, str) and short.strip():
        out["short"] = " ".join(short.split())[:60]   # the title as printed on the spine
    return out if "bg" in out and "ink" in out else {}


# Spines for the December 2026 ballot, matched to each real cover. Applied at
# startup only to a book of that title whose spine is still unset.
KNOWN_SPINES = {
    "the wilderness warrior": {"bg": "#2f3a2e", "ink": "#c98d4b", "ink2": "#e8dcc0", "type": "serif",
                               "short": "The Wilderness Warrior"},
    "regeneration": {"bg": "#6b7a3a", "ink": "#f2ead3", "type": "spaced"},
    # Orange, from the edition Alexander chose (2026-12-17); was navy and yellow.
    "james": {"bg": "#e8530e", "ink": "#141414", "ink2": "#fbf3cf", "type": "condensed"},
    "land is a big deal": {"bg": "#1d4382", "ink": "#ffffff", "ink2": "#d7e36a", "type": "bold"},
    "headshot": {"bg": "#f2d9cf", "ink": "#d42f1e", "ink2": "#1c1a1a", "type": "bold"},
}


# Seeded spine colours later replaced; a book still wearing one gets the new colours.
_REPLACED_SPINES = [{"bg": "#141c24", "ink": "#f2a81d", "ink2": "#f4f1ea", "type": "condensed"}]


def _known_key(title: str, table: Dict) -> Optional[str]:
    """Match "Regeneration (1991)" or "The Wilderness Warrior Theodore Roosevelt..."."""
    t = _re_year.sub("", title or "").split(":")[0].strip().lower()
    for key in table:
        if t == key or t.startswith(key + " "):
            return key
    return None


def known_spine_for(title: str) -> Optional[Dict]:
    key = _known_key(title, KNOWN_SPINES)
    return KNOWN_SPINES[key] if key else None


_re_year = __import__("re").compile(r"[ ]*[(][0-9]{4}[)][ ]*$")


KNOWN_KINDS = {
    "regeneration": "Novel",
    "james": "Novel",
    "the wilderness warrior": "History",
    "headshot": "Novel",
    "land is a big deal": "Economics",
}


def seed_known_spines() -> int:
    db = SessionLocal()
    try:
        n = 0
        for b in db.query(Book).all():
            kind_key = _known_key(b.title, KNOWN_KINDS)
            if kind_key and not (b.kind or "").strip():
                b.kind = KNOWN_KINDS[kind_key]
            spine = known_spine_for(b.title)
            if not spine:
                continue
            stored = clean_spine(b.spine)
            # Unset, set by this seed before it knew the short title, or an old seeded colour since replaced.
            if (not stored or ({k: v for k, v in spine.items() if k != "short"} == stored and "short" in spine)
                    or stored in _REPLACED_SPINES):
                b.spine = _json.dumps(spine)
                n += 1
        db.commit()
        return n
    except Exception as e:
        db.rollback()
        logger.error(f"seed_known_spines failed: {e}")
        return 0
    finally:
        db.close()


# Even-length descriptions for the ballot books (Alexander, 2026-12-17: "All
# descriptions should be around the same length"). Written once over the
# stored ones; an admin edit after that is kept.
BLURBS_SETTING = "blurbs_v1"
KNOWN_BLURBS = {
    "regeneration": "Craiglockhart war hospital, 1917. The decorated officer and poet Siegfried Sassoon has publicly refused to keep fighting, and the army doctor W. H. R. Rivers must decide whether to send him back. Real people and invented ones meet in a spare, unflinching novel about what war does to the mind.",
    "james": "Huckleberry Finn's journey down the Mississippi, told this time by the enslaved man Jim. Everett gives him his own voice, wit and hidden learning, and turns a famous American story into something harrowing, funny and new.",
    "the wilderness warrior": "Douglas Brinkley's history of Theodore Roosevelt the naturalist: the bird-watcher and hunter who, as president, protected about 230 million acres, from national forests and bird refuges to the first national monuments. A long, detailed account of how American conservation began.",
    "headshot": "Eight teenage girls meet at a run-down boxing gym in Reno to fight for the Daughters of America Cup. Each bout is a chapter, and each one jumps back and forward through the boxers' lives. A short, sharp debut novel about ambition, bodies and growing up.",
    "land is a big deal": "Lars Doucet argues that rising land values quietly drive high rents and low wages, because owners collect gains the whole community creates. He makes a plain-spoken case for Henry George's fix, a tax on the value of land, and answers the usual objections.",
}


# Earlier blurbs replaced by better ones. A stored description still equal to
# one of these was never edited by hand, so the new blurb takes its place.
_REPLACED_BLURBS = {
    "james": [KNOWN_BLURBS["james"] + " Winner of the 2025 Pulitzer Prize for Fiction."],
}


def seed_known_blurbs() -> int:
    """Write KNOWN_BLURBS over the stored descriptions, once."""
    db = SessionLocal()
    try:
        changed = False
        for b in db.query(Book).all():
            key = _known_key(b.title, KNOWN_BLURBS)
            if key and b.description in _REPLACED_BLURBS.get(key, []):
                b.description = KNOWN_BLURBS[key]
                changed = True
        if changed:
            db.commit()
        if db.query(Setting).filter(Setting.key == BLURBS_SETTING).first():
            return 0
        n = 0
        for b in db.query(Book).all():
            key = _known_key(b.title, KNOWN_BLURBS)
            if key:
                b.description = KNOWN_BLURBS[key]
                n += 1
        db.add(Setting(key=BLURBS_SETTING, value="1"))
        db.commit()
        return n
    except Exception as e:
        db.rollback()
        logger.error(f"seed_known_blurbs failed: {e}")
        return 0
    finally:
        db.close()


# What critics said about the December 2026 ballot, quoted word for word from
# the linked pages (checked 2026-12-17). Where no criticism could be found in a
# readable review, none is listed rather than one made up.
KNOWN_NOTICES = {
    "regeneration": [
        {"side": "for", "q": "The extent of that empathy earns Barker\u2019s work a place on the shelf of WW I literature.",
         "who": "Kirkus Reviews", "url": "https://www.kirkusreviews.com/book-reviews/pat-barker/regeneration/"},
        {"side": "against", "q": "Don\u2019t look here for the dramatic sweep of a war novel",
         "who": "Kirkus Reviews", "url": "https://www.kirkusreviews.com/book-reviews/pat-barker/regeneration/"},
    ],
    "james": [
        {"side": "for", "q": "This is Everett\u2019s most thrilling novel, but also his most soulful.",
         "who": "Dwight Garner, The New York Times", "url": "https://en.wikipedia.org/wiki/James_(novel)"},
        {"side": "for", "q": "Gripping, painful, funny, horrifying, this is multi-level entertainment, a consummate performance to the last.",
         "who": "Anthony Cummins, The Guardian", "url": "https://uk.style.yahoo.com/james-percival-everett-review-gripping-060025384.html"},
        {"side": "against", "q": "The Jim-Huck relationship, so moving and tender, is given a gloss that entirely changes its nature \u2026 not for the better in my view.",
         "who": "Suzi Feay, The Spectator", "url": "https://spectator.com/article/the-slaves-story-james-by-percival-everett-reviewed/"},
    ],
    "the wilderness warrior": [
        {"side": "for", "q": "Magisterial and timely, given the manifold environmental crises facing the current administration.",
         "who": "Kirkus Reviews", "url": "https://www.kirkusreviews.com/book-reviews/douglas-brinkley/the-wilderness-warrior/"},
        {"side": "against", "q": "the book could have used a read-through from a real birder to catch mistakes",
         "who": "Grant McCreary, The Birder\u2019s Library", "url": "https://www.birderslibrary.com/reviews/books/biographies/wilderness_warrior_theodore_roosevelt.htm"},
    ],
    "headshot": [
        {"side": "for", "q": "Make room, American fiction, for a meaningful new voice.",
         "who": "Dwight Garner, The New York Times Book Review", "url": "https://www.penguinrandomhouse.com/books/723031/headshot-by-rita-bullwinkel/"},
        {"side": "for", "q": "A brilliant sports novel.",
         "who": "The Atlantic", "url": "https://www.penguinrandomhouse.com/books/723031/headshot-by-rita-bullwinkel/"},
    ],
    "land is a big deal": [
        {"side": "for", "q": "among the clearest and most compelling writing in support of land value taxes that I\u2019ve seen.",
         "who": "Vitalik Buterin", "url": "https://landisabigdeal.com/"},
        {"side": "against", "q": "Honestly, I don\u2019t see that kind of movement coming out of this book: it\u2019s too wonky.",
         "who": "Tom MacWright", "url": "https://macwright.com/2025/03/22/land-is-a-big-deal"},
    ],
}
KNOWN_YEARS = {"regeneration": 1991, "james": 2024, "the wilderness warrior": 2009, "headshot": 2024, "land is a big deal": 2022}
# Prizes, from the publisher's page or Wikipedia (checked 2026-12-17). Shown with the book, not stored.
KNOWN_PRIZES = {
    "james": "Pulitzer Prize for Fiction 2025; National Book Award 2024; Booker Prize shortlist 2024",
    "headshot": "Pulitzer Prize finalist 2025; Booker Prize longlist 2024",
}
# Why this book, and why not: short reasons for the December 2026 ballot, drawn from
# the reviews above and the books' own facts. Written once, never over the admin's own.
KNOWN_REASONS = {
    "regeneration": (
        "A short, quiet novel about real people in the First World War: Siegfried Sassoon, Wilfred Owen and the doctor W. H. R. Rivers. The first of a trilogy whose last book won the Booker",
        "Almost no battle scenes and a slow plot: it is mostly conversations in a hospital",
    ),
    "james": (
        "The most praised novel of 2024, winner of the Pulitzer Prize and the National Book Award. Funny, fast and harrowing",
        "It leans on Huckleberry Finn, so it reads best if you know Twain's book. One critic felt it changes the Jim and Huck friendship for the worse",
    ),
    "the wilderness warrior": (
        "The full story of how Theodore Roosevelt protected 230 million acres of American wilderness. For anyone who likes big history and the outdoors",
        "960 pages, about 24 hours of reading. Reviewers found it heavy on detail",
    ),
    "headshot": (
        "A short, unusual debut about eight teenage boxers. A Pulitzer finalist and on the Booker longlist",
        "No dialogue and little plot in the usual sense: the fights are told by one hypnotic narrating voice, which not every reader enjoys",
    ),
    "land is a big deal": (
        "A clear, readable case for why rents rise and wages lag, with a concrete fix to argue about",
        "A policy argument, not a story, and wonky in places. Less to discuss if the group wants a novel",
    ),
}
REASONS_SETTING = "reasons_v1"


# Length is not a problem for this club: it read The Power Broker over six months
# (Alexander, 2026-12-18). These phrases are taken out of stored book text, once.
MONTH_PHRASES = (": hard to finish in a month", ", and short enough for one month")
MONTH_FIX_SETTING = "reasons_no_month_v1"


def drop_month_worries() -> int:
    """Remove the 'finish in a month' remarks from saved book text, once."""
    db = SessionLocal()
    try:
        if db.query(Setting).filter(Setting.key == MONTH_FIX_SETTING).first():
            return 0
        n = 0
        for b in db.query(Book).all():
            for field in ("good_if", "skip_if"):
                text = getattr(b, field) or ""
                new = text
                for ph in MONTH_PHRASES:
                    new = new.replace(ph, "")
                if new != text:
                    setattr(b, field, new)
                    n += 1
        db.add(Setting(key=MONTH_FIX_SETTING, value="1"))
        db.commit()
        return n
    except Exception as e:
        db.rollback()
        logger.error(f"drop_month_worries failed: {e}")
        return 0
    finally:
        db.close()


def seed_known_reasons() -> int:
    """Fill "why this book" and "why not" where a ballot book has neither, once."""
    db = SessionLocal()
    try:
        if db.query(Setting).filter(Setting.key == REASONS_SETTING).first():
            return 0
        n = 0
        for b in db.query(Book).all():
            key = _known_key(b.title, KNOWN_REASONS)
            if key and not (b.good_if or "").strip() and not (b.skip_if or "").strip():
                b.good_if, b.skip_if = KNOWN_REASONS[key]
                n += 1
        db.add(Setting(key=REASONS_SETTING, value="1"))
        db.commit()
        return n
    except Exception as e:
        db.rollback()
        logger.error(f"seed_known_reasons failed: {e}")
        return 0
    finally:
        db.close()


NOTICES_SETTING = "notices_v1"


def known_prizes_for(title: str) -> str:
    key = _known_key(title, KNOWN_PRIZES)
    return KNOWN_PRIZES[key] if key else ""


def seed_known_notices() -> int:
    """Fill critics' notices and first-published years where a ballot book has none, once."""
    db = SessionLocal()
    try:
        if db.query(Setting).filter(Setting.key == NOTICES_SETTING).first():
            return 0
        n = 0
        for b in db.query(Book).all():
            key = _known_key(b.title, KNOWN_NOTICES)
            if key and not clean_notices(b.notices):
                b.notices = _json.dumps(clean_notices(KNOWN_NOTICES[key]))
                n += 1
            ykey = _known_key(b.title, KNOWN_YEARS)
            if ykey and not b.year:
                b.year = KNOWN_YEARS[ykey]
        db.add(Setting(key=NOTICES_SETTING, value="1"))
        db.commit()
        return n
    except Exception as e:
        db.rollback()
        logger.error(f"seed_known_notices failed: {e}")
        return 0
    finally:
        db.close()


def seed_books_if_empty() -> int:
    """Seed the legacy hardcoded ballot once. Idempotent."""
    db = SessionLocal()
    try:
        if db.query(Book).count() > 0:
            return 0
        for b in LEGACY_BOOKS:
            db.add(Book(
                title=b["title"], author=b["author"], pages=b.get("pages"),
                description=b.get("description"), url=b.get("url"), status="active",
            ))
        db.commit()
        return len(LEGACY_BOOKS)
    except Exception as e:
        db.rollback()
        logger.error(f"seed_books_if_empty failed: {e}")
        return 0
    finally:
        db.close()


def get_books(status: Optional[str] = None) -> List[Dict]:
    db = SessionLocal()
    try:
        q = db.query(Book)
        if status:
            q = q.filter(Book.status == status)
        return [_book_to_dict(b) for b in q.order_by(Book.created_at).all()]
    finally:
        db.close()


def _find_duplicate_title(db, title: str) -> Optional[Book]:
    """Case-insensitive title match among non-archived books."""
    t = title.strip().lower()
    for b in db.query(Book).filter(Book.status != "archived").all():
        if b.title.strip().lower() == t:
            return b
    return None


def add_book(
    title: str,
    author: str,
    pages: Optional[int] = None,
    description: Optional[str] = None,
    url: Optional[str] = None,
    status: str = "active",
    suggested_by: Optional[str] = None,
    details: Optional[Dict] = None,
) -> Dict:
    db = SessionLocal()
    try:
        if _find_duplicate_title(db, title):
            return {"success": False, "reason": "duplicate"}
        book = Book(
            title=title.strip(), author=author.strip(), pages=pages,
            description=description, url=clean_book_url(url), status=status, suggested_by=suggested_by,
            **_detail_values(details or {}),
        )
        db.add(book)
        db.commit()
        db.refresh(book)
        return {"success": True, "book": _book_to_dict(book)}
    except Exception as e:
        db.rollback()
        logger.error(f"add_book failed: {e}")
        return {"success": False, "reason": "error"}
    finally:
        db.close()


def update_book(book_id: int, fields: Dict) -> Optional[Dict]:
    """Update title/author/pages/description/url/status and the bookstore
    details. A field left out or None is left as it is. Returns None if missing."""
    db = SessionLocal()
    try:
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return None
        for attr in ("title", "author", "pages", "description", "url", "status"):
            if attr in fields and fields[attr] is not None:
                value = fields[attr]
                if attr == "url":
                    value = clean_book_url(value)
                setattr(book, attr, value)
        for attr, value in _detail_values(fields).items():
            setattr(book, attr, value)
        db.commit()
        db.refresh(book)
        return _book_to_dict(book)
    except Exception as e:
        db.rollback()
        logger.error(f"update_book failed: {e}")
        return None
    finally:
        db.close()


def book_has_ballots(book_id: int) -> bool:
    """True if any current ballot scores, ranks or vetoes this book (by title).

    Score ballots store {"scores": {title: n}}; the guard originally checked
    only the legacy rank fields, so for every current score ballot it
    returned False and a scored book could be deleted mid-round."""
    db = SessionLocal()
    try:
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return False
        title = book.title
        for row in db.query(BookVote).all():
            try:
                ballot = _json.loads(row.vote_data)
            except Exception:
                continue
            scores = ballot.get("scores")
            if isinstance(scores, dict) and title in scores:
                return True
            if title in (ballot.get("rank1"), ballot.get("rank2"),
                         ballot.get("rank3"), ballot.get("rank4"), ballot.get("veto")):
                return True
        return False
    finally:
        db.close()


def delete_book(book_id: int) -> str:
    """Returns 'ok', 'not_found', or 'blocked' (referenced by a live ballot)."""
    if book_has_ballots(book_id):
        return "blocked"
    db = SessionLocal()
    try:
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            return "not_found"
        db.delete(book)
        db.commit()
        return "ok"
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Settings — admin-controlled site state (voting/suggestions open or closed).


def get_settings() -> Dict:
    """All settings, with defaults filled in for keys never written."""
    db = SessionLocal()
    try:
        stored = {s.key: s.value for s in db.query(Setting).all()}
        return {**_SETTING_DEFAULTS, **stored}
    finally:
        db.close()


def set_setting(key: str, value: str) -> Dict:
    db = SessionLocal()
    try:
        row = db.query(Setting).filter(Setting.key == key).first()
        if row:
            row.value = value
        else:
            db.add(Setting(key=key, value=value))
        db.commit()
        return {"success": True, "key": key, "value": value}
    except Exception as e:
        db.rollback()
        logger.error(f"set_setting failed: {e}")
        return {"success": False, "reason": "error"}
    finally:
        db.close()


def delete_round(round_id: int) -> bool:
    db = SessionLocal()
    try:
        row = db.query(VoteRound).filter(VoteRound.id == round_id).first()
        if not row:
            return False
        db.delete(row)
        db.commit()
        return True
    finally:
        db.close()


def update_round_label(round_id: int, label: Optional[str]) -> Optional[Dict]:
    """Rename a history entry. Updates both the column and the snapshot JSON."""
    db = SessionLocal()
    try:
        row = db.query(VoteRound).filter(VoteRound.id == round_id).first()
        if not row:
            return None
        row.label = label
        try:
            snap = _json.loads(row.snapshot)
            snap["label"] = label
            row.snapshot = _json.dumps(snap)
        except Exception:
            pass
        db.commit()
        return {"id": row.id, "label": row.label}
    except Exception as e:
        db.rollback()
        logger.error(f"update_round_label failed: {e}")
        return None
    finally:
        db.close()


def reset_round(label: Optional[str] = None, archive: bool = True) -> Dict:
    """Close the current round: optionally snapshot everything into VoteRound,
    then clear ballots + cards and archive all active books. Suggestions survive.
    When archive is False, or there are no ballots, no snapshot is written."""
    results = get_vote_results()
    ballots = get_all_ballots()
    cards = get_vote_cards()
    active_books = get_books("active")
    db = SessionLocal()
    try:
        summary: Dict = {"success": True, "archived_round": False, "winner": None}
        if ballots and archive:
            ranking = results.get("ranking") or []
            winner = ranking[-1] if ranking else None
            snapshot = {
                "last_vote_at": last_vote_at(),
                "label": label,
                "books": active_books,
                "ballots": ballots,
                "results": results,
                "cards": cards,
                "winner": winner,
            }
            db.add(VoteRound(
                label=label, winner=winner, total_ballots=len(ballots),
                snapshot=_json.dumps(snapshot),
            ))
            summary["archived_round"] = True
            summary["winner"] = winner
        summary["ballots_cleared"] = db.query(BookVote).delete()
        summary["cards_cleared"] = db.query(VoteCard).delete()
        summary["books_archived"] = (
            db.query(Book).filter(Book.status == "active").update({"status": "archived"})
        )
        db.commit()
        return summary
    except Exception as e:
        db.rollback()
        logger.error(f"reset_round failed: {e}")
        return {"success": False, "reason": "error"}
    finally:
        db.close()


def copy_round_books(round_id: int, include_winner: bool = False) -> Dict:
    """Put the books from an archived round back on the current ballot.

    Skips the round's winner unless include_winner is True — the club already
    read it — and skips any title already on the ballot or waiting as a
    suggestion. Ballots, cards and settings are left alone; this only adds
    books. Returns {"success", "copied": [titles], "skipped": [{title, reason}]}.
    """
    snapshot = get_round(round_id)
    if snapshot is None:
        return {"success": False, "reason": "not_found"}
    books = snapshot.get("books") or []
    if not books:
        return {"success": False, "reason": "no_books"}

    winner = (snapshot.get("winner") or "").strip().lower()
    copied: List[str] = []
    skipped: List[Dict] = []
    db = SessionLocal()
    try:
        for b in books:
            title = (b.get("title") or "").strip()
            author = (b.get("author") or "").strip()
            if not title or not author:
                continue
            if winner and not include_winner and title.lower() == winner:
                skipped.append({"title": title, "reason": "winner"})
                continue
            if _find_duplicate_title(db, title):
                skipped.append({"title": title, "reason": "duplicate"})
                continue
            db.add(Book(
                title=title,
                author=author,
                pages=b.get("pages"),
                description=b.get("desc") or b.get("description") or None,
                url=b.get("url") or None,
                status="active",
                **_detail_values(b),
            ))
            # Flush so a repeated title inside the same snapshot is caught too.
            db.flush()
            copied.append(title)
        db.commit()
        return {"success": True, "copied": copied, "skipped": skipped}
    except Exception as e:
        db.rollback()
        logger.error(f"copy_round_books failed: {e}")
        return {"success": False, "reason": "error"}
    finally:
        db.close()


def latest_round_books() -> Dict:
    """The books of the most recently closed round, for the bookstore preview
    when the ballot is empty: {"label", "books"}. Empty books when no round."""
    rounds = get_rounds()
    for r in rounds:
        snap = get_round(r["id"]) or {}
        books = snap.get("books") or []
        if books:
            return {"label": snap.get("label") or r.get("label") or "", "books": books}
    return {"label": "", "books": []}


# Every book the club has read, oldest first (Alexander, 2026-12-18). This is
# the starting list: once the admin saves the list in the Admin tab, the saved
# copy (setting READ_LIST_SETTING) is used instead. Dates corrected 2026-12-19.
# "reading" is when the club read it (from its vote to the month before the next vote), shown on its
# spine as a library label, two lines. "month" is the club meeting for that book, as Alexander gave it; rounds closed
# before the last vote's time was kept are dated by it. The
# History tab stands them in the bookcase. Spine colours and type are taken
# from each book's cover; pages only set how thick the spine looks.
READ_BOOKS = [
    {"title": "The Power Broker", "reading": ["Fall 2024 \u2013", "Spring 2025"], "author": "Robert A. Caro", "year": 1974, "pages": 1336,
     "spine": {"bg": "#f4efe6", "ink": "#c8231e", "ink2": "#1a1a1a", "type": "serif"}},
    {"title": "Team of Rivals", "reading": ["Summer \u2013", "Fall 2025"], "author": "Doris Kearns Goodwin", "year": 2005, "pages": 944,
     "spine": {"bg": "#3b3d34", "ink": "#ece2c8", "ink2": "#c9a85a", "type": "serif"}},
    {"title": "Go Tell It on the Mountain", "reading": ["Winter", "2025"], "author": "James Baldwin", "year": 1953, "pages": 272,
     "spine": {"bg": "#5e5a52", "ink": "#f1ece0", "ink2": "#d9d2c2", "type": "serif"}},
    {"title": "Sapiens", "reading": ["January \u2013", "April 2026"], "month": "2026-01", "author": "Yuval Noah Harari", "year": 2011, "pages": 443,
     "spine": {"bg": "#f7f3ec", "ink": "#c8362a", "ink2": "#222222", "type": "serif"}},
    {"title": "Orbital", "reading": ["May", "2026"], "month": "2026-05", "author": "Samantha Harvey", "year": 2023, "pages": 207,
     "spine": {"bg": "#24214f", "ink": "#f3ead8", "ink2": "#f2b13c", "type": "spaced"}},
    {"title": "The Radicalism of the American Revolution", "reading": ["June \u2013", "August 2026"], "month": "2026-06", "author": "Gordon S. Wood", "year": 1992, "pages": 447,
     "spine": {"bg": "#efe8d6", "ink": "#a3281f", "ink2": "#1d1d1d", "type": "condensed"}},
    {"title": "Working", "reading": ["July", "2026"], "month": "2026-07", "author": "Robert A. Caro", "year": 2019, "pages": 207,
     "spine": {"bg": "#f5f1e8", "ink": "#b3261e", "ink2": "#333333", "type": "serif"}},
    {"title": "Everything Is Tuberculosis", "reading": ["September", "2026"], "month": "2026-09", "author": "John Green", "year": 2025, "pages": 198,
     "spine": {"bg": "#f2d33b", "ink": "#1a1a1a", "ink2": "#b83a1f", "type": "condensed"}},
    {"title": "Americanos", "reading": ["October", "2026"], "month": "2026-10", "author": "John Charles Chasteen", "year": 2008, "pages": 202,
     "spine": {"bg": "#e7e4dc", "ink": "#2a2a2a", "ink2": "#6b6b6b", "type": "spaced"}},
    {"title": "The Metaphysical Club", "reading": ["November \u2013", "December 2026"], "month": "2026-11", "author": "Louis Menand", "year": 2001, "pages": 546,
     "spine": {"bg": "#efe7d8", "ink": "#1d1d1d", "ink2": "#b0302a", "type": "serif"}},
]


def _title_key(t: str) -> str:
    """'The Metaphysical Club (2001)' and 'Americanos: Latin America's...' -> their short title."""
    t = (t or "").split("(")[0].split(":")[0]
    return " ".join(t.lower().split())


READ_LIST_SETTING = "read_books"

_MONTHS = ["january", "february", "march", "april", "may", "june", "july",
           "august", "september", "october", "november", "december"]


def reading_lines(text: str) -> List[str]:
    """'January - April 2026' -> ['January \u2013', 'April 2026'] (two spine lines);
    'September 2026' -> ['September', '2026']. Blank -> []."""
    t = " ".join((text or "").replace("\u2014", "\u2013").split())
    if not t:
        return []
    m = re.match(r"^(.*?)\s*(?:\u2013|-)\s*(.*)$", t)
    if m and m.group(1) and m.group(2):
        return [m.group(1) + " \u2013", m.group(2)]
    if " " in t:
        head, tail = t.rsplit(" ", 1)
        return [head, tail]
    return [t]


def reading_month(lines: List[str]) -> Optional[str]:
    """The first month named, with the first year named: 'YYYY-MM', or None."""
    text = " ".join(lines or []).lower()
    year = re.search(r"\b(19|20)\d\d\b", text)
    for word in re.findall(r"[a-z]+", text):
        for i, name in enumerate(_MONTHS):
            if len(word) >= 3 and name.startswith(word):
                return f"{year.group(0)}-{i + 1:02d}" if year else None
    return None


def _int_or_none(v) -> Optional[int]:
    try:
        n = int(str(v).strip())
        return n if n > 0 else None
    except (TypeError, ValueError):
        return None


def get_read_list() -> List[Dict]:
    """The read-books list as the admin last saved it, else READ_BOOKS."""
    db = SessionLocal()
    try:
        row = db.query(Setting).filter(Setting.key == READ_LIST_SETTING).first()
        if row:
            try:
                saved = _json.loads(row.value)
                if isinstance(saved, list):
                    return saved
            except Exception:
                logger.error("read_books setting is not valid JSON; using the starting list")
        return [dict(b) for b in READ_BOOKS]
    finally:
        db.close()


def save_read_list(items: List[Dict]) -> Dict:
    """Replace the read-books list (oldest first). Each item: title (required),
    author, reading (text like 'June - August 2026' or a list of lines), year,
    pages, spine. Returns {"success", "books"} or {"success": False, "reason"}."""
    clean: List[Dict] = []
    for it in items or []:
        if not isinstance(it, dict):
            continue
        title = " ".join(str(it.get("title") or "").split())
        if not title:
            continue
        reading = it.get("reading")
        lines = reading_lines(" ".join(reading) if isinstance(reading, list) else str(reading or ""))
        spine = it.get("spine") if isinstance(it.get("spine"), dict) else {}
        spine = {k: str(v) for k, v in spine.items() if k in ("bg", "ink", "ink2", "type", "short") and v}
        # Colours go into a style attribute on the page: hex only.
        spine = {k: v for k, v in spine.items()
                 if k in ("type", "short") or re.fullmatch(r"#[0-9a-fA-F]{3,8}", v)}
        if not re.fullmatch(r"[a-z]{1,20}", spine.get("type", "serif")):
            spine.pop("type", None)
        book = {
            "title": title,
            "reading": lines,
            "author": " ".join(str(it.get("author") or "").split()),
            "year": _int_or_none(it.get("year")),
            "pages": _int_or_none(it.get("pages")),
            "spine": spine,
        }
        month = reading_month(lines)
        if month:
            book["month"] = month
        clean.append(book)
    db = SessionLocal()
    try:
        row = db.query(Setting).filter(Setting.key == READ_LIST_SETTING).first()
        value = _json.dumps(clean)
        if row:
            row.value = value
        else:
            db.add(Setting(key=READ_LIST_SETTING, value=value))
        db.commit()
        return {"success": True, "books": clean}
    except Exception as e:
        db.rollback()
        logger.error(f"save_read_list failed: {e}")
        return {"success": False, "reason": "error"}
    finally:
        db.close()


def read_books() -> List[Dict]:
    """The club's read books, oldest first, each with the vote round that
    chose it (if any). A round winner not yet on the list is added at the end."""
    rounds = list(reversed(_get_rounds()))   # oldest first
    by_key = {_title_key(r.get("winner") or ""): r for r in rounds if r.get("winner")}
    out = []
    for b in get_read_list():
        r = by_key.pop(_title_key(b.get("title") or ""), None)
        out.append(dict(b, round_id=r["id"] if r else None))
    for r in rounds:
        if _title_key(r.get("winner") or "") in by_key:
            out.append({"title": r["winner"].split(" (")[0], "author": "", "year": None, "pages": None,
                        "spine": {}, "round_id": r["id"]})
    return out


def last_vote_at() -> Optional[str]:
    """When the latest ballot was cast or changed, ISO time in UTC, or None."""
    from sqlalchemy import func
    db = SessionLocal()
    try:
        t = db.query(func.max(func.coalesce(BookVote.updated_at, BookVote.created_at))).scalar()
        if isinstance(t, str):
            return t.replace(" ", "T")
        return t.isoformat() if t else None
    finally:
        db.close()


def get_rounds() -> List[Dict]:
    """History listing, newest first. Summaries only — no full snapshots.
    A round without a recorded last vote carries the month of its book's
    club meeting ("month", YYYY-MM) when the winner is a known read book."""
    rows = _get_rounds()
    months = {_title_key(b.get("title") or ""): b.get("month") for b in get_read_list()}
    for r in rows:
        if not r.get("last_vote_at"):
            m = months.get(_title_key(r.get("winner") or ""))
            if m:
                r["month"] = m
    return rows


def _get_rounds() -> List[Dict]:
    db = SessionLocal()
    try:
        rows = db.query(VoteRound).order_by(VoteRound.created_at.desc()).all()
        return [
            {
                "id": r.id,
                "label": r.label,
                "winner": r.winner,
                "total_ballots": r.total_ballots,
                "created_at": r.created_at.isoformat() if r.created_at else None,
                # the day the last vote was cast; rounds closed before this was
                # recorded fall back to the day the round closed
                "last_vote_at": _snapshot_field(r.snapshot, "last_vote_at"),
            }
            for r in rows
        ]
    finally:
        db.close()


def _snapshot_field(raw: str, key: str):
    try:
        return (_json.loads(raw) or {}).get(key)
    except Exception:
        return None


def get_round(round_id: int) -> Optional[Dict]:
    db = SessionLocal()
    try:
        r = db.query(VoteRound).filter(VoteRound.id == round_id).first()
        if not r:
            return None
        try:
            snapshot = _json.loads(r.snapshot)
        except Exception:
            snapshot = {}
        snapshot["id"] = r.id
        snapshot["created_at"] = r.created_at.isoformat() if r.created_at else None
        return snapshot
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Seed helpers — used once on first boot to migrate data from Life.


def seed_if_empty(seed_data: Dict) -> Dict:
    """
    If no ballots exist yet, load from a dict of:
      {"ballots": [{voter, rank1, rank2, rank3, rank4, veto}, ...],
       "cards": [{author, text, created_at (iso)}, ...]}

    Idempotent — won't overwrite once any vote exists.
    """
    db = SessionLocal()
    summary = {"ballots_inserted": 0, "cards_inserted": 0, "skipped": False}
    try:
        existing = db.query(BookVote).count()
        if existing > 0:
            summary["skipped"] = True
            return summary
        for b in seed_data.get("ballots") or []:
            voter = b.get("voter")
            if not voter:
                continue
            payload = {
                "rank1": b.get("rank1"),
                "rank2": b.get("rank2"),
                "rank3": b.get("rank3"),
                "rank4": b.get("rank4"),
                "veto": b.get("veto"),
            }
            db.add(BookVote(voter_name=voter, vote_data=_json.dumps(payload)))
            summary["ballots_inserted"] += 1
        for c in seed_data.get("cards") or []:
            author = c.get("author") or "Anonymous"
            text = c.get("text")
            if not text:
                continue
            created = c.get("created_at")
            card = VoteCard(author=author, text=text)
            if created:
                try:
                    card.created_at = datetime.fromisoformat(created)
                except Exception:
                    pass
            db.add(card)
            summary["cards_inserted"] += 1
        db.commit()
        return summary
    except Exception as e:
        db.rollback()
        logger.error(f"seed_if_empty failed: {e}")
        summary["error"] = str(e)
        return summary
    finally:
        db.close()
