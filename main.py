"""
Book Club — standalone FastAPI service.

Originally a subroute of the Life project (https://life-production-a332.up.railway.app/vote);
moved to its own Railway project/domain so the personal Life stack stays
private and isolated.

Routes:
  GET  /                      → redirect to /vote
  GET  /vote                  → voting HTML page
  POST /vote/submit           → submit/upsert a ballot
  GET  /vote/results/data     → JSON results (public)
  GET  /vote/books            → active (votable) books
  GET  /vote/suggestions      → pending user suggestions
  POST /vote/suggest          → suggest a book (public)
  POST /vote/books?password   → add a book directly (admin)
  POST /vote/books/describe?password → draft a description with an LLM (admin)
  POST /vote/books/details?password  → draft critics' notices + details, quotes checked (admin)
  GET  /vote/cover?title&author      → redirect to a cover image, or 404
  GET  /vote/cover/img?title&author  → the cover picture itself, cached in the database
  PUT  /vote/books/{id}?password    → edit a book (admin)
  DELETE /vote/books/{id}?password  → remove a book/suggestion (admin)
  POST /vote/books/{id}/approve?password → suggestion → ballot (admin)
  POST /vote/admin/check?password   → verify admin password for UI unlock
  GET  /vote/settings         → voting_open / suggestions_open state (public)
  POST /vote/settings?password → set voting_open / suggestions_open (admin)
  POST /vote/reset?password&archive=true|false → close round (admin)
  GET  /vote/history          → past rounds (summaries)
  GET  /vote/history/{id}     → full frozen snapshot of a past round
  PUT  /vote/read-books?password      → replace the "books we have read" list (admin)
  PUT  /vote/history/{id}?password    → rename a past round (admin)
  DELETE /vote/history/{id}?password  → delete a past round (admin)
  POST /vote/history/{id}/copy?password → copy that round's books onto the ballot (admin)
  GET  /vote/cards            → list waiting-room cards
  POST /vote/cards            → create a card
  DELETE /vote/cards/{id}     → delete a card
  POST /vote/ballots?password → export all ballots (password-gated)
  DELETE /vote/ballot/{name}  → delete a specific ballot (password-gated)
  GET  /health                → health check
"""

import hmac
import json
import logging
import os
import time
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from pydantic import BaseModel

from database import _known_key  # noqa: E402
from database import (
    add_book,
    add_vote_card,
    cover_cache_key,
    get_cover_image,
    set_cover_image,
    seed_known_blurbs,
    seed_known_notices,
    seed_known_reasons,
    drop_month_worries,
    copy_round_books,
    delete_ballot_by_name,
    delete_book,
    delete_round,
    delete_vote_card,
    get_all_ballots,
    get_books,
    get_cached_cover,
    get_round,
    get_rounds,
    read_books,
    save_read_list,
    get_settings,
    get_vote_cards,
    get_vote_results,
    init_db,
    reset_round,
    seed_books_if_empty,
    seed_known_spines,
    clean_scores,
    SCORE_MIN,
    SCORE_MAX,
    set_cached_cover,
    set_setting,
    update_book,
    update_round_label,
    upsert_book_vote,
)

from describe import DescribeError, generate_description
import covers
import notices as notices_mod

# Template and body lifted verbatim from Life's backend/main.py.
from _digest_template import _DIGEST_TEMPLATE  # type: ignore
from _vote_body import _BOOK_VOTE_BODY  # type: ignore

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("book-club")

# The admin password comes from the environment only. There is no default:
# the old default was printed in the public README, so falling back to it was
# no check at all. When the variable is unset, admin endpoints fail closed
# (403, with the warning below) while the public site keeps working.
BALLOT_PASSWORD = os.getenv("BALLOT_PASSWORD", "")
if not BALLOT_PASSWORD:
    logger.warning(
        "BALLOT_PASSWORD is not set: admin endpoints are disabled until it is set."
    )

app = FastAPI(title="Tiny Type Big Book Club")


