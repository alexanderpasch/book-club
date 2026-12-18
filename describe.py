"""Auto-generate a book description in the house style, via OpenRouter.

The admin book form calls this to draft the "Short description" field. The
draft always lands in the textarea for the admin to read and edit -- nothing
is written to the database without a human pressing Save.

Split so the parts that need no network (prompt building, cleaning the model's
answer) are plain functions and unit-testable on their own.
"""

import os
import re
from typing import Optional

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# The Railway variable is named Open_Router, so accept that as well as the
# conventional name rather than making anyone rename a working variable.
API_KEY_VARS = ("OPENROUTER_API_KEY", "Open_Router", "OPEN_ROUTER")

# Vendor-namespaced or OpenRouter 404s the slug.
DESCRIBE_MODEL = os.getenv("BOOK_CLUB_DESCRIBE_MODEL", "anthropic/claude-sonnet-5")

# Longest draft we will accept back. Real ballot descriptions run 20-40 words;
# this is a guard against a runaway answer, not a target.
MAX_DESCRIPTION_CHARS = 400

REQUEST_TIMEOUT_SECONDS = 45.0

# Four real ballot entries. They carry the style so the prompt does not have to
# describe it in the abstract: one sentence of what the book is, present tense,
# no second person, awards as a short closing sentence.
_STYLE_EXAMPLES = [
    (
        "Caste", "Isabel Wilkerson",
        "Examines American racism as a caste system, drawing parallels with India "
        "and Nazi Germany to reveal how hierarchy, exclusion, and purity shape societies.",
    ),
    (
        "Frederick Douglass: Prophet of Freedom", "David W. Blight",
        "The definitive biography of the abolitionist, writer, and orator, drawing on "
        "new sources to capture Douglass's extraordinary life. Winner of the 2019 "
        "Pulitzer Prize for History.",
    ),
    (
        "Whale", "Cheon Myeong-kwan",
        "A magical realist Korean novel following three extraordinary women -- one who "
        "chases whales, her elephant-whispering daughter, and a one-eyed beekeeper. "
        "Shortlisted for the International Booker Prize.",
    ),
    (
        "The Great Leveler", "Walter Scheidel",
        "Argues that throughout history, only catastrophic violence -- mass warfare, "
        "revolution, state collapse, and plague -- has significantly reduced economic "
        "inequality.",
    ),
]

SYSTEM_PROMPT = (
    "You write one-line descriptions for the books on a book club ballot. "
    "Match the house style exactly:\n"
    "- One or two sentences, 20 to 40 words total.\n"
    "- Say what the book is and what it argues or follows. Present tense.\n"
    "- Third person. Never address the reader, never say \"this book\" or \"you\".\n"
    "- Plain and factual. No marketing language, no \"masterpiece\", no \"must-read\".\n"
    "- A major prize goes in a short closing sentence, e.g. \"Winner of the 2019 "
    "Pulitzer Prize for History.\" Leave it out if you are not certain of it.\n"
    "- Plain ASCII. Use -- for a dash.\n"
    "Reply with the description only. No title, no label, no quotation marks.\n"
    "If you do not actually know the book, reply with exactly: UNKNOWN"
)


def build_messages(title: str, author: str, note: Optional[str] = None) -> list:
    """The chat messages for one description. Few-shot, so the style is shown
    rather than only described."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for ex_title, ex_author, ex_desc in _STYLE_EXAMPLES:
        messages.append({"role": "user", "content": f"{ex_title} by {ex_author}"})
        messages.append({"role": "assistant", "content": ex_desc})
    ask = f"{title} by {author}"
    if note:
        ask += f"\n\nContext from whoever suggested it: {note}"
    messages.append({"role": "user", "content": ask})
    return messages


def clean_description(text: str) -> Optional[str]:
    """Normalize a model answer into something savable, or None if it is not a
    usable description (empty, or the model saying it does not know the book).

    Models wrap answers in quotes and prefixes even when told not to, so strip
    those rather than trusting the instruction.
    """
    if not text:
        return None
    cleaned = text.strip()

    # "Description:" / "Answer:" style prefixes.
    cleaned = re.sub(r"^(description|answer|blurb)\s*:\s*", "", cleaned, flags=re.IGNORECASE)
    # Surrounding quotes, straight or curly.
    cleaned = cleaned.strip().strip('"“”‘’\'').strip()
    # Any newlines the model added become single spaces.
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    if not cleaned:
        return None
    if cleaned.rstrip(".").strip().upper() == "UNKNOWN":
        return None
    if len(cleaned) > MAX_DESCRIPTION_CHARS:
        return None
    return cleaned


def read_api_key() -> Optional[str]:
    """First OpenRouter key found among the accepted variable names."""
    for name in API_KEY_VARS:
        value = (os.getenv(name) or "").strip()
        if value:
            return value
    return None


class DescribeError(Exception):
    """Carries a message that is safe and useful to show a person."""


async def generate_description(
    title: str,
    author: str,
    note: Optional[str] = None,
    api_key: Optional[str] = None,
) -> str:
    """Ask OpenRouter for a description. Raises DescribeError with a plain
    message on any failure -- the caller turns that into an HTTP error."""
    import httpx

    key = api_key if api_key is not None else read_api_key()
    if not key:
        raise DescribeError(
            "Description writing is not set up yet. It needs an OpenRouter key on the server."
        )

    payload = {
        "model": DESCRIBE_MODEL,
        "messages": build_messages(title, author, note),
        "max_tokens": 300,
        "temperature": 0.4,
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
        raise DescribeError("Could not reach the description service. Try again.")

    if resp.status_code == 401 or resp.status_code == 403:
        raise DescribeError("The description service rejected the server's key.")
    if resp.status_code == 429:
        raise DescribeError("The description service is rate limited right now. Try again in a minute.")
    if resp.status_code >= 400:
        raise DescribeError("The description service returned an error. Try again.")

    try:
        data = resp.json()
        choice = data["choices"][0]
        text = choice["message"]["content"]
        finish = choice.get("finish_reason")
    except Exception:
        raise DescribeError("The description service sent back something unreadable.")

    # A cut-off answer is a half sentence -- never offer it as a draft.
    if finish == "length":
        raise DescribeError("The description came back cut off. Try again.")

    cleaned = clean_description(text or "")
    if not cleaned:
        raise DescribeError(
            f"Could not write a description for \"{title}\". Check the title and author spelling, "
            "or write one by hand."
        )
    return cleaned
