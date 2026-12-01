import datetime

from typing import Dict, List, Optional, Sequence

from swarmforge.consensus_formatter_base import format_decision, format_consensus_summary, format_full_report, format_backoff_policy

class ConsensusFormatter:
    """Produces human-readable strings from consensus data structures.

    ...

    Expected input formats:
    ...

    """

    @staticmethod
    def _format_timedelta(td: datetime.timedelta) -> str:
        """Format a timedelta object to hours:minutes:seconds for human-readable output."""
        return f"{td.seconds // 3600}:{(td.seconds // 60) % 60}:{(td.seconds % 60)}"

    @staticmethod
    def swarm_heartbeats(agents: Sequence[Dict[str, object]]) -> str:
        """Compute and format heartbeats from a list of agent states.

        Each agent dict must contain at least 'last_heartbeat' key.
        Returns a formatted string with heartbeat summary.
        """
        now = datetime.datetime.now()
        heartbeat = [(a.get("agent_id", "Unknown"), a.get("last_heartbeat", now), now - a.get("last_heartbeat", now)) for a in agents if "last_heartbeat" in a]
        heartbeat_summary = "\n".join(f"{agent_id}: {self._format_timedelta(time_diff)} ago" for agent_id, last_heartbeat, time_diff in heartbeat)
        return f"=== Heartbeats ===\n{heartbeat_summary}"

    @staticmethod
    def swarm_metrics(agents: Sequence[Dict[str, object]]) -> str:
        """Compute and format swarm-level metrics from a list of agent states.

        ...

        Returns a formatted string with ...
        """
        ...