@app.middleware("http")
async def _security_headers(request, call_next):
    """Standard browser protections on every response. script-src keeps
    'unsafe-inline' because the vote page's own scripts are inline; the
    policy in the deep-dive plan omitted it, which would have broken the
    page it protects."""
    resp = await call_next(request)
    resp.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self' 'unsafe-inline'; "
        "img-src 'self' https: data:; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src https://fonts.gstatic.com"
    )
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["Referrer-Policy"] = "same-origin"
    return resp


@app.on_event("startup")
def _startup() -> None:
    init_db()
    seeded = seed_books_if_empty()
    if seeded:
        logger.info(f"Seeded {seeded} legacy books into books table")
    spines = seed_known_spines()
    blurbs = seed_known_blurbs()
    notices = seed_known_notices()
    seed_known_reasons()
    drop_month_worries()
    if notices:
        logger.info(f"Added critics' notices for {notices} books")
    if blurbs:
        logger.info(f"Wrote {blurbs} even-length book descriptions")
    if spines:
        logger.info(f"Set spine styles for {spines} books")
    logger.info("Book Club DB initialized")


# Failed admin password attempts are throttled across the app: after
# _ADMIN_FAIL_LIMIT failures inside the window, admin checks answer 429
# until the window clears. A successful check resets the count.
_ADMIN_FAIL_LIMIT = 10
_ADMIN_FAIL_WINDOW = 600.0
_admin_failures: List[float] = []


def _admin_throttled() -> bool:
    now = time.monotonic()
    _admin_failures[:] = [t for t in _admin_failures if now - t < _ADMIN_FAIL_WINDOW]
    return len(_admin_failures) >= _ADMIN_FAIL_LIMIT


def _require_password(password: str) -> None:
    if _admin_throttled():
        raise HTTPException(
            status_code=429,
            detail="Too many failed attempts. Try again in a few minutes.",
        )
    if not BALLOT_PASSWORD:
        logger.warning("Admin password check refused: BALLOT_PASSWORD is not set.")
        _admin_failures.append(time.monotonic())
        raise HTTPException(status_code=403, detail="Wrong password.")
    if not hmac.compare_digest(password or "", BALLOT_PASSWORD):
        _admin_failures.append(time.monotonic())
        raise HTTPException(status_code=403, detail="Wrong password.")
    _admin_failures.clear()


def _is_admin(password: Optional[str]) -> bool:
    """True when `password` is the admin password (constant-time compare,
    and never true while the password is unset)."""
    return bool(BALLOT_PASSWORD) and bool(password) and hmac.compare_digest(password, BALLOT_PASSWORD)


def _render_page(title: str, body: str) -> HTMLResponse:
    return HTMLResponse(_DIGEST_TEMPLATE.render(title=title, body=body))


# ---------------------------------------------------------------------------
# Public routes


@app.get("/")
async def root():
    return RedirectResponse(url="/vote", status_code=302)


@app.get("/health")
async def health():
    return {"status": "ok"}


# The page's engravings. Served by name from a fixed list, never by mounting
# a directory, so no other file in the repo can be reached.
_ART_DIR = Path(__file__).resolve().parent / "art"
_ART_FILES = {
    "flowers.png": "image/png",
    "bookcase.jpg": "image/jpeg",
    "bookcase.webp": "image/webp",
    "shop-sign.webp": "image/webp",
    "floor.webp": "image/webp",
    "marbled.jpg": "image/jpeg",
    "cover-james.jpg": "image/jpeg",
}

# Covers Alexander chose himself, kept with the code. They win over any looked-up cover.
_CHOSEN_COVERS = {"james": "cover-james.jpg"}


@app.get("/vote/art/{name}")
async def vote_art(name: str):
    if name not in _ART_FILES:
        raise HTTPException(status_code=404, detail="Not found.")
    return Response(
        content=(_ART_DIR / name).read_bytes(),
        media_type=_ART_FILES[name],
        headers={"Cache-Control": "public, max-age=604800"},
    )


@app.get("/vote", response_class=HTMLResponse)
async def book_vote():
    return _render_page("Tiny Type Big Book Club", _BOOK_VOTE_BODY)


