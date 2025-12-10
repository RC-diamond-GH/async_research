"""Task model for async simulation."""
import time
import uuid
from typing import Optional
import numpy as np


class Task:
    """Represents a task in the async system."""
    
    def __init__(
        self,
        processing_time: float,
        task_id: Optional[str] = None,
        creation_time: Optional[float] = None,
        priority: int = 0,
        estimated_processing_time: Optional[float] = None
    ):
        """
        Initialize a Task.
        
        Args:
            processing_time: Actual processing time for the task
            task_id: Unique identifier (auto-generated if None)
            creation_time: Task creation timestamp (current time if None)
            priority: Task priority (higher = more important)
            estimated_processing_time: Estimated processing time for SPT scheduling
        """
        self.task_id = task_id if task_id is not None else str(uuid.uuid4())
        self.creation_time = creation_time if creation_time is not None else time.time()
        self.processing_time = processing_time
        self.priority = priority
        self.estimated_processing_time = estimated_processing_time if estimated_processing_time is not None else processing_time


class TaskGenerator:
    """Generates tasks with specified arrival and service rate distributions."""
    
    def __init__(self, arrival_rate: float, service_rate: float, task_types: Optional[dict] = None):
        """
        Initialize a TaskGenerator.
        
        Args:
            arrival_rate: Average task arrival rate (λ) for Poisson process
            service_rate: Average service rate (μ) for exponential distribution
            task_types: Optional dict mapping task type names to priority/weight configs
        """
        self.arrival_rate = arrival_rate
        self.service_rate = service_rate
        self.task_types = task_types if task_types is not None else {}
        self._last_arrival_time = 0.0
    
    def generate_task(self, current_time: float, task_type: Optional[str] = None) -> Task:
        """
        Generate a new task.
        
        Args:
            current_time: Current simulation time
            task_type: Optional task type name (for priority-based scheduling)
        
        Returns:
            A new Task instance
        """
        # Generate processing time from exponential distribution
        # Mean = 1/μ, so we use np.random.exponential(1/service_rate)
        processing_time = np.random.exponential(1.0 / self.service_rate)
        
        # Get priority from task type if specified
        priority = 0
        if task_type and task_type in self.task_types:
            priority = self.task_types[task_type].get('priority', 0)
        
        return Task(
            processing_time=processing_time,
            creation_time=current_time,
            priority=priority,
            estimated_processing_time=processing_time  # For now, use actual time as estimate
        )
    
    def next_arrival_time(self, current_time: float) -> float:
        """
        Calculate the next task arrival time using Poisson process.
        
        Args:
            current_time: Current simulation time
        
        Returns:
            Next arrival time
        """
        # Inter-arrival time follows exponential distribution with rate λ
        inter_arrival = np.random.exponential(1.0 / self.arrival_rate)
        return current_time + inter_arrival

