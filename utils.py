import os
import pickle
import numpy as np
import pandas as pd
import seaborn as sn
from PIL import Image
from matplotlib import pyplot as plt
from sklearn.model_selection import StratifiedKFold
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from sklearn.metrics import accuracy_score, f1_score, top_k_accuracy_score, confusion_matrix, classification_report

from model_zoo import KNN, CLIPEncoder, CLIPLinearProbe, CLIPZeroShot

from logger import get_logger
logger = get_logger("Utils logger")

# Styles (folder names under data/<split>/) and the names used in the zero-shot CLIP prompts
STYLES = ['gothic', 'romanesque', 'baroque', 'neoclassical', 'georgian_colonial_revival', 'victorian', 'art_deco', 'brutalism']
STYLE_NAMES = ['Gothic', 'Romanesque', 'Baroque', 'Neoclassical', 'Georgian or Colonial Revival', 'Victorian', 'Art Deco', 'Brutalist']

# Prompt templates for zero-shot CLIP. The text embeddings of all templates are averaged for each style.
PROMPT_TEMPLATES = [
    "a photo of a {} building.",
    "a photo of {} architecture.",
    "a building in the {} style.",
    "an example of {} architecture.",
]

def load_model(model_name: str, encoder: CLIPEncoder = None, **params):
    """
    Function that initializes an (untrained) model by name.
    One of ['knn-color', 'knn-sift', 'clip-probe', 'clip-zeroshot'].
    """
    n_classes = len(STYLES)
    if model_name == 'knn-color':
        model = KNN(n_classes, feature='color', **params)
    elif model_name == 'knn-sift':
        model = KNN(n_classes, feature='sift', **params)
    elif model_name == 'clip-probe':
        model = CLIPLinearProbe(n_classes, encoder, **params)
    elif model_name == 'clip-zeroshot':
        model = CLIPZeroShot(n_classes, encoder, STYLE_NAMES, PROMPT_TEMPLATES)
    else:
        raise NotImplementedError(f"Unknown model: {model_name}")
    return model

def save_model(model, model_name: str, params: dict, models_dir: str):
    """
    Function for saving a trained model.
    """
    os.makedirs(models_dir, exist_ok=True)
    checkpoint = {
        "model_name": model_name,
        "params": params,
        "state_dict": model.state_dict()
    }
    save_path = os.path.join(models_dir, model_name + ".pkl")
    with open(save_path, "wb") as f:
        pickle.dump(checkpoint, f)
    return save_path

def load_trained_model(model_name: str, models_dir: str, encoder: CLIPEncoder = None):
    """
    Function for loading a model saved by train.py.
    """
    ckpt_path = os.path.join(models_dir, model_name + ".pkl")
    assert os.path.exists(ckpt_path), f"Checkpoint not found: {ckpt_path}. Run train.py first."
    with open(ckpt_path, "rb") as f:
        checkpoint = pickle.load(f)
    model = load_model(model_name, encoder=encoder, **checkpoint["params"])
    model.load_state_dict(checkpoint["state_dict"])
    return model, checkpoint["params"]

def load_params(model_name: str, models_dir: str) -> dict:
    """
    Function that returns the hyperparameters selected by train.py, or an empty dict if the model has not been trained.
    """
    ckpt_path = os.path.join(models_dir, model_name + ".pkl")
    if not os.path.exists(ckpt_path):
        return {}
    with open(ckpt_path, "rb") as f:
        return pickle.load(f)["params"]

def needs_encoder(model_names: list) -> bool:
    return any(model_name.startswith("clip") for model_name in model_names)

def compute_metrics(gt: np.ndarray, proba: np.ndarray) -> dict:
    """
    Function that computes top-1 accuracy, top-2 accuracy and macro-averaged F1.
    """
    preds = proba.argmax(axis=1)
    labels = list(range(len(STYLES)))
    return {
        "top1": accuracy_score(gt, preds),
        "top2": top_k_accuracy_score(gt, proba, k=2, labels=labels),
        "macro_f1": f1_score(gt, preds, labels=labels, average='macro', zero_division=0)
    }

def get_report(gt: np.ndarray, proba: np.ndarray) -> str:
    """
    Function that returns the per-class precision/recall/F1 report.
    """
    return classification_report(gt, proba.argmax(axis=1), labels=list(range(len(STYLES))), target_names=STYLES, zero_division=0)

def cross_validate(model_name: str, param_name: str, param_values: list, image_paths: list, labels: list, n_folds: int = 5, seed: int = 42, encoder: CLIPEncoder = None, fixed_params: dict = {}) -> dict:
    """
    Function that selects a hyperparameter with stratified k-fold cross-validation on the training data.
    Returns the mean validation top-1 accuracy of every value.
    fixed_params (e.g. the number of augmentations) are passed to the model unchanged.
    NOTE: augmented copies are created inside model.fit(), so they always stay in the same fold as their source image.
    """
    image_paths = np.array(image_paths)
    labels = np.array(labels)
    n_folds = min(n_folds, np.bincount(labels).min()) # NOTE: each class needs at least one image per fold
    skf = StratifiedKFold(n_splits=n_folds, shuffle=True, random_state=seed)

    scores = {value: [] for value in param_values}
    for train_idx, val_idx in skf.split(image_paths, labels):
        model = load_model(model_name, encoder=encoder, **fixed_params, **{param_name: param_values[0]})
        model.fit(list(image_paths[train_idx]), list(labels[train_idx]))
        for value in param_values:
            setattr(model, param_name, value)
            if param_name != 'k':                       # NOTE: k only affects prediction, so kNN does not need to be refit
                model.fit(list(image_paths[train_idx]), list(labels[train_idx]))
            proba = model.predict_proba(list(image_paths[val_idx]))
            scores[value].append(accuracy_score(labels[val_idx], proba.argmax(axis=1)))

    return {value: np.mean(fold_scores) for value, fold_scores in scores.items()}

