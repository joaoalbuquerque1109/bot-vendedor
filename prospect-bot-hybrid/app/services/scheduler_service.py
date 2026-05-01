import threading, time

class SchedulerService:
    def __init__(self, callback, logger, delay: float = 5):
        self.callback=callback; self.logger=logger; self.delay=delay
        self.running=False; self.thread=None

    def start(self):
        if self.running: return
        self.running=True
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
        self.logger.info('Rotina iniciada')

    def stop(self):
        self.running=False
        self.logger.info('Rotina parada')

    def _loop(self):
        while self.running:
            self.callback()
            time.sleep(self.delay)
