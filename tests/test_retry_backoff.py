"""Tests for src/swarmforge/retry_backoff.py"""

import time
import math
from unittest.mock import patch
import pytest

from swarmforge.retry_backoff import RetryBackoff, wrapped_retry_backoff, heartbeat_health_score


class TestRetryBackoffInit:
    def test_default_initialization(self) -> None:
        rb = RetryBackoff()
        assert rb.max_retries == 5
        assert rb.initial_delay == 1.0
        assert rb.backoff_factor == 2.0

    def test_custom_initialization(self) -> None:
        rb = RetryBackoff(max_retries=3, initial_delay=0.5, backoff_factor=3.0)
        assert rb.max_retries == 3
        assert rb.initial_delay == 0.5
        assert rb.backoff_factor == 3.0

    def test_invalid_max_retries_raises(self) -> None:
        with pytest.raises(ValueError, match="max_retries must be at least 1"):
            RetryBackoff(max_retries=0)

    def test_invalid_initial_delay_raises(self) -> None:
        with pytest.raises(ValueError, match="initial_delay must be positive"):
            RetryBackoff(initial_delay=0)

    def test_negative_initial_delay_raises(self) -> None:
        with pytest.raises(ValueError, match="initial_delay must be positive"):
            RetryBackoff(initial_delay=-1)

    def test_invalid_backoff_factor_raises(self) -> None:
        with pytest.raises(ValueError, match="backoff_factor must be positive"):
            RetryBackoff(backoff_factor=0)

    def test_negative_backoff_factor_raises(self) -> None:
        with pytest.raises(ValueError, match="backoff_factor must be positive"):
            RetryBackoff(backoff_factor=-1)


class TestRetryBackoffCall:
    def test_success_on_first_try(self) -> None:
        fn = lambda: "success"
        rb = RetryBackoff(max_retries=3)
        assert rb(fn) == "success"

    def test_success_after_retries(self) -> None:
        call_count = 0

        def flaky_fn() -> str:
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ValueError("temporary error")
            return "ok"

        rb = RetryBackoff(max_retries=5, initial_delay=0.001, backoff_factor=1.0)
        assert rb(flaky_fn) == "ok"
        assert call_count == 3

    def test_failure_exceeds_max_retries(self) -> None:
        call_count = 0

        def always_fail() -> None:
            nonlocal call_count
            call_count += 1
            raise ValueError("persistent error")

        rb = RetryBackoff(max_retries=3, initial_delay=0.001, backoff_factor=1.0)
        with pytest.raises(ValueError, match="persistent error"):
            rb(always_fail)
        assert call_count == 3

    @patch("time.sleep")
    def test_delay_increases_with_backoff_factor(self, mock_sleep: Any) -> None:
        call_count = 0

        def fail_twice() -> str:
            nonlocal call_count
            call_count += 1
            if call_count < 3:
                raise ValueError("fail")
            return "done"

        rb = RetryBackoff(max_retries=3, initial_delay=1.0, backoff_factor=2.0)
        rb(fail_twice)
        # Attempt 1 fails, sleep delay = 1.0 + jitter, actual delay value is logged
        # Attempt 2 fails, sleep delay = 2.0 + jitter
        assert mock_sleep.call_count == 2
        first_call_delay = mock_sleep.call_args_list[0][0][0]
        second_call_delay = mock_sleep.call_args_list[1][0][0]
        # Without jitter, expected: 1.0 then 2.0. Jitter adds up to 50%.
        assert 1.0 <= first_call_delay <= 1.5
        assert 2.0 <= second_call_delay <= 3.0

    def test_reraises_original_exception_type(self) -> None:
        rb = RetryBackoff(max_retries=2, initial_delay=0.001)
        with pytest.raises(KeyError):
            rb(lambda: {}["nonexistent"])

    def test_reraises_with_original_message(self) -> None:
        rb = RetryBackoff(max_retries=2, initial_delay=0.001)
        with pytest.raises(RuntimeError, match="custom error"):
            rb(lambda: (_ for _ in ()).throw(RuntimeError("custom error")))


