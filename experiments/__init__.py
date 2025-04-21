"""
Initialization file for the experiments package.
"""
from experiments.confirmation_bias import ConfirmationBiasExperiment

# Registry of available experiments
EXPERIMENTS = {
    "2-4-6": ConfirmationBiasExperiment
}

def get_experiment(name):
    """
    Get an experiment instance by name.
    
    Args:
        name (str): Name of the experiment to retrieve
        
    Returns:
        Experiment: The experiment instance
        
    Raises:
        ValueError: If experiment name is not found
    """
    if name not in EXPERIMENTS:
        raise ValueError(f"Experiment '{name}' not found. Available: {list(EXPERIMENTS.keys())}")
    
    return EXPERIMENTS[name]() 