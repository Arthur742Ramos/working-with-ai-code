# Event processor pytest session

This capture backs the hands-on session printed in section 3.6 and the
follow-up repair printed in section 3.7. A Claude Code session ran every
command below in a directory laid out the way the reader builds it:
`event_processor.py` (Listing 3.1), `test_baseline.py`, and
`test_events_contract.py`, all printed in the chapter.

## States

- `before/` is Listing 3.1, unchanged.
- `after_guard/` applies `patches/missing_events_guard.diff` (Listing 3.2).
- `after_zero_average/` applies `patches/zero_average.diff` (section 3.7).
- `tests_guard/` holds the tests used for the missing-events repair.
- `tests_zero_average/` applies `patches/empty_batch_test.diff`, which
  replaces the empty-batch expectation with the zero-average behavior.

## Evidence

Each file in `evidence/` is the stdout of:

```bash
python3 -m pytest -q --tb=short test_baseline.py test_events_contract.py
```

run with a 60-column terminal. Timings are normalized to `<time>`.

| Evidence | Module state | Tests | Exit |
|---|---|---|---|
| `guard-red.txt` | `before` | `tests_guard` | 1 |
| `guard-green.txt` | `after_guard` | `tests_guard` | 0 |
| `rejected-candidate.txt` | `after_guard` with `if not data.get("events")` | `tests_guard` | 1 |
| `zero-average-red.txt` | `after_guard` | `tests_zero_average` | 1 |
| `zero-average-green.txt` | `after_zero_average` | `tests_zero_average` | 0 |

## Replay

`../../test_reader_session.py` replays every case and checks the stored
patches against the states. It runs as part of the package suite:

```bash
python3 -m pytest -q -p no:cacheprovider
```

To rewrite the evidence after an intentional, reviewed change, run
`python3 test_reader_session.py` from the package root.

The older `event_processor_missing_events/` capture records the same guard
with script-based checks. The chapter now prints this pytest session instead,
because every file it runs appears in the chapter.

The tool label in this record is retained as recorded; this package does not contain native session logs to independently verify it.
