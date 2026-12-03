# Capture: CLI retry wiring

Session record for the retry-wiring exchange printed in section 2.4.

## Provenance

Captured on 2026-12-03 in a Claude Code session (model `claude-opus-5-5`)
acting on the files a reader builds from Listings 2.2 through 2.9:
`local_fixture.py`, `schema.py`, `pr_generator.py`, and `test_cli_retry.py`.
The printed transcript condenses the agent's prose and the unittest failure
output; the commands, exit statuses, and diff are unchanged.

## Files

- `before/pr_generator.py`: the generator as built at the end of section 2.3,
  with the CLI calling `generate_pr_description(diff)`.
- `evidence/red.txt`, `evidence/red.exit`: output of
  `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_cli_retry` against the
  before state (2 failures, exit 1). The session directory path in tracebacks
  is replaced with `<session-dir>`.
- `fix.patch`: the one-line repair, produced with `diff -u`.
- `evidence/green.txt`, `evidence/green.exit`: the same command after the
  repair (4 tests, OK, exit 0).

The repaired file is byte-identical to the top-level `pr_generator.py`.

## Reproduce

```bash
work=$(mktemp -d)
cp local_fixture.py schema.py test_cli_retry.py "$work"/
cp captures/cli_retry_wiring/before/pr_generator.py "$work"/
(cd "$work" && python3 -m unittest test_cli_retry)   # red, exit 1
(cd "$work" && patch -p1 < "$OLDPWD"/captures/cli_retry_wiring/fix.patch)
(cd "$work" && python3 -m unittest test_cli_retry)   # green, exit 0
```

Run the block from the `ch02` directory.

The tool and model labels in this record are retained as recorded; this package does not contain native session logs to independently verify them.
