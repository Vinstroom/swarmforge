from __future__ import annotations
from datetime import datetime, timedelta
from typing import NamedTuple

class HeartbeatData(NamedTuple):
    """Heartbeat data containing timestamp and status."""
    timestamp: datetime
    status: str

class HeartbeatTracker:
    """A utility for tracking heartbeats in the swarm."""
    def __init__(self) -> None:
        self._heartbeats: list[HeartbeatData] = []

    def add_heartbeat(self, status: str) -> None:
        """Record a new heartbeat with the current timestamp."""
        self._heartbeats.append(HeartbeatData(datetime.now(), status))

    def get_heartbeats(self, since: datetime | None = None) -> list[HeartbeatData]:
        """Retrieve heartbeats since the given timestamp.

        If `since` is None, return all heartbeats.
        """
        if since is None:
            return self._heartbeats

        return [hb for hb in self._heartbeats if hb.timestamp >= since]

    def get_latest_heartbeat(self) -> HeartbeatData | None:
        """Retrieve the most recent heartbeat, if any."""
        return self._heartbeats[-1] if self._heartbeats else None

    def get_time_since_last_heartbeat(self) -> timedelta | None:
        """Calculate the time that has passed since the last heartbeat."""
        last_heartbeat = self.get_latest_heartbeat()
        return timedelta(0) if last_heartbeat is None else datetime.now() - last_heartbeat.timestamp
