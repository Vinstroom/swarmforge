from time import sleep
from typing import Callable, Optional

class RetryBackoff:
    """A helper class to implement retry/backoff logic."""

    def __init__(self, max_retries: int = 5, backoff_factor: float = 2.0, base_delay: float = 1.0):
        """Initialize the RetryBackoff object.

        :param max_retries: Maximum number of retries.
        :param backoff_factor: Exponential backoff factor.
        :param base_delay: Base delay for exponential backoff.
        """
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.base_delay = base_delay
        self.retries = 0

    def __call__(self, func: Callable, *args, **kwargs) -> Optional[object]:
        """Call the decorated function with retry/backoff logic.

        :param func: The function to be called.
        :return: The result of the function, or None if max retries is reached.
        """
        while self.retries < self.max_retries:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                self.retries += 1
                backoff_delay = (self.backoff_factor ** self.retries) * self.base_delay
                sleep(backoff_delay)
                print(f"Retry {self.retries} after {backoff_delay:.2f} seconds.")

        print(f"Max retries reached. No more attempts.")
        return None

    def reset(self) -> None:
        """Reset the retry counter."""
        self.retries = 0
