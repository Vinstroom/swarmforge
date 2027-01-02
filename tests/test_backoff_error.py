import datetime
import time
from typing import Dict, Any
import pytest

from src.swarmforge.backoff_error import BackoffError

def test_backoff_error_initialization():
    err = BackoffError("Test error")
    assert err.message == "Test error"
    assert err.metadata == {}

def test_backoff_error_metadata():
    metadata = {"key": "value"}
    err = BackoffError("Test error", metadata)
    assert err.metadata == metadata

def test_backoff_error_elapsed_time():
    past_time = time.time() - 10  # 10 seconds ago
    metadata = {"timestamp": past_time}
    err = BackoffError("Test error", metadata)
    elapsed_time = err.elapsed_time
    assert elapsed_time > 0
    assert elapsed_time < 1

def test_backoff_error_timestamp():
    past_time = time.time() - 5  # 5 seconds ago
    metadata = {"timestamp": past_time}
    err = BackoffError("Test error", metadata)
    timestamp = err.timestamp
    assert timestamp.second == 0
    assert timestamp.second == int(past_time)

def test_backoff_error_default_metadata():
    err = BackoffError("Test error")
    assert err.metadata == {}
    with pytest.warns(RuntimeWarning, match="Missing timestamp in metadata"):
        assert datetime.datetime.fromtimestamp(err.metadata.get("timestamp", time.time())) == datetime.datetime.now()
