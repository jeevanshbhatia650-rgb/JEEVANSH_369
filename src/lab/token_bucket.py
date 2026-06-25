import time


class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float):
        self.capacity = capacity
        self.refill = refill_per_sec
        self.tokens = capacity
        self.last = time.monotonic()

    def allow(self, cost: float = 1.0, now: float | None = None) -> bool:
        t = time.monotonic() if now is None else now
        elapsed = max(0.0, t - self.last)
        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill)
        self.last = t
        if self.tokens >= cost:
            self.tokens -= cost
            return True
        return False
