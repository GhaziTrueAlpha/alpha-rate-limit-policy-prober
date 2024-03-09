# Rate-Limit Policy Prober & Retry Scheduler

> Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing

**Status:** v0.8.0 development checkpoint (2024-03-09)

## Recent checkpoints
- v0.3.0 (2020-08-22): rate-probe: add injectable-clock token bucket limiter primitives
- v0.4.0 (2020-09-01): tighten rate-probe: add local threaded lab server with rate-limit response headers implementation notes in...
- v0.5.0 (2021-05-07): rate-probe: add local threaded lab server with rate-limit response headers
- v0.6.0 (2021-05-10): summarize rate-probe: add request collector and print local lab status sequence implementation notes in DEVLOG
- v0.7.0 (2024-02-28): rate-probe: add request collector and print local lab status sequence
- v0.8.0 (2024-03-09): outline rate-probe: add rate-limit policy inference from collected observations implementation notes in DEVLOG

## Next milestone
- v0.9.0: rate-probe: add rate-limit policy inference from collected observations
