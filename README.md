# Book Club

> Tiny Type Big Book Club

Standalone voting site for an in-person book club. Score voting (each book gets -1 to +2; highest total wins, ties go to fewer -1s, then more +2s) + a waiting-room carousel of user-submitted cards. The book list lives in the database and is managed in the UI: anyone can suggest books, an admin approves them onto the ballot, and closing a round archives the full vote to a History tab.

## How a round works

1. Anyone suggests books on the **Suggest** tab (title + author, optional link/why). Suggestions are publicly visible but not votable.
2. The **Admin** tab (enter the ballot password to unlock; remembered per browser) is the control center — see below.
3. Voting is open while the ballot has at least 5 active books AND the admin hasn't closed it; otherwise the Vote tab shows a notice.
4. Ending a round snapshots the book list, every ballot, round-by-round results, winner, and cards into the **History** tab, then clears everything. The next round starts with an empty ballot; pending suggestions survive.

## Admin tab

Enter the ballot password to unlock. Everything is in one place:
- **Status** — open/close voting and open/close suggestions (enforced server-side, not just in the UI).
- **Books** — add / edit / remove books on the ballot (removing a book someone already voted for is blocked). *Write it for me* drafts the description from the title and author, in the style of the books already on the ballot; it fills the box for you to read and edit, and saves nothing on its own.
- **Pending suggestions** — approve onto the ballot or reject.
- **Votes cast** — full ballot table with per-vote delete.
- **History** — rename or delete archived rounds, or *Copy to ballot* to re-run a past round (its books go back on the current ballot; the winner and anything already listed are skipped).
- **End this round** — *Archive & Reset* (snapshot to History, then clear) or *Reset without archiving* (clear only).

Originally lived inside the Life project at `https://life-production-a332.up.railway.app/vote`. Extracted to its own Railway project + GitHub repo in April 2026 to decouple from personal systems. The old URL now redirects here.

## Stack

- FastAPI + uvicorn
- SQLAlchemy + SQLite on a Railway volume (`/app/data/book_club.db`)
- Inline Jinja2 template (no build step)

## Local development

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
# http://localhost:8000/vote
```

Tests (no test runner beyond stdlib `unittest`):

```bash
python3 -m unittest discover -p 'test_*.py' -v
```

## Environment variables

| Name | Purpose | Default |
|---|---|---|
| `BALLOT_PASSWORD` | Password to export ballots (`POST /vote/ballots`) and delete a vote | `bookclub2026` |
| `ADMIN_SEED_TOKEN` | Token for one-shot `POST /_admin/seed` migration endpoint | unset (endpoint disabled) |
| `DATABASE_URL` | Override DB URL (otherwise SQLite at `$RAILWAY_VOLUME_MOUNT_PATH/book_club.db`) | unset |
| `BOOK_CLUB_DB_PATH` | Override SQLite path directly | unset |
| `OPENROUTER_API_KEY` | Writes book descriptions (*Write it for me* in the admin book form). Also read from `Open_Router` / `OPEN_ROUTER`, which is what the Railway service actually uses. Unset = the button returns a plain "not set up" message | unset |
| `BOOK_CLUB_DESCRIBE_MODEL` | Model slug for that. Must be vendor-namespaced or OpenRouter 404s it | `anthropic/claude-sonnet-5` |

## Routes

| Method | Path | Auth |
|---|---|---|
| GET | `/` | — (redirect to `/vote`) |
| GET | `/vote` | — |
| POST | `/vote/submit` | — |
| GET | `/vote/results/data` | — |
| GET | `/vote/books` | — (active ballot) |
| GET | `/vote/suggestions` | — (pending suggestions) |
| POST | `/vote/suggest` | — |
| POST | `/vote/books?password=…` | password (add book) |
| POST | `/vote/books/describe?password=…` | password (draft a description; writes nothing) |
| PUT | `/vote/books/{id}?password=…` | password (edit book) |
| DELETE | `/vote/books/{id}?password=…` | password (remove book/suggestion; 409 if voted on) |
| POST | `/vote/books/{id}/approve?password=…` | password (suggestion → ballot) |
| POST | `/vote/admin/check?password=…` | password (UI admin unlock) |
| GET | `/vote/settings` | — (voting_open / suggestions_open) |
| POST | `/vote/settings?password=…` | password (set voting_open / suggestions_open) |
| POST | `/vote/reset?password=…&archive=true\|false` | password (close round; archive optional) |
| GET | `/vote/history` | — (past round summaries) |
| GET | `/vote/history/{id}` | — (full frozen snapshot) |
| PUT | `/vote/history/{id}?password=…` | password (rename a round) |
| DELETE | `/vote/history/{id}?password=…` | password (delete a round) |
| POST | `/vote/history/{id}/copy?password=…` | password (copy that round's books onto the ballot) |
| GET | `/vote/cards` | — |
| POST | `/vote/cards` | — |
| DELETE | `/vote/cards/{id}` | — |
| POST | `/vote/ballots?password=…` | password |
| DELETE | `/vote/ballot/{name}?password=…` | password |
| GET | `/health` | — |
| POST | `/_admin/seed?token=…` | token (one-shot migration) |

On first boot after this feature deploys, the previously hardcoded 12-book list is seeded into the new `books` table so the round in progress keeps working unchanged.

## One-shot migration from Life

```bash
# On Life side — export data (already done and saved in /tmp/bookclub-migrate/):
curl -X POST "https://life-production-a332.up.railway.app/vote/ballots?password=bookclub2026" > ballots.json
curl "https://life-production-a332.up.railway.app/vote/cards" > cards.json

# On book-club side — POST to the new site:
python3 -c "
import json, urllib.request
ballots = json.load(open('ballots.json'))['ballots']
cards = json.load(open('cards.json'))['cards']
body = json.dumps({'ballots': ballots, 'cards': cards}).encode()
req = urllib.request.Request(
    'https://<new-domain>/_admin/seed?token=<admin-token>',
    data=body, method='POST',
    headers={'Content-Type': 'application/json'},
)
print(urllib.request.urlopen(req).read().decode())
"
```
