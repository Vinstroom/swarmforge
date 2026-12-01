from datetime import datetime, timedelta

def get_heartbeat_interval(heartbeat_config: dict) -> timedelta:
    """Return heartbeat interval in seconds as a timedelta object."""
    return timedelta(seconds=heartbeat_config['interval'])

def is_heartbeat_late(last_seen: datetime, interval: timedelta) -> bool:
    """Return True if last seen heartbeat is late, False otherwise."""
    return datetime.now() - last_seen > interval

def get_time_until_next_heartbeat(last_seen: datetime, interval: timedelta) -> timedelta:
    """Return time until next expected heartbeat as a timedelta object."""
    next_heartbeat = last_seen + interval
    return max(timedelta(0), next_heartbeat - datetime.now())
