"""Tests for experiment module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from experiment import ExperimentConfig, run_experiment, generate_plot


def test_experiment_config_init():
    """Test ExperimentConfig initialization."""
    config = ExperimentConfig(
        arrival_rate=10.0,
        service_rate=5.0,
        num_executors=2,
        load_range=(0.1, 0.9, 0.1)
    )
    assert config.arrival_rate == 10.0
    assert config.service_rate == 5.0
    assert config.num_executors == 2


def test_run_experiment_with_all_schedulers():
    """Test running experiment with all schedulers."""
    config = ExperimentConfig(
        arrival_rate=10.0,
        service_rate=5.0,
        num_executors=2,
        load_range=(0.2, 0.8, 0.2),
        num_tasks=100
    )
    results = run_experiment(config)
    assert results is not None
    assert 'fifo' in results
    assert 'spt' in results
    assert 'priority' in results

