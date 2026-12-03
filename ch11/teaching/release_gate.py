import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path


def plan_digest(plan_path: Path) -> str:
    data = plan_path.read_bytes()
    return "sha256:" + hashlib.sha256(data).hexdigest()


def gate_failures(
    approval: dict,
    plan_path: Path,
    target: str,
    now: datetime,
) -> list[str]:
    approver = approval["approver"]
    if not isinstance(approver, str) or not approver.strip():
        raise ValueError("missing approver")
    failures = []
    if approval["target"] != target:
        failures.append("approval names another target")
    if approval["plan_digest"] != plan_digest(plan_path):
        failures.append("plan changed after approval")
    expires = datetime.fromisoformat(
        approval["expires_at"]
    )
    if now.utcoffset() is None or expires.utcoffset() is None:
        raise ValueError("timestamps require offsets")
    if now >= expires:
        failures.append("approval has expired")
    return failures


def main(args: list[str]) -> int:
    try:
        plan, approval_file, target, now = args
        approval = json.loads(
            Path(approval_file).read_text(encoding="utf-8")
        )
        failures = gate_failures(
            approval,
            Path(plan),
            target,
            datetime.fromisoformat(now),
        )
    except (OSError, KeyError, TypeError, ValueError):
        print("tool_error=unreadable gate input")
        return 1
    for failure in failures:
        print(f"gate_failure={failure}")
    if failures:
        print("gate=CLOSED")
        return 4
    print("gate=OPEN dry_run=true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
