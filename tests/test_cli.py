import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_default_cli_runs_bundled_lab_and_prints_json(self):
        proc = subprocess.run([sys.executable, str(ROOT / "rate_probe.py"), "--limit", "2", "--window", "5", "--max-requests", "5", "--format", "json"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertTrue(payload["policy"]["throttled"])
        self.assertEqual(payload["policy"]["observed_limit"], 2)
        self.assertEqual(payload["retry_schedule"]["attempts"], 5)
        self.assertGreaterEqual(payload["retry_schedule"]["schedule"][0]["delay_seconds"], payload["policy"]["retry_after_seconds"])

    def test_output_file_and_invalid_scheduler_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "report.md"
            ok = subprocess.run([sys.executable, str(ROOT / "rate_probe.py"), "--max-requests", "3", "--output", str(out)], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("# Rate-Limit Policy Probe Report", out.read_text(encoding="utf-8"))
            bad = subprocess.run([sys.executable, str(ROOT / "rate_probe.py"), "--attempts", "0"], capture_output=True, text=True, cwd=ROOT)
            self.assertEqual(bad.returncode, 2)
            self.assertIn("attempts must be >= 1", bad.stderr)

    def test_budget_validation_uses_argparse_error(self):
        proc = subprocess.run([sys.executable, str(ROOT / "rate_probe.py"), "--max-requests", "0"], capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("--max-requests must be between 1 and 100", proc.stderr)


if __name__ == "__main__":
    unittest.main()
