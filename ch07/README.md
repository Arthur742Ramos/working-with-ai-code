# Chapter 7 final support package

This self-contained package keeps the bounded tool-use loop, the final JSON validator and command-line runner, maintained tests, runnable fixtures, and the verified strict-float capture together.

## Chapter parity

- `agent_loop.py` is the complete implementation printed as Listing 7.1, "A minimal bounded tool-use loop."
- `demo_agent.py` and `contract.txt` make Listing 7.2 runnable with `python3 demo_agent.py`. Its adapter is scripted: no model or network is invoked.
- `test_strict_float.py` is Listing 7.3, the compact pytest check for exact built-in `float` validation.
- `captures/strict_float_validator/patches/strict_float_validator.diff` is the exact one-line production diff printed as Listing 7.4, "The one-line float registration."
- `orchestrate.py` is Listing 7.5, the compact scripted coordination example that redispatches only the rejected worker.
- `issue_injection.py` is Listing 7.6. Run `python3 issue_injection.py` to see the host deny a scripted request to call a disabled messaging tool. Both the model and tool are simulated; no message is sent.
- `teaching/orchestrate_adapters.py` is the fuller file-generating orchestration supplement: it coordinates three worker requests, creates scoped adapter files in a temporary workspace, and checks the assembled result. Offline workers are scripted; live mode sends separate requests to a configured chat-completions-compatible endpoint.
- `validator.py` is the maintained green after-state exercised by the package tests. It is support code, not a separate numbered listing.
- `cli.py` is the runnable command-line wrapper for the validator. It is support code, not a numbered listing.
- Tables 7.1 through 7.6 describe stop conditions, workflow choice, worker contracts, failure routing, recovery budgets, and autonomy postures. They are conceptual decision aids and have no executable table artifact in this package.

## Files

- `test_agent_loop.py` checks final text, allowed tool execution, forbidden tools, and step-budget exhaustion.
- `test_issue_injection.py` checks the denied request, a benign issue, and a control in which the harmless simulated tool is allowed.
- `test_strict_float.py` contains the five printed strict-float boundary cases from Listing 7.3.
- `test_validator.py` contains nine final-state checks, including the explicit policy that a `float` subclass is rejected.
- `fixtures/` contains one schema plus valid and invalid configuration files for the CLI.
- `pytest.ini` limits top-level discovery to `test_*.py` outside `captures/`, so historical capture internals run only through their replay command.
- `captures/strict_float_validator/` preserves the reconstructed red before-state, exact one-line patch, stored origin evidence, and isolated replay runner.

## Verify the final implementation

Run from this directory:

```bash
python3 -m pytest -q -p no:cacheprovider
```

The expected result is 36 passing tests: four bounded-loop tests, three injection-example tests, five printed strict-float tests, nine validator tests, and fifteen orchestration checks. Pytest does not recurse into `captures/`.

## Run the orchestration example

From `ch07/`, run the compact printed orchestration example (Listing 7.5):

```bash
python3 orchestrate.py
```

Or run the fuller file-generating offline demonstration (requires no model):

```bash
python3 teaching/orchestrate_adapters.py --demo
```

The host starts three worker requests with the same retry contract. It checks
each response's shape, then creates `email.py`, `sms.py`, and `push.py` in a
temporary workspace. Local interface checks pass for all three, but the shared
integration check finds that the push adapter used seconds instead of
milliseconds. The host retains the two accepted files, retries only push, and
reruns integration across all three. The report includes the initial local
checks, rejection, final integration checks, and whether accepted files stayed
unchanged. The temporary workspace is removed when the run ends.

The offline worker responses are scripted. Workers return JSON data, not Python
code; the host validates that data and generates the adapter files itself.
The tests also exercise the HTTP adapter against a local stub, not a live model.

For a live run, configure `AI_API_URL` with a chat-completions-compatible
endpoint and `AI_MODEL` with its model name. Supply `AI_API_KEY` if that
endpoint requires it, then run:

```bash
python3 teaching/orchestrate_adapters.py --live
```

The live mode makes three independent model calls and permits one retry per
rejected worker, for at most six calls. The endpoint may charge for those calls.
The host validates the JSON shape and assigned channel before generating files,
then checks their results against the millisecond contract. It has a per-request
timeout and requests a per-response token limit, but provides no run-level spend
or wall-clock cap, production sandbox, or privileged tools. The demo does not
let workers edit files directly or demonstrate an autonomous production agent.

## Run the validator CLI

The fixture schema requires a string host, a strict built-in integer port, and a strict built-in float ratio under `service`.

A valid configuration prints `ok` and exits 0:

```bash
python3 cli.py \
  --schema fixtures/schema.json \
  --config fixtures/config-valid.json
```

```text
ok
```

The invalid fixture uses a Boolean port and an integer ratio. It prints both dotted-path errors and exits 1:

```bash
python3 cli.py \
  --schema fixtures/schema.json \
  --config fixtures/config-invalid.json
```

```text
service.port: expected int
service.ratio: expected float
```

File, permission, and malformed-JSON errors remain caller-visible exceptions rather than validation results.

## Replay the captured repair

Run from `ch07/`. The subshell returns you to `ch07/` after replay:

```bash
(cd captures/strict_float_validator && python3 run_capture.py)
```

Replay rebuilds disposable red and repaired states, compares them with the stored evidence, verifies the exact patch and package-local checksums, and removes its working directory. Default replay does not rewrite evidence. The original canonical support checksums and green output remain archival provenance; replay does not resolve or execute repository-root paths.

## Remaining limitations

- `run_agent` limits tools and steps, but it does not enforce path or argument policy, spend caps, wall-clock deadlines, repeated-failure stops, or external success checks.
- A model response without a tool call ends `run_agent`; the caller must still verify any completion claim.
- The validator deliberately rejects `float` subclasses, integers used as floats, decimal objects, strings, and coercion. The final suite now tests the subclass boundary explicitly.
- The printed strengthened replay and its focused check cover five values, including a float subclass. The top-level suite also tests that boundary; the chapter distinguishes the strengthened replay from the original agent session.
- The minimal loop has no networked model adapter or production sandbox. Its callers supply `ask_model` and `run_tool` and own their security boundaries; the separate orchestration example has an optional chat endpoint, not a sandbox.
