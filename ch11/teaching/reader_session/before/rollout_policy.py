import json
from pathlib import Path


def load_plan(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def schema_accepts(plan):
    replicas = plan["replicas"]
    value = plan["rollout"]["max_unavailable"]
    return (
        type(replicas) is int
        and type(value) is int
        and 0 <= value <= replicas
    )


def policy_violations(plan):
    value = plan["rollout"]["max_unavailable"]
    if type(value) is not int or value not in (0, 1):
        return ["max_unavailable must be 0 or 1"]
    return []
