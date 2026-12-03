retry_strategy = BackoffRetry(
    max_attempts=5,
    backoff_time=3,
    backoff_multiplier=2,
)

def some_function():
    # simulate error by raising exception on first attempt
    if attempt > 0:
        return f"Success on attempt {attempt}"
    raise Exception("Failed")

result = retry_strategy(some_function)
print(result)
