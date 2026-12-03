"""Replay the chapter's captured red, repairs, and green checks."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
STEPS = (
    ("focused-red", "focused", 1),
    ("focused-green", "focused", 0),
    ("broader-green", "broader", 0),
    ("logging-red", "logging", 1),
    ("logging-green", "logging", 0),
    ("plan", "plan", 0),
)


def replay(record=False):
    with tempfile.TemporaryDirectory(prefix="ch05-reader-") as tmp:
        work = Path(tmp)
        shutil.copy2(ROOT / "before/orders.py", work / "orders.py")
        shutil.copy2(ROOT / "checks.py", work / "checks.py")
        for name, mode, expected in STEPS:
            if name in ("focused-green", "logging-green"):
                patch = "policy" if name == "focused-green" else "logging"
                subprocess.run(
                    ["patch", "-s", "-p1", "-i",
                     str(ROOT / f"patches/{patch}.diff")],
                    cwd=work, check=True,
                )
                target = "after" if patch == "policy" else "final"
                assert (work / "orders.py").read_bytes() == (
                    ROOT / target / "orders.py"
                ).read_bytes()
            result = subprocess.run(
                [sys.executable, "checks.py", mode], cwd=work,
                text=True, capture_output=True, check=False,
            )
            assert result.returncode == expected, (name, result.stderr)
            path = ROOT / "evidence" / f"{name}.txt"
            if record:
                path.write_text(result.stdout)
            else:
                assert result.stdout == path.read_text(), name
            print(f"{name}: verified")


if __name__ == "__main__":
    replay(record=sys.argv[1:] == ["--record"])
