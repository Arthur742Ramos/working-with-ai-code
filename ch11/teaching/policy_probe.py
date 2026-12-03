import json
from pathlib import Path
from types import SimpleNamespace

config = json.loads(Path("deployment.json").read_text())
plan = SimpleNamespace(
    replicas=config["replicas"],
    max_unavailable=config["rollout"]["max_unavailable"],
)
schema_ok = (
    type(plan.replicas) is int
    and type(plan.max_unavailable) is int
    and 0 <= plan.max_unavailable <= plan.replicas
)
if not schema_ok:
    print("schema=FAIL")
    raise SystemExit(1)

print("schema=PASS")
failures = []
if (
    type(plan.max_unavailable) is not int
    or plan.max_unavailable not in (0, 1)
):
    failures.append(
        "max_unavailable must be 0 or 1"
    )
if failures:
    print(f"policy=BLOCK: {failures[0]}")
    raise SystemExit(2)
print("policy=PASS")
