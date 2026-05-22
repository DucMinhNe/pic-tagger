"""Base model wrapper."""
from __future__ import annotations
from typing import Any


class BaseModel:
    """Base model wrapper."""

    def __init__(self, **config: Any) -> None:
        self.config = config

    def load(self, *args, **kwargs):
        """Load weights."""
        raise NotImplementedError

    def predict(self, *args, **kwargs):
        """Predict labels for a tensor."""
        raise NotImplementedError
