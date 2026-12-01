import json
import os
from datetime import datetime, timedelta, timezone
from typing import Optional

CONFIG_FILE = 'swarmforge_config.json'

def load_config(file_path: Optional[str] = None) -> dict:
    """
    Loads a configuration file for swarmforge.

    Returns:
        A dictionary representing the configuration.
    """
    if file_path is None:
        file_path = os.path.join(os.getcwd(), CONFIG_FILE)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Could not find config file: {file_path}")

    with open(file_path) as f:
        return json.load(f)


def parse_delay_seconds(delay_spec: str) -> float:
    """
    Parses a human-readable delay string into seconds.

    Supported suffixes: s (seconds), m (minutes), h (hours), d (days).
    Returns 0.0 for empty or invalid input.
    """
    if not delay_spec or not isinstance(delay_spec, str):
        return 0.0

    delay_spec = delay_spec.strip().lower()
    if not delay_spec:
        return 0.0

    if delay_spec.endswith('s') and not delay_spec.endswith('ms'):
        try:
            return float(delay_spec[:-1])
        except ValueError:
            return 0.0
    elif delay_spec.endswith('m'):
        try:
            return float(delay_spec[:-1]) * 60
        except ValueError:
            return 0.0
    elif delay_spec.endswith('h'):
        try:
            return float(delay_spec[:-1]) * 3600
        except ValueError:
            return 0.0
    elif delay_spec.endswith('d'):
        try:
            return float(delay_spec[:-1]) * 86400
        except ValueError:
            return 0.0
    else:
        try:
            return float(delay_spec)
        except ValueError:
            return 0.0


def compute_next_run_time(delay_seconds: float, *, from_time: Optional[datetime] = None) -> datetime:
    """
    Computes the next run timestamp given a delay in seconds.

    Args:
        delay_seconds: Delay until next run.
        from_time: Reference time (defaults to current UTC time).

    Returns:
        A timezone-aware datetime in UTC.
    """
    if delay_seconds < 0:
        raise ValueError(f"delay_seconds cannot be negative: {delay_seconds}")

    base = from_time if from_time is not None else datetime.now(timezone.utc)

    if base.tzinfo is None:
        base = base.replace(tzinfo=timezone.utc)

    return base + timedelta(seconds=delay_seconds)
