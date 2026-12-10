import pickle
from typing import Any

class SerializationHelper:
    """Helper for serializing and deserializing data using pickle."""

    @staticmethod
    def serialize(data: Any) -> bytes:
        """Serialize data using pickle."""
        return pickle.dumps(data)

    @staticmethod
    def deserialize(data: bytes) -> Any:
        """Deserialize data using pickle."""
        return pickle.loads(data)

# Usage example
data = {"key": "value"}
serialized_data = SerializationHelper.serialize(data)
deserialized_data = SerializationHelper.deserialize(serialized_data)
assert data == deserialized_data, "Serialization and deserialization failed."
