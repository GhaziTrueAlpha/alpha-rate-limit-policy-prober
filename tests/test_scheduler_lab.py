import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from probe.client import collect_observations
from probe.infer import infer_policy
from probe.lab_server import LabServer
from probe.scheduler import build_retry_schedule


class SchedulerLabTests(unittest.TestCase):
    def test_schedule_is_seeded_and_respects_retry_after_floor(self):
        first = build_retry_schedule(attempts=4, base_delay=0.5, cap=2.0, retry_after=1.75, jitter=0.2, seed=11)
        second = build_retry_schedule(attempts=4, base_delay=0.5, cap=2.0, retry_after=1.75, jitter=0.2, seed=11)
        self.assertEqual(first, second)
        self.assertGreaterEqual(first["schedule"][0]["delay_seconds"], 1.75)
        self.assertTrue(all(0 <= row["delay_seconds"] <= 2.0 for row in first["schedule"][1:]))
        self.assertEqual(first["schedule"][-1]["attempt"], 4)
        self.assertAlmostEqual(first["total_seconds"], sum(row["delay_seconds"] for row in first["schedule"]), places=2)

    def test_schedule_validation_errors(self):
        with self.assertRaises(ValueError):
            build_retry_schedule(attempts=0)
        with self.assertRaises(ValueError):
            build_retry_schedule(base_delay=0)
        with self.assertRaises(ValueError):
            build_retry_schedule(jitter=1.5)

    def test_local_lab_throttles_and_infers_limit(self):
        with LabServer(limit=2, window_seconds=5.0) as lab:
            observations = collect_observations(lab.url, max_requests=5)
        self.assertEqual([item["status"] for item in observations], [200, 200, 429])
        policy = infer_policy(observations)
        self.assertTrue(policy["throttled"])
        self.assertEqual(policy["allowed"], 2)
        self.assertEqual(policy["observed_limit"], 2)
        self.assertEqual(policy["window_seconds"], 5.0)
        self.assertGreaterEqual(policy["retry_after_seconds"], 1.0)

    def test_local_lab_within_budget_does_not_throttle(self):
        with LabServer(limit=5, window_seconds=5.0) as lab:
            observations = collect_observations(lab.url, max_requests=3)
        self.assertEqual([item["status"] for item in observations], [200, 200, 200])
        policy = infer_policy(observations)
        self.assertFalse(policy["throttled"])
        self.assertEqual(policy["observed_limit"], 5)
        self.assertEqual(policy["strategy"], "no-limit-observed")


if __name__ == "__main__":
    unittest.main()