class VoteSubmitRequest(BaseModel):
    display_name: str
    # One whole score per book on the ballot, -1 to +2, keyed by title.
    scores: Optional[dict] = None


@app.post("/vote/submit")
async def submit_vote(payload: VoteSubmitRequest, request: Request):
    if get_settings().get("voting_open") != "1":
        raise HTTPException(status_code=403, detail="Voting is closed.")
    voter_name = payload.display_name.strip()
    if not voter_name:
        raise HTTPException(status_code=400, detail="Name is required.")
    if payload.scores is None:
        # A page opened before score voting shipped still sends rankings.
        raise HTTPException(status_code=400, detail="The voting page has changed. Please reload it and vote again.")
    scores = clean_scores(payload.scores)
    if len(scores) != len(payload.scores):
        raise HTTPException(status_code=400, detail=f"Each score must be a whole number from {SCORE_MIN} to +{SCORE_MAX}.")
    titles = [b["title"] for b in get_books("active")]
    missing = [t for t in titles if t not in scores]
    if missing:
        raise HTTPException(status_code=400, detail="Score every book before you send: " + ", ".join(missing) + ".")
    extra = [t for t in scores if t not in titles]
    if extra:
        raise HTTPException(status_code=400, detail="The ballot has changed. Please reload the page and vote again.")
    result = upsert_book_vote(voter_name, {"scores": scores})
    if not result["success"]:
        raise HTTPException(status_code=500, detail="Could not save vote.")
    return {"success": True, "updated": result["updated"]}


def seal_results(r: dict, voting_open: bool) -> dict:
    """While score voting is open and someone has still to vote, nobody sees
    the totals: only who has voted. (Alexander, 2026-12-17: running results
    sway the people who vote late.)"""
    if r.get("method") != "score" or not voting_open or not r.get("awaiting") or not r.get("total_ballots"):
        return r
    return {
        "method": "score", "sealed": True,
        "books": [{"title": b["title"]} for b in sorted(r.get("books", []), key=lambda b: b["title"])],
        "total_ballots": r["total_ballots"], "voters": r.get("voters", []),
        "awaiting": r["awaiting"], "expected_voters": r.get("expected_voters", []),
        "tiebreak": None, "tied_winners": [], "ranking": [], "rounds": [], "vetoed": [],
    }


@app.get("/vote/results/data")
async def vote_results_data():
    return seal_results(get_vote_results(), get_settings().get("voting_open") == "1")


@app.post("/vote/ballots")
async def vote_ballots(password: str = Query(...)):
    _require_password(password)
    return {"ballots": get_all_ballots()}


@app.delete("/vote/ballot/{voter_name}")
async def delete_ballot(voter_name: str, password: str = Query(...)):
    _require_password(password)
    if not delete_ballot_by_name(voter_name):
        raise HTTPException(status_code=404, detail="Vote not found.")
    return {"deleted": voter_name}


class CardSubmitRequest(BaseModel):
    author: str
    text: str


@app.get("/vote/cards")
async def list_vote_cards():
    return {"cards": get_vote_cards()}


@app.post("/vote/cards")
async def create_vote_card(payload: CardSubmitRequest):
    author = payload.author.strip()
    text = payload.text.strip()
    if not author or not text:
        raise HTTPException(status_code=400, detail="Author and text are required.")
    if len(text) > 280:
        raise HTTPException(status_code=400, detail="Card text must be 280 characters or fewer.")
    card = add_vote_card(author, text)
    return {"success": True, "card": card}


@app.delete("/vote/cards/{card_id}")
async def remove_vote_card(card_id: int, key: Optional[str] = Query(None), password: Optional[str] = Query(None)):
    """A note is removed by the person who wrote it (the key their browser
    was given) or by the admin."""
    done = delete_vote_card(card_id, owner_key=key, admin=_is_admin(password))
    if done is False:
        raise HTTPException(status_code=404, detail="Note not found.")
    if done is None:
        raise HTTPException(status_code=403, detail="Only the person who wrote a note can remove it.")
    return {"success": True}


# ---------------------------------------------------------------------------
# Books — dynamic ballot, suggestions, and round history.


