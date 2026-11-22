def infer_policy(observations):
    if not observations:
        raise ValueError("no observations to analyze")
    allowed = [item for item in observations if item["status"] < 400]
    rejected = [item for item in observations if item["status"] == 429]
    header_limit = next((item["limit"] for item in observations if item.get("limit") is not None and item["limit"] > 0), None)
    observed_limit = header_limit if header_limit is not None else len(allowed)
    header_window = next((item["window_seconds"] for item in observations if item.get("window_seconds") is not None and item["window_seconds"] > 0), None)
    retry_values = [item["retry_after"] for item in rejected if item.get("retry_after") is not None]
    retry_after = max(retry_values) if retry_values else None
    throttled = bool(rejected)
    if header_window is not None:
        window, window_source = header_window, "header"
    elif retry_after is not None:
        window, window_source = retry_after, "retry-after-upper-bound"
    else:
        window, window_source = None, "unknown"
    other_errors = sorted({int(item["status"]) for item in observations if item["status"] >= 400 and item["status"] != 429})
    return {
        "requests_sent": len(observations),
        "allowed": len(allowed),
        "throttled": throttled,
        "observed_limit": observed_limit,
        "limit_source": "header" if header_limit is not None else "observed-successes",
        "window_seconds": window,
        "window_source": window_source,
        "retry_after_seconds": retry_after,
        "other_errors": other_errors,
        "strategy": "burst-sensitive-limiter" if throttled else "no-limit-observed",
    }
