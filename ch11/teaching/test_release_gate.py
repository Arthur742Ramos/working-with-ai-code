"""Checks for the dry-run release gate in teaching/."""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import pytest

import release_gate


HERE = Path(__file__).parent
PLAN = HERE / "plan.txt"
APPROVAL = HERE / "approval.json"
TARGET = "production/sample-api"
BEFORE_EXPIRY = "2030-04-25T09:30:00+00:00"
AFTER_EXPIRY = "2030-04-25T10:15:00+00:00"


def _approval() -> dict:
    return json.loads(APPROVAL.read_text(encoding="utf-8"))


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "release_gate.py", *args],
        cwd=HERE,
        capture_output=True,
        text=True,
        check=False,
    )


def test_stored_plan_is_the_policy_passing_plan() -> None:
    root = HERE.parent
    rendered = subprocess.run(
        [sys.executable, "deployment_guard.py", "plan",
         "deployment.json"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert PLAN.read_text(encoding="utf-8") == rendered


def test_approval_binds_the_stored_plan_digest() -> None:
    assert _approval()["plan_digest"] == (
        release_gate.plan_digest(PLAN)
    )


def test_gate_opens_for_exact_target_and_plan() -> None:
    result = _run(
        "plan.txt", "approval.json", TARGET, BEFORE_EXPIRY
    )
    assert result.returncode == 0
    assert result.stdout == "gate=OPEN dry_run=true\n"


def test_gate_closes_when_approval_expires() -> None:
    result = _run(
        "plan.txt", "approval.json", TARGET, AFTER_EXPIRY
    )
    assert result.returncode == 4
    assert result.stdout == (
        "gate_failure=approval has expired\n"
        "gate=CLOSED\n"
    )


def test_gate_closes_for_another_target() -> None:
    failures = release_gate.gate_failures(
        _approval(),
        PLAN,
        "staging/sample-api",
        datetime.fromisoformat(BEFORE_EXPIRY),
    )
    assert failures == ["approval names another target"]


def test_gate_closes_when_plan_bytes_change(
    tmp_path: Path,
) -> None:
    changed = tmp_path / "plan.txt"
    changed.write_text(
        PLAN.read_text(encoding="utf-8").replace(
            "max unavailable 1", "max unavailable 2"
        ),
        encoding="utf-8",
    )
    failures = release_gate.gate_failures(
        _approval(),
        changed,
        TARGET,
        datetime.fromisoformat(BEFORE_EXPIRY),
    )
    assert failures == ["plan changed after approval"]


def test_unreadable_approval_is_a_tool_error(
    tmp_path: Path,
) -> None:
    broken = tmp_path / "approval.json"
    broken.write_text("{}", encoding="utf-8")
    result = _run(
        "plan.txt", str(broken), TARGET, BEFORE_EXPIRY
    )
    assert result.returncode == 1
    assert result.stdout == "tool_error=unreadable gate input\n"


@pytest.mark.parametrize("value", [None, "", "   ", 42, [], {}])
def test_invalid_approver_is_a_tool_error(
    tmp_path: Path, value,
) -> None:
    approval = _approval()
    approval["approver"] = value
    broken = tmp_path / "approval.json"
    broken.write_text(json.dumps(approval), encoding="utf-8")
    result = _run(
        "plan.txt", str(broken), TARGET, BEFORE_EXPIRY
    )
    assert result.returncode == 1
    assert result.stdout == "tool_error=unreadable gate input\n"


def test_missing_approver_is_a_tool_error(tmp_path: Path) -> None:
    approval = _approval()
    del approval["approver"]
    broken = tmp_path / "approval.json"
    broken.write_text(json.dumps(approval), encoding="utf-8")
    result = _run(
        "plan.txt", str(broken), TARGET, BEFORE_EXPIRY
    )
    assert result.returncode == 1
    assert result.stdout == "tool_error=unreadable gate input\n"


@pytest.mark.parametrize(
    ("expiry", "now"),
    [
        ("2030-04-25T10:00:00", "2030-04-25T09:30:00"),
        ("2030-04-25T10:00:00", BEFORE_EXPIRY),
        ("2030-04-25T10:00:00+00:00", "2030-04-25T09:30:00"),
    ],
)
def test_naive_timestamps_are_a_tool_error(
    tmp_path: Path, expiry: str, now: str,
) -> None:
    approval = _approval()
    approval["expires_at"] = expiry
    approval_file = tmp_path / "approval.json"
    approval_file.write_text(json.dumps(approval), encoding="utf-8")
    result = _run("plan.txt", str(approval_file), TARGET, now)
    assert result.returncode == 1
    assert result.stdout == "tool_error=unreadable gate input\n"
