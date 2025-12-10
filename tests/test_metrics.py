"""Tests for metrics module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from metrics import MetricsCollector, calculate_average_wait_time, calculate_throughput


def test_calculate_average_wait_time_with_valid_data():
    """Test calculation with valid data."""
    wait_times = [1.0, 2.0, 3.0, 4.0, 5.0]
    result = calculate_average_wait_time(wait_times)
    assert result == 3.0


def test_calculate_average_wait_time_with_empty_list():
    """Test calculation with empty list."""
    result = calculate_average_wait_time([])
    assert result == 0.0


def test_calculate_average_wait_time_with_single_value():
    """Test calculation with single value."""
    result = calculate_average_wait_time([5.0])
    assert result == 5.0


def test_calculate_average_wait_time_with_zero_wait_times():
    """Test calculation with zero wait times."""
    result = calculate_average_wait_time([0.0, 0.0, 0.0])
    assert result == 0.0


def test_metrics_collector_init():
    """Test MetricsCollector initialization."""
    collector = MetricsCollector()
    assert collector is not None


def test_metrics_collector_record_wait_time():
    """Test recording wait time."""
    collector = MetricsCollector()
    collector.record_wait_time(1.5)
    collector.record_wait_time(2.5)
    wait_times = collector.get_all_metrics()['wait_times']
    assert len(wait_times) == 2
    assert wait_times == [1.5, 2.5]


def test_calculate_throughput_with_valid_data():
    """Test throughput calculation."""
    # 10 tasks completed in 5 seconds = 2 tasks/second
    result = calculate_throughput(num_completed=10, time_window=5.0)
    assert result == 2.0

