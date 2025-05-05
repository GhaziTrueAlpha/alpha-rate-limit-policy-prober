import json


def render_report(policy, schedule, fmt="md"):
    payload = {"policy": policy, "retry_schedule": schedule}
    if fmt == "json":
        return json.dumps(payload, indent=2, sort_keys=True) + "\n"
    lines = [
        "# Rate-Limit Policy Probe Report",
        "",
        "## Inferred policy",
        "",
        f"- Requests sent: {policy['requests_sent']}",
        f"- Allowed observed: {policy['allowed']}",
        f"- Throttled: {policy['throttled']}",
        f"- Observed limit: {policy['observed_limit']} ({policy['limit_source']})",
        f"- Window estimate: {policy['window_seconds']}s ({policy['window_source']})",
        f"- Retry-After hint: {policy['retry_after_seconds']}",
        f"- Other error statuses: {policy['other_errors'] or 'none'}",
        f"- Strategy guess: {policy['strategy']}",
        "",
        "## Jittered retry schedule",
        "",
        "| Attempt | Delay (s) | Earliest retry (s) |",
        "| --- | --- | --- |",
    ]
    for row in schedule["schedule"]:
        lines.append(f"| {row['attempt']} | {row['delay_seconds']} | {row['earliest_at_seconds']} |")
    lines += ["", f"Total planned wait: {schedule['total_seconds']}s", ""]
    return "\n".join(lines)
