import time


class TokenBucket:
    def __init__(self, limit, window_seconds, clock=time.monotonic):
        self.limit = max(1, int(limit))
        self.window = float(window_seconds)
        if self.window <= 0:
            raise ValueError("window_seconds must be positive")
        self.clock = clock
        self.tokens = float(self.limit)
        self.updated = self.clock()

    def _rate(self):
        return self.limit / self.window

    def _refill(self):
        now = self.clock()
        elapsed = max(0.0, now - self.updated)
        self.tokens = min(float(self.limit), self.tokens + elapsed * self._rate())
        self.updated = now

    def allow(self):
        self._refill()
        if self.tokens >= 1.0:
            self.tokens -= 1.0
            return True, 0.0
        wait = (1.0 - self.tokens) / self._rate()
        return False, wait

    def snapshot(self):
        self._refill()
        return self.limit, max(0, int(self.tokens)), self.window
