"""Unit tests for NeuralScope's core components."""

import unittest
import math

import torch

from neuralscope import (
    ExperimentConfig,
    Sender,
    Receiver,
    generate_dataset,
    encode_dataset,
    build_experimental_tensors,
    train_agents,
)


class TestNeuralScope(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)

    def test_dataset_size(self):
        dataset = generate_dataset()

        self.assertEqual(len(dataset), 6000)

    def test_unique_objects(self):
        dataset = generate_dataset()

        self.assertEqual(
            dataset["target_id"].nunique(), 16
        )

    def test_balanced_audiences(self):
        dataset = generate_dataset()

        counts = dataset["audience_id"].value_counts()

        self.assertTrue((counts == 2000).all())

    def test_invalid_dataset_size(self):
        with self.assertRaises(ValueError):
            generate_dataset(50)

    def test_tensor_dimensions(self):
        x, a, k, y = build_experimental_tensors()

        self.assertEqual(tuple(x.shape), (48, 8))
        self.assertEqual(tuple(a.shape), (48, 3))
        self.assertEqual(tuple(k.shape), (48, 8))
        self.assertEqual(tuple(y.shape), (48,))

    def test_receiver_knowledge(self):
        x, a, k, y = build_experimental_tensors()

        ids = a.argmax(dim=1)

        # Receivers knowing colour receive colour only.
        self.assertTrue(torch.equal(
            k[ids == 0, :4],
            x[ids == 0, :4]
        ))

        self.assertTrue(
            torch.all(k[ids == 0, 4:] == 0)
        )

        # Receivers knowing shape receive shape only.
        self.assertTrue(torch.equal(
            k[ids == 1, 4:],
            x[ids == 1, 4:]
        ))

        self.assertTrue(
            torch.all(k[ids == 1, :4] == 0)
        )

        # Uninformed receivers receive no object features.
        self.assertTrue(
            torch.all(k[ids == 2] == 0)
        )

    def test_sender_dimensions(self):
        x, a, k, y = build_experimental_tensors()

        sender = Sender()

        messages = sender(x, a)

        self.assertEqual(
            tuple(messages.shape), (48, 2)
        )

    def test_message_range(self):
        x, a, k, y = build_experimental_tensors()

        messages = Sender()(x, a)

        self.assertTrue(
            torch.all(messages >= -1)
        )

        self.assertTrue(
            torch.all(messages <= 1)
        )

    def test_blind_sender_invariance(self):
        x, a, k, y = build_experimental_tensors()

        sender = Sender(audience_aware=False)

        original = sender(x, a)

        altered = sender(
            x, torch.roll(a, shifts=1, dims=1)
        )

        torch.testing.assert_close(
            original, altered, rtol=0, atol=0
        )

    def test_receiver_dimensions(self):
        x, a, k, y = build_experimental_tensors()

        messages = Sender()(x, a)

        predictions = Receiver()(messages, k)

        self.assertEqual(
            tuple(predictions.shape), (48, 16)
        )

    def test_custom_message_dimension(self):
        config = ExperimentConfig(message_dim=4)

        x, a, k, y = build_experimental_tensors()

        sender = Sender(config=config)
        receiver = Receiver(config=config)

        messages = sender(x, a)
        predictions = receiver(messages, k)

        self.assertEqual(
            tuple(messages.shape), (48, 4)
        )

        self.assertEqual(
            tuple(predictions.shape), (48, 16)
        )

    def test_training_smoke(self):
        config = ExperimentConfig(training_steps=10)

        sender, receiver, history = train_agents(
            seed=42,
            config=config
        )

        self.assertEqual(len(history), 10)

        self.assertTrue(
            all(math.isfinite(v) for v in history)
        )

    def test_training_reproducibility(self):
        config = ExperimentConfig(training_steps=10)

        s1, r1, h1 = train_agents(
            seed=42,
            config=config
        )

        s2, r2, h2 = train_agents(
            seed=42,
            config=config
        )

        self.assertEqual(h1, h2)

        for p1, p2 in zip(
            s1.parameters(), s2.parameters()
        ):
            torch.testing.assert_close(
                p1, p2, rtol=0, atol=0
            )

        for p1, p2 in zip(
            r1.parameters(), r2.parameters()
        ):
            torch.testing.assert_close(
                p1, p2, rtol=0, atol=0
            )


if __name__ == "__main__":
    unittest.main()
