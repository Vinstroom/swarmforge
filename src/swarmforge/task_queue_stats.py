from collections import defaultdict
from typing import Dict, Optional, List, Tuple
from datetime import datetime, timedelta

from src.swarmforge.task_queue_item import TaskQueueItem

class TaskQueueStats:
    """A helper to collect and summarize statistics related to task queues."""

    def __init__(self, window_size: timedelta = timedelta(minutes=5)):
        self._task_counts: Dict[str, int] = defaultdict(int)
        self._task_durations: Dict[str, List[float]] = defaultdict(list)
        self._last_timestamps: Dict[str, datetime] = {}
        self._window_size = window_size

    def record_task(self, name: str, item: TaskQueueItem) -> None:
        """Record the start of a task."""
        self._task_counts[name] += 1
        self._last_timestamps[name] = datetime.now()

    def mark_task_completion(self, name: str, item: TaskQueueItem) -> Optional[float]:
        """Mark the completion of a task and return its duration, or None if not recorded."""
        last_timestamp = self._last_timestamps.get(name)
        if last_timestamp is None:
            return None

        duration = (datetime.now() - last_timestamp).total_seconds()
        self._task_durations[name].append(duration)

        # Remove durations older than the window size
        while self._task_durations[name] and (datetime.now() - timedelta(seconds=self._task_durations[name][0]) > self._window_size):
            self._task_durations[name].pop(0)

        return duration

    def get_task_counts(self) -> Dict[str, int]:
        """Return a dictionary of task names and their counts within the window size."""
        return {name: count for name, count in self._task_counts.items() if datetime.now() - self._last_timestamps[name] <= self._window_size}

    def get_task_avg_durations(self) -> Dict[str, float]:
        """Return a dictionary of task names and their average durations within the window size."""
        return {name: sum(durations) / len(durations) if durations else 0.0
                for name, durations in self._task_durations.items()
                if durations and datetime.now() - timedelta(seconds=durations[0]) <= self._window_size}

    def get_task_throughput(self) -> Dict[str, float]:
        """Return a dictionary of task names and their throughput (tasks per second) within the window size."""
        now = datetime.now()
        return {name: count / (now - last_timestamp).total_seconds() if count else 0.0
                for name, last_timestamp in self._last_timestamps.items()
                if now - last_timestamp <= self._window_size}
