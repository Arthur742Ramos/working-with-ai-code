"""Replay the reader-layout capture printed in section 4.5."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
CAPTURE = ROOT / "captures" / "reader_layout_409_replay"
OLD_LINE = "        if result.status < 400:\n"
NEW_LINE = "        if result.status < 400 or result.status == 409:\n"


def run_pytest(workdir: Path, *args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ, COLUMNS="52", PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
         *args],
        cwd=workdir, env=env, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )


def evidence_lines(name: str) -> list[str]:
    path = CAPTURE / "evidence" / name
    return path.read_text(encoding="utf-8").splitlines()


def test_reader_capture_replays(tmp_path: Path):
    shutil.copy(ROOT / "walking_skeleton.py", tmp_path / "importer.py")
    shutil.copy(ROOT / "test_skeleton.py", tmp_path)
    shutil.copy(CAPTURE / "test_replay.py", tmp_path)

    red = run_pytest(tmp_path, "test_replay.py")
    assert red.returncode == 1
    for line in (
        "importer.py:76: RuntimeError",
        "FAILED test_replay.py::test_conflict_is_idempotent_replay",
    ):
        assert line in red.stdout
        assert line in evidence_lines("red.txt")
    assert evidence_lines("red.txt")[-1] == "exit 1"

    importer = tmp_path / "importer.py"
    lines = importer.read_text(encoding="utf-8").splitlines(True)
    assert lines[72] == OLD_LINE
    lines[72] = NEW_LINE
    importer.write_text("".join(lines), encoding="utf-8")
    patch = (CAPTURE / "fix.patch").read_text(encoding="utf-8")
    assert "-" + OLD_LINE in patch and "+" + NEW_LINE in patch
    assert "@@ -70,7 +70,7 @@" in patch

    focused = run_pytest(tmp_path, "test_replay.py")
    full = run_pytest(tmp_path)
    assert focused.returncode == 0 and full.returncode == 0
    assert "1 passed" in focused.stdout
    assert "2 passed" in full.stdout
    assert evidence_lines("green-focused.txt")[-2].startswith("1 passed")
    assert evidence_lines("green-full.txt")[-2].startswith("2 passed")
