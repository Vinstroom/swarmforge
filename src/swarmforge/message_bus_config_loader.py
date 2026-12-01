"""Configuration loader for message bus settings.

Loads YAML/JSON/TOML configurations for message bus channels, topics,
and routing rules with schema validation and default values.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

try:
    import tomllib
except ImportError:
    tomllib = None  # type: ignore[assignment]


@dataclass(frozen=True)
class ChannelConfig:
    """Configuration for a single message bus channel."""

    name: str
    max_size: int = 1000
    ttl_seconds: float = 300.0
    ack_timeout: float = 30.0
    retry_policy: str = "exponential"
    max_retries: int = 3
    priority: int = 0
    encryption: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ChannelConfig":
        """Create from dictionary with validation."""
        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Channel name must be a non-empty string")
        return cls(
            name=name.strip(),
            max_size=data.get("max_size", 1000),
            ttl_seconds=data.get("ttl_seconds", 300.0),
            ack_timeout=data.get("ack_timeout", 30.0),
            retry_policy=data.get("retry_policy", "exponential"),
            max_retries=data.get("max_retries", 3),
            priority=data.get("priority", 0),
            encryption=bool(data.get("encryption", False)),
        )


@dataclass(frozen=True)
class TopicConfig:
    """Configuration for a message topic/binding."""

    name: str
    channel: str
    routing_key: str = "#"
    schema_file: Optional[str] = None
    durable: bool = True
    auto_delete: bool = False

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TopicConfig":
        """Create from dictionary with validation."""
        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Topic name must be a non-empty string")
        channel = data.get("channel")
        if not isinstance(channel, str) or not channel.strip():
            raise ValueError("Topic channel must be a non-empty string")
        return cls(
            name=name.strip(),
            channel=channel.strip(),
            routing_key=data.get("routing_key", "#"),
            schema_file=data.get("schema_file"),
            durable=bool(data.get("durable", True)),
            auto_delete=bool(data.get("auto_delete", False)),
        )


@dataclass(frozen=True)
class MessageBusConfig:
    """Complete message bus configuration."""

    channels: Dict[str, ChannelConfig] = field(default_factory=dict)
    topics: Dict[str, TopicConfig] = field(default_factory=dict)
    broker_url: str = "memory://"
    heartbeat_interval: float = 10.0
    batch_size: int = 100
    prefetch_count: int = 10
    connection_timeout: float = 5.0
    reconnect_delay: float = 1.0
    max_reconnect_attempts: int = 5

    @classmethod
    def default(cls) -> "MessageBusConfig":
        """Return a default configuration with one channel."""
        return cls(
            channels={
                "default": ChannelConfig(
                    name="default",
                    max_size=1000,
                    ttl_seconds=300.0,
                    ack_timeout=30.0,
                    retry_policy="exponential",
                    max_retries=3,
                    priority=0,
                    encryption=False,
                )
            },
            topics={},
        )


def _parse_toml(filepath: Path) -> Dict[str, Any]:
    """Parse TOML configuration file."""
    if tomllib is None:
        raise ImportError("tomllib not available; install Python 3.11+ or tomli")
    with filepath.open("rb") as f:
        return tomllib.load(f)


def _parse_yaml(filepath: Path) -> Dict[str, Any]:
    """Parse YAML configuration file (optional dependency)."""
    try:
        import yaml  # type: ignore[import-untyped]
    except ImportError:
        raise ImportError(
            "PyYAML is required to load .yaml/.yml config files"
        )
    with filepath.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def _parse_json(filepath: Path) -> Dict[str, Any]:
    """Parse JSON configuration file."""
    with filepath.open("r", encoding="utf-8") as f:
        return json.load(f)


_PARSERS = {
    ".toml": _parse_toml,
    ".yaml": _parse_yaml,
    ".yml": _parse_yaml,
    ".json": _parse_json,
}


def load_message_bus_config(
    filepath: Union[str, Path],
    overrides: Optional[Dict[str, Any]] = None,
) -> MessageBusConfig:
    """Load message bus configuration from a file.

    Supports .toml, .yaml, .yml, and .json formats.

    Args:
        filepath: Path to the configuration file.
        overrides: Optional dictionary of values to override loaded config.

    Returns:
        A populated MessageBusConfig instance.

    Raises:
        FileNotFoundError: If the config file does not exist.
        ValueError: If the file format is unsupported or config is invalid.
    """
    path = Path(filepath).expanduser().resolve()
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")

    suffix = path.suffix.lower()
    parser = _PARSERS.get(suffix)
    if parser is None:
        raise ValueError(
            f"Unsupported config format '{suffix}'. "
            f"Supported: {', '.join(_PARSERS.keys())}"
        )

    data = parser(path)

    if not isinstance(data, dict):
        raise ValueError("Root configuration must be a dictionary")

    # Apply overrides
    if overrides:
        _deep_merge(data, overrides)

    return _build_config(data)


def _deep_merge(base: Dict[str, Any], overlay: Dict[str, Any]) -> None:
    """Recursively merge overlay dict into base dict."""
    for key, value in overlay.items():
        if key in base and isinstance(base[key], dict) and isinstance(value, dict):
            _deep_merge(base[key], value)
        else:
            base[key] = value


def _build_config(data: Dict[str, Any]) -> MessageBusConfig:
    """Build MessageBusConfig from parsed dictionary."""
    channels: Dict[str, ChannelConfig] = {}
    for ch_data in data.get("channels", []):
        if not isinstance(ch_data, dict):
            continue
        channel = ChannelConfig.from_dict(ch_data)
        channels[channel.name] = channel

    topics: Dict[str, TopicConfig] = {}
    for t_data in data.get("topics", []):
        if not isinstance(t_data, dict):
            continue
        topic = TopicConfig.from_dict(t_data)
        topics[topic.name] = topic

    broker_url = os.environ.get(
        "MESSAGE_BUS_BROKER_URL",
        data.get("broker_url", "memory://"),
    )

    return MessageBusConfig(
        channels=channels or {"default": ChannelConfig(name="default")},
        topics=topics,
        broker_url=broker_url,
        heartbeat_interval=float(data.get("heartbeat_interval", 10.0)),
        batch_size=int(data.get("batch_size", 100)),
        prefetch_count=int(data.get("prefetch_count", 10)),
        connection_timeout=float(data.get("connection_timeout", 5.0)),
        reconnect_delay=float(data.get("reconnect_delay", 1.0)),
        max_reconnect_attempts=int(data.get("max_reconnect_attempts", 5)),
    )
