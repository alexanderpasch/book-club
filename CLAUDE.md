# Book Club

Standalone FastAPI voting site for the Tiny Type Big Book Club, at
https://atxbookclub.up.railway.app/vote. Extracted from the Life project in April 2026 so
the personal stack stays private. Flat layout: `main.py` (routes), `database.py` (models +
logic), `_vote_body.py` (the whole page — HTML/CSS/JS inside one Python string),
`_digest_template.py` (page shell).

## Deploying

**Verify before claiming anything shipped — both ways.** On 2026-08-25 a push to `main` did
reach production (the deployed page served the newly pushed code), while the Railway
dashboard's active deployment row still read `railway up ... via CLI` from a month earlier.
The two signals disagreed, and a session guessed instead of checking. Don't guess: check the
running site.

```bash
# Is a specific change actually live? Grep the deployed page for a string only it contains.
curl -sL https://atxbookclub.up.railway.app/vote | grep -c 'some-string-from-your-change'

# Is a new route registered? 404 means old code; 403/422 means the route exists.
curl -s -o /dev/null -w '%{http_code}\n' -X POST 'https://atxbookclub.up.railway.app/your/route'
```

`git push origin main` is the deploy to try first. If the change isn't live a couple of
minutes later, the fallback is `railway up`, run locally by Alexander — cloud sessions have
no Railway credentials, and reaching `railway.com` at all requires a cloud environment with
Full or Custom network access.

## Tests

```bash
python3 -m unittest discover -p 'test_*.py' -v
```

`unittest` is the collector and pytest is not installed, so function-style `test_*` defs are
never collected. Write `unittest.TestCase` subclasses or they will not run.

## Editing the page

`_vote_body.py` is one non-raw Python triple-quoted string containing the page's HTML, CSS
and JavaScript. Python processes the escapes before the browser ever sees them, so inside
that string a JavaScript escape needs **two** backslashes:

```python
# BAD  → Python turns this into a real newline and breaks the JS string literal
alert("Done.\n\nNext round is open.")

# GOOD → reaches the browser as \n\n
alert("Done.\\n\\nNext round is open.")
```

A redesign on 2026-12-18 replaced a block of this string and took the Admin votes list, its
remove button and the Suggest tab's script with it; the page still called them, so Admin broke
at the first missing function. After replacing a block, check that every function the page
still calls is still defined. `test_admin_votes.py` covers removing a vote.

Syntax-check the rendered result rather than trusting the source:

```bash
python3 -c "
from fastapi.testclient import TestClient; import main
page = TestClient(main.app).get('/vote').text
open('/tmp/v.js','w').write(page.split('<script>')[1].split('</script>')[0])"
node --check /tmp/v.js
```

## Voting and the page

Score voting since December 2026: every book gets a whole score from -1 (would rather not) to
+2 (would love to read), highest total wins, a tie goes to fewer -1s, then more +2s
(`database.score_tally`). The first ballots used -2 to +3; past rounds are read with that range. A round that still
holds ranked ballots is counted the old way (`get_ranked_results`), so History stays right.
Each book's spine uses its real cover's colours and type (`Book.spine`, set in the admin form;
`KNOWN_SPINES` fills the December 2026 ballot). The engravings live in `art/` and are served
by name from a fixed list at `/vote/art/<name>`; never mount the directory. Covers are served
from our domain by `/vote/cover/img` (fetched once from fixed hosts, kept in `cover_images`).
`KNOWN_BLURBS` rewrote the five December descriptions once to even length (setting `blurbs_v1`).
`test_vote_ui.py` opens the page in Chromium at phone and desktop width; run it after any
change to how the page looks.

## Storage

SQLite on a Railway volume (`$RAILWAY_VOLUME_MOUNT_PATH/book_club.db`). The volume shadows
any database file committed to the repo, so seeding must happen in-process at startup —
see `seed_books_if_empty()`. Set `BOOK_CLUB_DB_PATH` to a temp file when testing locally so
you never touch real ballots.

## Conventions

- Admin routes are gated by `?password=` against `BALLOT_PASSWORD`, checked with
  `_require_password()`. Every new admin route uses it.
- Errors shown to people are plain and actionable, never technical.
- The OpenRouter key is read by `describe.read_api_key()`, which accepts
  `OPENROUTER_API_KEY` **or** `Open_Router` — the Railway service uses the latter.
  Never read the key with a bare `os.getenv("OPENROUTER_API_KEY")`; it will be empty
  in production and the feature will look broken.
- LLM calls go through `describe.py` (OpenRouter). The model slug is an env var
  (`BOOK_CLUB_DESCRIBE_MODEL`) — never hardcode one at a call site. A generated
  description is always a draft a human edits before saving; never write one straight
  to the database, and never keep an answer that came back with `finish_reason=length`
  (that is a half sentence).
- No emojis unless Alexander asks.
- Commits: `Type: Brief description`.

Notes (`/vote/cards`, shown on Results while votes come in): the writer's browser keeps
the note's `owner_key`; a note is removed only with that key or the admin password.
History stands the read-books list (plus any later round winner) in the bookcase: the Admin tab's
"Books we have read" editor saves it to the `read_books` setting (`PUT /vote/read-books`), and
`database.READ_BOOKS` is only the starting list until the first save. It
dates each round by its last vote (`last_vote_at`, kept in snapshots from 2026-12-18 on).
