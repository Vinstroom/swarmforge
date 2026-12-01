from typing import List, Callable

class EventEmitter:
    """
    A simple event emitter that can register callbacks for specific events.
    """

    def __init__(self):
        self._callbacks: dict[str, List[Callable]] = {}

    def emit(self, event: str, *args, **kwargs):
        """
        Emits an event and calls all registered callbacks for that event.
        """
        if event in self._callbacks:
            for callback in self._callbacks[event]:
                callback(*args, **kwargs)

    def register(self, event: str, callback: Callable):
        """
        Registers a callback for a specific event.
        """
        if event not in self._callbacks:
            self._callbacks[event] = []
        self._callbacks[event].append(callback)
