# Code style guide (matching Mikael's existing repos)

Derived from github.com/MikaYeghi: NYSTCTreeHealth (2025, primary reference), real-synthetic-discriminator,
satellite-image-classification, MNIST-dataset. All code in this project should follow these conventions.

## Project layout
- Flat top-level scripts, one per stage: `preprocess.py`, `train.py`, `inference.py` (or `evaluate.py`), `utils.py`.
- Packages for reusable parts: `dataset/` (Dataset classes) and `model_zoo/` (one model class per file,
  file named after the class, e.g. `model_zoo/MLP.py`). `__init__.py` re-exports: `from .MLP import *`.
- Optional `evaluator.py` with an `<Project>Evaluator` class that accumulates preds/gt and plots a confusion matrix.
- Optional `logger.py` with his colored `get_logger(name)` + `CustomFormatter`; module-level
  `logger = get_logger("Train logger")` in each file.
- `notebooks/EDA.ipynb` for exploration; scripts state if they replicate notebook logic.
- Checkpoints go to `saved_models/`, figures/metrics to `results/`. Both git-ignored, as are `data/` and the venv.
- README: title, overview, Installation (git clone, then venv / conda commands in code blocks), Data
  (numbered setup steps with a directory tree), then usage per script.

## Configuration
- Prefer a `# Configs` block of UPPER_CASE constants at the top of `main()`, each with an aligned
  trailing comment explaining it, e.g.
  `BATCH_SIZE = 128                                    # training/validation batch size`
  `DEVICE = 'cuda:0'                                   # one of ['cpu', 'cuda:0']`
- Comments listing allowed values use the form `# one of [...]`.
- (Older repos used `config.py` or a YAML + yacs `CfgNode`; use that only if configs grow large.)

## Script structure
- Module docstring at the top of each script: `"""\nThis script is used to train a DL model.\n"""`.
- Helper functions above `main()`, then `def main():` and `if __name__ == "__main__":\n    main()`.
- A `run_checks(...)` function that `assert os.path.exists(path), f"... not found: {path}"` before work.
- Steps inside `main()` separated by short `# Load the data`, `# Initialize the model`, `# Training`,
  `# Validation` comments.
- `make_train_step(model, loss_fn, optimizer)` closure pattern is used in several repos.

## Python conventions
- 4-space indent, snake_case functions/variables, CamelCase classes, UPPER_CASE config constants.
- f-strings everywhere; numbers printed with `round(x, 4)`, percentages as `round(100 * x, 2)` + `%`.
- Light type hints on function signatures (`data_path: str`, `-> str`), not on locals. No dataclasses.
- Short docstrings in functions: `"""\nFunction for saving a model checkpoint.\n"""`.
- Inline comments explain intent; `NOTE:` and `TODO:` tags used in comments.
- Imports: plain `import x` first, then `from x import y`; roughly short-to-long line ordering.
- Dataset classes: `__init__` stores args, calls `self.extract_data(...)` or `self.extract_metadata(...)`
  (list of dicts with `"image_path"`, `"category"`), prints/logs `f"Loaded a ... dataset with {len(self)} ..."`,
  plus `__getitem__`, `__len__`, and helpers like `label_dist()`.
- Models: `class X(nn.Module)` with `super().__init__()`; torchvision backbones with replaced `fc`.
- Training loop: `tqdm` over the loader, Adam + `ExponentialLR`, CrossEntropyLoss, track best val loss,
  print `"=" * 20 + f"EPOCH {epoch + 1}/{N_EPOCHS}" + "=" * 20`.
- Checkpoints: dict with `"model_state_dict"`, `"epoch"`, losses; also save `last.pth`.
- Metrics via `sklearn.metrics` (`classification_report`, `f1_score`, `accuracy_score`, `confusion_matrix`),
  printed with `pprint`. Confusion matrix plotted with seaborn heatmap (`annot=True, cmap="Blues"`) to `results/`.
- Plots: matplotlib, `plt.grid(True)`, axis labels and titles, saved with `plt.savefig`, then `plt.close('all')`.
- Avoid: leftover `import pdb` (present in old repos but not something to copy), heavy abstraction, dataclasses.
