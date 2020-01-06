# Rate-Limit Policy Prober & Retry Scheduler

> Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing

**Status:** v0.2.0 development checkpoint (2020-01-06)

## Recent checkpoints
- v0.1.0 (2020-01-01): rate-probe: scaffold budget-aware CLI options and parameter validation
- v0.2.0 (2020-01-06): capture rate-probe: add injectable-clock token bucket limiter primitives implementation notes in DEVLOG

## Next milestone
- v0.3.0: rate-probe: add injectable-clock token bucket limiter primitives
