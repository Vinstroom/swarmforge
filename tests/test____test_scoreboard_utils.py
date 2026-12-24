import pytest
from src.swarmforge.scoreboard_utils import calculate_score, rank_agents

def test_calculate_score():
    agent = {"metric1": 5, "metric2": 7}
    metrics = {"metric1": 2, "metric2": 3}
    assert calculate_score(agent, metrics) == 34

def test_rank_agents():
    agents = [{"metric1": 5, "metric2": 7}, {"metric1": 3, "metric2": 6}]
    metrics = {"metric1": 2, "metric2": 3}
    ranked_agents = rank_agents(agents, metrics)
    assert ranked_agents == [{"metric1": 3, "metric2": 6}, {"metric1": 5, "metric2": 7}]

def test_rank_agents_empty():
    agents = []
    metrics = {"metric1": 2, "metric2": 3}
    with pytest.raises(IndexError):
        rank_agents(agents, metrics)

def test_rank_agents_single_agent():
    agents = [{"metric1": 5, "metric2": 7}]
    metrics = {"metric1": 2, "metric2": 3}
    ranked_agents = rank_agents(agents, metrics)
    assert ranked_agents == [{"metric1": 5, "metric2": 7}]
