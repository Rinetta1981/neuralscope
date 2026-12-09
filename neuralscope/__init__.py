"""NeuralScope: sociolinguistic interpretability of neural agents."""

from .core import (
    AUDIENCES,
    COLORS,
    SHAPES,
    ExperimentConfig,
    Sender,
    Receiver,
    generate_dataset,
    encode_dataset,
    build_experimental_tensors,
    train_agents,
)

__version__ = "0.1.0"

__all__ = [
    "AUDIENCES",
    "COLORS",
    "SHAPES",
    "ExperimentConfig",
    "Sender",
    "Receiver",
    "generate_dataset",
    "encode_dataset",
    "build_experimental_tensors",
    "train_agents",
]
