"""Zero-shot tagger using CLIP."""
from __future__ import annotations
from typing import Any


class ClipTagger:
    """Zero-shot tagger using CLIP."""

    def __init__(self, **config: Any) -> None:
        self.config = config

    def load(self, *args, **kwargs):
        """Load CLIP weights."""
        raise NotImplementedError

    def tag(self, *args, **kwargs):
        """Tag an image with a label set."""
        raise NotImplementedError


_DEFAULT_LABELS = ['cat', 'dog', 'car', 'tree', 'sky', 'water', 'food', 'person']


# always coerce to RGB before encode
