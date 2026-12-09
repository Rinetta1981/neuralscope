"""Core neural communication components for NeuralScope."""

from dataclasses import dataclass

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F


COLORS = ("red", "blue", "green", "yellow")

SHAPES = ("circle", "square", "triangle", "diamond")

AUDIENCES = {
    0: "knows_color",
    1: "knows_shape",
    2: "knows_neither"
}


@dataclass(frozen=True)
class ExperimentConfig:
    """Configuration for a neural communication experiment."""

    message_dim: int = 2
    hidden_dim: int = 32
    training_steps: int = 500
    learning_rate: float = 0.01
    training_noise: float = 0.15
    training_repeats: int = 8


def generate_dataset(n_samples=6000, seed=42):
    """Generate a balanced object-audience dataset."""

    if n_samples < 48 or n_samples % 48 != 0:
        raise ValueError(
            "n_samples must be a positive multiple of 48."
        )

    rng = np.random.default_rng(seed)
    records = []

    for color_id in range(4):
        for shape_id in range(4):
            for audience_id in AUDIENCES:
                for _ in range(n_samples // 48):

                    records.append({
                        "color_id": color_id,
                        "shape_id": shape_id,
                        "audience_id": audience_id,
                        "color": COLORS[color_id],
                        "shape": SHAPES[shape_id],
                        "audience": AUDIENCES[audience_id],
                        "target_id": color_id * 4 + shape_id
                    })

    dataset = pd.DataFrame(records)

    indices = rng.permutation(len(dataset))

    return dataset.iloc[indices].reset_index(drop=True)


def encode_dataset(df):
    """Convert experimental observations into tensors."""

    color_ids = torch.tensor(
        df["color_id"].values, dtype=torch.long
    )

    shape_ids = torch.tensor(
        df["shape_id"].values, dtype=torch.long
    )

    audience_ids = torch.tensor(
        df["audience_id"].values, dtype=torch.long
    )

    targets = torch.tensor(
        df["target_id"].values, dtype=torch.long
    )

    color_vectors = F.one_hot(color_ids, 4).float()
    shape_vectors = F.one_hot(shape_ids, 4).float()

    objects = torch.cat(
        [color_vectors, shape_vectors], dim=1
    )

    audiences = F.one_hot(audience_ids, 3).float()

    knowledge = torch.zeros(len(df), 8)

    knows_color = audience_ids == 0
    knows_shape = audience_ids == 1

    knowledge[knows_color, :4] = (
        color_vectors[knows_color]
    )

    knowledge[knows_shape, 4:] = (
        shape_vectors[knows_shape]
    )

    return objects, audiences, knowledge, targets


def build_experimental_tensors(seed=42):
    """Return all 48 unique object-audience combinations."""

    dataset = generate_dataset(48, seed=seed)

    dataset = dataset.sort_values(
        ["target_id", "audience_id"]
    ).reset_index(drop=True)

    return encode_dataset(dataset)


class Sender(nn.Module):
    """Encode an object into a learned latent message."""

    def __init__(
        self,
        audience_aware=True,
        config=None
    ):

        super().__init__()

        config = config or ExperimentConfig()

        self.audience_aware = audience_aware

        self.network = nn.Sequential(
            nn.Linear(11, config.hidden_dim),
            nn.ReLU(),
            nn.Linear(
                config.hidden_dim,
                config.message_dim
            ),
            nn.Tanh()
        )

    def forward(self, objects, audiences):

        if not self.audience_aware:
            audiences = torch.zeros_like(audiences)

        inputs = torch.cat(
            [objects, audiences], dim=1
        )

        return self.network(inputs)


class Receiver(nn.Module):
    """Interpret messages using existing recipient knowledge."""

    def __init__(self, config=None):

        super().__init__()

        config = config or ExperimentConfig()

        self.network = nn.Sequential(
            nn.Linear(
                config.message_dim + 8,
                config.hidden_dim
            ),
            nn.ReLU(),
            nn.Linear(config.hidden_dim, 16)
        )

    def forward(self, messages, knowledge):

        inputs = torch.cat(
            [messages, knowledge], dim=1
        )

        return self.network(inputs)


def train_agents(
    audience_aware=True,
    seed=42,
    config=None,
    tensors=None
):
    """Jointly train a sender and receiver under noise."""

    config = config or ExperimentConfig()

    if tensors is None:
        tensors = build_experimental_tensors()

    x, a, k, y = tensors

    torch.manual_seed(seed)

    sender = Sender(audience_aware, config)
    receiver = Receiver(config)

    optimizer = torch.optim.Adam(
        list(sender.parameters()) +
        list(receiver.parameters()),
        lr=config.learning_rate
    )

    loss_function = nn.CrossEntropyLoss()
    history = []

    train_x = x.repeat(config.training_repeats, 1)
    train_a = a.repeat(config.training_repeats, 1)
    train_k = k.repeat(config.training_repeats, 1)
    train_y = y.repeat(config.training_repeats)

    for _ in range(config.training_steps):

        optimizer.zero_grad()

        messages = sender(train_x, train_a)

        noise = (
            torch.randn_like(messages) *
            config.training_noise
        )

        predictions = receiver(
            messages + noise,
            train_k
        )

        loss = loss_function(predictions, train_y)

        loss.backward()
        optimizer.step()

        history.append(loss.item())

    return sender, receiver, history
