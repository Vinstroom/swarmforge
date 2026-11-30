import time
import random
from typing import Callable, Any

class RetryBackoff:
    """A self-contained retry and backoff strategy for task queues."""

    def __init__(self, max_retries: int = 5, initial_delay: float = 1.0, backoff_factor: float = 2.0):
        """
        Initialize RetryBackoff with max_retries, initial_delay, and backoff_factor.

        :param max_retries: Maximum number of retries (default: 5)
        :param initial_delay: Initial delay between retries (default: 1.0 second)
        :param backoff_factor: Factor by which the delay increases (default: 2.0)
        """
        self.max_retries = max_retries
        self.initial_delay = initial_delay
        self.backoff_factor = backoff_factor
        self.current_delay = initial_delay

    def __call__(self, fn: Callable[[], Any]) -> Any:
        """Call the given function with retry and backoff strategy."""
        retries = 0
        while retries < self.max_retries:
            try:
                return fn()
            except Exception as e:
                retries += 1
                if retries >= self.max_retries:
                    raise e
                delay = self.current_delay + random.uniform(0, self.current_delay)
                time.sleep(delay)
                self.current_delay *= self.backoff_factor
        raise RuntimeError(f"Function failed after {retries} retries.")

def wrapped_retry_backoff(fn: Callable[[], Any]) -> Callable[[], Any]:
    """
    A decorator that adds retry and backoff strategy to the given function.

    :param fn: The function to wrap
    :return: The wrapped function
    """
    return RetryBackoff()(fn)
