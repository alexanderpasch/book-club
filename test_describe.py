"""Tests for auto-generated book descriptions.

Run with:  python3 -m unittest test_describe -v
No network: the OpenRouter call is stubbed out.
"""

import asyncio
import os
import tempfile
import unittest
from unittest import mock

# database.py builds its engine at import time, so point it at a temp file first.
_TMPDIR = tempfile.mkdtemp()
os.environ["BOOK_CLUB_DB_PATH"] = os.path.join(_TMPDIR, "test_book_club.db")
os.environ.pop("DATABASE_URL", None)

import describe  # noqa: E402
import main  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402


class CleanDescriptionTest(unittest.TestCase):
    def test_plain_text_passes_through(self):
        text = "Examines American racism as a caste system."
        self.assertEqual(describe.clean_description(text), text)

    def test_strips_surrounding_quotes(self):
        self.assertEqual(
            describe.clean_description('"A vivid history of the war."'),
            "A vivid history of the war.",
        )

    def test_strips_curly_quotes(self):
        self.assertEqual(
            describe.clean_description("“A vivid history.”"),
            "A vivid history.",
        )

    def test_strips_label_prefix(self):
        self.assertEqual(
            describe.clean_description("Description: A vivid history."),
            "A vivid history.",
        )

    def test_collapses_newlines_and_whitespace(self):
        self.assertEqual(
            describe.clean_description("A vivid\n\nhistory   of  the war."),
            "A vivid history of the war.",
        )

    def test_unknown_is_rejected(self):
        self.assertIsNone(describe.clean_description("UNKNOWN"))
        self.assertIsNone(describe.clean_description("unknown."))

    def test_empty_is_rejected(self):
        self.assertIsNone(describe.clean_description(""))
        self.assertIsNone(describe.clean_description("   \n  "))

    def test_runaway_answer_is_rejected(self):
        self.assertIsNone(describe.clean_description("word " * 200))


class BuildMessagesTest(unittest.TestCase):
    def test_ends_with_the_book_being_asked_about(self):
        messages = describe.build_messages("Whale", "Cheon Myeong-kwan")
        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(messages[-1]["role"], "user")
        self.assertEqual(messages[-1]["content"], "Whale by Cheon Myeong-kwan")

    def test_examples_alternate_user_and_assistant(self):
        messages = describe.build_messages("Whale", "Cheon Myeong-kwan")
        roles = [m["role"] for m in messages[1:]]
        self.assertEqual(roles, ["user", "assistant"] * 4 + ["user"])

    def test_note_is_included_as_context(self):
        messages = describe.build_messages("Whale", "Cheon", note="Booker shortlist")
        self.assertIn("Booker shortlist", messages[-1]["content"])


class _FakeResponse:
    def __init__(self, status_code, payload):
        self.status_code = status_code
        self._payload = payload

    def json(self):
        return self._payload


def _fake_openrouter(status_code=200, payload=None):
    """Patch httpx.AsyncClient so generate_description never hits the network."""
    class _Client:
        def __init__(self, *a, **kw):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *a):
            return False

        async def post(self, *a, **kw):
            _Client.last_kwargs = kw
            return _FakeResponse(status_code, payload or {})

    return mock.patch("httpx.AsyncClient", _Client), _Client


def _ok_payload(text, finish_reason="stop"):
    return {"choices": [{"message": {"content": text}, "finish_reason": finish_reason}]}


