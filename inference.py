"""
This script is used to evaluate the trained models on the test photos.
It prints top-1/top-2 accuracy, macro-F1 and the per-class report, and saves confusion matrices and per-image predictions to `results/`.
If VISUALIZE is True, it also saves one figure per test photo with the prediction of every model to `results/predictions/`.
If PLOT_FEATURES is True, it also plots the CLIP image features of the training and test photos (PCA and t-SNE) to `results/clip_features.png`.
If IMAGE_PATH is set, it instead prints the top-2 styles predicted for that single image.
The test set is chosen with a command-line argument, e.g.:
    python inference.py test            # ordinary test data (data/test)
    python inference.py colonial-test   # red-brick buildings that are not Georgian/Colonial Revival (data/colonial-test)
"""

import os
import argparse
import numpy as np
import pandas as pd
from pprint import pprint
from dataset import StyleDataset
from utils import STYLES, load_trained_model, needs_encoder, compute_metrics, get_report, plot_confmat, plot_metrics, is_champaign, plot_predictions, plot_features
from model_zoo import CLIPEncoder

from logger import get_logger
logger = get_logger("Inference logger")

def run_checks(test_dir: str, models_dir: str, models: list, image_path: str, visualize: bool, manifest_path: str):
    """
    Function for running some basic checks before proceeding to inference.
    """
    if image_path:
        assert os.path.exists(image_path), f"Image not found: {image_path}"
    else:
        assert os.path.exists(test_dir), f"Test data not found: {test_dir}"
        if visualize:
            assert os.path.exists(manifest_path), f"Test manifest not found: {manifest_path}"
    for model_name in models:
        ckpt_path = os.path.join(models_dir, model_name + ".pkl")
        assert os.path.exists(ckpt_path), f"Checkpoint not found: {ckpt_path}. Run train.py first."

def predict_image(models: dict, image_path: str):
    """
    Function that prints the top-2 predicted styles of a single image for every model.
    """
    for model_name, model in models.items():
        proba = model.predict_proba([image_path])[0]
        top2 = proba.argsort()[::-1][:2]
        print(f"{model_name}: " + " | ".join(f"{STYLES[c]} ({round(100 * proba[c], 1)}%)" for c in top2))

def visualize_predictions(image_paths: list, gt: np.ndarray, all_proba: dict, manifest_path: str, save_dir: str):
    """
    Function that saves one figure per test photo with the top-1 prediction of every model (in its best setting).
    """
    os.makedirs(save_dir, exist_ok=True)
    manifest = pd.read_csv(manifest_path).set_index("filename") # filename is "<style>/<image>", e.g. "gothic/01.jpg"
    for i, image_path in enumerate(image_paths):
        key = "/".join(os.path.normpath(image_path).split(os.sep)[-2:])
        building, location = manifest.loc[key, "building"], manifest.loc[key, "location"]
        predictions = {model_name: (proba[i].argmax(), proba[i].max()) for model_name, proba in all_proba.items()}
        save_path = os.path.join(save_dir, key.replace("/", "_").rsplit(".", 1)[0] + ".png")
        plot_predictions(image_path, gt[i], predictions, building, is_champaign(location), save_path)
    logger.info(f"Saved {len(image_paths)} prediction figures to {save_dir}")

