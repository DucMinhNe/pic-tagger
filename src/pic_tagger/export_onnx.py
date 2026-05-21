"""ONNX export."""
from __future__ import annotations


def export_resnet(out: str):
    """Export ResNet to ONNX."""
    raise NotImplementedError


_DYNAMIC = {'input': {0: 'batch'}, 'output': {0: 'batch'}}


# opset 17 seems to work
