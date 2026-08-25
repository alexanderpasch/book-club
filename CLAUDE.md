# Book Club

Standalone FastAPI voting site for the ATX Book Club, at
https://atxbookclub.up.railway.app/vote. Extracted from the Life project in April 2026 so
the personal stack stays private. Flat layout: `main.py` (routes), `database.py` (models +
logic), `_vote_body.py` (the whole page — HTML/CSS/JS inside one Python string),
`_digest_template.py` (page shell).

## Deploying — read this before you say anything shipped

**Check the Railway service's Source first.** As of 2026-08-25 this service had **no GitHub
source connected**: its live deployment came from `railway up` via the CLI. A `git push`
deployed nothing. Do not tell anyone a push shipped until you have confirmed the mechanism.

| If the service's Source is... | Then the deploy is... |
|---|---|
| Connected to `alexanderpasch/book-club` | `git push origin main` — auto-deploys, like the Life project |
| Not connected (CLI-deployed) | `railway up`, run locally by Alexander. Claude cloud sessions cannot do this — no CLI, no token, and `railway.com` is blocked by the egress policy |

Confirm in the Railway dashboard → **book-club** service → **Settings → Source**.

### Verifying

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://atxbookclub.up.railway.app/health
```

`200` means it is live. `000` means the host is blocked by this session's egress proxy — the
check failed, and you have learned nothing about the deploy. Say so rather than guessing.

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

Syntax-check the rendered result rather than trusting the source:

```bash
python3 -c "
from fastapi.testclient import TestClient; import main
page = TestClient(main.app).get('/vote').text
open('/tmp/v.js','w').write(page.split('<script>')[1].split('</script>')[0])"
node --check /tmp/v.js
```

## Storage

SQLite on a Railway volume (`$RAILWAY_VOLUME_MOUNT_PATH/book_club.db`). The volume shadows
any database file committed to the repo, so seeding must happen in-process at startup —
see `seed_books_if_empty()`. Set `BOOK_CLUB_DB_PATH` to a temp file when testing locally so
you never touch real ballots.

## Conventions

- Admin routes are gated by `?password=` against `BALLOT_PASSWORD`, checked with
  `_require_password()`. Every new admin route uses it.
- Errors shown to people are plain and actionable, never technical.
- No emojis unless Alexander asks.
- Commits: `Type: Brief description`.
