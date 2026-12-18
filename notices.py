"""Draft a book's bookstore details (critics for and against, year, kind,
the bookseller's note) with a web-searching model, and check each quote
against the page it came from.

Like describe.py, this only ever produces a draft: the admin form shows it,
a person edits it, and nothing reaches the database until they press Save.
Quotes are the risky part, because a model can invent a plausible line and
pin it on a real critic. So every quote with a link is looked for on that
page, and the form says which ones were not found.
"""

import ipaddress
import json
import os
import re
import socket
from typing import Dict, List, Optional
from urllib.parse import urljoin, urlparse

from describe import OPENROUTER_URL, DESCRIBE_MODEL, DescribeError, read_api_key

# Same model as descriptions unless set; the web plugin does the searching.
NOTICES_MODEL = os.getenv("BOOK_CLUB_NOTICES_MODEL", DESCRIBE_MODEL)
REQUEST_TIMEOUT_SECONDS = 90.0
PAGE_TIMEOUT_SECONDS = 10.0
MAX_PAGE_BYTES = 3_000_000

SYSTEM_PROMPT = (
    "You help a book club choose its next read. For the book given, search the web "
    "for published reviews and reply with one JSON object, nothing else:\n"
    "{\n"
    '  "year": first publication year as a number, or null,\n'
    '  "kind": what sort of book, 1 to 3 words, e.g. "Novel", "Intellectual history", "Memoir",\n'
    '  "pages": page count of the main print edition as a number, or null,\n'
    '  "praise": [ {"quote": "...", "who": "Critic name, Publication", "url": "https://..."} ],\n'
    '  "criticism": [ {"quote": "...", "who": "Critic name, Publication", "url": "https://..."} ],\n'
    '  "note": "two sentences on what reading it is like and who will enjoy it",\n'
    '  "good_if": "pick it if ... (finish the sentence, under 12 words)",\n'
    '  "skip_if": "pass if ... (finish the sentence, under 12 words)"\n'
    "}\n"
    "Rules for praise and criticism:\n"
    "- Up to 3 of each. Each quote must be copied word for word from the page at url, "
    "one sentence, under 30 words. Never reword or invent a quote.\n"
    "- Prefer named critics in real publications over reader reviews.\n"
    "- criticism means real objections from reviewers. If no reviewer objected, "
    "return an empty list rather than stretching.\n"
    "- url must be the page the quote is on.\n"
    "Plain ASCII. No markdown. If you cannot find the book, reply with exactly: UNKNOWN"
)


def build_messages(title: str, author: str) -> list:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"{title} by {author}"},
    ]


def _first_json_object(text: str) -> Optional[dict]:
    """The model's JSON, tolerating a code fence or a sentence around it."""
    if not text:
        return None
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        data = json.loads(text[start:end + 1])
    except Exception:
        return None
    return data if isinstance(data, dict) else None


def _short(value, limit: int) -> str:
    return " ".join(str(value or "").split())[:limit]


def parse_details(text: str) -> Optional[Dict]:
    """Turn the model's answer into form fields, or None if unusable.

    Returns {year, kind, pages, notices: [{side, q, who, url}], note, good_if, skip_if}.
    """
    if not text or text.strip().rstrip(".").upper() == "UNKNOWN":
        return None
    data = _first_json_object(text)
    if not data:
        return None

    def as_int(v, lo, hi):
        try:
            n = int(v)
        except (TypeError, ValueError):
            return None
        return n if lo <= n <= hi else None

    notices: List[Dict] = []
    for side, key in (("for", "praise"), ("against", "criticism")):
        for item in (data.get(key) or [])[:3]:
            if not isinstance(item, dict):
                continue
            q = _short(item.get("quote"), 400).strip('"\u201c\u201d ')
            who = _short(item.get("who"), 160)
            url = _short(item.get("url"), 500)
            if not url.startswith("https://") and not url.startswith("http://"):
                url = ""
            if q and who:
                notices.append({"side": side, "q": q, "who": who, "url": url})

    def finish(v):
        v = _short(v, 160).rstrip(".")
        return re.sub(r"^(pick it if|pass if)\s+", "", v, flags=re.IGNORECASE)

    return {
        "year": as_int(data.get("year"), 1, 2100),
        "kind": _short(data.get("kind"), 40),
        "pages": as_int(data.get("pages"), 1, 5000),
        "notices": notices,
        "note": _short(data.get("note"), 600),
        "good_if": finish(data.get("good_if")),
        "skip_if": finish(data.get("skip_if")),
    }


# --- Checking quotes against their pages -----------------------------------

