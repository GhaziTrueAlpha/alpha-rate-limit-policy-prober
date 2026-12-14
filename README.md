# Rate-Limit Policy Prober & Retry Scheduler

Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing  
**Edition:** Public  
**Maintainer:** Alpha Insiders

## Features
- Bundled threaded local HTTP lab with configurable token-bucket limit and window plus standard rate-limit headers
- Budgeted probe collector that stops on the first 429 and parses numeric or HTTP-date Retry-After hints
- Policy inference for observed limit, window source, throttling state, other error statuses, and strategy guess
- Seeded jittered exponential backoff scheduler with first-retry floor, Markdown/JSON reports, and unittest coverage

## Quick start
```bash
Run python rate_probe.py --format md for a self-contained local lab probe and retry plan. Use --limit 3 --window 1.5 to change the lab policy, or pass --url only for an endpoint you are authorized to test. Run python -m unittest discover -s tests to verify limiter, inference, scheduler, and CLI behavior.
```

## Project layout
- `CHANGELOG.md`
- `LICENSE`
- `README.md`
- `VERSION`
- `docs/DEVLOG.md`
- `probe/__init__.py`
- `probe/client.py`
- `probe/infer.py`
- `probe/lab_server.py`
- `probe/limiter.py`
- `probe/report.py`
- `probe/scheduler.py`
- `rate_probe.py`
- `tests/test_cli.py`
- `tests/test_client_edges.py`
- `tests/test_limiter_infer.py`
- `tests/test_scheduler_lab.py`

## Versioning
This repository follows a versioned commit timeline: each commit in the history records a concrete milestone, starting from 0.1.0 up to v1.0.0. See `CHANGELOG.md` for the full release timeline.

## License
MIT © 2026 Alpha Insiders
