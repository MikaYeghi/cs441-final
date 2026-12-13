# CS 441 Final Project - Architectural Style Classification

## Project Overview
Given a photo of a building, classify its architectural style. 8 styles: Gothic, Romanesque, Baroque, Neoclassical,
Georgian / Colonial Revival, Victorian, Art Deco, Brutalism.

The training set is small (10 Wikimedia Commons images per style, see [data/SOURCES.md](data/SOURCES.md)).
The test set consists of my own photos (phone gallery, Champaign-Urbana campus), not taken from any ML dataset.

Models compared:
1. **knn-color**: k-nearest neighbors on HSV color histograms (baseline).
2. **knn-sift**: k-nearest neighbors on SIFT bag-of-words features (baseline).
3. **clip-probe**: logistic regression on frozen CLIP ViT-B/32 image embeddings (proposed approach).
4. **clip-zeroshot**: zero-shot CLIP with text prompts such as "a photo of a Gothic building." (no training images).

## Installation

First, clone the repository:
```
git clone git@github.com:MikaYeghi/cs441-final.git
cd cs441-final
```

Then create the Python environment:
```
python -m venv .venv
source .venv/bin/activate
pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
pip install -r requirements.txt
```
The CLIP weights (~580 MB) are downloaded automatically into `.cache/open_clip` on the first run.

## Data

```
data
├── train
│   ├── gothic
│   │   ├── 01.jpg
│   │   └── ...
│   └── ...                 # one folder per style
├── test                    # my own photos, same folder structure as train
├── train_manifest.csv      # source, author and license of every training image
└── SOURCES.md
```
Folder names must match `STYLES` in [utils.py](utils.py).

## Usage

1. Train all models. Hyperparameters (k for kNN, C for the linear probe) are selected with 5-fold cross-validation on the training images:
```
python train.py
```
2. Evaluate on the test photos (metrics, confusion matrices, and per-image predictions are saved to `results/`):
```
python inference.py                  # ordinary test set (data/test)
python inference.py colonial-test    # red-brick buildings that are not Georgian/Colonial Revival (data/colonial-test)
```
To classify a single photo, set `IMAGE_PATH` in `inference.py`.

3. Training-size study (1, 3, 5, 10 images per class, 5 random subsets each, plotted against zero-shot CLIP):
```
python study.py
```

4. Visualize the CLIP image features of the training and test photos (PCA and t-SNE), saved to `results/clip_features.png`:
```
python features.py
```

## Files
- `train.py`, `inference.py`, `study.py`, `features.py`: the stages above. Configs are at the top of each `main()`.
- `utils.py`: style list, prompt templates, model loading/saving, metrics, cross-validation, plots.
- `model_zoo/KNN.py`: color histogram and SIFT bag-of-words features, kNN classifier.
- `model_zoo/CLIP.py`: frozen CLIP encoder, linear probe, zero-shot classifier.
- `dataset/dataset.py`: `StyleDataset`, reads `data/<split>/<style>/*.jpg`.
