"""Tests for utils module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from utils import calculate_system_load


def test_calculate_with_valid_params():
    """Test calculation with valid parameters."""
    # ρ = λ / (c * μ)
    # λ = 10, μ = 5, c = 2
    # ρ = 10 / (2 * 5) = 1.0
    result = calculate_system_load(arrival_rate=10.0, service_rate=5.0, num_executors=2)
    assert result == 1.0


def test_calculate_with_zero_arrival_rate():
    """Test calculation with zero arrival rate."""
    result = calculate_system_load(arrival_rate=0.0, service_rate=5.0, num_executors=2)
    assert result == 0.0


def test_calculate_load_less_than_one():
    """Test calculation when load is less than one."""
    # λ = 5, μ = 10, c = 2
    # ρ = 5 / (2 * 10) = 0.25
    result = calculate_system_load(arrival_rate=5.0, service_rate=10.0, num_executors=2)
    assert result == 0.25


def test_calculate_with_zero_service_rate():
    """Test calculation with zero service rate."""
    result = calculate_system_load(arrival_rate=10.0, service_rate=0.0, num_executors=2)
    assert result == 0.0


def test_calculate_with_zero_executors():
    """Test calculation with zero executors."""
    result = calculate_system_load(arrival_rate=10.0, service_rate=5.0, num_executors=0)
    assert result == 0.0


def test_calculate_load_greater_than_one():
    """Test calculation when load is greater than one."""
    # λ = 20, μ = 5, c = 2
    # ρ = 20 / (2 * 5) = 2.0
    result = calculate_system_load(arrival_rate=20.0, service_rate=5.0, num_executors=2)
    assert result == 2.0


def test_calculate_load_equals_one():
    """Test calculation when load equals one."""
    # λ = 10, μ = 5, c = 2
    # ρ = 10 / (2 * 5) = 1.0
    result = calculate_system_load(arrival_rate=10.0, service_rate=5.0, num_executors=2)
    assert result == 1.0


def test_calculate_accuracy():
    """Test calculation accuracy with decimal values."""
    # λ = 7.5, μ = 3.0, c = 2
    # ρ = 7.5 / (2 * 3.0) = 1.25
    result = calculate_system_load(arrival_rate=7.5, service_rate=3.0, num_executors=2)
    assert abs(result - 1.25) < 1e-10

