# Rate-Limit Policy Prober & Retry Scheduler

> Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing

**Status:** v0.12.0 development checkpoint (2024-10-14)

## Recent checkpoints
- v0.7.0 (2024-02-28): rate-probe: add request collector and print local lab status sequence
- v0.8.0 (2024-03-09): outline rate-probe: add rate-limit policy inference from collected observations implementation notes in DEVLOG
- v0.9.0 (2024-04-15): rate-probe: add rate-limit policy inference from collected observations
- v0.10.0 (2024-04-22): prepare rate-probe: add seeded jittered retry scheduler and print plan as JSON implementation notes in DEVLOG
- v0.11.0 (2024-10-09): rate-probe: add seeded jittered retry scheduler and print plan as JSON
- v0.12.0 (2024-10-14): polish rate-probe: add Markdown and JSON report renderer for policy and retry plan implementation notes in...

## Next milestone
- v0.13.0: rate-probe: add Markdown and JSON report renderer for policy and retry plan
