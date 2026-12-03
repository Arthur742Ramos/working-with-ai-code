"""Replay the printed pytest session for the event processor.

Each case copies one recorded module state and one test state into a
temporary directory, runs the printed pytest command, and compares the
output with the stored evidence. Timings are normalized because they vary
between runs.
"""
import difflib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

CAPTURE = (Path(__file__).resolve().parent
           / "captures" / "event_processor_pytest_session")
COMMAND = ["-m", "pytest", "-q", "-p", "no:cacheprovider",
           "--tb=short", "test_baseline.py",
           "test_events_contract.py"]
CANDIDATE_GUARD = '    if not data.get("events"):\n'
ACCEPTED_GUARD = '    if "events" not in data:\n'

CASES = {
    "guard-red": ("before", "tests_guard", 1),
    "guard-green": ("after_guard", "tests_guard", 0),
    "rejected-candidate": ("candidate", "tests_guard", 1),
    "zero-average-red": ("after_guard", "tests_zero_average", 1),
    "zero-average-green": (
        "after_zero_average", "tests_zero_average", 0),
}


def normalize(text):
    return re.sub(r" in \d+\.\d+s", " in <time>", text)


def module_source(state):
    if state == "candidate":
        source = (CAPTURE / "after_guard"
                  / "event_processor.py").read_text()
        assert source.count(ACCEPTED_GUARD) == 1
        return source.replace(ACCEPTED_GUARD, CANDIDATE_GUARD)
    return (CAPTURE / state / "event_processor.py").read_text()


def run_case(work, state, tests):
    (work / "event_processor.py").write_text(module_source(state))
    for test in (CAPTURE / tests).glob("test_*.py"):
        shutil.copy(test, work / test.name)
    env = dict(os.environ, COLUMNS="60",
               PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, *COMMAND], cwd=work, env=env,
        capture_output=True, text=True, check=False,
    )


@pytest.mark.parametrize("name", sorted(CASES))
def test_session_output_matches_evidence(name, tmp_path):
    state, tests, expected_exit = CASES[name]
    result = run_case(tmp_path, state, tests)
    assert result.returncode == expected_exit, result.stdout
    expected = (CAPTURE / "evidence" / f"{name}.txt").read_text()
    assert normalize(result.stdout) == expected


@pytest.mark.parametrize("patch, before, after", [
    ("missing_events_guard.diff",
     "before/event_processor.py",
     "after_guard/event_processor.py"),
    ("zero_average.diff",
     "after_guard/event_processor.py",
     "after_zero_average/event_processor.py"),
    ("empty_batch_test.diff",
     "tests_guard/test_events_contract.py",
     "tests_zero_average/test_events_contract.py"),
])
def test_stored_patches_match_states(patch, before, after):
    name = Path(after).name
    diff = difflib.unified_diff(
        (CAPTURE / before).read_text().splitlines(True),
        (CAPTURE / after).read_text().splitlines(True),
        fromfile=f"a/{name}", tofile=f"b/{name}",
    )
    stored = (CAPTURE / "patches" / patch).read_text()
    assert "".join(diff) == stored


def record():
    """Rewrite evidence after an intentional, reviewed change."""
    import tempfile
    for name, (state, tests, _) in CASES.items():
        with tempfile.TemporaryDirectory() as tmp:
            result = run_case(Path(tmp), state, tests)
        (CAPTURE / "evidence" / f"{name}.txt").write_text(
            normalize(result.stdout))


if __name__ == "__main__":
    record()