class SuggestRequest(BaseModel):
    title: str
    author: str
    url: Optional[str] = None
    note: Optional[str] = None  # "why this book" — stored as the description
    suggested_by: Optional[str] = None


class Notice(BaseModel):
    side: str              # "for" or "against"
    q: str                 # the quote, or a summary when para is true
    who: str               # critic and publication
    url: Optional[str] = None
    para: bool = False


class BookDetails(BaseModel):
    """Bookstore details shown in the book view. All optional."""
    year: Optional[int] = None
    kind: Optional[str] = None
    cover_url: Optional[str] = None
    notices: Optional[List[Notice]] = None
    note: Optional[str] = None
    good_if: Optional[str] = None
    skip_if: Optional[str] = None
    spine: Optional[dict] = None   # {bg, ink, ink2, type}; see database.clean_spine

    def detail_fields(self) -> dict:
        fields = self.model_dump(include={"year", "kind", "cover_url", "note", "good_if", "skip_if", "spine"})
        if self.notices is not None:
            fields["notices"] = [n.model_dump() for n in self.notices]
        return fields


class BookCreateRequest(BookDetails):
    title: str
    author: str
    pages: Optional[int] = None
    desc: Optional[str] = None
    url: Optional[str] = None


class BookUpdateRequest(BookDetails):
    title: Optional[str] = None
    author: Optional[str] = None
    pages: Optional[int] = None
    desc: Optional[str] = None
    url: Optional[str] = None
    clear_year: bool = False  # the admin emptied the year box


@app.get("/vote/books")
async def list_books():
    """Active (votable) books — the ballot the page renders."""
    return {"books": get_books("active")}


@app.get("/vote/suggestions")
async def list_suggestions():
    """Pending suggestions, publicly visible but not votable."""
    return {"suggestions": get_books("suggested")}


@app.post("/vote/suggest")
async def suggest_book(payload: SuggestRequest):
    if get_settings().get("suggestions_open") != "1":
        raise HTTPException(status_code=403, detail="Suggestions are closed.")
    title = payload.title.strip()
    author = payload.author.strip()
    if not title or not author:
        raise HTTPException(status_code=400, detail="Title and author are required.")
    result = add_book(
        title=title,
        author=author,
        url=(payload.url or "").strip() or None,
        description=(payload.note or "").strip() or None,
        status="suggested",
        suggested_by=(payload.suggested_by or "").strip() or None,
    )
    if not result["success"]:
        if result.get("reason") == "duplicate":
            raise HTTPException(status_code=409, detail="That book is already on the ballot or suggested.")
        raise HTTPException(status_code=500, detail="Could not save suggestion.")
    return result


@app.post("/vote/books")
async def create_book(payload: BookCreateRequest, password: str = Query(...)):
    _require_password(password)
    title = payload.title.strip()
    author = payload.author.strip()
    if not title or not author:
        raise HTTPException(status_code=400, detail="Title and author are required.")
    result = add_book(
        title=title, author=author, pages=payload.pages,
        description=payload.desc, url=payload.url, status="active",
        details=payload.detail_fields(),
    )
    if not result["success"]:
        if result.get("reason") == "duplicate":
            raise HTTPException(status_code=409, detail="That book is already on the ballot or suggested.")
        raise HTTPException(status_code=500, detail="Could not add book.")
    return result


class BookDescribeRequest(BaseModel):
    title: str
    author: str
    note: Optional[str] = None  # optional steer, e.g. a suggester's "why this book"


@app.post("/vote/books/describe")
async def describe_book(payload: BookDescribeRequest, password: str = Query(...)):
    """Draft a description in the ballot's house style. Admin-only, and it
    saves nothing -- the draft goes back to the form for a human to edit."""
    _require_password(password)
    title = payload.title.strip()
    author = payload.author.strip()
    if not title or not author:
        raise HTTPException(status_code=400, detail="Title and author are required.")
    try:
        description = await generate_description(
            title, author, (payload.note or "").strip() or None
        )
    except DescribeError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
    logger.info(f"Drafted description for {title!r} by {author!r}")
    return {"success": True, "description": description}


