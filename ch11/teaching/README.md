# Chapter 11 teaching supplements

This directory holds standalone teaching examples that stay outside the sealed
top-level Chapter 11 capture checksums and 29-test package suite.

## Dry-run release gate (Listing 11.7)

`release_gate.py` checks an approval JSON record against a saved plan digest,
target string, and offset-aware timestamp. It exits `0` (`gate=OPEN dry_run=true`)
when all checks pass, `4` (`gate=CLOSED`) on target mismatch, plan drift, or
expiration, and `1` (`tool_error=unreadable gate input`) on missing, malformed,
or naive-timestamp inputs. It performs no deployment write.

## Rollout policy listings (Listings 11.1–11.2)

`rollout_policy.py` (Listing 11.1) and `test_rollout_policy.py` (Listing 11.2)
live in `teaching/ch11/` at the repository root so `ch11/` keeps its sealed
29-test pytest collection unchanged. Run them from `teaching/ch11/` with:

```bash
python3 -m pytest -q test_rollout_policy.py
```

## Earlier standalone policy probe

`policy_probe.py` preserves the compact branch-only probe from an earlier draft.
Run it from the Chapter 11 directory with:

```bash
python3 teaching/policy_probe.py
```

It prints `['max_unavailable must be 0 or 1']`. In a disposable copy, change
only the supplied value from `2` to `1` and it prints `[]`; a Boolean is still
rejected. The top-level capture package and its sealed `ch11/README.md`,
`ch11/parity.md`, and `ch11/test_listing_parity.py` retain the earlier listing
numbering and captured evidence unchanged.
