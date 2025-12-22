# Rate-Limit Policy Prober & Retry Scheduler

> Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing

**Status:** v0.15.0 development checkpoint (2025-12-22)

## Recent checkpoints
- v0.10.0 (2024-04-22): prepare rate-probe: add seeded jittered retry scheduler and print plan as JSON implementation notes in DEVLOG
- v0.11.0 (2024-10-09): rate-probe: add seeded jittered retry scheduler and print plan as JSON
- v0.12.0 (2024-10-14): polish rate-probe: add Markdown and JSON report renderer for policy and retry plan implementation notes in...
- v0.13.0 (2025-05-05): rate-probe: add Markdown and JSON report renderer for policy and retry plan
- v0.14.0 (2025-12-16): rate-probe: integrate reporting, format selection, and output files into CLI
- v0.15.0 (2025-12-22): record rate-probe: add unit tests for token bucket and policy inference implementation notes in DEVLOG

## Next milestone
- v0.17.0: rate-probe: add unit tests for token bucket and policy inference
