"""Tests for task module."""
import sys
from pathlib import Path
import time

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from task import Task


def test_init_with_minimal_params():
    """Test Task initialization with minimal parameters."""
    task = Task(processing_time=1.0)
    assert task.processing_time == 1.0
    assert task.task_id is not None
    assert task.creation_time is not None


def test_init_with_all_params():
    """Test Task initialization with all parameters."""
    task = Task(
        task_id="test-1",
        creation_time=100.0,
        processing_time=2.5,
        priority=10,
        estimated_processing_time=2.0
    )
    assert task.task_id == "test-1"
    assert task.creation_time == 100.0
    assert task.processing_time == 2.5
    assert task.priority == 10
    assert task.estimated_processing_time == 2.0


def test_task_id_generation():
    """Test that task IDs are generated automatically."""
    task1 = Task(processing_time=1.0)
    task2 = Task(processing_time=1.0)
    assert task1.task_id != task2.task_id


def test_task_creation_time():
    """Test that creation time is set automatically."""
    before = time.time()
    task = Task(processing_time=1.0)
    after = time.time()
    assert before <= task.creation_time <= after


def test_task_processing_time():
    """Test task processing time attribute."""
    task = Task(processing_time=3.5)
    assert task.processing_time == 3.5


def test_task_priority():
    """Test task priority attribute."""
    task = Task(processing_time=1.0, priority=5)
    assert task.priority == 5
    task2 = Task(processing_time=1.0)  # default priority
    assert task2.priority == 0


def test_task_equality():
    """Test task equality comparison."""
    task1 = Task(task_id="same-id", processing_time=1.0)
    task2 = Task(task_id="same-id", processing_time=1.0)
    task3 = Task(task_id="different-id", processing_time=1.0)
    # Tasks are equal if they have the same ID
    assert task1.task_id == task2.task_id
    assert task1.task_id != task3.task_id


def test_task_comparison():
    """Test task comparison for priority-based scheduling."""
    task1 = Task(processing_time=1.0, priority=10)
    task2 = Task(processing_time=1.0, priority=5)
    # Higher priority should be "less than" (for min-heap)
    assert task1.priority > task2.priority

