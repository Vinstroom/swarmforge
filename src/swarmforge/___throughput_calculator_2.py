"""
src/swarmforge/throughput_calculator.py
"""

from dataclasses import dataclass
from typing import List
from datetime import datetime, timedelta
import statistics
import time

@dataclass
class Heartbeat:
    timestamp: datetime
    message: str

class HeartbeatThroughputCalculator:
    """Calculates throughput related to heartbeats."""

    def __init__(self, window_size: timedelta = timedelta(minutes=5)):
        self.window_size = window_size
        self.heartbeats: List[Heartbeat] = []

    def add_heartbeat(self, heartbeat: Heartbeat):
        """Adds a heartbeat into the calculator."""
        self.heartbeats.append(heartbeat)

    def calculate_mean_interval(self) -> timedelta:
        """Calculates the average interval between heartbeats."""
        timestamps = [hb.timestamp for hb in self.heartbeats]
        intervals = [timestamps[i+1] - timestamps[i] for i in range(len(timestamps)-1)]
        mean_interval = statistics.mean(intervals)
        return mean_interval

    def calculate_mean_throughput(self) -> float:
        """Calculates the mean throughput based on the mean interval."""
        mean_interval = self.calculate_mean_interval()
        mean_throughput = 1 / mean_interval.total_seconds()
        return mean_throughput

    def calculate_window_throughput(self) -> float:
        """Calculates the throughput over the last window_size."""
        current_time = datetime.now()
        window_start = current_time - self.window_size
        relevant_heartbeats = [hb for hb in self.heartbeats if window_start <= hb.timestamp <= current_time]
        return len(relevant_heartbeats) / self.window_size.total_seconds()
