"""Event loop simulator for async system."""
from typing import List, Dict, Any, Optional
from task import Task
from schedulers import FIFOScheduler, SPTScheduler, PriorityScheduler
from metrics import MetricsCollector, calculate_average_wait_time


class EventLoopSimulator:
    """Simulates an event loop with epoll_wait-like behavior."""
    
    def __init__(self, scheduler, num_executors: int = 1):
        """
        Initialize event loop simulator.
        
        Args:
            scheduler: Scheduler instance (FIFO, SPT, or Priority)
            num_executors: Number of executor threads
        """
        self.scheduler = scheduler
        self.num_executors = num_executors
        self.executors = [None] * num_executors  # Track which task each executor is running
        self.current_time = 0.0
        self.completed_tasks = []
        self.metrics = MetricsCollector()
    
    def add_task(self, task: Task):
        """Add a task to the ready queue (simulating epoll_wait returning ready handles)."""
        self.scheduler.schedule(task)
    
    def get_ready_tasks(self, current_time: float) -> List[Task]:
        """
        Get tasks that are ready to be processed (simulating epoll_wait).
        
        Args:
            current_time: Current simulation time
        
        Returns:
            List of ready tasks
        """
        # In a real system, this would be the result of epoll_wait
        # For simulation, we check which tasks have arrived
        ready = []
        # This is simplified - in real implementation, we'd check task arrival times
        return ready
    
    def process_tasks(self, time_step: float = 0.1):
        """
        Process tasks for one time step.
        
        Args:
            time_step: Time step for simulation
        """
        # Update executor states
        for i in range(self.num_executors):
            if self.executors[i] is not None:
                task, start_time = self.executors[i]
                elapsed = self.current_time - start_time
                if elapsed >= task.processing_time:
                    # Task completed
                    wait_time = start_time - task.creation_time
                    self.metrics.record_wait_time(wait_time)
                    self.completed_tasks.append(task)
                    self.executors[i] = None
        
        # Assign new tasks to free executors
        for i in range(self.num_executors):
            if self.executors[i] is None:
                next_task = self.scheduler.get_next()
                if next_task is not None:
                    self.executors[i] = (next_task, self.current_time)
        
        self.current_time += time_step
    
    def simulate_until_completion(self, max_time: float = 1000.0, time_step: float = 0.1):
        """
        Simulate until all tasks are completed or max_time is reached.
        
        Args:
            max_time: Maximum simulation time
            time_step: Time step for simulation
        """
        while self.current_time < max_time:
            # Check if all tasks are done
            if all(executor is None for executor in self.executors) and self.scheduler.get_next() is None:
                break
            self.process_tasks(time_step)


def run_simulation(
    tasks: List[Task],
    scheduler,
    num_executors: int = 1,
    simulation_time: float = 100.0,
    time_step: float = 0.1
) -> Dict[str, Any]:
    """
    Run a simulation with given tasks and scheduler.
    
    Args:
        tasks: List of tasks to simulate
        scheduler: Scheduler instance
        num_executors: Number of executor threads
        simulation_time: Maximum simulation time
        time_step: Time step for simulation
    
    Returns:
        Dictionary with metrics (average_wait_time, throughput, etc.)
    """
    simulator = EventLoopSimulator(scheduler=scheduler, num_executors=num_executors)
    
    # Sort tasks by creation time
    sorted_tasks = sorted(tasks, key=lambda t: t.creation_time)
    
    # Simulate event loop
    task_index = 0
    while simulator.current_time < simulation_time:
        # Add tasks that have arrived
        while task_index < len(sorted_tasks) and sorted_tasks[task_index].creation_time <= simulator.current_time:
            simulator.add_task(sorted_tasks[task_index])
            task_index += 1
        
        # Process tasks
        simulator.process_tasks(time_step)
        
        # Check if all tasks are done
        if task_index >= len(sorted_tasks):
            if all(executor is None for executor in simulator.executors) and simulator.scheduler.get_next() is None:
                break
    
    # Calculate metrics
    wait_times = simulator.metrics.get_all_metrics()['wait_times']
    avg_wait_time = calculate_average_wait_time(wait_times)
    throughput = len(simulator.completed_tasks) / simulator.current_time if simulator.current_time > 0 else 0.0
    
    return {
        'average_wait_time': avg_wait_time,
        'throughput': throughput,
        'num_completed': len(simulator.completed_tasks),
        'simulation_time': simulator.current_time
    }

