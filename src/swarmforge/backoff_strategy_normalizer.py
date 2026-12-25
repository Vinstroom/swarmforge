# src/swarmforge/backoff_strategy_normalizer.py

from typing import Any

def normalize_strategy(strategy: str) -> str:
    """
    Normalize a backoff strategy string by lowercasing and stripping whitespace.
    """
    return strategy.lower().strip()

def normalize_parameters(parameters: dict[str, Any]) -> dict[str, Any]:
    """
    Normalize backoff strategy parameters by converting them to lowercase and removing leading/trailing whitespace.
    """
    return {key.lower().strip(): val for key, val in parameters.items()}
