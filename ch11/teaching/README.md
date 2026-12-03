# Reader session

`reader_session/before/` contains the complete proposal, policy, and tests printed
in the chapter. The agent's focused red, one-line diff, focused green, and full
five-test green are preserved in `reader_session/evidence/`. To replay them in a
temporary directory, run from here:

```bash
python3 verify_reader_reproduction.py
```

The verifier also checks the dry-run gate's open, changed-plan, and expired
approval outcomes. The earlier `policy_probe.py` and `deployment.json` remain
available for reference. The sealed 24-test historical session remains under
`../captures/deployment_policy_value/`.

# Dry-run release gate

`release_gate.py` is the complete program printed in Listing 11.7. It checks an
approval record against a saved plan without making a deployment. `plan.txt`
contains the plan, and `setup_reader_gate.py` creates a matching teaching-only
`approval.json` from the saved bytes. Run both commands from a scratch copy:

```bash
python3 setup_reader_gate.py
python3 release_gate.py plan.txt approval.json \
  production/sample-api 2030-04-25T09:30:00+00:00
```

The gate prints `gate=OPEN dry_run=true` and exits `0`. Change the plan value from `max unavailable 1` to `max unavailable 2` without
recreating the approval, and it
prints `gate_failure=plan changed after approval` followed by `gate=CLOSED`,
then exits `4`. Run `python3 -m pytest -q test_release_gate.py` here to check
all seven gate cases. Default package discovery excludes this later teaching
test to preserve the historical 29-test capture; explicit invocation runs it.