def plot_confmat(gt: np.ndarray, proba: np.ndarray, title: str, save_path: str):
    """
    Function that plots the row-normalized confusion matrix.
    """
    confmat = confusion_matrix(gt, proba.argmax(axis=1), labels=list(range(len(STYLES))), normalize='true')
    confmat = pd.DataFrame(confmat, index=STYLES, columns=STYLES)
    plt.figure(figsize=(9, 7.5))
    sn.heatmap(confmat, annot=True, fmt=".2f", cmap="Blues", vmin=0, vmax=1)
    plt.xlabel("Predicted style")
    plt.ylabel("True style")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close('all')

def plot_metrics(all_metrics: pd.DataFrame, title: str, save_path: str):
    """
    Function that plots top-1/top-2 accuracy and macro-F1 of every model as grouped bars.
    """
    x = np.arange(len(all_metrics))
    width = 0.27
    plt.figure(figsize=(8, 4.5))
    for i, (metric, name) in enumerate([("top1", "Top-1"), ("top2", "Top-2"), ("macro_f1", "Macro-F1")]):
        bars = plt.bar(x + (i - 1) * width, 100 * all_metrics[metric], width, label=name)
        plt.bar_label(bars, fmt="%.0f", fontsize=8)
    plt.axhline(100 / len(STYLES), color='gray', linestyle=':', label="chance")
    plt.xticks(x, all_metrics["model"])
    plt.ylabel("%")
    plt.ylim(0, 105)
    plt.title(title)
    plt.grid(True, axis='y')
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close('all')

def is_champaign(location: str) -> bool:
    """
    Function that checks whether a test photo was taken in Champaign-Urbana, based on its location in the test manifest.
    """
    return any(city in location for city in ["Champaign", "Urbana"])

def plot_predictions(image_path: str, true_label: int, predictions: dict, building: str, champaign: bool, save_path: str):
    """
    Function that plots a test photo together with the top-1 prediction of every model.
    predictions: {model_name: (predicted label, confidence)}. Correct predictions are green, incorrect ones are red.
    """
    image = Image.open(image_path).convert('RGB')
    image.thumbnail((800, 800))
    fig, (ax_image, ax_text) = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={'width_ratios': [1.6, 1]})

    # Photo
    ax_image.imshow(image)
    ax_image.axis('off')
    ax_image.set_title(building, fontsize=11)

    # Ground truth, location and predictions
    ax_text.axis('off')
    ax_text.text(0, 0.95, f"True style: {STYLE_NAMES[true_label]}", fontsize=12, fontweight='bold', va='top')
    ax_text.text(0, 0.86, "Champaign" if champaign else "Not Champaign", fontsize=11, va='top',
                 color='tab:blue' if champaign else 'gray', fontstyle='italic')
    for i, (model_name, (pred, confidence)) in enumerate(predictions.items()):
        y = 0.70 - i * 0.15
        color = 'green' if pred == true_label else 'red'
        ax_text.text(0, y, model_name, fontsize=11, va='top')
        ax_text.text(0, y - 0.06, f"{STYLE_NAMES[pred]} ({round(100 * confidence)}%)", fontsize=12, va='top', color=color, fontweight='bold')

    plt.tight_layout()
    plt.savefig(save_path, dpi=100)
    plt.close('all')

def plot_projection(ax, points: np.ndarray, labels: np.ndarray, splits: np.ndarray, title: str):
    """
    Function that draws a 2D projection of the features, colored by style. Training images are circles, test photos are stars.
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

def plot_features(features: np.ndarray, labels: np.ndarray, splits: np.ndarray, pca_dim: int, perplexity: float, seed: int, save_path: str):
    """
    Function that projects the (CLIP) features to 2D in two ways and plots them side by side:
    PCA, and t-SNE applied to the first pca_dim principal components (PCA is used to denoise the features before t-SNE).
    """
    pca = PCA(n_components=pca_dim, random_state=seed).fit(features)
    pca_features = pca.transform(features)
    variance_2d = round(100 * float(pca.explained_variance_ratio_[:2].sum()), 1)
    logger.info(f"Variance explained by the first 2 / {pca_dim} principal components: {variance_2d}% / {round(100 * float(pca.explained_variance_ratio_.sum()), 1)}%")
    tsne_features = TSNE(n_components=2, perplexity=perplexity, init='pca', random_state=seed).fit_transform(pca_features)

    fig, axes = plt.subplots(1, 2, figsize=(18, 6.5))
    plot_projection(axes[0], pca_features[:, :2], labels, splits, f"PCA (first 2 components, {variance_2d}% of the variance)")
    plot_projection(axes[1], tsne_features, labels, splits, f"t-SNE (on the first {pca_dim} principal components)")
    # Two legends next to the plots: one for the styles (colors), one for the data splits (markers)
    fig.legend(*axes[1].get_legend_handles_labels(), loc='lower left', bbox_to_anchor=(0.835, 0.48), title="Style")
    split_handles = [plt.Line2D([], [], marker='o', color='w', markerfacecolor='lightgray', markeredgecolor='k', markersize=7, label="Training image"),
                     plt.Line2D([], [], marker='*', color='w', markerfacecolor='lightgray', markeredgecolor='k', markersize=13, label="Test photo")]
    fig.legend(handles=split_handles, loc='upper left', bbox_to_anchor=(0.835, 0.42), title="Data split")
    fig.suptitle("CLIP image features")
    plt.tight_layout(rect=[0, 0, 0.83, 1]) # leave room for the legends on the right
    plt.savefig(save_path)
    plt.close('all')
