"""Exercise the printed standalone orphan reproduction and repair."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "examples/orphan_probe.py"


class OrphanProbeTest(unittest.TestCase):
    def test_red_then_named_error(self):
        source = SOURCE.read_text()
        with tempfile.TemporaryDirectory() as name:
            script = Path(name) / "orphan_probe.py"
            script.write_text(source)
            red = subprocess.run(
                [sys.executable, str(script)], capture_output=True, text=True,
            )
            self.assertEqual(red.returncode, 1)
            self.assertEqual(red.stdout, (
                "PASS: orphan found; valid total is 2498 cents\n"
                "FAIL: TypeError: 'NoneType' object is not subscriptable\n"
            ))
            old = "        price = product[0]\n"
            repair = (
                "        if product is None:\n"
                "            raise MissingProductError(\n"
                '                f"order {order_id} references "\n'
                '                f"missing product {code}"\n'
                "            )\n"
            )
            self.assertEqual(source.count(old), 1)
            script.write_text(source.replace(old, repair + old))
            green = subprocess.run(
                [sys.executable, str(script)], capture_output=True, text=True,
            )
            self.assertEqual(green.returncode, 0)
            self.assertEqual(green.stdout, (
                "PASS: orphan found; valid total is 2498 cents\n"
                "PASS: order 7 references missing product 90233\n"
            ))


if __name__ == "__main__":
    unittest.main()
