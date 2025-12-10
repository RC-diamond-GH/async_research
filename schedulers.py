"""Scheduling strategies for async system."""
from typing import Optional, List
from collections import deque
import heapq
from task import Task


class FIFOScheduler:
    """First-In-First-Out scheduler."""
    
    def __init__(self):
        """Initialize FIFO scheduler."""
        self._queue = deque()
    
    def schedule(self, task: Task):
        """Add a task to the queue."""
        self._queue.append(task)
    
    def get_next(self) -> Optional[Task]:
        """Get the next task (FIFO order)."""
        if not self._queue:
            return None
        return self._queue.popleft()


class SPTScheduler:
    """Shortest Processing Time First scheduler."""
    
    def __init__(self):
        """Initialize SPT scheduler."""
        self._heap = []
    
    def schedule(self, task: Task):
        """Add a task to the priority queue (by estimated processing time)."""
        # Use min-heap: (estimated_time, task_id, task)
        heapq.heappush(self._heap, (task.estimated_processing_time, task.task_id, task))
    
    def get_next(self) -> Optional[Task]:
        """Get the next task (shortest estimated time first)."""
        if not self._heap:
            return None
        _, _, task = heapq.heappop(self._heap)
        return task


class PriorityScheduler:
    """Priority-based scheduler with starvation prevention."""
    
    def __init__(self, weights: Optional[dict] = None):
        """
        Initialize Priority scheduler.
        
        Args:
            weights: Optional dict mapping priority levels to weights
        """
        self._heap = []
        self._weights = weights if weights is not None else {}
        self._task_counts = {}  # Track tasks per priority for starvation prevention
    
    def schedule(self, task: Task):
        """Add a task to the priority queue."""
        # Use max-heap (negate priority): (-priority, task_id, task)
        # Higher priority = more negative = comes first in min-heap
        heapq.heappush(self._heap, (-task.priority, task.task_id, task))
        self._task_counts[task.priority] = self._task_counts.get(task.priority, 0) + 1
    
    def get_next(self) -> Optional[Task]:
        """Get the next task (highest priority first, with starvation prevention)."""
        if not self._heap:
            return None
        
        # Simple implementation: just return highest priority
        # TODO: Add starvation prevention logic
        _, _, task = heapq.heappop(self._heap)
        self._task_counts[task.priority] = self._task_counts.get(task.priority, 1) - 1
        return task


def fifo() -> FIFOScheduler:
    """Factory function for FIFO scheduler."""
    return FIFOScheduler()


def spt() -> SPTScheduler:
    """Factory function for SPT scheduler."""
    return SPTScheduler()


def priority(weights: Optional[dict] = None) -> PriorityScheduler:
    """Factory function for Priority scheduler."""
    return PriorityScheduler(weights=weights)

