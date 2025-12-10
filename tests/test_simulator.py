"""Tests for simulator module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from simulator import EventLoopSimulator, run_simulation
from schedulers import FIFOScheduler
from task import Task
from metrics import MetricsCollector


def test_event_loop_simulator_init():
    """Test EventLoopSimulator initialization."""
    scheduler = FIFOScheduler()
    simulator = EventLoopSimulator(scheduler=scheduler, num_executors=2)
    assert simulator.scheduler == scheduler
    assert simulator.num_executors == 2


def test_run_simulation_with_fifo_scheduler():
    """Test running simulation with FIFO scheduler."""
    from schedulers import fifo
    tasks = [
        Task(processing_time=1.0, creation_time=0.0),
        Task(processing_time=1.0, creation_time=0.1),
    ]
    metrics = run_simulation(tasks=tasks, scheduler=fifo(), num_executors=1, simulation_time=10.0)
    assert metrics is not None
    assert 'average_wait_time' in metrics


def test_run_simulation_returns_metrics():
    """Test that run_simulation returns metrics."""
    from schedulers import fifo
    tasks = [Task(processing_time=0.5, creation_time=0.0)]
    metrics = run_simulation(tasks=tasks, scheduler=fifo(), num_executors=1, simulation_time=5.0)
    assert isinstance(metrics, dict)
    assert 'average_wait_time' in metrics

