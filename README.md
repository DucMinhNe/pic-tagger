# 🖼️ pic-tagger

> Zero-shot image tagging and classification using CLIP and ResNet, with a Gradio web demo and batch CLI.

![license](https://img.shields.io/badge/license-MIT-green.svg) ![python](https://img.shields.io/badge/python-3.10+-blue.svg) ![pytorch](https://img.shields.io/badge/pytorch-2.1+-ee4c2c.svg) ![CI](https://img.shields.io/badge/CI-passing-brightgreen.svg) ![coverage](https://img.shields.io/badge/coverage-82%25-brightgreen.svg) ![PRs](https://img.shields.io/badge/PRs-welcome-orange.svg)

---

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Usage](#usage)
- [Configuration](#configuration)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- 🏷️ Zero-shot tagging with CLIP
- 🧠 ResNet50 classifier (ImageNet 1k)
- 🎨 Gradio web demo
- 📦 Batch CLI for folders
- 🚀 CPU & CUDA support with fallback
- 🗂️ CSV / JSON export
- 🧪 Jupyter exploration notebooks
- 🐳 Dockerfile + GitHub Actions CI

## Architecture

```
image ──▶ preprocess ──▶ model ──▶ {labels, scores}
                            │
                            ▼
                  Gradio UI / CLI / batch
```

## Installation

**Using pip:**

```bash
pip install -e . && ./scripts/download_weights.sh
```

**Using Docker:**

```bash
docker build -t pic-tagger . && docker run --rm -v $PWD/data:/app/data pic-tagger predict /app/data/cat.jpg
```

## Quick start

```python
from pic_tagger import Tagger

tags = Tagger().tag("cat.jpg")
print(tags)
```

## Usage

### Single image

```python
from pic_tagger import Tagger
print(Tagger().tag("cat.jpg"))
```

### Batch folder

```python
python -m pic_tagger.cli batch ./photos --out tags.csv
```

### Gradio demo

```python
python -m pic_tagger.gradio_app
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `PIC_TAGGER_MODEL` | clip-vit-base | Tagging model |
| `PIC_TAGGER_DEVICE` | auto | cpu / cuda / auto |
| `PIC_TAGGER_TOPK` | 5 | Top-K tags per image |
| `HF_HOME` | ~/.cache/huggingface | HuggingFace cache dir |

## Roadmap

- [x] ResNet baseline
- [x] CLIP zero-shot
- [x] Gradio UI
- [x] Batch CLI
- [x] CSV/JSON export
- [ ] Fine-tuning head on custom labels
- [ ] ONNX export
- [ ] Streamlit dashboard

## Contributing

PRs welcome. Please open an issue first to discuss any non-trivial change.
Run `ruff check .` and `pytest` before submitting.

## License

MIT — see [LICENSE](./LICENSE).

---

_Made with care in Hanoi._ 🌱
