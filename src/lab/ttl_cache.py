import time


class TTLCache:
    def __init__(self, ttl_seconds: float):
        self.ttl = ttl_seconds
        self._store: dict[str, tuple[float, object]] = {}

    def set(self, key: str, value: object, now: float | None = None) -> None:
        t = time.monotonic() if now is None else now
        self._store[key] = (t + self.ttl, value)

    def get(self, key: str, now: float | None = None):
        t = time.monotonic() if now is None else now
        entry = self._store.get(key)
        if entry is None or entry[0] <= t:
            self._store.pop(key, None)
            return None
        return entry[1]
