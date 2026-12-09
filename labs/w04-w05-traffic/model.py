"""Core student exercises. Metrics are (mean_loss, accuracy_fraction)."""

import torch
from torch import nn


class TrafficCNN(nn.Module):
    def __init__(self, num_classes=43):
        super().__init__()
        # Suggested path: [B,3,32,32] → [B,16,16,16] → [B,32,8,8] → [B,43].
        raise NotImplementedError("W04-T1: declare convolution and classifier layers")

    def forward(self, images):
        raise NotImplementedError("W04-T1: produce logits without softmax")


def train_epoch(model, batches, optimizer, criterion, device):
    """Train one epoch. Weight each batch loss by its number of examples."""
    raise NotImplementedError("W04-T2: training mode, gradients and optimizer updates")


def evaluate(model, batches, criterion, device):
    """Evaluate one epoch. Return loss and accuracy without updating weights."""
    raise NotImplementedError("W04-T3: evaluation mode and gradient-free metrics")


def save_model(model, path):
    """Save state_dict to path; the output folder is provided by the caller."""
    raise NotImplementedError("W04-T4: save the learned parameters")


def load_model(path, device):
    """Restore a new TrafficCNN instance from its saved state_dict."""
    raise NotImplementedError("W04-T4: load weights onto the requested device")
