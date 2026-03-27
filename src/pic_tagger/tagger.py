"""High-level tagging API."""
from __future__ import annotations
from typing import Any


class Tagger:
    """High-level tagging API."""

    def __init__(self, **config: Any) -> None:
        self.config = config

    def tag(self, *args, **kwargs):
        """Tag a single image."""
        raise NotImplementedError

    def tag_batch(self, *args, **kwargs):
        """Tag many images."""
        raise NotImplementedError


def _topk(scores, k):
    return sorted(scores.items(), key=lambda x: -x[1])[:k]