class TestWrappedRetryBackoff:
    def test_wrapped_function_returns_result(self) -> None:
        @wrapped_retry_backoff
        def simple() -> str:
            return "hello"

        assert simple() == "hello"

    def test_wrapped_function_retries_and_succeeds(self) -> None:
        call_count = 0

        @wrapped_retry_backoff
        def flaky() -> str:
            nonlocal call_count
            call_count += 1
            if call_count < 2:
                raise ValueError("temporary")
            return "done"

        assert flaky() == "done"
        assert call_count == 2

    def test_wrapped_function_raises_after_retries(self) -> None:
        call_count = 0

        @wrapped_retry_backoff
        def always_fail() -> None:
            nonlocal call_count
            call_count += 1
            raise ValueError("persistent")

        with pytest.raises(ValueError, match="persistent"):
            always_fail()
        assert call_count == 5  # default max_retries


class TestHeartbeatHealthScore:
    def test_empty_heartbeats_returns_zero(self) -> None:
        assert heartbeat_health_score([], now=100.0) == 0.0

    def test_no_recent_heartbeats_returns_zero(self) -> None:
        # Single heartbeat very old
        assert heartbeat_health_score([10.0], now=100.0, max_gap=10.0) == 0.0

    def test_single_recent_heartbeat_returns_half(self) -> None:
        now = 100.0
        # One heartbeat within max_gap
        score = heartbeat_health_score([95.0], now=now, max_gap=10.0)
        assert score == 0.5

    def test_single_heartbeat_on_boundary_returns_half(self) -> None:
        now = 100.0
        score = heartbeat_health_score([90.0], now=now, max_gap=10.0)
        assert score == 0.5

    def test_single_heartbeat_just_outside_boundary_returns_zero(self) -> None:
        now = 100.0
        score = heartbeat_health_score([89.999], now=now, max_gap=10.0)
        assert score == 0.0

    def test_perfect_health_with_two_recent_heartbeats(self) -> None:
        now = 100.0
        # Two heartbeats very close together and recent
        score = heartbeat_health_score([99.9, 100.0], now=now, max_gap=10.0)
        assert math.isclose(score, 1.0, abs_tol=0.01)

    def test_perfectly_spaced_health_score(self) -> None:
        now = 100.0
        # Three heartbeats with zero gaps and zero age
        score = heartbeat_health_score([100.0, 100.0, 100.0], now=100.0, max_gap=10.0)
        assert math.isclose(score, 1.0, abs_tol=0.01)

    def test_health_decreases_with_larger_gaps(self) -> None:
        now = 100.0
        # Heartbeats with a large gap
        score_small_gap = heartbeat_health_score([95.0, 100.0], now=now, max_gap=10.0)
        score_large_gap = heartbeat_health_score([80.0, 100.0], now=now, max_gap=10.0)
        assert score_large_gap < score_small_gap

    def test_health_decreases_with_older_last_heartbeat(self) -> None:
        now = 100.0
        score_recent = heartbeat_health_score([90.0, 99.0], now=now, max_gap=10.0)
        score_old = heartbeat_health_score([90.0, 91.0], now=now, max_gap=10.0)
        assert score_old < score_recent

    def test_outdated_heartbeats_are_excluded(self) -> None:
        now = 100.0
        # One very old (outside 3 * max_gap), one recent
        score = heartbeat_health_score([10.0, 99.0], now=now, max_gap=10.0)
        # Only recent [99.0] remains -> single -> 0.5
        assert score == 0.5

    def test_multiple_recent_heartbeats_uses_average_gap(self) -> None:
        now = 100.0
        # Three heartbeats: gaps of 1 and 1 -> avg gap = 1
        score = heartbeat_health_score([98.0, 99.0, 100.0], now=now, max_gap=10.0)
        expected_gap_score = math.exp(-1.0 / 10.0)
        expected_age_score = math.exp(-0.0 / 10.0)
        expected = 0.5 * expected_gap_score + 0.5 * expected_age_score
        assert math.isclose(score, expected, rel_tol=1e-6)

    def test_uses_current_time_when_not_provided(self) -> None:
        before = time.monotonic()
        score = heartbeat_health_score([before])
        after = time.monotonic()
        # Should be 0.5 since it's recent
        assert score == 0.5

    def test_heartbeats_not_sorted(self) -> None:
        now = 100.0
        score = heartbeat_health_score([100.0, 90.0, 95.0], now=now, max_gap=10.0)
        # Should work regardless of order
        assert 0.0 < score < 1.0
