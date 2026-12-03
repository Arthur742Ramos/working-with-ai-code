# Printed examples and supplements

This map connects each chapter's current examples to the runnable packages.
Captured sessions retain their original wording and evidence, even when a
later chapter revision changes a listing or its presentation.

| Chapter | Current printed surface | Runnable source and check |
|---|---|---|
| 1 | Fallback-observability repair and standalone check | `ch01/reader_example/` holds the current compact application and check. `ch01/captures/fallback_observability/` retains the earlier starting application, patch, and recorded results separately. |
| 2 | Offline PR-description generator in Listings 2.2–2.9 | `ch02/local_fixture.py`, `ch02/schema.py`, and `ch02/pr_generator.py` provide the deterministic generator and bounded retry. `ch02/anthropic_adapter.py` is the optional live-provider boundary; `ch02/captures/cli_retry_wiring/` holds the later reader-layout session and `ch02/run_checks.py` checks the earlier capture and fixture correction. |
| 3 | Starting processor, missing-events guard, and empty-batch repair | `ch03/captures/event_processor_pytest_session/` records the reader-layout session. Run `ch03/test_reader_session.py` with pytest to replay its checks and patches; the earlier capture remains intact. |
| 4 | Listings 4.2–4.12: importer, session, and receipt check | `ch04/test_skeleton.py` checks the assembled pre-replay importer. `ch04/captures/reader_layout_409_replay/` records the later reader-layout session. `ch04/test_replay_receipt.py` checks the hardened receipt; the original capture stays unchanged. |
| 5 | Listings 5.2–5.7 and the order-summary session | `teaching/ch05/timestamp_parser.py` and `teaching/ch05/test_order_assertions.py` supply the parser and intentionally failing weak-assertion example. `ch05/reader_session/` contains the complete printed service, checks, patches, and red/green replay; the earlier service capture and its logging correction remain archived. |
| 6 | Eight printed validator cases and maintained runner | The printed tests give seven passes and one failure before the integer policy repair, then eight passes. `ch06/validate_config.py` is the maintained runner; `ch06/test_cli.py` checks validation and loading-error outputs. Existing packaged JSON fixtures remain the broader nested example; `ch06/cli.py` stays unchanged for capture replay. |
| 7 | Validator repair, scripted tool loop, and worker orchestration | `ch07/captures/strict_float_validator/` preserves the equivalent reconstructed starting validator and the Listing 7.5 patch; `ch07/test_printed_neighbors.py` contains the three printed neighboring checks. `ch07/demo_agent.py` and `ch07/contract.txt` use a scripted model. `ch07/orchestrate.py` is the printed coordinator; `ch07/teaching/orchestrate_adapters.py` is a separate adapter demo. |
| 8 | Draft, conserving intermediate, repaired allocation | `ch08/teaching/draft_allocation.py`, `ch08/test_allocation.py`, `ch08/test_golden.py`, and `ch08/captures/lost_cent_allocation/run_capture.py`. |
| 9 | Alert repair and source-selection trace | `ch09/teaching/alert_session/` replays the alert repair using the printed test and guard. `ch09/teaching/retrieval_demo.py` runs the source-selection trace; `ch09/retrieval.py` retains the earlier store/model extension. |
| 10 | Listings 10.4–10.11 | `ch10/teaching/row_probe.py` (10.4, SQLite row probe); `ch10/batch_case/probe_atomicity.py` (10.5, second-write failure trigger); `ch10/batch_case/reminders/repository.py` (10.6, transaction); `ch10/batch_case/reminders/batch_service.py` (10.7–10.8, validation and service); `ch10/batch_case/reminders/batch_handler.py` (10.9, request boundary); `ch10/teaching/sqlite_atomicity_demo.py` (10.10, optional transaction demonstration); `ch10/manual_check.py` (10.11, response and storage). |
| 11 | Listings 11.1–11.7 and the rollout session | `ch11/teaching/reader_session/` contains the printed policy, tests, and captured red/green results. `verify_reader_reproduction.py` replays the session and the printed gate setup. `release_gate.py` checks the supplied approval and saved plan without deploying. The earlier capture remains unchanged. |
| 12 | Denominator repair in Listings 12.1–12.3 | `ch12/captures/benchmark_denominator/` holds the starting metric, exact patch, and recorded checks. `ch12/reader_example/` matches the current printed after-state; the older top-level implementation remains for the sealed companion replay. |
| Appendix A | Parser and cross-module access trials | `appA/parser.py` and `appA/test_parser.py` reproduce the parser trial. `appA/access_trial/` contains the printed store, service and tests. Each verifier checks the expected failure and a temporary reference repair. |

Run each chapter's maintained commands from its README. For the additional standalone examples:

```sh
(cd ch04 && python3 -m pytest -q test_skeleton.py)
(cd ch03 && python3 -m pytest -q test_reader_session.py)
(cd ch04 && python3 teaching/idempotency_probe.py)
python3 ch05/reader_session/replay.py
(cd ch07 && python3 orchestrate.py)
(cd ch07 && python3 demo_agent.py)
(cd ch07 && python3 teaching/orchestrate_adapters.py --demo)
python3 ch09/teaching/retrieval_demo.py
(cd ch09 && python3 teaching/alert_session/replay.py)
python3 ch10/teaching/row_probe.py
python3 ch10/teaching/sqlite_atomicity_demo.py
(cd ch11/teaching && python3 verify_reader_reproduction.py)
(cd ch12/reader_example && python3 -m unittest -v test_workflow_metrics)
python3 appA/verify_trial.py
python3 appA/verify_access_trial.py
```

The Chapter 5 hollow-assertion example intentionally fails one test:

```sh
python3 -m pytest -q teaching/ch05/test_order_assertions.py
```

Expected: one failed and one passed test. The failure demonstrates the behavior
that the weak assertions accepted. The commands above need no live model or
external service.

Both Appendix A starting fixtures fail intentionally: direct
`python3 -m unittest -v test_parser` from `appA/` and
`python3 -m unittest -v test_access` from `appA/access_trial/` each report one
failure in four tests. Use the verifiers above as green checks; they do not
modify the printed fixtures.
