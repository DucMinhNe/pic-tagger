"""Fine-tune classifier head."""
from __future__ import annotations


def train(dataset, epochs: int = 3):
    """Fine-tune the head."""
    raise NotImplementedError


def _load_dataset(path):
    pass  # TODO: implement ImageFolder loader


# tried Adam, switching to SGD


# parking this -- need labelled data
