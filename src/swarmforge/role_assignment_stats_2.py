import collections
from typing import Dict, List

class RoleAssignmentStats:
    def __init__(self):
        self.role_counts: Dict[str, int] = collections.defaultdict(int)
        self.total_assignments = 0

    def update(self, roles: List[str]):
        self.total_assignments += 1
        for role in roles:
            self.role_counts[role] += 1

    def get_stats(self) -> Dict[str, float]:
        total_roles = sum(self.role_counts.values())
        return {role: count / total_roles for role, count in self.role_counts.items()}
