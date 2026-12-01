from typing import Any, Optional
import time

class HeartbeatError(Exception):
    def __init__(
        self,
        message: str,
        agent_id: Optional[str] = None,
        last_heartbeat: Optional[float] = None,
    ):
        super().__init__(message)
        self.agent_id = agent_id
        self.last_heartbeat = last_heartbeat

class HeartbeatTooOldError(HeartbeatError):
    def __init__(self, agent_id: Optional[str], last_heartbeat: float):
        super().__init__("Heartbeat from the past", agent_id, last_heartbeat)

class HeartbeatTooNewError(HeartbeatError):
    def __init__(self, agent_id: Optional[str], last_heartbeat: float):
        super().__init__("Future heartbeat received", agent_id, last_heartbeat)

def create_heartbeat_error(
    message: str, agent_id: Optional[str], last_heartbeat: Optional[float]
) -> HeartbeatError:
    if last_heartbeat is not None and last_heartbeat < time.time() - 10:
        return HeartbeatTooOldError(agent_id, last_heartbeat)
    if last_heartbeat is not None and last_heartbeat > time.time() + 10:
        return HeartbeatTooNewError(agent_id, last_heartbeat)
    return HeartbeatError(message, agent_id, last_heartbeat)

def is_valid_heartbeat(
    agent_id: Optional[str], last_heartbeat: Optional[float]
) -> bool:
    if last_heartbeat is None or agent_id is None:
        return False
    return 10 > last_heartbeat > time.time() - 10
