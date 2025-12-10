"""Experiment configuration and execution."""
from typing import Dict, List, Tuple, Any
import numpy as np
import matplotlib.pyplot as plt
from task import TaskGenerator
from simulator import run_simulation
from schedulers import fifo, spt, priority
from utils import calculate_system_load
from matplotlib import font_manager


class ExperimentConfig:
    """Configuration for running experiments."""
    
    def __init__(
        self,
        arrival_rate: float = 10.0,
        service_rate: float = 5.0,
        num_executors: int = 2,
        load_range: Tuple[float, float, float] = (0.1, 0.9, 0.1),
        num_tasks: int = 1000,
        simulation_time: float = 1000.0
    ):
        """
        Initialize experiment configuration.
        
        Args:
            arrival_rate: Base arrival rate (will be adjusted for different loads)
            service_rate: Service rate (μ)
            num_executors: Number of executor threads
            load_range: (min_load, max_load, step) tuple
            num_tasks: Number of tasks to generate per experiment
            simulation_time: Maximum simulation time
        """
        self.arrival_rate = arrival_rate
        self.service_rate = service_rate
        self.num_executors = num_executors
        self.load_range = load_range
        self.num_tasks = num_tasks
        self.simulation_time = simulation_time
    
    def validate(self) -> bool:
        """Validate configuration."""
        if self.service_rate <= 0 or self.num_executors <= 0:
            return False
        if self.load_range[0] < 0 or self.load_range[1] > 2.0:
            return False
        return True


def run_experiment(config: ExperimentConfig) -> Dict[str, Dict[float, float]]:
    """
    Run experiments with different schedulers and loads.
    
    Args:
        config: Experiment configuration
    
    Returns:
        Dictionary mapping scheduler names to {load: avg_wait_time} dictionaries
    """
    if not config.validate():
        raise ValueError("Invalid experiment configuration")
    
    results = {
        'fifo': {},
        'spt': {},
        'priority': {}
    }
    
    min_load, max_load, step = config.load_range
    loads = np.arange(min_load, max_load + step, step)
    
    for load in loads:
        # Calculate arrival rate for this load: λ = ρ * c * μ
        arrival_rate = load * config.num_executors * config.service_rate
        
        # Generate tasks
        generator = TaskGenerator(arrival_rate=arrival_rate, service_rate=config.service_rate)
        tasks = []
        current_time = 0.0
        for _ in range(config.num_tasks):
            task = generator.generate_task(current_time)
            tasks.append(task)
            current_time = generator.next_arrival_time(current_time)
        
        # Run with each scheduler
        for scheduler_name, scheduler_func in [('fifo', fifo), ('spt', spt), ('priority', priority)]:
            scheduler = scheduler_func()
            metrics = run_simulation(
                tasks=tasks.copy(),
                scheduler=scheduler,
                num_executors=config.num_executors,
                simulation_time=config.simulation_time
            )
            results[scheduler_name][load] = metrics['average_wait_time']
    
    return results

def generate_plot(
    results: Dict[str, Dict[float, float]],
    output_file: str = "scheduling_comparison.png",
    title: str = "Comparison of Average Task Wait Time under Different Scheduling Strategies"
) -> None:
    """
    Generate comparison plot for different scheduling strategies.
    
    Args:
        results: Results from run_experiment
        output_file: Output file path
        title: Plot title
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Extract data for each scheduler
    schedulers = ['fifo', 'spt', 'priority']
    colors = {'fifo': 'blue', 'spt': 'green', 'priority': 'red'}
    labels = {'fifo': 'FIFO', 'spt': 'SPT', 'priority': 'Priority'}
    
    for scheduler_name in schedulers:
        if scheduler_name in results:
            loads = sorted(results[scheduler_name].keys())
            wait_times = [results[scheduler_name][load] for load in loads]
            ax.plot(loads, wait_times, color=colors[scheduler_name], label=labels[scheduler_name], marker='o')
    
    ax.set_xlabel('System Load ρ')
    ax.set_ylabel('Average Task Wait Time')
    ax.set_title(title)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

