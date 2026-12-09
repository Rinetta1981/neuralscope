"""Verify parity between the archived notebook and Python package."""

import ast
import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F

import neuralscope as ns


ROOT = Path(__file__).resolve().parents[1]

NOTEBOOK = (
    ROOT
    / "notebooks"
    / "NeuralScope_v0.1_COMPLETE"
    / "NeuralScope_01_02.ipynb"
)


def load_reference_implementation():
    """Extract the original research definitions."""

    notebook = json.loads(
        NOTEBOOK.read_text(encoding="utf-8")
    )

    namespace = {
        "np": np,
        "pd": pd,
        "torch": torch,
        "nn": nn,
        "F": F,
        "__name__": "notebook_reference"
    }

    constants = {
        "COLORS",
        "SHAPES",
        "AUDIENCES",
        "MESSAGE_DIM",
        "HIDDEN_DIM",
        "TRAINING_STEPS",
        "LEARNING_RATE",
        "TRAIN_NOISE"
    }

    definitions = {
        "generate_dataset",
        "encode_dataset",
        "Sender",
        "Receiver",
        "train_agents"
    }

    seen = set()

    for cell in notebook["cells"]:

        if cell["cell_type"] != "code":
            continue

        source = "".join(cell["source"])

        if source in seen:
            continue

        seen.add(source)

        tree = ast.parse(source)

        for node in tree.body:

            selected = False

            if isinstance(node, ast.Assign):

                selected = any(
                    isinstance(target, ast.Name)
                    and target.id in constants
                    for target in node.targets
                )

            elif isinstance(
                node, (ast.FunctionDef, ast.ClassDef)
            ):

                selected = node.name in definitions

            if selected:

                module = ast.Module(
                    body=[node],
                    type_ignores=[]
                )

                exec(
                    compile(
                        module,
                        "<archived_notebook>",
                        "exec"
                    ),
                    namespace
                )

    required = constants | definitions

    missing = required - set(namespace)

    if missing:
        raise RuntimeError(
            f"Missing reference definitions: {missing}"
        )

    # Reconstruct the notebook's training tensors.
    dataset = namespace["generate_dataset"]()

    dataset = (
        dataset
        .drop_duplicates(
            ["target_id", "audience_id"]
        )
        .sort_values(
            ["target_id", "audience_id"]
        )
        .reset_index(drop=True)
    )

    tensors = namespace["encode_dataset"](dataset)

    for name, tensor in zip(
        ["x", "a", "k", "y"], tensors
    ):
        namespace[name] = tensor

    return namespace


class TestNotebookParity(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        torch.set_num_threads(1)

        cls.reference = (
            load_reference_implementation()
        )

    def test_dataset_parity(self):
        """Both implementations generate identical datasets."""

        original = self.reference[
            "generate_dataset"
        ]()

        modular = ns.generate_dataset()

        pd.testing.assert_frame_equal(
            original,
            modular
        )

    def test_tensor_parity(self):
        """All four training tensors must match."""

        original = tuple(
            self.reference[name]
            for name in ["x", "a", "k", "y"]
        )

        modular = ns.build_experimental_tensors()

        for reference_tensor, package_tensor in zip(
            original, modular
        ):

            torch.testing.assert_close(
                reference_tensor,
                package_tensor,
                rtol=0,
                atol=0
            )

    def compare_training(self, audience_aware, seed):
        """Compare full training runs under matched settings."""

        original_sender, original_receiver, original_loss = (
            self.reference["train_agents"](
                audience_aware=audience_aware,
                seed=seed
            )
        )

        package_sender, package_receiver, package_loss = (
            ns.train_agents(
                audience_aware=audience_aware,
                seed=seed
            )
        )

        # Compare all 500 training loss values.
        np.testing.assert_array_equal(
            original_loss,
            package_loss
        )

        # Compare every trained neural network parameter.
        for original_model, package_model in [
            (original_sender, package_sender),
            (original_receiver, package_receiver)
        ]:

            original_state = original_model.state_dict()
            package_state = package_model.state_dict()

            self.assertEqual(
                set(original_state),
                set(package_state)
            )

            for name in original_state:

                torch.testing.assert_close(
                    original_state[name],
                    package_state[name],
                    rtol=0,
                    atol=0
                )

        x, a, k, y = ns.build_experimental_tensors()

        with torch.no_grad():

            original_messages = original_sender(x, a)
            package_messages = package_sender(x, a)

            torch.testing.assert_close(
                original_messages,
                package_messages,
                rtol=0,
                atol=0
            )

            original_logits = original_receiver(
                original_messages, k
            )

            package_logits = package_receiver(
                package_messages, k
            )

            torch.testing.assert_close(
                original_logits,
                package_logits,
                rtol=0,
                atol=0
            )

    def test_audience_aware_pilot_parity(self):
        self.compare_training(True, 42)

    def test_audience_blind_pilot_parity(self):
        self.compare_training(False, 42)

    def test_audience_aware_replication_parity(self):
        self.compare_training(True, 100)

    def test_audience_blind_replication_parity(self):
        self.compare_training(False, 100)


if __name__ == "__main__":
    unittest.main()
