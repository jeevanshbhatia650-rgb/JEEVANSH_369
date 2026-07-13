def summarize_status(checks: dict[str, bool]) -> dict:
    ok = all(checks.values())
    return {'status': 'ok' if ok else 'degraded', 'checks': checks}
