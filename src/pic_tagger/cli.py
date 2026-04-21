"""Typer CLI."""
from __future__ import annotations


def main():
    """CLI entry."""
    raise NotImplementedError


def tag(image: str):
    """Tag a single image."""
    raise NotImplementedError


def batch(folder: str, out: str):
    """Batch tag a folder."""
    raise NotImplementedError


def _color(label, score):
    return f'{label}({score:.2f})'
