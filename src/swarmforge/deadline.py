import time
from datetime import datetime, timedelta

def calculate_deadline(current_time: datetime, interval: timedelta) -> datetime:
    """Calculate the deadline for the next heartbeat based on the interval."""
    return current_time + interval
