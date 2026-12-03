"""Rebuild the printed session and verify its red, diff, and green."""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

PACKAGE = Path(__file__).resolve().parents[1]
SESSION = PACKAGE / "teaching" / "reader_session"


def normalize(output):
    return re.sub(r"in \d+(?:\.\d+)?s", "in <TIME>s", output)


files = {
    name: (SESSION / "before" / name).read_text()
    for name in (
        "deployment.json", "rollout_policy.py", "test_rollout_policy.py"
    )
}
patch = (SESSION / "evidence" / "change.diff").read_text()


args = [sys.executable, "-m", "pytest", "-q", "--tb=short",
        "-p", "no:cacheprovider"]
env = dict(os.environ)
for key in ("CI", "BUILD_NUMBER", "PYTHONPATH", "PYTEST_ADDOPTS"):
    env.pop(key, None)
env.update(COLUMNS="80", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")


def run(work, target, expected, receipt):
    result = subprocess.run(
        args + [target], cwd=work, env=env,
        text=True, capture_output=True, check=False,
    )
    assert result.returncode == expected, result.stdout + result.stderr
    expected_output = (SESSION / "evidence" / receipt).read_text()
    assert normalize(result.stdout) == normalize(expected_output), (
        result.stdout, expected_output
    )
    return result.stdout


focused = "test_rollout_policy.py::test_proposal_satisfies_policy"
with tempfile.TemporaryDirectory(prefix="chapter11-reader-") as temp:
    work = Path(temp)
    for name, content in files.items():
        (work / name).write_text(content)
    red = run(work, focused, 1, "focused-red.txt")
    assert "max_unavailable must be 0 or 1" in red
    result = subprocess.run(
        ["patch", "-p1"], cwd=work, input=patch,
        text=True, capture_output=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    expected = files["deployment.json"].replace(
        '"max_unavailable": 2', '"max_unavailable": 1'
    )
    assert (work / "deployment.json").read_text() == expected
    focused_green = run(work, focused, 0, "focused-green.txt")
    broader_green = run(work, "test_rollout_policy.py", 0,
                        "broader-green.txt")
    assert "1 passed" in focused_green
    assert "5 passed" in broader_green

print("Session files and diff reproduce the captured session.")
print("Focused red, focused green, and five-test green verified.")


gate = (PACKAGE / "teaching" / "release_gate.py").read_text()
plan = (PACKAGE / "teaching" / "plan.txt").read_text()
setup = PACKAGE / "teaching" / "setup_reader_gate.py"
with tempfile.TemporaryDirectory(prefix="chapter11-gate-") as temp:
    work = Path(temp)
    (work / "release_gate.py").write_text(gate)
    (work / "plan.txt").write_text(plan)
    setup_result = subprocess.run(
        [sys.executable, str(setup)], cwd=work, env=env,
        text=True, capture_output=True, check=False,
    )
    assert setup_result.returncode == 0, setup_result.stderr
    gate_command = [
        sys.executable, "release_gate.py", "plan.txt", "approval.json",
        "production/sample-api", "2030-04-25T09:30:00+00:00",
    ]
    good = subprocess.run(gate_command, cwd=work, text=True,
                          capture_output=True, check=False)
    assert (good.returncode, good.stdout) == (0, "gate=OPEN dry_run=true\n")
    (work / "plan.txt").write_text(
        plan.replace("max unavailable 1", "max unavailable 2")
    )
    changed = subprocess.run(gate_command, cwd=work, text=True,
                             capture_output=True, check=False)
    assert (changed.returncode, changed.stdout) == (
        4, "gate_failure=plan changed after approval\ngate=CLOSED\n"
    )
    (work / "plan.txt").write_text(plan)
    gate_command[-1] = "2030-04-25T10:15:00+00:00"
    expired = subprocess.run(gate_command, cwd=work, text=True,
                             capture_output=True, check=False)
    assert expired.returncode == 4
    assert "gate_failure=approval has expired" in expired.stdout

print("Gate, plan, and approval setup reproduce both outcomes.")
