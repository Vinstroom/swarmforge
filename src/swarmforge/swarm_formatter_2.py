import json
from typing import Dict, Any, List
from datetime import datetime

class SwarmFormatter:
    """
    A formatter for generating human-readable output related to SwarmForge swarm.
    It's self-contained and doesn't depend on other formats or statistics.
    """

    @staticmethod
    def format_swarm_info(swarm_data: Dict[str, Any]) -> str:
        """
        Convert swarm data into a human-readable string.
        """
        formatted_info = {}

        formatted_info['swarm_id'] = swarm_data.get('swarm_id', 'Unknown')
        formatted_info['start_time'] = datetime.fromtimestamp(swarm_data['start_time']).strftime('%Y-%m-%d %H:%M:%S')
        formatted_info['end_time'] = datetime.fromtimestamp(swarm_data['end_time']).strftime('%Y-%m-%d %H:%M:%S')
        formatted_info['num_bots'] = swarm_data['num_bots']
        formatted_info['consensus_throughput'] = f"{swarm_data['consensus_throughput']:.2f} messages/s"
        formatted_info['role_throughput'] = f"{swarm_data['role_throughput']:.2f} roles/s"

        return json.dumps(formatted_info, indent=4)

    @staticmethod
    def format_swarm_stats(swarm_stats: List[Dict[str, Any]]) -> str:
        """
        Convert list of swarm stats into a human-readable string.
        """
        formatted_stats = [SwarmFormatter.format_swarm_info(swarm) for swarm in swarm_stats]
        return '\n'.join(formatted_stats)
