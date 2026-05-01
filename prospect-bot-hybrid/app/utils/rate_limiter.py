from datetime import datetime

class DailyLimiter:
    def __init__(self, max_daily: int):
        self.max_daily = max_daily
        self._count = 0
        self._day = datetime.utcnow().date()

    def allow(self) -> bool:
        today = datetime.utcnow().date()
        if today != self._day:
            self._day = today
            self._count = 0
        if self._count >= self.max_daily:
            return False
        self._count += 1
        return True
