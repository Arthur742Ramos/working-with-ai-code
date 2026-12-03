# Chapter 5 reader session

This package supports the complete small incident in section 5.4. Its starting
`before/orders.py` and `checks.py` are printed in Listings 5.4 and 5.5. The
policy and logging patches are Listings 5.6 and 5.7. `after/orders.py` and
`final/orders.py` retain the corresponding states. This fixture uses an
in-memory database and an HTTP-style handler result; it does not claim a real
network request or deployed service.

The session was run by a Codex coding agent. The printed prompt restates the
example's contract; it is not a verbatim retained user message. The focused red,
three-hunk policy patch, focused and broader green runs, logging red, logging
patch, and logging green were executed in that order. The plan check was run
separately. A later non-recording replay verifies these same states and outputs.
The earlier `incident_orphan_product_policy` capture and its evidence remain
unchanged as an archival record of a different, larger service.

Run `python3 replay.py` for a non-recording replay. `python3 replay.py --record`
updates only the local evidence after an intentional reviewed change. The
reader can reproduce the same checks from the printed listings without this
package or any network access. Python's `patch` utility is needed for this
internal replay; readers can apply the printed edits by hand.