class BookDetailsDraftRequest(BaseModel):
    title: str
    author: str


@app.post("/vote/books/details")
async def draft_book_details(payload: BookDetailsDraftRequest, password: str = Query(...)):
    """Search the web for reviews and draft the bookstore details. Admin-only,
    saves nothing, and reports which quotes were found on their pages."""
    _require_password(password)
    title = covers.search_title(payload.title.strip())
    author = payload.author.strip()
    if not title or not author:
        raise HTTPException(status_code=400, detail="Title and author are required.")
    try:
        details = await notices_mod.draft_details(title, author)
    except DescribeError as exc:
        raise HTTPException(status_code=502, detail=str(exc))
    checks = await notices_mod.check_quotes(details["notices"])
    logger.info(f"Drafted bookstore details for {title!r}: {len(checks)} notices")
    return {"success": True, "details": details, "checks": checks}


async def _cover_url(title: str, author: str):
    key = cover_cache_key(covers.search_title(title), author)
    cached = get_cached_cover(key)
    url = cached["url"] if cached else ""
    if not url and (cached is None or covers.miss_is_stale(cached["checked_at"])):
        url = await covers.find_cover(title, author) or ""
        set_cached_cover(key, url)
    return key, url


@app.get("/vote/cover/img")
async def book_cover_image(title: str = Query(..., max_length=300), author: str = Query("", max_length=200)):
    """The cover picture from our own domain: fetched once, kept in the
    database, cached by the browser for a month. Falls back to a redirect."""
    title = title.strip()
    if not title:
        raise HTTPException(status_code=404, detail="No cover.")
    chosen = _known_key(title, _CHOSEN_COVERS)
    if chosen:
        name = _CHOSEN_COVERS[chosen]
        return Response(content=(_ART_DIR / name).read_bytes(), media_type=_ART_FILES[name],
                        headers={"Cache-Control": "public, max-age=2592000"})
    key, url = await _cover_url(title, author)
    if not url:
        return Response(status_code=404, headers={"Cache-Control": "public, max-age=3600"})
    img = get_cover_image(key)
    if img is None:
        got = await covers.fetch_image(url)
        if got is None:
            return RedirectResponse(url, status_code=302, headers={"Cache-Control": "public, max-age=3600"})
        set_cover_image(key, got[0], got[1])
        img = {"data": got[0], "mime": got[1]}
    return Response(content=img["data"], media_type=img["mime"],
                    headers={"Cache-Control": "public, max-age=2592000"})


@app.get("/vote/cover")
async def book_cover(title: str = Query(..., max_length=300), author: str = Query("", max_length=200)):
    """Send the browser to a cover image for this book, or 404 so the page
    keeps its drawn jacket. Looked up once per book, then cached."""
    title = title.strip()
    if not title:
        raise HTTPException(status_code=404, detail="No cover.")
    key, url = await _cover_url(title, author)
    if not url:
        return Response(status_code=404, headers={"Cache-Control": "public, max-age=3600"})
    return RedirectResponse(url, status_code=302, headers={"Cache-Control": "public, max-age=86400"})


@app.put("/vote/books/{book_id}")
async def edit_book(book_id: int, payload: BookUpdateRequest, password: str = Query(...)):
    _require_password(password)
    fields = {
        "title": (payload.title or "").strip() or None,
        "author": (payload.author or "").strip() or None,
        "pages": payload.pages,
        "description": payload.desc,
        "url": payload.url,
        **payload.detail_fields(),
    }
    if payload.clear_year:
        fields["year"] = ""
    book = update_book(book_id, fields)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found.")
    return {"success": True, "book": book}


@app.delete("/vote/books/{book_id}")
async def remove_book(book_id: int, password: str = Query(...)):
    _require_password(password)
    outcome = delete_book(book_id)
    if outcome == "not_found":
        raise HTTPException(status_code=404, detail="Book not found.")
    if outcome == "blocked":
        raise HTTPException(
            status_code=409,
            detail="Someone already voted for this book. Reset the round to remove it.",
        )
    return {"success": True}


