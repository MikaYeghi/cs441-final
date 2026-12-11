"""
This script runs the training-size study: every trainable model is fit on 1, 3, 5, ... training images per class
(several random subsets each) and evaluated on the test photos. Zero-shot CLIP is drawn as a reference line.
Hyperparameters are taken from the models saved by train.py (cross-validation is not possible with 1 image per class).
"""

import os
import numpy as np
import pandas as pd
from tqdm import tqdm
from pprint import pprint
from matplotlib import pyplot as plt
from dataset import StyleDataset
from utils import STYLES, load_model, load_params, needs_encoder, compute_metrics
from model_zoo import CLIPEncoder

from logger import get_logger
logger = get_logger("Study logger")

def run_checks(train_dir: str, test_dir: str):
    """
    Function for running some basic checks before proceeding.
    """
    assert os.path.exists(train_dir), f"Training data not found: {train_dir}"
    assert os.path.exists(test_dir), f"Test data not found: {test_dir}"

def plot_study(results: pd.DataFrame, zeroshot_metrics: dict, metric: str, save_path: str):
    """
    Function that plots the mean (+/- std over the random subsets) of a metric against the number of training images per class.
    """
    plt.figure()
    for model_name, model_results in results.groupby("model"):
        summary = model_results.groupby("n_per_class")[metric].agg(['mean', 'std']).reset_index()
        plt.errorbar(summary["n_per_class"], 100 * summary["mean"], yerr=100 * summary["std"].fillna(0), marker='o', capsize=3, label=model_name)
    if zeroshot_metrics:
        plt.axhline(100 * zeroshot_metrics[metric], color='k', linestyle='--', label="clip-zeroshot")
    plt.axhline(100 / len(STYLES), color='gray', linestyle=':', label="chance")
    plt.xscale('log')
    plt.minorticks_off()
    n_values = sorted(results["n_per_class"].unique())
    plt.xticks(n_values, [str(n) for n in n_values])
    plt.xlabel("Training images per class")
    plt.ylabel(f"{metric} (%)")
    plt.title("Performance vs. training set size")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close('all')

def main():
    # Configs
    TRAIN_DIR = "data/train"                                # directory with the training images (one folder per style)
    TEST_DIR = "data/test"                                  # directory with the test photos (one folder per style)
    MODELS_DIR = "saved_models"                             # directory of models trained by train.py (only their hyperparameters are used)
    RESULTS_DIR = "results"                                 # directory for storing the study results
    MODELS = ['knn-color', 'knn-sift', 'clip-probe']        # trainable models to include in the study
    N_PER_CLASS = [1, 3, 5, 10]                             # training set sizes (images per class)
    N_SEEDS = 5                                             # number of random subsets per training set size
    INCLUDE_ZEROSHOT = True                                 # one of [True, False]
    CLIP_MODEL = 'ViT-B-32-quickgelu'                       # open_clip architecture
    CLIP_PRETRAINED = 'openai'                              # open_clip pretrained weights tag
    DEVICE = 'cuda:0'                                       # one of ['cpu', 'cuda:0']

    # Run some checks
    run_checks(TRAIN_DIR, TEST_DIR)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Load the data
    train_data = StyleDataset(TRAIN_DIR, STYLES, verbose=True)
    test_data = StyleDataset(TEST_DIR, STYLES, verbose=True)
    assert len(test_data) > 0, f"No test images found in {TEST_DIR}"
    test_paths = test_data.get_image_paths()
    gt = np.array(test_data.get_labels())

    # Initialize the frozen CLIP encoder
    encoder = CLIPEncoder(CLIP_MODEL, CLIP_PRETRAINED, device=DEVICE) if needs_encoder(MODELS) or INCLUDE_ZEROSHOT else None

    # Zero-shot reference
    zeroshot_metrics = None
    if INCLUDE_ZEROSHOT:
        zeroshot = load_model('clip-zeroshot', encoder=encoder)
        zeroshot_metrics = compute_metrics(gt, zeroshot.predict_proba(test_paths))
        logger.info(f"Zero-shot CLIP top-1 accuracy: {round(100 * zeroshot_metrics['top1'], 2)}%")

    # Run the study
    results = []
    for model_name in MODELS:
        params = load_params(model_name, MODELS_DIR)     # NOTE: empty (default hyperparameters) if train.py has not been run
        logger.info(f"{model_name}: using {params if params else 'default hyperparameters'}")
        for n in N_PER_CLASS:
            n_seeds = 1 if n >= max(train_data.label_dist().values()) else N_SEEDS # NOTE: using all images gives the same subset for every seed
            for seed in tqdm(range(n_seeds), desc=f"{model_name}, {n} per class"):
                subset = train_data.subsample(n, seed=seed)
                model_params = dict(params)
                if 'k' in model_params:
                    model_params['k'] = min(model_params['k'], n) # NOTE: k cannot exceed the number of images per class in a sensible way
                model = load_model(model_name, encoder=encoder, **model_params)
                model.fit(subset.get_image_paths(), subset.get_labels())
                metrics = compute_metrics(gt, model.predict_proba(test_paths))
                results.append({"model": model_name, "n_per_class": n, "seed": seed, **metrics})

    # Save the results
    results = pd.DataFrame(results)
    results.to_csv(os.path.join(RESULTS_DIR, "study_results.csv"), index=False)
    pprint(results.groupby(["model", "n_per_class"])[["top1", "top2", "macro_f1"]].mean().round(4))
    for metric in ["top1", "top2", "macro_f1"]:
        plot_study(results, zeroshot_metrics, metric, os.path.join(RESULTS_DIR, f"study_{metric}.png"))
    logger.info(f"Saved the study results and plots to {RESULTS_DIR}")

if __name__ == "__main__":
    main()
