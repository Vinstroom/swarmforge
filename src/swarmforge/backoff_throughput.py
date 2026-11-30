from collections import defaultdict
from datetime import datetime, timedelta
from typing import DefaultDict

from swarmforge import timestamp_utils

# Backoff throughput calculator
class BackoffThroughput:
    def __init__(self, window_size: int = 60):
        self.window_size = window_size
        self.start_time = datetime.utcnow()
        self.exceptions: DefaultDict[str, int] = defaultdict(int)
        self.successes: DefaultDict[str, int] = defaultdict(int)

    def record_exception(self, agent_id: str):
        self.exceptions[agent_id] += 1
        self.prune_data()

    def record_success(self, agent_id: str):
        self.successes[agent_id] += 1
        self.prune_data()

    def prune_data(self):
        now = datetime.utcnow()
        cutoff = now - timedelta(seconds=self.window_size)
        for key in list(self.exceptions.keys()):
            if timestamp_utils.timestamp_to_datetime(self.exceptions[key][-1]) < cutoff:
                self.exceptions[key] = self.exceptions[key][1:]
        for key in list(self.successes.keys()):
            if timestamp_utils.timestamp_to_datetime(self.successes[key][-1]) < cutoff:
                self.successes[key] = self.successes[key][1:]

    def get_throughput(self, agent_id: str) -> tuple[float, float]:
        if not self.exceptions[agent_id] or not self.successes[agent_id]:
            return 0.0, 0.0

        exceptions = self.exceptions[agent_id]
        successes = self.successes[agent_id]

        exception_throughput = len(exceptions) / ((timestamp_utils.timestamp_to_datetime(exceptions[-1]) - timestamp_utils.timestamp_to_datetime(exceptions[0])) / timedelta(seconds=1))
        success_throughput = len(successes) / ((timestamp_utils.timestamp_to_datetime(successes[-1]) - timestamp_utils.timestamp_to_datetime(successes[0])) / timedelta(seconds=1))

        return exception_throughput, success_throughput
