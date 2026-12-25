from time import sleep
from typing import Callable, Optional

import backoff

class RetryBackoff:
    """A helper class for retrying tasks with exponential backoff."""

    def __init__(self, factor: float = 2.0, jitter: float = 0.1):
        """Initialize the RetryBackoff instance.

        Args:
            factor: The backoff factor by which to multiply the previous delay.
            jitter: The fraction of the total delay to introduce random jitter.
        """
        self._factor = factor
        self._jitter = jitter

    def retry(self, func: Callable, *args, **kwargs) -> Optional[Callable]:
        """Retry the given function with exponential backoff on exceptions.

        Args:
            func: The function to retry.
            *args, **kwargs: Positional and keyword arguments to pass to the function.

        Returns:
            The return value of the function, or None if it raised an exception.
        """
        return backoff.on_exception(
            backoff.expo,
            Exception,
            factor=self._factor,
            jitter=self._jitter,
            max_time=60,  # Maximum backoff time in seconds
        )(func)(*args, **kwargs)

def retry_task_with_backoff(func: Callable, *args, **kwargs) -> Optional[Callable]:
    """A simple wrapper for retrying a task with exponential backoff.

    This function is useful when you want to retry a task with a default backoff
    strategy (factor=2.0 and jitter=0.1).

    Args:
        func: The function to retry.
        *args, **kwargs: Positional and keyword arguments to pass to the function.

    Returns:
        The return value of the function, or None if it raised an exception.
    """
    return RetryBackoff().retry(func, *args, **kwargs)