_TAG_RE = re.compile(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", re.S | re.I)
_QUOTE_CHARS = str.maketrans({
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
    "\u2013": "-", "\u2014": "-", "\u00a0": " ",
})


def normalize_text(text: str) -> str:
    """Lowercase, plain quotes and dashes, HTML entities decoded, single spaces,
    and punctuation reduced to spaces so a comma the model dropped still matches."""
    import html

    text = html.unescape(text or "").translate(_QUOTE_CHARS).lower()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def page_text(raw_html: str) -> str:
    return normalize_text(_TAG_RE.sub(" ", raw_html or ""))


def quote_on_page(quote: str, text_of_page: str) -> bool:
    """True if the quote (normalized) appears in the page text. A quote cut
    with an ellipsis counts if every piece is there."""
    pieces = [normalize_text(p) for p in re.split(r"\.\.\.|\u2026", quote or "")]
    pieces = [p for p in pieces if len(p.split()) >= 3]
    if not pieces:
        return False
    return all(p in text_of_page for p in pieces)


def is_public_host(host: str) -> bool:
    """Refuse addresses inside a private network, so a drafted link cannot be
    used to reach the server's own network."""
    if not host:
        return False
    try:
        infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
    except Exception:
        return False
    for info in infos:
        try:
            ip = ipaddress.ip_address(info[4][0])
        except ValueError:
            return False
        if not ip.is_global:
            return False
    return bool(infos)


async def _fetch_page(client, url: str) -> Optional[str]:
    for _ in range(4):  # the page plus up to three redirects, each one checked
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not is_public_host(parsed.hostname or ""):
            return None
        resp = await client.get(url)
        if resp.status_code in (301, 302, 303, 307, 308) and resp.headers.get("location"):
            url = urljoin(url, resp.headers["location"])
            continue
        if resp.status_code != 200:
            return None
        return resp.text[:MAX_PAGE_BYTES]
    return None


async def check_quotes(notices: List[Dict]) -> List[Dict]:
    """[{q, who, found}] for each notice; found is None when it had no link,
    False when the page could not be read or the quote is not on it."""
    import httpx

    results: List[Dict] = []
    pages: Dict[str, Optional[str]] = {}
    headers = {"User-Agent": "Mozilla/5.0 (compatible; ATXBookClubBallot/1.0)"}
    async with httpx.AsyncClient(timeout=PAGE_TIMEOUT_SECONDS, headers=headers,
                                 follow_redirects=False) as client:
        for n in notices:
            url = n.get("url") or ""
            if not url:
                results.append({"q": n["q"], "who": n["who"], "found": None})
                continue
            if url not in pages:
                try:
                    raw = await _fetch_page(client, url)
                except Exception:
                    raw = None
                pages[url] = page_text(raw) if raw else None
            text_of_page = pages[url]
            found = bool(text_of_page) and quote_on_page(n["q"], text_of_page)
            results.append({"q": n["q"], "who": n["who"], "found": found})
    return results


async def draft_details(title: str, author: str, api_key: Optional[str] = None) -> Dict:
    """Ask the model, with web search, for the bookstore details. Raises
    DescribeError with a plain message on any failure."""
    import httpx

    key = api_key if api_key is not None else read_api_key()
    if not key:
        raise DescribeError(
            "Gathering reviews is not set up yet. It needs an OpenRouter key on the server."
        )
    payload = {
        "model": NOTICES_MODEL,
        "messages": build_messages(title, author),
        "plugins": [{"id": "web", "max_results": 8}],
        "max_tokens": 1500,
        "temperature": 0.2,
    }
    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "X-Title": "Tiny Type Big Book Club",
    }
    try:
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT_SECONDS) as client:
            resp = await client.post(OPENROUTER_URL, json=payload, headers=headers)
    except Exception:
        raise DescribeError("Could not reach the review search. Try again.")
    if resp.status_code in (401, 403):
        raise DescribeError("The review search rejected the server's key.")
    if resp.status_code == 429:
        raise DescribeError("The review search is rate limited right now. Try again in a minute.")
    if resp.status_code >= 400:
        raise DescribeError("The review search returned an error. Try again.")
    try:
        choice = resp.json()["choices"][0]
        text = choice["message"]["content"]
        finish = choice.get("finish_reason")
    except Exception:
        raise DescribeError("The review search sent back something unreadable.")
    if finish == "length":
        raise DescribeError("The review search came back cut off. Try again.")
    details = parse_details(text or "")
    if not details:
        raise DescribeError(
            f"Could not find reviews for \"{title}\". Check the spelling, or fill the fields by hand."
        )
    return details
