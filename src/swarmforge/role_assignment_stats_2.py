from collections import defaultdict
from typing import Dict, List
from swarmforge.role_assignment_parser import RoleAssignmentData

class RoleAssignmentStats:
    """Class to compute and store role assignment statistics."""

    def __init__(self):
        self._role_counts: Dict[str, int] = defaultdict(int)
        self._agent_counts: Dict[str, int] = defaultdict(int)

    def update(self, data: RoleAssignmentData):
        """Update statistics with new role assignment data."""
        for role, agents in data.roles.items():
            self._role_counts[role] += 1
            for agent in agents:
                self._agent_counts[agent] += 1

    @property
    def role_counts(self) -> Dict[str, int]:
        """Get current role counts."""
        return self._role_counts.copy()

    @property
    def agent_counts(self) -> Dict[str, int]:
        """Get current agent counts."""
        return self._agent_counts.copy()
