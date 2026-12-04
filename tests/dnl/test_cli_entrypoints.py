from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]


class CanonicalCliEntrypointTest(unittest.TestCase):
    def test_help_runs_from_outside_the_repository(self) -> None:
        # Agents can invoke tools from another checkout, without skill shims
        # adding the canonical script directory to the import path for them.
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("tree.py", "query.py", "qa.py", "dnl_util.py"):
                with self.subTest(script=name):
                    completed = subprocess.run(
                        [sys.executable, str(REPO_ROOT / "scripts" / "dnl" / name), "--help"],
                        cwd=tmp,
                        text=True,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        check=False,
                    )
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    self.assertIn("usage:", completed.stdout)
                    self.assertEqual(completed.stderr, "")


if __name__ == "__main__":
    unittest.main()
