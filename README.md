# Rate-Limit Policy Prober & Retry Scheduler

> Authorized API testers need to understand throttling behavior without hammering a target or guessing backoff values. This toolkit runs a strictly budgeted probe sequence against a bundled local token-bucket lab server (or an explicitly supplied authorized URL), infers limit and Retry-After semantics, and outputs a jittered retry schedule. It stops on the first throttled response.

**Stack:** Cyber Security - Bypassing

**Status:** v0.21.0 development checkpoint (2026-12-01)

## Recent checkpoints
- v0.16.0 (2025-12-30): review rate-probe: add unit tests for token bucket and policy inference implementation notes in DEVLOG
- v0.17.0 (2026-09-04): rate-probe: add unit tests for token bucket and policy inference
- v0.18.0 (2026-10-24): rate-probe: add scheduler invariants and local lab integration tests
- v0.19.0 (2026-10-27): outline rate-probe: harden Retry-After date parsing and positive-header inference implementation notes in...
- v0.20.0 (2026-11-22): rate-probe: harden Retry-After date parsing and positive-header inference
- v0.21.0 (2026-12-01): outline rate-probe: finalize CLI error handling and add end-to-end local-lab tests implementation notes in...

## Next milestone
- v1.0.0: rate-probe: finalize CLI error handling and add end-to-end local-lab tests
