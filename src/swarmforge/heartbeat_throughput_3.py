# src/swarmforge/heartbeat_throughput_3.py

import time
from typing import Iterator

from swarmforge.timestamp import get_current_millis, Delta

class HeartbeatThroughputError(Exception):
    """Custom error type for heartbeat throughput operations."""
    def __init__(self, message: str, rate: float | None = None):
        self.rate = rate
        super().__init__(f"Heartbeat throughput error: {message} (rate={rate})" if rate is not None else f"Heartbeat throughput error: {message}")

def validate_heartbeat_timestamp(timestamp: int) -> None:
    """Validate heartbeat timestamp is positive and not in the future."""
    if timestamp <= 0:
        raise HeartbeatThroughputError("timestamp must be positive", rate=0.0)
    if timestamp > get_current_millis():
        raise HeartbeatThroughputError("timestamp cannot be in the future", rate=0.0)

class HeartbeatThroughputCalculator:
    """
    A self-contained rate calculator for heartbeats.
    Keeps track of the last heartbeat timestamps and calculates the throughput.
    """
    def __init__(self):
        self._last_heartbeat_timestamp: int = 0
        self._heartbeats_count = 0
        self._last_rate_calculation_timestamp: int = 0

    def on_heartbeat(self, timestamp: int) -> None:
        validate_heartbeat_timestamp(timestamp)
        self._heartbeats_count += 1
        if self._last_heartbeat_timestamp == 0:
            self._last_heartbeat_timestamp = timestamp
        else:
            self._last_rate_calculation_timestamp = get_current_millis()

    def rate(self) -> float:
        if self._last_rate_calculation_timestamp == 0:
            return 0

        current_timestamp = get_current_millis()
        elapsed_time_ms = current_timestamp - self._last_rate_calculation_timestamp
        if elapsed_time_ms <= 0:
            raise HeartbeatThroughputError("elapsed time must be positive for rate calculation", rate=0.0)

        rate = (self._heartbeats_count - 1) / (elapsed_time_ms / 1000.0)
        self._last_rate_calculation_timestamp = current_timestamp

        # Reset the count and timestamp for the next rate calculation
        self._heartbeats_count = 1
        self._last_heartbeat_timestamp = self._last_rate_calculation_timestamp

        return rate

    def as_delta(self) -> Delta:
        return Delta(self.rate())
