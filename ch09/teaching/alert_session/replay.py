#!/usr/bin/env python3
"""Replay the printed alert session in a throwaway project.

The project holds exactly the files the session uses:
the starting alerts.py, the shared client, the focused
test file, and the house-rule guard. The script runs the
focused test (red), applies alerts.patch, then runs the
focused test and the whole project suite (green).

Default mode compares each run with evidence/. Pass
--record to rewrite evidence/ from a fresh run.
"""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parents[1]
EVIDENCE = HERE / "evidence"
PATCH = HERE / "alerts.patch"
FOCUSED = (
    "test_alerts.py::"
    "test_send_alert_calls_shared_client"
)
PROJECT_FILES = {
    "alerts.py": HERE / "start" / "alerts.py",
    "http_client.py": PACKAGE / "http_client.py",
    "test_alerts.py": HERE / "test_alerts.py",
    "test_house_rules.py": PACKAGE / "test_house_rules.py",
}
RUNS = (
    ("focused_red", ["python3", "-m", "pytest", "-q", FOCUSED], 1),
    ("focused_green", ["python3", "-m", "pytest", "-q", FOCUSED], 0),
    ("project_green", ["python3", "-m", "pytest", "-q"], 0),
)


def pytest_env():
    env = dict(os.environ)
    # Pytest expands assertion diffs on CI and wraps output at the
    # terminal width. Match the capture's local 80-column display.
    for name in ("PYTHONPATH", "PYTEST_ADDOPTS", "CI", "BUILD_NUMBER"):
        env.pop(name, None)
    env["COLUMNS"] = "80"
    return env


def run(command, cwd):
    argv = [sys.executable] + command[1:]
    return subprocess.run(
        argv,
        cwd=cwd,
        env=pytest_env(),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def apply_patch(cwd):
    subprocess.run(
        ["patch", "-s", "-p1", "-i", str(PATCH)],
        cwd=cwd,
        check=True,
    )


def stable(text):
    return re.sub(r"in \d+(?:\.\d+)?s", "in <TIME>s", text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()

    results = {}
    with tempfile.TemporaryDirectory(prefix="alert-") as tmp:
        project = Path(tmp)
        for name, source in PROJECT_FILES.items():
            shutil.copy2(source, project / name)
        for key, command, expected_exit in RUNS:
            if key == "focused_green":
                apply_patch(project)
            result = run(command, project)
            if result.returncode != expected_exit:
                raise SystemExit(
                    f"{key}: exit {result.returncode}, "
                    f"expected {expected_exit}\n{result.stdout}"
                )
            results[key] = result.stdout

    for key, output in results.items():
        path = EVIDENCE / f"{key}.txt"
        if args.record:
            path.write_text(output, encoding="utf-8")
        elif stable(output) != stable(
            path.read_text(encoding="utf-8")
        ):
            raise SystemExit(f"{key}: output drifted from {path}")
        print(f"{key.upper()}: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
