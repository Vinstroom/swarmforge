"""Heartbeat ranking based on reliability and recent activity."""

from typing import Dict, List
from datetime import datetime, timedelta
from src.swarmforge.heartbeat import Heartbeat

def rank_heartbeats(
    heartbeats: List[Heartbeat],
    reliability_threshold: float = 0.8,
    activity_threshold: datetime = datetime.now() - timedelta(minutes=5),
) -> Dict[str, float]:
    """Rank heartbeats based on reliability and recent activity.

    Heartbeats with reliability below `reliability_threshold` or last activity
    below `activity_threshold` are penalized.

    Returns:
        A dictionary mapping bot IDs to their ranked scores.
    """
    ranked_heartbeats = {}
    for heartbeat in heartbeats:
        score = heartbeat.reliability
        if datetime.now() - heartbeat.last_activity > activity_threshold:
            score *= 0.5  # Penalize for inactivity
        if heartbeat.reliability < reliability_threshold:
            score *= 0.5  # Penalize for low reliability
        ranked_heartbeats[heartbeat.bot_id] = score
    return ranked_heartbeats
