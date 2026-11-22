import urllib.error
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime


def parse_retry_after(value):
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        seconds = float(text)
        return seconds if seconds >= 0 else None
    except ValueError:
        pass
    try:
        when = parsedate_to_datetime(text)
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        return max(0.0, (when - datetime.now(timezone.utc)).total_seconds())
    except (TypeError, ValueError, OverflowError):
        return None


def _to_int(value):
    try:
        return int(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def _to_float(value):
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None


def probe_once(url, timeout=3.0):
    request = urllib.request.Request(url, headers={"User-Agent": "RateLimitProbe/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
            headers = {key.lower(): value for key, value in response.headers.items()}
    except urllib.error.HTTPError as exc:
        status = exc.code
        headers = {key.lower(): value for key, value in exc.headers.items()}
        exc.read()
    except urllib.error.URLError as exc:
        raise RuntimeError(f"probe request failed: {exc.reason}") from exc
    raw_retry = headers.get("retry-after")
    return {
        "status": status,
        "limit": _to_int(headers.get("x-ratelimit-limit")),
        "remaining": _to_int(headers.get("x-ratelimit-remaining")),
        "window_seconds": _to_float(headers.get("x-ratelimit-window")),
        "retry_after": parse_retry_after(raw_retry),
        "raw_retry_after": raw_retry,
    }


def collect_observations(url, max_requests=12, delay=0.0, sleeper=None):
    observations = []
    for _ in range(max(1, int(max_requests))):
        observation = probe_once(url)
        observation["n"] = len(observations) + 1
        observations.append(observation)
        if observation["status"] == 429:
            break
        if delay > 0:
            if sleeper is None:
                import time
                sleeper = time.sleep
            sleeper(delay)
    return observations
