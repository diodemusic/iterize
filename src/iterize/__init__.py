import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def retry_call(func: Callable[[], T], *, attempts: int = 3, delay: float = 1.0) -> T:
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    if delay < 0:
        raise ValueError("delay must be at least 0")

    while True:
        try:
            return func()
        except Exception:
            attempts -= 1
            if attempts == 0:
                raise
            time.sleep(delay)
