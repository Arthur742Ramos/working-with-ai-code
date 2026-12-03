"""Verify the complete reader session in a fresh project copy."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_reader_session_replays_all_steps():
    result = subprocess.run(
        [sys.executable, "reader_session/replay.py"], cwd=ROOT,
        text=True, capture_output=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        "focused-red: verified",
        "focused-green: verified",
        "broader-green: verified",
        "logging-red: verified",
        "logging-green: verified",
        "plan: verified",
    ]
