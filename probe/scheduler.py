import random


def build_retry_schedule(attempts=5, base_delay=0.5, cap=8.0, retry_after=None, jitter=0.3, seed=7):
    if attempts < 1:
        raise ValueError("attempts must be >= 1")
    if base_delay <= 0 or cap <= 0:
        raise ValueError("base_delay and cap must be positive")
    if not 0.0 <= jitter <= 1.0:
        raise ValueError("jitter must be between 0 and 1")
    rng = random.Random(seed)
    schedule = []
    elapsed = 0.0
    for attempt in range(1, attempts + 1):
        base = min(cap, base_delay * (2 ** (attempt - 1)))
        spread = base * jitter
        delay = min(cap, max(0.0, base + rng.uniform(-spread, spread)))
        if attempt == 1 and retry_after is not None:
            delay = max(delay, float(retry_after))
        delay = round(delay, 3)
        elapsed += delay
        schedule.append({"attempt": attempt, "delay_seconds": delay, "earliest_at_seconds": round(elapsed, 3)})
    return {"attempts": attempts, "cap_seconds": cap, "retry_after_floor": retry_after, "schedule": schedule, "total_seconds": round(elapsed, 3)}
