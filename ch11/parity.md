# Chapter 11 listing parity

The chapter is the publication authority. This ledger covers Listing 11.1, Listing 11.2, Listing 11.3, Listing 11.4, Listing 11.5, Listing 11.6, and Listing 11.7. The source and checks below preserve
the reader-visible files, session evidence, excerpts, and command output.

| Listing | Printed item | Maintained source |
|---|---|---|
| 11.1 | Complete rollout policy and loader | `teaching/reader_session/before/rollout_policy.py` |
| 11.2 | Complete proposal and boundary tests | `teaching/reader_session/before/test_rollout_policy.py` |
| 11.3 | Pipeline stage and stop functions | `pipeline.py`, `run_stage()` and `run_pipeline()` (one-line docstrings omitted) |
| 11.4 | Select one deployment's events | `incident_triage.py`, `select_timeline()` (one-line docstring omitted) |
| 11.5 | Source-linked incident timeline | `incident.jsonl` rendered by `python3 incident_triage.py incident.jsonl deploy-104` |
| 11.6 | Post-change evidence packet | `listing_11_5.txt`, byte-for-byte despite its historical filename |
| 11.7 | Dry-run approval gate | `teaching/release_gate.py`; `teaching/test_release_gate.py` checks its behavior and saved plan |

`teaching/verify_reader_reproduction.py` replays the maintained reader files and diff and reproduces the focused red,
focused green, and five-test green in a temporary directory. The book-side
verifier separately checks that these files match the printed listings.

The earlier session is retained under `captures/deployment_policy_value/` with
its own immutable before-state and output. Its 24-test broader run and the
five historical `test_listing_parity.py` checks belong to the previous listing
layout and are not attributed to the new reader session. The capture replay
continues to verify that historical evidence and the package-local suite.
