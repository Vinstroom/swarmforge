from typing import Iterator, Optional, Dict

Role = Dict[str, int]

class RoleIterator:
    """Iterator for assigning roles to agents."""

    def __init__(self, roles: Optional[Dict[str, int]] = None):
        if roles is None:
            roles = {}
        self.roles = roles
        self.index = 0

    def __iter__(self) -> Iterator[Role]:
        return self

    def __next__(self) -> Role:
        if self.index == len(self.roles):
            raise StopIteration

        role = self.roles[self.index]
        self.index += 1
        return role

    def reset(self) -> None:
        """Reset the iterator to the beginning."""
        self.index = 0

    def add_role(self, role: Role) -> None:
        """Add a new role to the iterator."""
        self.roles.append(role)
        self.index = len(self.roles)
