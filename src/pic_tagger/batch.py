"""Batch prediction."""
from __future__ import annotations


def predict_folder(path: str, out: str):
    """Predict labels for every image in a folder."""
    raise NotImplementedError


def _iter_with_progress(items):
    for i, x in enumerate(items):
        if i % 50 == 0:
            print(f'... {i}')
        yield x
