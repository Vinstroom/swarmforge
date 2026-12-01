# src/swarmforge/throughput_calculator.py

from collections import defaultdict
from datetime import timedelta
from typing import DefaultDict, Dict, List, Tuple

class ThroughputCalculator:
    """Calculates throughput for backoff policies and swarm-level metrics."""

    def __init__(self, update_interval: timedelta):
        self.update_interval = update_interval
        self.reset_statistics()

    def reset_statistics(self):
        """Resets the statistics."""
        self.message_counts: DefaultDict[Tuple[str, str], int] = defaultdict(int)
        self.last_reset_time = None

    def record_message(self, source: str, destination: str):
        """Records a message for throughput calculation."""
        self.message_counts[(source, destination)] += 1
        if self.last_reset_time is None or time.time() - self.last_reset_time >= self.update_interval.seconds:
            self.calculate_and_reset()

    def calculate_and_reset(self):
        """Calculates and resets the throughput statistics."""
        throughput = {key: value / self.update_interval.total_seconds() for key, value in self.message_counts.items()}
        self.message_counts.clear()
        self.last_reset_time = time.time()
        return throughput

    def get_throughput(self) -> Dict[Tuple[str, str], float]:
        """Returns the current throughput statistics."""
        if self.last_reset_time is None or time.time() - self.last_reset_time >= self.update_interval.seconds:
            return self.calculate_and_reset()
        return self.message_counts
