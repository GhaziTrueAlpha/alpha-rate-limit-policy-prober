#!/usr/bin/env python3
"""Probe rate-limit behavior against a bundled local lab server or an authorized endpoint."""
import argparse

from probe.client import collect_observations
from probe.lab_server import LabServer


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", help="authorized endpoint to probe instead of the bundled local lab")
    parser.add_argument("--limit", type=int, default=5, help="demo lab burst limit")
    parser.add_argument("--window", type=float, default=2.0, help="demo lab window seconds")
    parser.add_argument("--max-requests", type=int, default=12, help="hard probe budget (1-100)")
    parser.add_argument("--delay", type=float, default=0.0, help="delay between allowed-mode probes")
    parser.add_argument("--attempts", type=int, default=5)
    parser.add_argument("--base-delay", type=float, default=0.5)
    parser.add_argument("--cap", type=float, default=8.0)
    parser.add_argument("--jitter", type=float, default=0.3)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--output")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not 1 <= args.max_requests <= 100:
        parser.error("--max-requests must be between 1 and 100")
    if args.delay < 0:
        parser.error("--delay cannot be negative")
    if not args.url and (args.limit < 1 or args.window <= 0):
        parser.error("--limit must be >= 1 and --window must be positive")
    if args.url:
        observations = collect_observations(args.url, max_requests=args.max_requests, delay=args.delay)
    else:
        with LabServer(limit=args.limit, window_seconds=args.window) as lab:
            observations = collect_observations(lab.url, max_requests=args.max_requests, delay=args.delay)
    print("statuses:", " ".join(str(item["status"]) for item in observations))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
