# CS 441 Final Project

Working hypothesis (from the practice pitch, to be confirmed): classify a building photo's
architectural style (e.g. brutalism, baroque, Victorian, Gothic, classical) with very little
training data. Baseline: SIFT features + nearest neighbors. Main approach: pretrained CLIP
image features + nearest neighbors / zero-shot / linear probe.

## Layout
- `data/train/<style>/*.jpg`  few-shot training images (3-5 per style)
- `data/test/<style>/*.jpg`   hand-curated test images (own photos + web), not from an existing ML dataset
- `dataset/`, `model_zoo/`  Dataset and model classes; top-level scripts (`train.py`, `inference.py`, `utils.py`) per STYLE.md
- `notebooks/`  exploration and report figures
- `results/`    metrics, confusion matrices (git-ignored)

## Setup
```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
```
