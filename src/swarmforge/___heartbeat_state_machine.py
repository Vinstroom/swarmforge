from typing import Optional, Callable
import time
from src.swarmforge.heartbeat import Heartbeat, HeartbeatError

class HeartbeatState:
    """Represents the state of heartbeat."""

    def __init__(self, last_heartbeat: float = 0.0, last_failed_at: float = None):
        self.last_heartbeat = last_heartbeat
        self.last_failed_at = last_failed_at

    def __repr__(self) -> str:
        return f"HeartbeatState(last_heartbeat={self.last_heartbeat}, last_failed_at={self.last_failed_at})"

class HeartbeatStateMachine:
    """A state machine for handling heartbeat."""

    def __init__(
        self,
        heartbeat_interval: float,
        on_heartbeat: Callable[[], None],
        on_failure: Optional[Callable[[HeartbeatError], None]] = None,
    ):
        self.heartbeat_interval = heartbeat_interval
        self.on_heartbeat = on_heartbeat
        self.on_failure = on_failure
        self.state = HeartbeatState()

    def send_heartbeat(self) -> None:
        """Send a heartbeat and update the state machine."""
        if time.time() - self.state.last_heartbeat >= self.heartbeat_interval:
            heartbeat = Heartbeat()
            try:
                heartbeat.send()
                self.state.last_heartbeat = time.time()
                self.on_heartbeat()
            except HeartbeatError as e:
                self.state.last_failed_at = time.time()
                if self.on_failure:
                    self.on_failure(e)
        else:
            raise HeartbeatError("Heartbeat not due yet")

    def reset_failure(self) -> None:
        """Reset the last failed at timestamp in the state."""
        self.state.last_failed_at = None
