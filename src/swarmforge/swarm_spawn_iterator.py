from typing import Iterator, Optional, Tuple

class SwarmSpawnIterator:
    """
    An iterator for spawning autonomous bots/agents in a swarm.
    Yields the next agent to be spawned.
    """

    def __init__(
        self,
        total_agents: int,
        agent_template: dict,
        agent_counter: Optional[int] = 0,
    ):
        """
        Initialize the iterator with total number of agents, an agent template,
        and an optional agent counter.
        """
        self.total_agents = total_agents
        self.agent_template = agent_template
        self.agent_counter = agent_counter

    def __iter__(self) -> Iterator[Tuple[int, dict]]:
        """
        Return an iterator object.
        """
        return self

    def __next__(self) -> Tuple[int, dict]:
        """
        Get the next agent to be spawned.
        """
        if self.agent_counter >= self.total_agents:
            raise StopIteration

        agent_id = self.agent_counter
        agent_data = self.agent_template.copy()
        agent_data['id'] = agent_id

        self.agent_counter += 1
        return agent_id, agent_data
