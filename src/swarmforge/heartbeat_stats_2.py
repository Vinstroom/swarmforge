from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, DefaultDict

@dataclass
class HeartbeatStats:
    """Heartbeat statistics for a swarm of agents."""

    num_heartbeats: int = 0
    num_lost_heartbeats: int = 0
    last_heartbeat: float = 0.0
    avg_heartbeat_interval: float = 0.0

    def update(self, timestamp: float) -> None:
        """Update statistics with the latest heartbeat."""
        self.num_heartbeats += 1
        interval = timestamp - self.last_heartbeat if self.last_heartbeat else timestamp
        self.last_heartbeat = timestamp
        self.num_lost_heartbeats = self.num_heartbeats - 1 - self.last_heartbeat
        self.avg_heartbeat_interval = sum(interval for _ in range(self.num_heartbeats)) / self.num_heartbeats

    def reset(self) -> None:
        """Reset statistics to initial state."""
        self.num_heartbeats = 0
        self.num_lost_heartbeats = 0
        self.last_heartbeat = 0.0
        self.avg_heartbeat_interval = 0.0

class HeartbeatStatsCollection:
    """A collection of heartbeat stats objects, keyed by agent ID."""

    def __init__(self) -> None:
        self.stats: Dict[str, HeartbeatStats] = defaultdict(HeartbeatStats)

    def update(self, agent_id: str, timestamp: float) -> None:
        """Update the given agent's heartbeat statistics."""
        self.stats[agent_id].update(timestamp)

    def reset(self, agent_id: str) -> None:
        """Reset the given agent's heartbeat statistics."""
        self.stats[agent_id].reset()

    def get_all_stats(self) -> DefaultDict[str, HeartbeatStats]:
        """Get all heartbeat stats objects."""
        return self.stats
