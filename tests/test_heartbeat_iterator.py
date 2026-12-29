from pytest import raises

from swarmforge.heartbeat_iterator import (
    HeartbeatSample,
    HeartbeatIterator,
    heartbeat_generator,
)

def test_heartbeat_iterator_no_filter():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 2.0),
    ]
    hb_iter = HeartbeatIterator(hb_samples)
    samples = list(hb_iter)
    assert samples == hb_samples[0:3]

def test_heartbeat_iterator_with_filter():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 3.0),  # stale
    ]
    hb_iter = HeartbeatIterator(hb_samples, max_age_sec=2.0)
    samples = list(hb_iter)
    assert samples == hb_samples[0:2]

def test_heartbeat_iterator_remaining():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 2.0),
    ]
    hb_iter = HeartbeatIterator(hb_samples)
    assert hb_iter.remaining == 3
    list(hb_iter)
    assert hb_iter.remaining == 0

def test_heartbeat_generator():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 2.0),
    ]
    hb_gen = heartbeatGenerator(hb_samples, max_age_sec=2.0)
    samples = list(hb_gen)
    assert samples == hb_samples[0:2]

def test_heartbeat_generator_stale():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 3.0),  # stale
    ]
    hb_gen = heartbeatGenerator(hb_samples, max_age_sec=2.0)
    samples = list(hb_gen)
    assert samples == hb_samples[0:2]

def test_heartbeat_generator_negative_age():
    hb_samples = [
        HeartbeatSample("a1", 0.0),
        HeartbeatSample("a2", 1.0),
        HeartbeatSample("a3", 2.0),
    ]
    with raises(ValueError):
        list(heartbeat_generator(hb_samples, max_age_sec=-2.0))
