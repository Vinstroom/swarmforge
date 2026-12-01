from typing import Dict, Any
import json
import os

class HeartbeatConfigLoader:
    """Loads and validates heartbeat configuration."""

    def __init__(self, config_file: str):
        """Initialize with the path to the config file."""
        self.config_file = config_file

    def load_config(self) -> Dict[str, Any]:
        """Load and return the configuration."""
        if not os.path.exists(self.config_file):
            raise FileNotFoundError(f"Config file not found: {self.config_file}")

        with open(self.config_file, "r") as f:
            config = json.load(f)

        self.validate_config(config)

        return config

    def validate_config(self, config: Dict[str, Any]) -> None:
        """Validate the loaded configuration."""
        required_keys = {"interval", "timeout", "retries"}

        for key in required_keys:
            if key not in config:
                raise ValueError(f"Config missing required key: {key}")

            if not isinstance(config[key], int):
                raise TypeError(f"Config key '{key}' must be an integer")

        # Add more validation checks as needed
