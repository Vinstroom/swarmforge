from collections import deque
from typing import Deque, Optional
import uuid
from datetime import datetime

class TaskState(enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    EXPIRED = "expired"

class Task:
    def __init__(self, task_id: uuid.UUID, priority: int, expire: datetime):
        self.task_id = task_id
        self.priority = priority
        self.expire = expire
        self.state = TaskState.PENDING

class TaskQueue:
    def __init__(self, queue_name: str):
        self.queue_name = queue_name
        self.tasks: Deque[Task] = deque()

    def add_task(self, priority: int, expire: datetime):
        if expire < datetime.now():
            raise ValueError("Task expire time cannot be in the past")

        task_id = uuid.uuid4()
        task = Task(task_id=task_id, priority=priority, expire=expire)
        self.tasks.append(task)
        self._reorder_queue()

    def pop_next_task(self) -> Optional[Task]:
        if not self.tasks:
            return None

        task = self.tasks.popleft()
        if task.expire < datetime.now():
            task.state = TaskState.EXPIRED
            self.tasks.append(task)
            self._reorder_queue()
            return None

        task.state = TaskState.IN_PROGRESS
        return task

    def _reorder_queue(self):
        self.tasks = deque(sorted(self.tasks, key=lambda x: (x.priority, x.expire)))

    def get_active_tasks(self) -> Deque[Task]:
        return deque(task for task in self.tasks if task.state != TaskState.COMPLETED and task.state != TaskState.FAILED and task.state != TaskState.EXPIRED)
