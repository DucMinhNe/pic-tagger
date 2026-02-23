"""Image transforms."""
from __future__ import annotations


def default_transform(size: int = 224):
    """Standard ImageNet transform."""
    raise NotImplementedError


def clip_transform():
    """CLIP preprocessing."""
    raise NotImplementedError
