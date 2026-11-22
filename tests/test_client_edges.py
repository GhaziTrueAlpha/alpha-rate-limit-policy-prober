import sys
import unittest
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from probe.client import parse_retry_after
from probe.infer import infer_policy


class ClientEdgeTests(unittest.TestCase):
    def test_http_date_retry_after_is_converted_to_seconds(self):
        future = datetime.now(timezone.utc) + timedelta(seconds=30)
        parsed = parse_retry_after(format_datetime(future, usegmt=True))
        self.assertIsNotNone(parsed)
        self.assertTrue(20 <= parsed <= 35)

    def test_retry_after_empty_and_past_date_are_safe(self):
        self.assertIsNone(parse_retry_after("   "))
        past = format_datetime(datetime.now(timezone.utc) - timedelta(seconds=60), usegmt=True)
        self.assertEqual(parse_retry_after(past), 0.0)

    def test_non_positive_headers_are_ignored_and_other_errors_reported(self):
        observations = [
            {"status": 200, "limit": 0, "remaining": None, "window_seconds": -1, "retry_after": None},
            {"status": 200, "limit": 0, "remaining": None, "window_seconds": -1, "retry_after": None},
            {"status": 503, "limit": 0, "remaining": None, "window_seconds": -1, "retry_after": None},
        ]
        policy = infer_policy(observations)
        self.assertEqual(policy["observed_limit"], 2)
        self.assertEqual(policy["limit_source"], "observed-successes")
        self.assertEqual(policy["window_source"], "unknown")
        self.assertEqual(policy["other_errors"], [503])
        self.assertFalse(policy["throttled"])

    def test_empty_observations_raise_value_error(self):
        with self.assertRaises(ValueError):
            infer_policy([])


if __name__ == "__main__":
    unittest.main()
