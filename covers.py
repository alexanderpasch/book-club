"""Find a book's cover image, server-side.

The page shows a drawn cloth jacket for every book, and lays the real cover on
top when one is found. Covers come from Open Library first, then Google Books.
Only those two fixed hosts are ever asked, so the public lookup route cannot be
pointed anywhere else. Each title + author is looked up once and cached in the
database (database.CoverCache); a miss is retried after a week.

Split so the parts that need no network (building the query, reading the
answers) are plain functions and unit-testable on their own.
"""

import re
from datetime import datetime, timedelta
from typing import Optional
from urllib.parse import quote, urlencode

OPEN_LIBRARY_SEARCH = "https://openlibrary.org/search.json"
GOOGLE_BOOKS_SEARCH = "https://www.googleapis.com/books/v1/volumes"
USER_AGENT = "ATXBookClubBallot/1.0 (+https://atxbookclub.up.railway.app/vote)"
TIMEOUT_SECONDS = 8.0
RETRY_MISS_AFTER = timedelta(days=7)


def search_title(title: str) -> str:
    """Ballot titles carry a year and a subtitle ("Hot Seat \u2014 Hot City: The
    Austin Mayor's Story (2026)"). Search with the main title only."""
    t = re.sub(r"\s*\(\d{4}\)\s*$", "", title or "")
    return " ".join(t.split(":")[0].split())


def open_library_url(title: str, author: str) -> str:
    params = {"title": title, "author": author, "limit": 5, "fields": "cover_i,title"}
    return OPEN_LIBRARY_SEARCH + "?" + urlencode(params)


def open_library_cover(data: dict) -> Optional[str]:
    """First search hit that has a cover, as a large cover URL."""
    for doc in (data or {}).get("docs") or []:
        cover_id = doc.get("cover_i")
        if isinstance(cover_id, int) and cover_id > 0:
            # default=false makes Open Library 404 instead of a blank image.
            return f"https://covers.openlibrary.org/b/id/{cover_id}-L.jpg?default=false"
    return None


def google_books_url(title: str, author: str) -> str:
    q = f'intitle:"{title}" inauthor:"{author}"'
    return GOOGLE_BOOKS_SEARCH + "?q=" + quote(q) + "&maxResults=5&printType=books"


def google_books_cover(data: dict) -> Optional[str]:
    for item in (data or {}).get("items") or []:
        links = (item.get("volumeInfo") or {}).get("imageLinks") or {}
        url = links.get("thumbnail") or links.get("smallThumbnail")
        if isinstance(url, str) and url:
            url = url.replace("http://", "https://", 1)
            # zoom=1 is the small thumbnail; drop the page-curl edge effect.
            return url.replace("&edge=curl", "")
    return None


def miss_is_stale(checked_at: Optional[datetime]) -> bool:
    return checked_at is None or datetime.utcnow() - checked_at > RETRY_MISS_AFTER


async def find_cover(title: str, author: str) -> Optional[str]:
    """Ask Open Library, then Google Books. None when neither has a cover or
    neither answers."""
    import httpx

    headers = {"User-Agent": USER_AGENT}
    async with httpx.AsyncClient(timeout=TIMEOUT_SECONDS, headers=headers,
                                 follow_redirects=True) as client:
        for build, read in ((open_library_url, open_library_cover),
                            (google_books_url, google_books_cover)):
            try:
                resp = await client.get(build(search_title(title), author))
                if resp.status_code != 200:
                    continue
                found = read(resp.json())
                if found:
                    return found
            except Exception:
                continue
    return None


# Cover bytes are fetched once and served from our own domain, so a book's
# sheet shows its cover at once. Only these hosts (and their subdomains) are
# ever fetched, redirects included.
IMAGE_HOSTS = ("covers.openlibrary.org", "archive.org", "books.google.com",
               "books.googleusercontent.com")
MAX_IMAGE_BYTES = 3 * 1024 * 1024


def image_host_allowed(url: str) -> bool:
    from urllib.parse import urlparse
    try:
        u = urlparse(url)
    except ValueError:
        return False
    host = (u.hostname or "").lower()
    if u.scheme not in ("https", "http") or not host:
        return False
    return any(host == h or host.endswith("." + h) for h in IMAGE_HOSTS)


async def fetch_image(url: str):
    """(bytes, mime) for a cover URL on an allowed host, or None."""
    import httpx

    headers = {"User-Agent": USER_AGENT}
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT_SECONDS, headers=headers,
                                     follow_redirects=False) as client:
            for _ in range(4):
                if not image_host_allowed(url):
                    return None
                resp = await client.get(url)
                if resp.status_code in (301, 302, 303, 307, 308):
                    url = str(resp.next_request.url) if resp.next_request else ""
                    continue
                if resp.status_code != 200:
                    return None
                mime = resp.headers.get("content-type", "").split(";")[0].strip()
                data = resp.content
                if not mime.startswith("image/") or not data or len(data) > MAX_IMAGE_BYTES:
                    return None
                return data, mime
    except Exception:
        return None
    return None
