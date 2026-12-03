# Reader-layout rollout session

This session was run by Codex on 2026-12-03 against the three files in
`before/`, after reading them. The focused test failed. The agent then
reported a plan to change only the proposal's `max_unavailable` value, made
that change in `.work/deployment.json`, generated `evidence/change.diff` with
`diff -u`, and ran the focused test and full five-case test file successfully.
The chapter request summarizes the assigned task; it is not a verbatim human
prompt. `evidence/` holds the actual tool output. The chapter condenses that
output and replaces elapsed time with `<TIME>`.

From the Chapter 11 package, `python3 teaching/verify_reader_reproduction.py`
copies these preserved files into a fresh temporary directory, runs the red,
applies the recorded diff, and runs both green checks. The book-side verifier
separately checks them against the printed configuration and listings. The comparison normalizes
only elapsed time and fixes pytest's display environment to the captured width.
