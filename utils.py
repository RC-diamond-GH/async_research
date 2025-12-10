"""Utility functions for the async research project."""


def calculate_system_load(arrival_rate: float, service_rate: float, num_executors: int) -> float:
    """
    Calculate system load (utilization) ρ.
    
    Formula: ρ = λ / (c * μ)
    where:
        λ (lambda) = arrival rate
        μ (mu) = service rate
        c = number of executors
    
    Args:
        arrival_rate: Average task arrival rate (λ)
        service_rate: Average task service rate (μ)
        num_executors: Number of executor threads (c)
    
    Returns:
        System load (ρ), a dimensionless value between 0 and potentially > 1
    """
    if num_executors == 0 or service_rate == 0:
        return 0.0
    return arrival_rate / (num_executors * service_rate)

