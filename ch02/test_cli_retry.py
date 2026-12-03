import contextlib, io, json, runpy, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

import local_fixture
import pr_generator  # noqa: F401  # Import before chdir.

SCRIPT = Path(__file__).with_name("pr_generator.py")
VALID = json.dumps(local_fixture.VALID_RESPONSE)


def run_cli(chat):
    calls, err = [], io.StringIO()
    def counted(*a, **kw):
        calls.append(1)
        return chat(*a, **kw)
    with (tempfile.TemporaryDirectory() as tmp,
          contextlib.chdir(tmp),
          patch.object(local_fixture, "chat", counted),
          contextlib.redirect_stdout(io.StringIO()),
          contextlib.redirect_stderr(err)):
        try:
            runpy.run_path(str(SCRIPT), run_name="__main__")
            code = 0
        except SystemExit as stop:
            code = stop.code
    return code, len(calls), err.getvalue()


class CliRetryTests(unittest.TestCase):
    def test_retries_after_malformed_json(self):
        c, n, e = run_cli(local_fixture.chat)
        self.assertEqual((c, n), (0, 2), e)

    def test_valid_first_reply_uses_one_call(self):
        c, n, e = run_cli(lambda *a, **kw: VALID)
        self.assertEqual((c, n), (0, 1), e)

    def test_stops_after_three_calls(self):
        c, n, e = run_cli(lambda *a, **kw: "not-json")
        self.assertEqual((c, n), (1, 3), e)
        self.assertIn("Failed after 3 attempts", e)

    def test_provider_error_prints_one_line(self):
        def refuse(*a, **kw):
            raise RuntimeError("Provider stopped")
        c, n, e = run_cli(refuse)
        self.assertEqual((c, n), (1, 1), e)
        self.assertEqual(e, "Error: Provider stopped\n")


if __name__ == "__main__":
    unittest.main()
