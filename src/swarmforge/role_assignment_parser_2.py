from typing import List, Tuple
from swarmforge.backoff_error import BackoffError
from swarmforge.backoff_strategy_normalizer import BackoffStrategyNormalizer
from swarmforge.string_normalization_2 import normalize_string

class RoleAssignmentParser:
    """Parses and validates role assignment strings."""

    def __init__(self, backoff_normalizer: BackoffStrategyNormalizer):
        self.backoff_normalizer = backoff_normalizer

    def parse(self, role_assignment: str) -> Tuple[str, List[str]]:
        """Parse and validate a role assignment string.

        Args:
            role_assignment: Role assignment string (e.g., "role1,role2 role3")

        Returns:
            A tuple of (role, agent_roles): The main role and a list of agent roles.

        Raises:
            BackoffError: If the string is not valid.
        """
        normalized = normalize_string(role_assignment)
        split = normalized.split(',')

        if len(split) < 2:
            raise BackoffError(f"Invalid role assignment string: {role_assignment}")

        role = split[0].strip()
        agent_roles = [r.strip() for r in split[1].split()]

        if not role or not agent_roles:
            raise BackoffError(f"Invalid role assignment string: {role_assignment}")

        return role, self.backoff_normalizer.normalize(role), agent_roles
