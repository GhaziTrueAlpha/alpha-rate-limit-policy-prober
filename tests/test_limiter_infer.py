import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from probe.client import parse_retry_after
from probe.infer import infer_policy
from probe.limiter import TokenBucket


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


class LimiterInferTests(unittest.TestCase):
    def test_token_bucket_allows_burst_then_returns_wait(self):
        clock = FakeClock()
        bucket = TokenBucket(limit=2, window_seconds=2.0, clock=clock)
        self.assertTrue(bucket.allow()[0])
        self.assertTrue(bucket.allow()[0])
        allowed, wait = bucket.allow()
        self.assertFalse(allowed)
        self.assertAlmostEqual(wait, 1.0)
        clock.advance(1.0)
        self.assertTrue(bucket.allow()[0])

    def test_infer_policy_prefers_headers_and_retry_after(self):
        observations = [
            {"status": 200, "limit": 3, "remaining": 2, "window_seconds": 1.5, "retry_after": None},
            {"status": 200, "limit": 3, "remaining": 1, "window_seconds": 1.5, "retry_after": None},
            {"status": 429, "limit": 3, "remaining": 0, "window_seconds": 1.5, "retry_after": 1.2},
        ]
        policy = infer_policy(observations)
        self.assertTrue(policy["throttled"])
        self.assertEqual(policy["allowed"], 2)
        self.assertEqual(policy["observed_limit"], 3)
        self.assertEqual(policy["limit_source"], "header")
        self.assertEqual(policy["window_seconds"], 1.5)
        self.assertEqual(policy["window_source"], "header")
        self.assertEqual(policy["retry_after_seconds"], 1.2)
        self.assertEqual(policy["strategy"], "burst-sensitive-limiter")

    def test_infer_policy_without_throttle_or_headers(self):
        observations = [
            {"status": 200, "limit": None, "remaining": None, "window_seconds": None, "retry_after": None},
            {"status": 200, "limit": None, "remaining": None, "window_seconds": None, "retry_after": None},
        ]
        policy = infer_policy(observations)
        self.assertFalse(policy["throttled"])
        self.assertEqual(policy["observed_limit"], 2)
        self.assertEqual(policy["limit_source"], "observed-successes")
        self.assertIsNone(policy["window_seconds"])
        self.assertEqual(policy["window_source"], "unknown")
        self.assertEqual(policy["strategy"], "no-limit-observed")

    def test_parse_retry_after_numeric_and_invalid(self):
        self.assertEqual(parse_retry_after("2.5"), 2.5)
        self.assertEqual(parse_retry_after("0"), 0.0)
        self.assertIsNone(parse_retry_after("-3"))
        self.assertIsNone(parse_retry_after("not-a-delay"))


if __name__ == "__main__":
    unittest.main()
