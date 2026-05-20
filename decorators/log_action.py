import logging
import time
from functools import wraps

logging.basicConfig(
    filename="actions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_action(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        message = f"Метод {func.__name__} выполнен за {elapsed:.6f} сек."
        logging.info(message)
        print(message)
        return result

    return wrapper