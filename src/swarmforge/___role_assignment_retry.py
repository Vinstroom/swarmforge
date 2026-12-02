from typing import Callable
from swarmforge.backoff_policies_and_metrics import BackoffPolicy, get_metrics_from_policy
from swarmforge.backoff_strategy import BackoffStrategy

def retry_role_assignment(
    role_assignment_fn: Callable[[], bool],
    backoff_policy: BackoffPolicy,
    backoff_strategy: BackoffStrategy,
) -> Callable[[], None]:
    """A decorator to add retry/backoff behavior to a role assignment function."""

    def wrapper() -> None:
        backoff_metrics = get_metrics_from_policy(backoff_policy)

        while True:
            if role_assignment_fn():
                # Role assignment succeeded, exit the loop.
                break
            else:
                # Role assignment failed, apply backoff strategy.
                backoff_strategy(backoff_metrics)

    return wrapper
