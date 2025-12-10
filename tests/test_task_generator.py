"""Tests for TaskGenerator."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from task import TaskGenerator


def test_init_with_arrival_rate():
    """Test TaskGenerator initialization with arrival rate."""
    generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
    assert generator.arrival_rate == 10.0
    assert generator.service_rate == 5.0


def test_init_with_service_rate():
    """Test TaskGenerator initialization with service rate."""
    generator = TaskGenerator(arrival_rate=5.0, service_rate=2.0)
    assert generator.service_rate == 2.0


def test_generate_task_returns_task():
    """Test that generate_task returns a Task instance."""
    from task import Task
    generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
    task = generator.generate_task(current_time=0.0)
    assert isinstance(task, Task)
    assert task.creation_time == 0.0


def test_generate_task_with_exponential_service():
    """Test that generated tasks have exponential service times."""
    import numpy as np
    np.random.seed(42)
    generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
    tasks = [generator.generate_task(current_time=0.0) for _ in range(1000)]
    # Mean should be approximately 1/service_rate = 0.2
    mean_processing = np.mean([t.processing_time for t in tasks])
    assert abs(mean_processing - 0.2) < 0.1  # Allow some variance


def test_generate_multiple_tasks():
    """Test generating multiple tasks."""
    from task import Task
    generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
    tasks = [generator.generate_task(current_time=i*0.1) for i in range(10)]
    assert len(tasks) == 10
    assert all(isinstance(t, Task) for t in tasks)


def test_next_arrival_time():
    """Test next arrival time calculation."""
    import numpy as np
    np.random.seed(42)
    generator = TaskGenerator(arrival_rate=10.0, service_rate=5.0)
    next_time = generator.next_arrival_time(current_time=0.0)
    assert next_time > 0.0

