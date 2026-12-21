import time
import random
import math
from typing import Callable, Any, Sequence

class RetryBackoff:
    """A self-contained retry and backoff strategy for task queues."""

    def __init__(self, max_retries: int = 5, initial_delay: float = 1.0, backoff_factor: float = 2.0):
        """
        Initialize RetryBackoff with max_retries, initial_delay, and backoff_factor.

        :param max_retries: Maximum number of retries (default: 5)
        :param initial_delay: Initial delay between retries (default: 1.0 second)
        :param backoff_factor: Factor by which the delay increases (default: 2.0)
        """
        if max_retries < 1:
            raise ValueError("max_retries must be at least 1")
        if initial_delay <= 0:
            raise ValueError("initial_delay must be positive")
        if backoff_factor <= 0:
            raise ValueError("backoff_factor must be positive")
        self.max_retries = max_retries
        self.initial_delay = initial_delay
        self.backoff_factor = backoff_factor

    def __call__(self, fn: Callable[[], Any]) -> Any:
        """Call the given function with retry and backoff strategy."""
        current_delay = self.initial_delay
        retries = 0
        while retries < self.max_retries:
            try:
                return fn()
            except Exception as e:
                retries += 1
                if retries >= self.max_retries:
                    raise e
                jitter = random.uniform(0, current_delay * 0.5)
                delay = current_delay + jitter
                time.sleep(delay)
                current_delay *= self.backoff_factor
        raise RuntimeError(f"Function failed after {retries} retries.")


def wrapped_retry_backoff(fn: Callable[[], Any]) -> Callable[[], Any]:
    """
    A decorator that adds retry and backoff strategy to the given function.

    :param fn: The function to wrap
    :return: The wrapped function
    """
    return RetryBackoff()(fn)


def heartbeat_health_score(heartbeat_times: Sequence[float], now: float | None = None, max_gap: float = 10.0) -> float:
    """
    Compute a normalized health score (0.0 to 1.0) for an agent based on recent heartbeat times.

    A score of 1.0 indicates perfect health (recent, consistent heartbeats).
    A score of 0.0 indicates the agent is likely dead.

    :param heartbeat_times: Sequence of recent heartbeat timestamps (monotonic or unix time).
    :param now: Current timestamp; defaults to time.monotonic().
    :param max_gap: Maximum allowable gap (seconds) between consecutive heartbeats before health drops.
    :return: Health score between 0.0 and 1.0.
    """
    if now is None:
        now = time.monotonic()
    if not heartbeat_times:
        return 0.0
    # Sort to ensure chronological order
    sorted_times = sorted(heartbeat_times)
    # Remove heartbeats older than 3 * max_gap from consideration
    cutoff = now - (3 * max_gap)
    recent = [t for t in sorted_times if t >= cutoff]
    if len(recent) < 2:
        # With only one or zero recent heartbeats, score based on recency alone
        if len(recent) == 1 and recent[0] >= now - max_gap:
            return 0.5  # recent but insufficient history
        return 0.0
    # Compute average gap between consecutive heartbeats
    gaps = [recent[i + 1] - recent[i] for i in range(len(recent) - 1)]
    avg_gap = sum(gaps) / len(gaps)
    # Time since last heartbeat
    last_age = now - recent[-1]
    # Normalize both metrics: 1.0 when gap/age is small, 0.0 when it exceeds max_gap
    gap_score = math.exp(-avg_gap / max_gap)
    age_score = math.exp(-last_age / max_gap)
    # Combine scores (both equally important)
    return 0.5 * gap_score + 0.5 * age_score
