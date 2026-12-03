"""Run the script-style checks and the hollow-test listing under pytest."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def run(command):
    return subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


@pytest.mark.parametrize(
    "script",
    ["test_orphan_policy.py", "test_orphan_policy_broader.py"],
)
def test_script_check_passes(script):
    result = run([sys.executable, str(ROOT / "tests" / script)])
    assert result.returncode == 0, result.stdout


def test_order_assertions_listing_fails_only_on_behavior():
    result = run([
        sys.executable, "-m", "pytest", "-q",
        "-p", "no:cacheprovider", "--noconftest",
        str(ROOT / "examples" / "test_order_assertions.py"),
    ])
    assert result.returncode == 1, result.stdout
    assert "1 failed, 1 passed" in result.stdout
    assert "test_order_behavior" in result.stdout
    assert "assert 'error' == 'completed'" in result.stdout
