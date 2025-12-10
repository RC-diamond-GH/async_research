"""Main entry point for async research project."""
from experiment import ExperimentConfig, run_experiment, generate_plot


def main():
    """Main function to run experiments and generate plots."""
    # Configure experiment
    config = ExperimentConfig(
        arrival_rate=10.0,
        service_rate=5.0,
        num_executors=2,
        load_range=(0.1, 0.9, 0.1),
        num_tasks=1000,
        simulation_time=1000.0
    )
    
    # Run experiments
    print("Running experiments...")
    results = run_experiment(config)
    
    # Generate plot
    print("Generating plot...")
    generate_plot(results, output_file="scheduling_comparison.png")
    
    print("Done! Plot saved to scheduling_comparison.png")


if __name__ == "__main__":
    main()
