import contextlib
import io
import json
import runpy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import local_fixture

# Import now: run_cli() later works in a temporary
# directory where these modules cannot be found.
import pr_generator  # noqa: F401

SCRIPT = Path(__file__).with_name("pr_generator.py")
VALID = json.dumps(local_fixture.VALID_RESPONSE)


def run_cli(chat):
    """Run pr_generator.py with a stand-in chat().

    Return the exit code, the number of chat calls,
    and everything the CLI wrote to stderr."""
    calls = []

    def counted(*args, **kwargs):
        calls.append(1)
        return chat(*args, **kwargs)

    err = io.StringIO()
    with (tempfile.TemporaryDirectory() as tmp,
          contextlib.chdir(tmp),
          patch.object(local_fixture, "chat", counted),
          contextlib.redirect_stdout(io.StringIO()),
          contextlib.redirect_stderr(err)):
        try:
            runpy.run_path(str(SCRIPT),
                           run_name="__main__")
            code = 0
        except SystemExit as stop:
            code = stop.code
    return code, len(calls), err.getvalue()


class CliRetryTests(unittest.TestCase):
    def test_cli_retries_after_malformed_json(self):
        code, calls, err = run_cli(local_fixture.chat)
        self.assertEqual((code, calls), (0, 2), err)

    def test_valid_first_reply_makes_one_call(self):
        code, calls, err = run_cli(
            lambda *args, **kwargs: VALID)
        self.assertEqual((code, calls), (0, 1), err)

    def test_retries_stop_after_three_calls(self):
        code, calls, err = run_cli(
            lambda *args, **kwargs: "not-json")
        self.assertEqual((code, calls), (1, 3), err)
        self.assertIn("Failed after 3 attempts", err)

    def test_provider_error_prints_one_line(self):
        def refuse(*args, **kwargs):
            raise RuntimeError(
                "Provider stopped with refusal")

        code, calls, err = run_cli(refuse)
        self.assertEqual((code, calls), (1, 1), err)
        self.assertEqual(
            err, "Error: Provider stopped with refusal\n")


if __name__ == "__main__":
    unittest.main()
