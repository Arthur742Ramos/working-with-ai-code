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


def test_orphan_probe_reproduces_failure_and_repair(tmp_path):
    source = (ROOT / "examples" / "orphan_probe.py").read_text()
    script = tmp_path / "orphan_probe.py"
    script.write_text(source)
    red = run([sys.executable, str(script)])
    assert red.returncode == 1
    assert red.stdout == (
        "PASS: orphan found; valid total is 2498 cents\n"
        "FAIL: TypeError: 'NoneType' object is not subscriptable\n"
    )

    old = "        price = product[0]\n"
    repair = (
        "        if product is None:\n"
        "            raise MissingProductError(\n"
        '                f"order {order_id} references "\n'
        '                f"missing product {code}"\n'
        "            )\n"
    )
    assert source.count(old) == 1
    script.write_text(source.replace(old, repair + old))
    green = run([sys.executable, str(script)])
    assert green.returncode == 0
    assert green.stdout == (
        "PASS: orphan found; valid total is 2498 cents\n"
        "PASS: order 7 references missing product 90233\n"
    )
