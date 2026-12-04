import pytest
from src.swarmforge.swarm_config_loader import SwarmConfig, load_swarm_config

def test_load_swarm_config_default():
    config = load_swarm_config()
    assert config.swarm_id == 'default_swarm'
    assert config.task_queue_url == 'localhost:6379'
    assert config.heartbeat_interval == 5.0
    assert config.backoff_strategy == 'exponential'
    assert config.consensus_threshold == 0.7

def test_load_swarm_config_custom_file():
    custom_config_file = 'custom_swarm_config.yaml'
    with open(custom_config_file, 'w') as f:
        f.write('swarm_id: custom_swarm\n')
        f.write('task_queue_url: custom_queue:6379\n')
        f.write('heartbeat_interval: 10.0\n')
        f.write('backoff_strategy: linear\n')
        f.write('consensus_threshold: 0.8\n')
    config = load_swarm_config(custom_config_file)
    assert config.swarm_id == 'custom_swarm'
    assert config.task_queue_url == 'custom_queue:6379'
    assert config.heartbeat_interval == 10.0
    assert config.backoff_strategy == 'linear'
    assert config.consensus_threshold == 0.8

def test_load_swarm_config_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_swarm_config('nonexistent_config.yaml')
