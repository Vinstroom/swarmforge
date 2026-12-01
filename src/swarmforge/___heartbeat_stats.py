"""
This module provides the functionality to generate statistics based on heartbeat data.
"""

from collections import defaultdict
from typing import Dict, List, Tuple
from datetime import datetime, timedelta

from swarmforge.heartbeat_cache import HeartbeatCache
from swarmforge.timestamp import TimeStamp

class HeartbeatStats:
    """
    Heartbeat statistics manager.
    This class processes heartbeat data and provides methods to calculate various statistics.
    """

    def __init__(self, heartbeats: List[Tuple[str, int, datetime]]):
        """
        Initialize HeartbeatStats with a list of tuple containing agent id, heartbeat interval and
        last heartbeat timestamp.
        """
        self.heartbeats: Dict[str, Tuple[int, datetime]] = {
            id_: (interval, last_heartbeat) for id_, interval, last_heartbeat in heartbeats
        }

    def calculate_statistics(self, current_time: datetime) -> Dict[str, Dict[str, int]]:
        """
        Calculate statistics based on current time.
        This method returns a dictionary containing statistics for each agent.
        """
        stats: Dict[str, Dict[str, int]] = defaultdict(lambda: {"online": 0, "offline": 0})

        for agent_id, (interval, last_heartbeat) in self.heartbeats.items():
            time_since_last_heartbeat = current_time - last_heartbeat
            if time_since_last_heartbeat < timedelta(seconds=interval):
                stats[agent_id]["online"] += 1
            else:
                stats[agent_id]["offline"] += 1

        return stats
