# Reader-layout `409` replay capture

The chapter's section 4.5 session prints this capture. It acts on the same
three files the reader builds:

- `importer.py`: Listings 4.2 through 4.5, identical to `../../walking_skeleton.py`
- `test_skeleton.py`: Listing 4.6, identical to `../../test_skeleton.py`
- `test_replay.py`: Listing 4.7, kept in this folder

A Claude Code session read `importer.py`, ran `test_replay.py` (red), applied
`fix.patch` (Listing 4.8), then ran `test_replay.py` and the full suite
(green). The raw output is in `evidence/`; each file ends with the exit status.
The runs used `COLUMNS=52` so the output fits a printed page.

The contract prompt printed in the chapter was written for the chapter; the
commands, output, and diff are the session's own.

`../../test_reader_capture.py` replays the capture in a temporary directory and
checks the red line, the patch, and both green summaries.

The tool label in this record is retained as recorded; this package does not contain native session logs to independently verify it.