def main():
    # Parse the arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("test_set", nargs='?', default="test", help="name of the test set folder under data/, e.g. 'test' or 'colonial-test'")
    args = parser.parse_args()

    # Configs
    TEST_DIR = os.path.join("data", args.test_set)          # directory with the test photos (one folder per style)
    MODELS_DIR = "saved_models"                             # directory of trained models
    RESULTS_DIR = "results" if args.test_set == "test" else os.path.join("results", args.test_set) # directory for storing the metrics, confusion matrices and predictions
    MODELS = ['knn-color', 'knn-sift', 'clip-probe', 'clip-zeroshot'] # models to evaluate
    VISUALIZE = True                                        # whether to save one figure per test photo with the prediction of every model
    MANIFEST_PATH = f"data/{args.test_set}_manifest.csv"                  # test manifest with the building name and location of every photo (used for VISUALIZE)
    PLOT_FEATURES = True                                    # whether to plot the CLIP image features of the training and test photos (PCA and t-SNE)
    TRAIN_DIR = "data/train"                                # directory with the training images (used for PLOT_FEATURES)
    PCA_DIM = 50                                            # number of principal components passed to t-SNE (used for PLOT_FEATURES)
    PERPLEXITY = 30                                         # t-SNE perplexity, must be smaller than the number of photos (used for PLOT_FEATURES)
    RANDOM_SEED = 42                                        # seed for PCA and t-SNE (used for PLOT_FEATURES)
    IMAGE_PATH = None                                       # either None (evaluate on TEST_DIR), or the path of a single image to classify
    CLIP_MODEL = 'ViT-B-32-quickgelu'                       # open_clip architecture (must match train.py)
    CLIP_PRETRAINED = 'openai'                              # open_clip pretrained weights tag (must match train.py)
    DEVICE = 'cuda:0'                                       # one of ['cpu', 'cuda:0']

    # Run some checks
    run_checks(TEST_DIR, MODELS_DIR, MODELS, IMAGE_PATH, VISUALIZE, MANIFEST_PATH)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Load the models
    encoder = CLIPEncoder(CLIP_MODEL, CLIP_PRETRAINED, device=DEVICE) if (needs_encoder(MODELS) or PLOT_FEATURES) else None
    models = {model_name: load_trained_model(model_name, MODELS_DIR, encoder=encoder)[0] for model_name in MODELS}

    # Classify a single image
    if IMAGE_PATH:
        predict_image(models, IMAGE_PATH)
        return

    # Load the test data
    test_data = StyleDataset(TEST_DIR, STYLES, verbose=True)
    assert len(test_data) > 0, f"No test images found in {TEST_DIR}"
    image_paths = test_data.get_image_paths()
    gt = np.array(test_data.get_labels())

    # Evaluate every model
    all_metrics = []
    all_proba = {}
    for model_name, model in models.items():
        print("=" * 20 + f" {model_name} " + "=" * 20)
        proba = model.predict_proba(image_paths)
        all_proba[model_name] = proba

        # Print the metrics
        metrics = compute_metrics(gt, proba)
        print(f"Top-1 accuracy: {round(100 * metrics['top1'], 2)}% | Top-2 accuracy: {round(100 * metrics['top2'], 2)}% | Macro-averaged F1 score: {round(100 * metrics['macro_f1'], 2)}%")
        print(get_report(gt, proba))
        all_metrics.append({"model": model_name, **metrics})

        # Save the confusion matrix
        plot_confmat(gt, proba, f"{model_name} (top-1: {round(100 * metrics['top1'], 1)}%)", os.path.join(RESULTS_DIR, f"confmat_{model_name}.png"))

        # Save the per-image predictions (useful for the error analysis)
        top2 = proba.argsort(axis=1)[:, ::-1][:, :2]
        pd.DataFrame({
            "image_path": image_paths,
            "true": [STYLES[c] for c in gt],
            "pred_1": [STYLES[c] for c in top2[:, 0]],
            "pred_2": [STYLES[c] for c in top2[:, 1]],
            "confidence": proba.max(axis=1).round(4),
            "correct": top2[:, 0] == gt
        }).to_csv(os.path.join(RESULTS_DIR, f"predictions_{model_name}.csv"), index=False)

    # Save the summary
    all_metrics = pd.DataFrame(all_metrics)
    all_metrics.to_csv(os.path.join(RESULTS_DIR, "test_metrics.csv"), index=False)
    plot_metrics(all_metrics, f"{'Test set' if args.test_set == 'test' else args.test_set} ({len(test_data)} photos)", os.path.join(RESULTS_DIR, "test_metrics.png"))
    pprint(all_metrics.round(4))

    # Visualize the predictions of every model for each test photo
    if VISUALIZE:
        visualize_predictions(image_paths, gt, all_proba, MANIFEST_PATH, os.path.join(RESULTS_DIR, "predictions"))

    # Plot the CLIP image features of the training and test photos (original photos only, no augmentations)
    if PLOT_FEATURES:
        train_data = StyleDataset(TRAIN_DIR, STYLES)
        features = encoder.encode_images(train_data.get_image_paths() + image_paths)
        labels = np.concatenate([train_data.get_labels(), gt])
        splits = np.array(["train"] * len(train_data) + ["test"] * len(image_paths))
        plot_features(features, labels, splits, PCA_DIM, PERPLEXITY, RANDOM_SEED, os.path.join(RESULTS_DIR, "clip_features.png"))

if __name__ == "__main__":
    main()
