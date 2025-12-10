"""Tests for schedulers module."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from schedulers import FIFOScheduler, SPTScheduler, PriorityScheduler
from task import Task


def test_fifo_init():
    """Test FIFOScheduler initialization."""
    scheduler = FIFOScheduler()
    assert scheduler is not None


def test_fifo_schedule_with_single_task():
    """Test FIFO scheduling with a single task."""
    scheduler = FIFOScheduler()
    task = Task(processing_time=1.0)
    scheduler.schedule(task)
    assert scheduler.get_next() == task


def test_fifo_schedule_maintains_order():
    """Test that FIFO maintains task order."""
    scheduler = FIFOScheduler()
    task1 = Task(processing_time=1.0)
    task2 = Task(processing_time=2.0)
    task3 = Task(processing_time=3.0)
    scheduler.schedule(task1)
    scheduler.schedule(task2)
    scheduler.schedule(task3)
    assert scheduler.get_next() == task1
    assert scheduler.get_next() == task2
    assert scheduler.get_next() == task3


def test_fifo_empty_queue_returns_none():
    """Test that empty FIFO queue returns None."""
    scheduler = FIFOScheduler()
    assert scheduler.get_next() is None


def test_spt_init():
    """Test SPTScheduler initialization."""
    scheduler = SPTScheduler()
    assert scheduler is not None


def test_spt_schedule_orders_by_processing_time():
    """Test that SPT orders tasks by estimated processing time."""
    scheduler = SPTScheduler()
    task1 = Task(processing_time=3.0, estimated_processing_time=3.0)
    task2 = Task(processing_time=1.0, estimated_processing_time=1.0)
    task3 = Task(processing_time=2.0, estimated_processing_time=2.0)
    scheduler.schedule(task1)
    scheduler.schedule(task2)
    scheduler.schedule(task3)
    # Should return shortest first
    assert scheduler.get_next() == task2
    assert scheduler.get_next() == task3
    assert scheduler.get_next() == task1


def test_priority_init():
    """Test PriorityScheduler initialization."""
    scheduler = PriorityScheduler()
    assert scheduler is not None


def test_priority_schedule_orders_by_priority():
    """Test that Priority orders tasks by priority."""
    scheduler = PriorityScheduler()
    task1 = Task(processing_time=1.0, priority=5)
    task2 = Task(processing_time=1.0, priority=10)
    task3 = Task(processing_time=1.0, priority=1)
    scheduler.schedule(task1)
    scheduler.schedule(task2)
    scheduler.schedule(task3)
    # Should return highest priority first
    assert scheduler.get_next() == task2
    assert scheduler.get_next() == task1
    assert scheduler.get_next() == task3

