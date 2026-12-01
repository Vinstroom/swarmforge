from dataclasses import dataclass
from typing import List

@dataclass
class SpawnConfig:
    num_bots: int
    bot_kwargs: List[str]

class SpawnParser:
    @classmethod
    def from_config(cls, config: dict) -> SpawnConfig:
        num_bots = config.get('num_bots', 0)
        bot_kwargs = config.get('bot_kwargs', [])
        return SpawnConfig(num_bots, bot_kwargs)

    @classmethod
    def from_string(cls, string: str) -> SpawnConfig:
        # Parse spawn config from a string
        # Implementation depends on the format of the string
        pass
