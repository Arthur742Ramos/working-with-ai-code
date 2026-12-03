# Chapter 11 final support package

This internal package keeps the green deployment-policy example, operational fixtures, listing-parity checks, and the verified `max_unavailable` capture together. It runs without the repository root, staged chapters, canonical support files, or another chapter package.

## Files

- `deployment_guard.py` contains the complete policy, approval-surface, and post-change verification implementation. The separate reader session tests the same unavailable-capacity rule in a compact module.
- `deployment.json` is the green book state. Its six-replica rollout sets `max_unavailable` to `1`.
- `pipeline.py` preserves launched child exit codes, reports a launch error with `tool_error` and exit `127`, and stops before the production write boundary. Its two printed functions map to Listing 11.3.
- `incident_triage.py` builds the bounded selector in Listing 11.4 and renders `incident.jsonl` as the exact Listing 11.5 timeline.
- `listing_11_5.txt` is the maintained byte-exact post-change evidence packet for Listing 11.6.
- `observation.json` supplies generic post-change facts used by verification.
- `test_deployment_guard.py`, `test_incident_triage.py`, and `test_pipeline.py` preserve the 24 operational checks used by the earlier captured broader run.
- `test_listing_parity.py` retains five checks from the earlier listing layout; the operational code they check remains unchanged.
- `parity.md` records source, excerpting, command-output, and artifact mappings for Listings 11.1 through 11.7.
- `pytest.ini` and `conftest.py` prevent default pytest discovery from collecting the intentionally red captures and the later teaching checks.
- `teaching/reader_session/` contains the three reader files and red/green evidence for the new printed session. `teaching/verify_reader_reproduction.py` replays those files and checks the gate and its setup.
- `captures/deployment_policy_value/` preserves the immutable red before-state, focused test, exact one-line patch, raw evidence, and package-local replay runner.

## Verify the final implementation

Run from this directory:

```bash
python3 -m pytest -q -p no:cacheprovider
```

The expected result is 29 passing tests: 24 operational tests plus five listing-parity checks. Pytest does not collect capture internals during this run.

Run the read-only operational examples with:

```bash
python3 deployment_guard.py plan deployment.json
python3 deployment_guard.py verify \
  deployment.json observation.json
python3 incident_triage.py incident.jsonl deploy-104
python3 pipeline.py
```

The pipeline stops at `READY_FOR_APPROVAL`. It performs no production write, provider-native plan, approval lookup, credential exchange, target query, verification, or recovery action. Its test stage runs the 24 operational checks; the five listing-parity checks remain a separate package and publication gate.

## Replay the captured repair

The previously printed session remains preserved as historical evidence. Run its replay from this directory:

```bash
python3 captures/deployment_policy_value/run_capture.py
```

That historical replay reconstructs the disposable red and repaired states from files inside this package, compares focused red, exact patch, focused green, and 24-test broader green with stored evidence, then runs all 29 top-level package tests. It verifies package-local checksums and removes temporary work on success or failure. Default replay does not rewrite evidence.

The original 24-test canonical-support output remains in `evidence/canonical-support-green.txt` as historical origin provenance. Replay checksum-verifies that artifact but does not locate or execute the original repository-root files. The separately labeled `evidence/final-package-green.txt` records the current package-local suite.

## Verify isolation

From `ch11/`, a POSIX shell can verify a unique temporary copy. The
subshell returns to your starting directory, and the exit trap removes the
copy on success or failure:

```bash
(
  package_copy=$(mktemp -d "${TMPDIR:-/tmp}/ch11-final.XXXXXX") || exit 1
  trap 'rm -rf -- "$package_copy"' EXIT
  cp -R . "$package_copy/" || exit 1
  cd "$package_copy" || exit 1
  python3 -m pytest -q -p no:cacheprovider || exit 1
  python3 captures/deployment_policy_value/run_capture.py
)
```

No command needs the source repository after the copy finishes.

## Remaining limitations

- The package makes no cloud call, issues no live credential, and changes no target system.
- The small release driver does not generate a provider-native plan, read an approval record, or execute provider-side Apply, Verify, or Recovery jobs.
- A launched child preserves its own exit code; a launch failure has no child exit and returns `127` with a `tool_error` record.
- The verifier returns policy block `2` before observation, input/tool error `1` for unreadable or malformed input, and verification failure `3` for failed loaded postconditions.
- A failed loaded postcondition emits `recovery=REQUESTED`; the marker is a request, not recovery authorization.
- The rollout thresholds are teaching decisions, not universal production defaults.
- The tests do not prove that five replicas can carry live traffic or preserve rollback headroom.
- Repository policy checks do not detect target drift or replace a provider-native plan.
- The observation and incident fixtures do not exercise live telemetry, approval systems, deployment controllers, or rollback execution.
- The capture proves only the bounded configuration repair and its maintained regression surface.
