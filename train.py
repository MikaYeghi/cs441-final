"""
This script is used to train the models on the training images.
Hyperparameters (k for kNN, C for the CLIP linear probe) are selected with k-fold cross-validation on the training data,
then each model is refit on all training images and saved to `saved_models/`.
"""

import os
import random
import numpy as np
import pandas as pd
from pprint import pprint
from dataset import StyleDataset
from utils import STYLES, load_model, save_model, needs_encoder, cross_validate
from model_zoo import CLIPEncoder

from logger import get_logger
logger = get_logger("Train logger")

def run_checks(train_dir: str):
    """
    Function for running some basic checks before proceeding to training.
    """
    assert os.path.exists(train_dir), f"Training data not found: {train_dir}"
    for style in STYLES:
        assert os.path.exists(os.path.join(train_dir, style)), f"Style directory not found: {os.path.join(train_dir, style)}"

def main():
    # Configs
    TRAIN_DIR = "data/train"                                # directory with the training images (one folder per style)
    MODELS_DIR = "saved_models"                             # directory for storing trained models
    RESULTS_DIR = "results"                                 # directory for storing the cross-validation results
    MODELS = ['knn-color', 'knn-sift', 'clip-probe', 'clip-zeroshot'] # models to train
    HYPERPARAMS = {                                         # hyperparameter name and candidate values selected by cross-validation
        'knn-color': ('k', [1, 3, 5, 7]),
        'knn-sift': ('k', [1, 3, 5, 7]),
        'clip-probe': ('C', [0.1, 1.0, 10.0, 100.0]),
    }
    AUGMENTATIONS = {                                       # number of augmented copies added per training image (training only, never at test time)
        'knn-color': 10,
        'knn-sift': 10,
        'clip-probe': 10,
    }
    N_FOLDS = 5                                             # number of cross-validation folds
    CLIP_MODEL = 'ViT-B-32-quickgelu'                       # open_clip architecture
    CLIP_PRETRAINED = 'openai'                              # open_clip pretrained weights tag
    RANDOM_SEED = 42                                        # random seed for reproducibility
    DEVICE = 'cuda:0'                                       # one of ['cpu', 'cuda:0']

    # Run some checks
    run_checks(TRAIN_DIR)
    random.seed(RANDOM_SEED)
    np.random.seed(RANDOM_SEED)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # Load the data
    train_data = StyleDataset(TRAIN_DIR, STYLES, verbose=True)
    image_paths, labels = train_data.get_image_paths(), train_data.get_labels()

    # Initialize the frozen CLIP encoder (shared by the CLIP models)
    encoder = CLIPEncoder(CLIP_MODEL, CLIP_PRETRAINED, device=DEVICE) if needs_encoder(MODELS) else None

    cv_results = []
    for model_name in MODELS:
        print("=" * 20 + f" {model_name} " + "=" * 20)

        # Select the hyperparameter with cross-validation
        params = {'n_augmentations': AUGMENTATIONS[model_name]} if model_name in AUGMENTATIONS else {}
        if model_name in HYPERPARAMS:
            param_name, param_values = HYPERPARAMS[model_name]
            scores = cross_validate(model_name, param_name, param_values, image_paths, labels, n_folds=N_FOLDS, seed=RANDOM_SEED, encoder=encoder, fixed_params=params)
            best_value = max(scores, key=scores.get)
            params[param_name] = best_value
            for value, score in scores.items():
                cv_results.append({"model": model_name, "param": param_name, "value": value, "cv_top1": score})
            logger.info(f"Cross-validation top-1 accuracy per {param_name}: { {v: f'{round(100 * s, 2)}%' for v, s in scores.items()} }")
            logger.info(f"Selected {param_name}={best_value} ({round(100 * scores[best_value], 2)}%)")
        else:
            # Models without hyperparameters (zero-shot CLIP) do not learn from the training images,
            # so their accuracy on all training images equals their mean accuracy over the validation folds
            model = load_model(model_name, encoder=encoder)
            proba = model.predict_proba(image_paths)
            score = np.mean(proba.argmax(axis=1) == np.array(labels))
            cv_results.append({"model": model_name, "param": "-", "value": "-", "cv_top1": score})
            logger.info(f"Top-1 accuracy on the training images: {round(100 * score, 2)}%")

        # Refit on all training images and save
        model = load_model(model_name, encoder=encoder, **params)
        model.fit(image_paths, labels)
        save_path = save_model(model, model_name, params, MODELS_DIR)
        logger.info(f"Saved {model_name} to {save_path}")

    # Save the cross-validation results
    cv_results = pd.DataFrame(cv_results)
    cv_results.to_csv(os.path.join(RESULTS_DIR, "cv_results.csv"), index=False)
    pprint(cv_results)

if __name__ == "__main__":
    main()
