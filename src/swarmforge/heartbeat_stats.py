import time

class HeartbeatStats:
    """Class to handle and calculate stats related to heartbeats."""

    def __init__(self):
        self._last_heartbeat_time: float = 0.0
        self._heartbeat_interval: float = 0.0  # in seconds
        self._heartbeats_received: int = 0
        self._heartbeats_expected: int = 0

    @property
    def heartbeat_interval(self) -> float:
        """The expected interval between heartbeats in seconds."""
        return self._heartbeat_interval

    @heartbeat_interval.setter
    def heartbeat_interval(self, interval: float):
        self._heartbeat_interval = max(interval, 0)

    def receive_heartbeat(self) -> None:
        """Record the receipt of a heartbeat and update stats."""
        current_time = time.monotonic()
        self._last_heartbeat_time = current_time
        self._heartbeats_received += 1
        self._heartbeats_expected += 1

    def acknowledge_heartbeat(self) -> None:
        """Acknowledge an expected heartbeat was not received."""
        current_time = time.monotonic()
        if self._heartbeats_expected > 0 and current_time - self._last_heartbeat_time >= self._heartbeat_interval:
            self._heartbeats_expected -= 1

    def reset_heartbeats_expected(self) -> None:
        """Reset the expected heartbeats to the actual number received."""
        self._heartbeats_expected = self._heartbeats_received

    def expected_heartbeats_missed(self) -> int:
        """Calculate and return the number of expected heartbeats that were not received."""
        return self._heartbeats_expected - self._heartbeats_received
