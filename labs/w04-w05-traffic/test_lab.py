from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from model import TrafficCNN, evaluate, load_model, save_model, train_epoch


class W04(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(2)
        torch.manual_seed(101)
        self.device = torch.device("cpu")
        self.batches = DataLoader(TensorDataset(torch.rand(5, 3, 32, 32),
                                               torch.tensor([0, 1, 2, 3, 4])), batch_size=3)
        self.criterion = nn.CrossEntropyLoss()

    def test_t1_shape(self):
        self.assertEqual(TrafficCNN()(torch.rand(2, 3, 32, 32)).shape, (2, 43))

    def test_t2_updates(self):
        model = TrafficCNN().eval()
        old = [p.detach().clone() for p in model.parameters()]
        optimizer = torch.optim.SGD(model.parameters(), lr=0.05)
        loss, accuracy = train_epoch(model, self.batches, optimizer, self.criterion, self.device)
        self.assertTrue(model.training)
        self.assertTrue(any(not torch.equal(before, after) for before, after in zip(old, model.parameters())))
        self.assertTrue(0 <= accuracy <= 1 and 0 < loss < 100)

    def test_t3_metrics(self):
        class Probe(nn.Module):
            def forward(self, images):
                if self.training or torch.is_grad_enabled():
                    raise AssertionError("Evaluate in eval mode with no gradients.")
                return torch.tensor([[2., 0.]]).expand(len(images), -1)

        examples = TensorDataset(torch.zeros(5, 1), torch.tensor([0, 0, 0, 1, 1]))
        loss, accuracy = evaluate(Probe(), DataLoader(examples, batch_size=3), self.criterion, self.device)
        expected = self.criterion(torch.tensor([[2., 0.]]).expand(5, -1), examples.tensors[1])
        self.assertAlmostEqual(loss, expected.item(), places=6)
        self.assertAlmostEqual(accuracy, 0.6)

    def test_t4_restore(self):
        model = TrafficCNN().eval()
        images, _ = next(iter(self.batches))
        with TemporaryDirectory() as temporary:
            path = Path(temporary) / "model.pt"
            save_model(model, path)
            restored = load_model(path, self.device).eval()
            torch.testing.assert_close(model(images), restored(images))


if __name__ == "__main__":
    unittest.main()
