# src/swarmforge/swarm_coordinator.py

from typing import Dict, Callable
from .backoff_wrapper import BackoffWrapper
from .heartbeat_state_machine import HeartbeatStateMachine
from .role_assignment_retry import RoleAssignmentRetry

def swarm_coordinator(
    backoff_policy: Callable[[], float],
    heartbeat_state_machine: HeartbeatStateMachine,
    role_assignment_retry: RoleAssignmentRetry,
    metrics: Dict[str, float],
) -> Dict[str, float]:
    """
    Coordinates the swarm by managing backoffs, heartbeats, and role assignments,
    updating the metrics dictionary with swarm-level information.
    """
    # Apply backoff policy
    backoff_time = backoff_policy()
    metrics["total_backoff_time"] = metrics.get("total_backoff_time", 0) + backoff_time

    # Update heartbeat state
    heartbeat_state_machine.tick()
    metrics["heartbeat_state"] = heartbeat_state_machine.state

    # Handle role assignment retries
    role_assignment_retry.try_assignment()
    metrics["role_assignment_retries"] = role_assignment_retry.num_retries

    return metrics
