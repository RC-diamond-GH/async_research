"""Metrics collection and calculation for async simulation."""
from typing import List, Dict, Any


class MetricsCollector:
    """Collects performance metrics during simulation."""
    
    def __init__(self):
        """Initialize metrics collector."""
        self.wait_times: List[float] = []
        self.completion_times: List[float] = []
    
    def record_wait_time(self, wait_time: float):
        """Record a task wait time."""
        self.wait_times.append(wait_time)
    
    def record_completion_time(self, completion_time: float):
        """Record a task completion time."""
        self.completion_times.append(completion_time)
    
    def get_all_metrics(self) -> Dict[str, Any]:
        """Get all collected metrics."""
        return {
            'wait_times': self.wait_times.copy(),
            'completion_times': self.completion_times.copy()
        }
    
    def reset(self):
        """Reset all metrics."""
        self.wait_times.clear()
        self.completion_times.clear()


def calculate_average_wait_time(wait_times: List[float]) -> float:
    """
    Calculate average wait time.
    
    Args:
        wait_times: List of wait times
    
    Returns:
        Average wait time, or 0.0 if list is empty
    """
    if not wait_times:
        return 0.0
    return sum(wait_times) / len(wait_times)


def calculate_throughput(num_completed: int, time_window: float) -> float:
    """
    Calculate system throughput.
    
    Args:
        num_completed: Number of completed tasks
        time_window: Time window for completion
    
    Returns:
        Throughput (tasks per unit time), or 0.0 if time_window is 0
    """
    if time_window == 0.0:
        return 0.0
    return num_completed / time_window

