import logging
from queue import Queue

log_queue: Queue[str] = Queue()

class UILogHandler(logging.Handler):
    def emit(self, record):
        log_queue.put(self.format(record))

def get_logger(name: str = 'prospect-bot'):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
    stream = logging.StreamHandler()
    stream.setFormatter(fmt)
    ui = UILogHandler()
    ui.setFormatter(fmt)
    logger.addHandler(stream)
    logger.addHandler(ui)
    return logger
