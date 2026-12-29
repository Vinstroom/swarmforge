import argparse
import re
from typing import Optional

from swarmforge.timestamp import Timestamp

def _sanitize_role(role: str) -> str:
    """Remove any non-alphanumeric characters from the given role."""
    return re.sub(r'\W+', '', role).lower()

def _format_timestamp(ts: int) -> str:
    """Format timestamp for human-readable output."""
    return datetime.datetime.fromtimestamp(ts).isoformat()

def _format_consensus(config: dict) -> str:
    """Format consensus config for human-readable output."""
    role = _sanitize_role(config['role'])
    return (f"Consensus started at {_format_timestamp(config['start_time'])}, "
            f"running for {config['duration']} seconds with "
            f"{config['agent_count']} agents in '{role}' role.")

def parse_spawn_config(args: argparse.Namespace) -> tuple[dict, str]:
    """Parse spawn config from command line arguments and format consensus output."""
    try:
        timestamp = Timestamp(datetime.datetime.fromisoformat(args.timestamp))
        config = {
            "start_time": timestamp.timestamp,
            "duration": args.duration,
            "agent_count": args.agents,
            "role": _sanitize_role(args.role),
        }
        return config, _format_consensus(config)
    except ValueError as e:
        raise argparse.ArgumentTypeError(f"Invalid timestamp format: {e}")

def main() -> None:
    """Parse command line arguments, print spawn config, and formatted consensus output."""
    parser = argparse.ArgumentParser(description="Spawn swarm configuration.")
    parser.add_argument("-t", "--timestamp", required=True, help="Start time in ISO 8601 format")
    parser.add_argument("-d", "--duration", required=True, type=int, help="Duration in seconds")
    parser.add_argument("-a", "--agents", required=True, type=int, help="Number of agents")
    parser.add_argument("-r", "--role", required=True, help="Role for the swarm")

    args = parser.parse_args()

    config, consensus_str = parse_spawn_config(args)
    print(config)
    print(consensus_str)

if __name__ == "__main__":
    main()
