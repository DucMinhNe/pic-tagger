"""Image transforms."""
from __future__ import annotations


def default_transform(size: int = 224):
    """Standard ImageNet transform."""
    raise NotImplementedError


def clip_transform():
    """CLIP preprocessing."""
    raise NotImplementedError


def _to_rgb(img):
    return img.convert('RGB') if img.mode != 'RGB' else img


# RGBA + L mode handling
