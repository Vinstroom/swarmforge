import time
from dataclasses import dataclass
from typing import Any, Dict, List

@dataclass
class BackoffPolicy:
    strategy: str  # 'constant', 'linear', 'exponential'
    initial_delay: int  # delay for the first wait (ms)
    multiplier: float  # multiplier for subsequent waits (0.0 to 1.0)
    max_delay: int  # maximum delay (ms)
    give_up_threshold: int  # in how many attempts to give up (wait time) (ms)

class SwarmMetrics:
    agent_count: int
    task_completion_count: int
    task_failure_count: int
    current_backoff_wait: int  # current total wait time because of backoff (ms)

class BackoffPoliciesAndMetrics:
    backoff_policies: Dict[str, BackoffPolicy]  # keyed by policy name
    swarm_metrics: SwarmMetrics

    def __init__(self):
        self.backoff_policies = {}
        self.swarm_metrics = SwarmMetrics(agent_count=0, task_completion_count=0, task_failure_count=0, current_backoff_wait=0)

    def add_backoff_policy(self, policy_name: str, policy: BackoffPolicy):
        self.backoff_policies[policy_name] = policy

    def inc_task_completion(self):
        self.swarm_metrics.task_completion_count += 1

    def inc_task_failure(self):
        self.swarm_metrics.task_failure_count += 1

    def add_to_backoff_wait(self, delay: int):
        self.swarm_metrics.current_backoff_wait += delay

    def get_backoff_wait_time(self, policy_name: str, attempt: int) -> int:
        policy = self.backoff_policies.get(policy_name)
        if not policy or not self._validate_strategy(policy.strategy):
            raise ValueError("Invalid backoff policy or strategy")

        delays = self._calculate_delays(policy, attempt)
        return sum(delays)

    def _validate_strategy(self, strategy: str) -> bool:
        valid_strategies = ['constant', 'linear', 'exponential']
        return strategy.lower() in valid_strategies

    def _calculate_delays(self, policy: BackoffPolicy, attempt: int) -> List[int]:
        delays = [policy.initial_delay]
        for i in range(1, attempt):
            if policy.strategy.lower() == 'constant':
                delays.append(policy.initial_delay)
            elif policy.strategy.lower() == 'linear':
                delays.append(policy.initial_delay + (i * (policy.initial_delay * policy.multiplier)))
            elif policy.strategy.lower() == 'exponential':
                delays.append(delays[-1] * policy.multiplier)
            if delays[-1] > policy.max_delay:
                delays[-1] = policy.max_delay
        return delays
