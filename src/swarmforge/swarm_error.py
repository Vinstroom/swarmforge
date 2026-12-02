# src/swarmforge/swarm_error.py

from typing import Optional

class SwarmError(Exception):
    """Base class for all swarmforge exceptions."""

    def __init__(self, msg: str, extra: Optional[dict] = None):
        super().__init__(msg)
        self.extra = extra or {}

    def __repr__(self):
        return f"{self.__class__.__name__}({self.args[0]})"

class BackoffError(SwarmError):
    """Raised when there is an issue with the backoff policies."""

class SwarmMetricsError(SwarmError):
    """Raised when there is an issue with swarm-level metrics."""
