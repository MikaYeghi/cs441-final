"""
This script visualizes the image features extracted by CLIP's (frozen) image encoder.
The training and test photos are embedded with CLIP and projected to 2D in two ways:
PCA, and t-SNE applied to the first principal components (PCA is used to denoise the features before t-SNE).
Every point is colored by its style; training images are circles and test photos are stars.
"""

import os
import numpy as np
from matplotlib import pyplot as plt
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from dataset import StyleDataset
from utils import STYLES, STYLE_NAMES
from model_zoo import CLIPEncoder

from logger import get_logger
logger = get_logger("Features logger")

def run_checks(data_dirs: dict):
    """
    Function for running some basic checks before proceeding.
    """
    for split, data_dir in data_dirs.items():
        assert os.path.exists(data_dir), f"{split} data not found: {data_dir}"

def plot_projection(ax, points: np.ndarray, labels: np.ndarray, splits: np.ndarray, title: str):
    """
    Function that draws a 2D projection of the features, colored by style, with a different marker for every split.
    """
    markers = {"train": 'o', "test": '*'}
    sizes = {"train": 30, "test": 120}
    colors = plt.cm.tab10(np.arange(len(STYLES)))
    for split in markers:
        for category in range(len(STYLES)):
            mask = (labels == category) & (splits == split)
            ax.scatter(points[mask, 0], points[mask, 1], color=colors[category], marker=markers[split], s=sizes[split],
                       edgecolors='k', linewidths=0.4, alpha=0.85, label=STYLE_NAMES[category] if split == "train" else None)
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(True)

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

    # Project to 2D: PCA, and t-SNE on the first PCA_DIM principal components
    pca = PCA(n_components=PCA_DIM, random_state=RANDOM_SEED).fit(features)
    pca_features = pca.transform(features)
    logger.info(f"Variance explained by the first 2 / {PCA_DIM} principal components: {round(100 * float(pca.explained_variance_ratio_[:2].sum()), 1)}% / {round(100 * float(pca.explained_variance_ratio_.sum()), 1)}%")
    tsne_features = TSNE(n_components=2, perplexity=PERPLEXITY, init='pca', random_state=RANDOM_SEED).fit_transform(pca_features)

    # Plot both projections
    fig, axes = plt.subplots(1, 2, figsize=(15, 6.5))
    plot_projection(axes[0], pca_features[:, :2], labels, splits, f"PCA (first 2 components, {round(100 * float(pca.explained_variance_ratio_[:2].sum()), 1)}% of the variance)")
    plot_projection(axes[1], tsne_features, labels, splits, f"t-SNE (on the first {PCA_DIM} principal components)")
    axes[1].legend(loc='center left', bbox_to_anchor=(1.01, 0.5), title="Style (circles: train, stars: test)")
    fig.suptitle("CLIP image features")
    plt.tight_layout()
    save_path = os.path.join(RESULTS_DIR, "clip_features.png")
    plt.savefig(save_path)
    plt.close('all')
    logger.info(f"Saved the plot to {save_path}")

if __name__ == "__main__":
    main()
