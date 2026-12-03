"""Verify the printed reader check against the captured policy."""
from dataclasses import replace
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

PACKAGE = Path(__file__).resolve().parents[1]
CAPTURE = PACKAGE / "captures" / "deployment_policy_value"
sys.path.insert(0, str(PACKAGE))
from deployment_guard import load_plan, policy_violations

spec = importlib.util.spec_from_file_location(
    "captured_policy_test", CAPTURE / "tests/test_deployment_policy.py"
)
captured = importlib.util.module_from_spec(spec)
spec.loader.exec_module(captured)

printed = (PACKAGE / "teaching/policy_probe.py").read_text()
config = json.loads((PACKAGE / "teaching/deployment.json").read_text())
assert config == {"replicas": 6, "rollout": {"max_unavailable": 2}}
plan = load_plan(CAPTURE / "before/deployment.json")
assert plan.replicas == config["replicas"]

cases = (
    (2, 2, "schema=PASS\npolicy=BLOCK: "
           "max_unavailable must be 0 or 1\n"),
    (1, 0, "schema=PASS\npolicy=PASS\n"),
    (0, 0, "schema=PASS\npolicy=PASS\n"),
    (7, 1, "schema=FAIL\n"),
    (-1, 1, "schema=FAIL\n"),
    (True, 1, "schema=FAIL\n"),
)
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    (work / "policy_probe.py").write_text(printed)
    for value, expected_exit, expected_output in cases:
        config["rollout"]["max_unavailable"] = value
        (work / "deployment.json").write_text(json.dumps(config))
        result = subprocess.run(
            [sys.executable, "policy_probe.py"], cwd=work,
            capture_output=True, text=True, check=False,
        )
        assert result.returncode == expected_exit, (value, result)
        assert result.stdout == expected_output, (value, result.stdout)
        assert result.stderr == "", (value, result.stderr)
        assert captured._schema_accepts_max_unavailable(config) == (
            expected_exit != 1
        )
        if expected_exit != 1:
            actual = policy_violations(replace(plan, max_unavailable=value))
            expected = (
                ["max_unavailable must be 0 or 1"] if value == 2 else []
            )
            assert actual == expected, (value, actual)
print("Reader reproduction and captured policy agree in six cases.")
