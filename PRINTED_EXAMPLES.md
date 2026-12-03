# Printed examples and supplements

This map connects each chapter's current examples to the runnable packages.
Captured sessions retain their original wording and evidence, even when a
later chapter revision changes a listing or its presentation.

| Chapter | Current printed surface | Runnable source and check |
|---|---|---|
| 1 | Fallback-observability repair in Listings 1.1–1.5 | `ch01/captures/fallback_observability/` contains the starting application, exact patch, and recorded red and green results. `ch01/app.py`, `ch01/check_limiter.py` (Listing 1.2), and the focused and broader tests check the maintained repair. |
| 2 | Offline PR-description generator in Listings 2.2–2.10 | `ch02/local_fixture.py`, `ch02/schema.py`, and `ch02/pr_generator.py` provide the deterministic generator and bounded retry. `ch02/test_cli_retry.py` is Listing 2.9; `ch02/anthropic_adapter.py` is the optional live-provider boundary (Listing 2.10) wrapping SDK and configuration failures in `ProviderError`; `ch02/run_checks.py` separates the recorded repair from the current package checks. |
| 3 | Starting processor, baseline/contract checks, and repairs in Listings 3.1–3.6 | `ch03/test_baseline.py` (Listing 3.2) and `ch03/test_events_contract.py` (Listings 3.3 and 3.5) check the baseline, missing-events guard (Listing 3.4), and empty-batch zero average (Listing 3.6); `ch03/captures/event_processor_missing_events/run_capture.py` replays the recorded guard. `ch03/event_processor.py` and `ch03/test_event_processor.py` extend the printed example. |
| 4 | Listings 4.2–4.12 dry-run discriminator, replay receipt, and optional endpoint probe | `ch04/test_skeleton.py` checks the assembled pre-replay Listings 4.2–4.5. `ch04/test_replay_receipt.py` (Listing 4.12) checks verified replay receipts including duplicate-member rejection against `ch04/importer_current.py`. `ch04/teaching/idempotency_probe.py` compares replay and conflicting-payload behavior on local HTTP fixtures. The original capture stays unchanged. |
| 5 | Listings 5.2–5.7 and the full HTTP incident package | `teaching/ch05/timestamp_parser.py` and `teaching/ch05/test_order_assertions.py` supply Listings 5.2–5.3. `ch05/reader_session/orders.py` and `ch05/reader_session/checks.py` provide the self-contained SQLite reader session for Listings 5.4–5.7 (`focused`, `broader`, `logging`, and `plan`). `ch05/server.py`, `ch05/corrections/missing_product_logging/`, and `ch05/tests/` preserve the HTTP server, captured policy repair, and logging follow-up. |
| 6 | Eight printed validator tests and maintained runner in Listings 6.1–6.5 | Listings 6.1 and 6.2 print all eight cases from `ch06/test_validator.py` (seven green/one red before the integer policy repair and eight green after). `ch06/validate_config.py` is the maintained runner (Listing 6.3); `ch06/test_cli.py` checks validation and loading-error outputs. Existing packaged JSON fixtures remain the broader nested example; `ch06/cli.py` stays unchanged for capture replay. |
| 7 | Bounded loop, strict-float check, scripted orchestration, and injection demo in Listings 7.1–7.7 | `ch07/agent_loop.py` (Listing 7.1), `ch07/demo_agent.py` with `ch07/contract.txt` (Listing 7.2), starting `validator.py` (`ch07/captures/strict_float_validator/before/validator.py`, Listing 7.3), `ch07/test_strict_float.py` (Listing 7.4), the captured float patch (Listing 7.5), `ch07/orchestrate.py` (Listing 7.6), and `ch07/issue_injection.py` (Listing 7.7). `ch07/teaching/orchestrate_adapters.py` provides the fuller file-generating orchestration supplement. |
| 8 | Draft, conserving intermediate, repaired allocation | `ch08/teaching/draft_allocation.py`, `ch08/test_allocation.py`, `ch08/test_golden.py`, and `ch08/captures/lost_cent_allocation/run_capture.py`. |
| 9 | Outbound HTTP rule, compact alert/guard listings (9.1–9.5), and source-selection trace | `ch09/AGENTS.md` (Listing 9.1), `ch09/http_client.py` (Listing 9.2), and `ch09/alerts.py`, `ch09/test_alerts.py`, and `ch09/test_house_rules.py` retain the full maintained green suite corresponding to compact Listings 9.3–9.5. `ch09/teaching/retrieval_demo.py` runs section 9.3's trace as an optional supplement (recall 1.0 with two required sources; 0.5 fails with one). `ch09/retrieval.py` and the sealed package parity record retain the earlier store/model extension. |
| 10 | Listings 10.4–10.11 | `ch10/teaching/row_probe.py` (10.4, SQLite row probe); `ch10/batch_case/probe_atomicity.py` (10.5, second-write failure trigger); `ch10/batch_case/reminders/repository.py` (10.6, transaction); `ch10/batch_case/reminders/batch_service.py` (10.7–10.8, validation and service); `ch10/batch_case/reminders/batch_handler.py` (10.9, request boundary); `ch10/teaching/sqlite_atomicity_demo.py` (10.10, optional transaction demonstration); `ch10/manual_check.py` (10.11, response and storage). |
| 11 | Rollout policy (11.1–11.2), pipeline/triage (11.3–11.6), and dry-run release gate (11.7) | `teaching/ch11/rollout_policy.py` and `teaching/ch11/test_rollout_policy.py` provide Listings 11.1–11.2 outside `ch11/`'s sealed 29-test capture suite; `ch11/teaching/release_gate.py` provides the fail-closed dry-run gate in Listing 11.7; `ch11/teaching/policy_probe.py` preserves the earlier standalone branch probe. `ch11/teaching/README.md` describes these supplements, while checksum-protected `ch11/README.md` and `ch11/parity.md` retain the earlier listing mapping. |
| 12 | Denominator repair in Listings 12.1–12.3 | `ch12/captures/benchmark_denominator/` holds the starting metric, exact patch, and recorded checks. `ch12/workflow_metrics.py` (matching Listing 12.1 + 12.3) and `ch12/test_workflow_metrics.py` (all four tests in Listing 12.2) provide the maintained implementation and tests; `ch12/README.md` explains replay compatibility. |
| Appendix A | Parser and cross-module access trials | `appA/parser.py` and `appA/test_parser.py` reproduce the parser trial. `appA/access_trial/` contains the printed store, service and tests. Each verifier checks the expected failure and a temporary reference repair. |

Run each chapter's maintained commands from its README. For the additional standalone examples:

```sh
(cd ch02 && python3 test_cli_retry.py)
(cd ch03 && python3 -m pytest -q test_baseline.py test_events_contract.py)
(cd ch04 && python3 -m pytest -q test_skeleton.py)
(cd ch04 && python3 teaching/idempotency_probe.py)
(cd ch05/reader_session && python3 checks.py focused && python3 checks.py broader && python3 checks.py logging && python3 checks.py plan)
(cd ch07 && python3 demo_agent.py)
(cd ch07 && python3 orchestrate.py)
(cd ch07 && python3 teaching/orchestrate_adapters.py --demo)
python3 ch09/teaching/retrieval_demo.py
python3 ch10/teaching/row_probe.py
python3 ch10/teaching/sqlite_atomicity_demo.py
(cd teaching/ch11 && python3 -m pytest -q test_rollout_policy.py)
python3 ch11/teaching/policy_probe.py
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
