"""
This script visualizes the image features extracted by CLIP's (frozen) image encoder.
The training and test photos are embedded with CLIP and projected to 2D in two ways:
PCA, and t-SNE applied to the first principal components (PCA is used to denoise the features before t-SNE).
Every point is colored by its style; training images are circles and test photos are stars.
"""

import os
import numpy as np
from dataset import StyleDataset
from utils import STYLES, plot_features
from model_zoo import CLIPEncoder

from logger import get_logger
logger = get_logger("Features logger")

def run_checks(data_dirs: dict):
    """
    Function for running some basic checks before proceeding.
    """
    for split, data_dir in data_dirs.items():
        assert os.path.exists(data_dir), f"{split} data not found: {data_dir}"

def main():
    # Configs
    DATA_DIRS = {"train": "data/train", "test": "data/test"} # photos to embed (one folder per style)
    RESULTS_DIR = "results"                                 # directory for storing the plot
    PCA_DIM = 50                                            # number of principal components passed to t-SNE
    PERPLEXITY = 30                                         # t-SNE perplexity (must be smaller than the number of photos)
    CLIP_MODEL = 'ViT-B-32-quickgelu'                       # open_clip architecture (must match train.py)
    CLIP_PRETRAINED = 'openai'                              # open_clip pretrained weights tag (must match train.py)
    RANDOM_SEED = 42                                        # seed for t-SNE
    DEVICE = 'cuda:0'                                       # one of ['cpu', 'cuda:0']

    # Run some checks
    run_checks(DATA_DIRS)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Load the data (original photos only, no augmentations)
    image_paths, labels, splits = [], [], []
    for split, data_dir in DATA_DIRS.items():
        data = StyleDataset(data_dir, STYLES)
        image_paths += data.get_image_paths()
        labels += data.get_labels()
        splits += [split] * len(data)
    labels, splits = np.array(labels), np.array(splits)
    logger.info(f"Embedding {len(image_paths)} photos with CLIP")

    # Extract the CLIP image features (L2-normalized)
    encoder = CLIPEncoder(CLIP_MODEL, CLIP_PRETRAINED, device=DEVICE)
    features = encoder.encode_images(image_paths)

    # Project to 2D (PCA, and t-SNE on the first PCA_DIM principal components) and plot
    save_path = os.path.join(RESULTS_DIR, "clip_features.png")
    plot_features(features, labels, splits, PCA_DIM, PERPLEXITY, RANDOM_SEED, save_path)
    logger.info(f"Saved the plot to {save_path}")

if __name__ == "__main__":
    main()