@app.post("/vote/books/{book_id}/approve")
async def approve_book(book_id: int, password: str = Query(...)):
    _require_password(password)
    book = update_book(book_id, {"status": "active"})
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found.")
    return {"success": True, "book": book}


@app.post("/vote/admin/check")
async def admin_check(password: str = Query(...)):
    _require_password(password)
    return {"ok": True}


@app.post("/vote/reset")
async def reset_vote(password: str = Query(...), archive: bool = Query(True)):
    _require_password(password)
    summary = reset_round(archive=archive)
    if not summary.get("success"):
        raise HTTPException(status_code=500, detail="Reset failed.")
    logger.info(f"Round reset (archive={archive}): {summary}")
    return summary


PUBLIC_SETTINGS = ("voting_open", "suggestions_open")


@app.get("/vote/settings")
async def vote_settings():
    """Public — Vote/Suggest tabs read this to reflect open/closed state.
    Only the two public keys leave the server: the settings table also holds
    internal one-shot flags, and whatever anyone stores there must not
    become public by default."""
    all_settings = get_settings()
    return {k: all_settings.get(k, "") for k in PUBLIC_SETTINGS}


class SettingRequest(BaseModel):
    key: str
    value: str


@app.post("/vote/settings")
async def update_setting(payload: SettingRequest, password: str = Query(...)):
    _require_password(password)
    if payload.key not in ("voting_open", "suggestions_open"):
        raise HTTPException(status_code=400, detail="Unknown setting.")
    if payload.value not in ("0", "1"):
        raise HTTPException(status_code=400, detail="Value must be '0' or '1'.")
    result = set_setting(payload.key, payload.value)
    if not result.get("success"):
        raise HTTPException(status_code=500, detail="Could not save setting.")
    return result


@app.get("/vote/history")
async def vote_history():
    return {"rounds": get_rounds(), "read": read_books()}


class ReadListRequest(BaseModel):
    books: List[dict] = []


@app.put("/vote/read-books")
async def update_read_books(payload: ReadListRequest, password: str = Query(...)):
    """Admin edit of the History bookcase: titles, authors and when each was read."""
    _require_password(password)
    result = save_read_list(payload.books)
    if not result.get("success"):
        raise HTTPException(status_code=500, detail="Could not save the book list.")
    return {"success": True, "read": read_books()}


@app.get("/vote/history/{round_id}")
async def vote_history_detail(round_id: int):
    snapshot = get_round(round_id)
    if snapshot is None:
        raise HTTPException(status_code=404, detail="Round not found.")
    return snapshot


class RoundLabelRequest(BaseModel):
    label: Optional[str] = None


@app.put("/vote/history/{round_id}")
async def rename_history(round_id: int, payload: RoundLabelRequest, password: str = Query(...)):
    _require_password(password)
    result = update_round_label(round_id, (payload.label or "").strip() or None)
    if result is None:
        raise HTTPException(status_code=404, detail="Round not found.")
    return {"success": True, "round": result}


@app.delete("/vote/history/{round_id}")
async def remove_history(round_id: int, password: str = Query(...)):
    _require_password(password)
    if not delete_round(round_id):
        raise HTTPException(status_code=404, detail="Round not found.")
    return {"success": True}


@app.post("/vote/history/{round_id}/copy")
async def copy_history_round(
    round_id: int,
    password: str = Query(...),
    include_winner: bool = Query(False),
):
    """Start a new round from an old one: re-add that round's books to the
    current ballot. The winner is left off unless include_winner=true, and
    books already on the ballot are skipped. Nothing else is changed."""
    _require_password(password)
    result = copy_round_books(round_id, include_winner=include_winner)
    if not result.get("success"):
        reason = result.get("reason")
        if reason == "not_found":
            raise HTTPException(status_code=404, detail="Round not found.")
        if reason == "no_books":
            raise HTTPException(
                status_code=409,
                detail="That round has no saved book list to copy.",
            )
        raise HTTPException(status_code=500, detail="Could not copy that round.")
    logger.info(f"Copied round {round_id} to ballot: {result}")
    return result
