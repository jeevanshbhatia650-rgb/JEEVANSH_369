def expo_backoff_ms(attempt: int, base_ms: int = 100, cap_ms: int = 5000) -> int:
    return min(cap_ms, base_ms * (2 ** max(0, attempt)))
