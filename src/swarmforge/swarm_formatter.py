import time
from typing import Dict, List

from . import (
    consensus_metrics,
    consensus_stats,
    consensus_throughput,
    heartbeats,
    heartbeats_throughput,
    role_scheduler,
    scoreboard,
    swarm_state_machine,
    backoff_policy,  # Add backoff_policy import
)

class SwarmFormatter:
    """Formatter to generate human-readable output for swarm metrics."""

    def __init__(self, swarm_state_machine: swarm_state_machine.SwarmStateMachine):
        self._swarm_state_machine = swarm_state_machine

    def format(self) -> str:
        """Generate a human-readable string representing the current swarm state."""
        ...

        # Backoff Policy Metrics (New)
        backoff_policy_state = self._swarm_state_machine.backoff_policy
        output += self._format_backoff_policy_metrics(backoff_policy_state.metrics, now)

        return output

    # ... (other formatting methods)

    def _format_backoff_policy_metrics(
        self, metrics: backoff_policy.BackoffPolicyMetrics, now: float
    ) -> str:
        """Format backoff policy metrics into a human-readable string."""
        output = "### Backoff Policy Metrics\n"

        for metric, value in metrics.items():
            output += f"{metric}: {self._normalize_value(value)}\n"

        return output

    @staticmethod
    def _normalize_value(value: float) -> str:
        """Normalize a value between 0 and 1 for better readability."""
        if 0 <= value <= 1:
            return f"{value * 100:.2f}%"
        return f"{value:.2f}"
