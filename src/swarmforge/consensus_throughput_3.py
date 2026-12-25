from collections import deque
from time import time
from typing import Deque

class ConsensusThroughputCalculator:
    """Calculates consensus throughput as proposals per second"""

    def __init__(self, window_size: int = 60):
        """Initialize with a time window size in seconds"""
        self.window_size = window_size
        self.window_start_time = time()
        self.proposals_in_window: Deque[int] = deque()

    def record_proposal(self):
        """Record a consensus proposal and update throughput"""
        current_time = time()
        if current_time - self.window_start_time > self.window_size:
            self.window_start_time = current_time
            self.proposals_in_window.clear()
        self.proposals_in_window.append(1)

    @property
    def throughput(self) -> float:
        """Get the current consensus throughput in proposals per second"""
        return len(self.proposals_in_window) / (time() - self.window_start_time)