class GenerateDescriptionTest(unittest.TestCase):
    def _run(self, coro):
        return asyncio.get_event_loop_policy().new_event_loop().run_until_complete(coro)

    def test_returns_cleaned_description(self):
        patcher, _ = _fake_openrouter(200, _ok_payload('"A vivid history."'))
        with patcher:
            result = self._run(
                describe.generate_description("Whale", "Cheon", api_key="k")
            )
        self.assertEqual(result, "A vivid history.")

    def test_missing_key_is_a_clear_error(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            for name in describe.API_KEY_VARS:
                os.environ.pop(name, None)
            with self.assertRaises(describe.DescribeError) as ctx:
                self._run(describe.generate_description("Whale", "Cheon"))
        self.assertIn("OpenRouter key", str(ctx.exception))

    def test_truncated_answer_is_rejected(self):
        patcher, _ = _fake_openrouter(200, _ok_payload("A vivid history of the", "length"))
        with patcher:
            with self.assertRaises(describe.DescribeError) as ctx:
                self._run(describe.generate_description("Whale", "Cheon", api_key="k"))
        self.assertIn("cut off", str(ctx.exception))

    def test_unknown_book_is_rejected(self):
        patcher, _ = _fake_openrouter(200, _ok_payload("UNKNOWN"))
        with patcher:
            with self.assertRaises(describe.DescribeError):
                self._run(describe.generate_description("Zzzz", "Nobody", api_key="k"))

    def test_bad_key_reports_the_key(self):
        patcher, _ = _fake_openrouter(401, {})
        with patcher:
            with self.assertRaises(describe.DescribeError) as ctx:
                self._run(describe.generate_description("Whale", "Cheon", api_key="k"))
        self.assertIn("key", str(ctx.exception))

    def test_rate_limit_says_try_again(self):
        patcher, _ = _fake_openrouter(429, {})
        with patcher:
            with self.assertRaises(describe.DescribeError) as ctx:
                self._run(describe.generate_description("Whale", "Cheon", api_key="k"))
        self.assertIn("again", str(ctx.exception))

    def test_unreadable_body_is_handled(self):
        patcher, _ = _fake_openrouter(200, {"nope": True})
        with patcher:
            with self.assertRaises(describe.DescribeError):
                self._run(describe.generate_description("Whale", "Cheon", api_key="k"))

    def test_model_slug_is_vendor_namespaced(self):
        self.assertIn("/", describe.DESCRIBE_MODEL)


class ReadApiKeyTest(unittest.TestCase):
    """Railway holds the key under Open_Router, not the conventional name."""

    def _clear(self):
        for name in describe.API_KEY_VARS:
            os.environ.pop(name, None)

    def test_reads_the_conventional_name(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            self._clear()
            os.environ["OPENROUTER_API_KEY"] = "abc"
            self.assertEqual(describe.read_api_key(), "abc")

    def test_reads_the_railway_name(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            self._clear()
            os.environ["Open_Router"] = "xyz"
            self.assertEqual(describe.read_api_key(), "xyz")

    def test_conventional_name_wins_when_both_are_set(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            self._clear()
            os.environ["OPENROUTER_API_KEY"] = "abc"
            os.environ["Open_Router"] = "xyz"
            self.assertEqual(describe.read_api_key(), "abc")

    def test_blank_value_counts_as_unset(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            self._clear()
            os.environ["OPENROUTER_API_KEY"] = "   "
            os.environ["Open_Router"] = "xyz"
            self.assertEqual(describe.read_api_key(), "xyz")

    def test_none_set_returns_none(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            self._clear()
            self.assertIsNone(describe.read_api_key())


class DescribeRouteTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(main.app)
        self.pw = main.BALLOT_PASSWORD

    def test_wrong_password_is_refused(self):
        resp = self.client.post(
            "/vote/books/describe?password=nope",
            json={"title": "Whale", "author": "Cheon"},
        )
        self.assertEqual(resp.status_code, 403)

    def test_missing_title_is_refused(self):
        resp = self.client.post(
            f"/vote/books/describe?password={self.pw}",
            json={"title": "  ", "author": "Cheon"},
        )
        self.assertEqual(resp.status_code, 400)

    def test_returns_a_description(self):
        async def fake(title, author, note=None):
            return "A vivid history."

        with mock.patch.object(main, "generate_description", fake):
            resp = self.client.post(
                f"/vote/books/describe?password={self.pw}",
                json={"title": "Whale", "author": "Cheon"},
            )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["description"], "A vivid history.")

    def test_generation_failure_surfaces_the_message(self):
        async def fake(title, author, note=None):
            raise describe.DescribeError("Could not reach the description service. Try again.")

        with mock.patch.object(main, "generate_description", fake):
            resp = self.client.post(
                f"/vote/books/describe?password={self.pw}",
                json={"title": "Whale", "author": "Cheon"},
            )
        self.assertEqual(resp.status_code, 502)
        self.assertIn("Try again", resp.json()["detail"])

    def test_nothing_is_written_to_the_ballot(self):
        async def fake(title, author, note=None):
            return "A vivid history."

        before = len(main.get_books("active")) + len(main.get_books("suggested"))
        with mock.patch.object(main, "generate_description", fake):
            self.client.post(
                f"/vote/books/describe?password={self.pw}",
                json={"title": "Brand New Book", "author": "Nobody"},
            )
        after = len(main.get_books("active")) + len(main.get_books("suggested"))
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
