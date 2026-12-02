import json
from typing import Any, Dict

class HeartbeatSerializer:
    """
    Serialize and deserialize heartbeat data.
    """
    @staticmethod
    def serialize(heartbeat_data: Dict[str, Any]) -> str:
        """
        Serialize heartbeat data into a JSON string.

        :param heartbeat_data: Heartbeat data to serialize.
        :return: JSON string.
        """
        return json.dumps(heartbeat_data)

    @staticmethod
    def deserialize(heartbeat_json: str) -> Dict[str, Any]:
        """
        Deserialize heartbeat data from a JSON string.

        :param heartbeat_json: JSON string to deserialize.
        :return: Heartbeat data.
        """
        return json.loads(heartbeat_json)
