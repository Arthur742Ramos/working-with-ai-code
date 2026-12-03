# Current policy probe

`policy_probe.py` is the complete standalone program printed in Listing 11.1. The chapter's two-field JSON example is in `deployment.json` beside the probe. Run `python3 policy_probe.py` in that directory. For `max_unavailable: 2`, the schema passes and the policy blocks with exit status 2. Change the value to 1 and both checks pass with exit status 0. A value outside the schema and a Boolean fail the schema with status 1.

`verify_reader_reproduction.py` runs six probe cases and compares them against the captured schema and full policy. Run it from this directory:

```bash
python3 verify_reader_reproduction.py
```

The reader probe covers only the schema and unavailable-capacity branch, not the captured session's entire policy function or 24-test suite. It does not query a service or establish a live capacity threshold.

# Dry-run release gate

`release_gate.py` is the complete program printed in Listing 11.6. It checks an approval record against a saved plan before a protected Apply job requests a credential, and it writes nothing. Run it from this directory:

```bash
python3 release_gate.py plan.txt approval.json \
  production/sample-api 2030-04-25T09:30:00+00:00
```

It prints `gate=OPEN dry_run=true` and exits `0`. With a time at or after the approval's `expires_at`, another target, or a plan whose bytes changed after approval, it prints one `gate_failure=` line per problem, then `gate=CLOSED`, and exits `4`. Unreadable or incomplete input prints `tool_error=unreadable gate input` and exits `1`.

`plan.txt` is the saved output of `python3 deployment_guard.py plan deployment.json` from the parent directory. `approval.json` records the `sha256:` digest of that file. If the plan output changes, regenerate `plan.txt` and the digest together. Run `python3 -m pytest -q test_release_gate.py` in this directory to check the gate and both artifacts. Chapter 11's collection configuration excludes this later teaching check from the historical package's default test count; the explicit command still runs it.

To reproduce the changed-plan output printed in the chapter, regenerate a plan from a copy of `deployment.json` with `max_unavailable` set to `2` (the plan command exits `2` with `policy=BLOCK`), save it as `plan.txt` in a scratch directory with copies of `release_gate.py` and `approval.json`, and run the same gate command there.
