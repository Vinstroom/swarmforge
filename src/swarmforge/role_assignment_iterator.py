from typing import Iterator, Tuple

class RoleAssignmentIterator:
    """An iterator that yields role assignments for each agent in the swarm."""

    def __init__(self, agent_ids: list[str], roles: list[str]):
        """
        Initialize the role assignment iterator.

        :param agent_ids: A list of unique agent IDs.
        :param roles: A list of roles to assign.
        """
        if len(agent_ids) != len(set(agent_ids)):
            raise ValueError("Agent IDs must be unique")

        if len(roles) == 0:
            raise ValueError("At least one role must be provided")

        self.agent_ids = agent_ids
        self.roles = roles
        self.index = 0

    def __iter__(self) -> Iterator[Tuple[str, str]]:
        """Return the iterator object itself, allowing use in a for loop."""
        return self

    def __next__(self) -> Tuple[str, str]:
        """
        Return the next item from the iterator.

        :raises StopIteration: When there are no more items to return.
        """
        if self.index >= len(self.agent_ids):
            raise StopIteration

        role = self.roles[self.index % len(self.roles)]
        agent_id = self.agent_ids[self.index]
        self.index += 1
        return agent_id, role
