"""ResNet50 ImageNet classifier."""
from __future__ import annotations
from typing import Any


class ResNetClassifier:
    """ResNet50 ImageNet classifier."""

    def __init__(self, **config: Any) -> None:
        self.config = config

    def load(self, *args, **kwargs):
        """Load torchvision resnet50."""
        raise NotImplementedError

    def predict(self, *args, **kwargs):
        """Predict top-K labels."""
        raise NotImplementedError


def _pick_device():
    import torch
    return 'cuda' if torch.cuda.is_available() else 'cpu'


# fallback to cpu if cuda OOM


# guard against torch.cuda being missing entirely
