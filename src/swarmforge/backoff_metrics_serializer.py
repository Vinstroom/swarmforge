import json
from typing import Dict, Any
from src.swarmforge.backoff_metrics import BackoffMetrics

class BackoffMetricsSerializer:
    """Serialize BackoffMetrics to JSON and back."""

    @staticmethod
    def serialize(metrics: BackoffMetrics) -> str:
        """Convert BackoffMetrics to JSON string."""
        return json.dumps(metrics.model_dump(), default=str)

    @staticmethod
    def deserialize(json_str: str) -> BackoffMetrics:
        """Parse JSON string to BackoffMetrics."""
        return BackoffMetrics(**json.loads(json_str))
