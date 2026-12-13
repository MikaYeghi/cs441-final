import os
import glob
import zlib
import random
from PIL import Image, ImageEnhance

from logger import get_logger
logger = get_logger("Dataset logger")

AUGMENTATION_TAG = "#aug"                                # augmented copies are referenced as "<image_path>#aug<k>"

def augment_image(image: Image.Image, rng: random.Random) -> Image.Image:
    """
    Function that applies safe augmentations, i.e. ones that do not change the architectural style:
    moderate random crop (60-100% of the area), horizontal flip, mild brightness/contrast changes.
    NOTE: no hue/saturation changes, vertical flips or large rotations, since color, material and verticality are style cues.
    """
    # Random crop: 60-100% of the area, aspect ratio jittered by up to 4/3
    width, height = image.size
    scale = rng.uniform(0.6, 1.0)
    ratio = rng.uniform(3 / 4, 4 / 3)
    crop_width = min(width, int(round(width * (scale * ratio) ** 0.5)))
    crop_height = min(height, int(round(height * (scale / ratio) ** 0.5)))
    left = rng.randint(0, width - crop_width)
    top = rng.randint(0, height - crop_height)
    image = image.crop((left, top, left + crop_width, top + crop_height))

    # Horizontal flip
    if rng.random() < 0.5:
        image = image.transpose(Image.FLIP_LEFT_RIGHT)

    # Mild brightness and contrast changes (+/- 20%)
    image = ImageEnhance.Brightness(image).enhance(rng.uniform(0.8, 1.2))
    image = ImageEnhance.Contrast(image).enhance(rng.uniform(0.8, 1.2))

    return image

def open_image(image_key: str) -> Image.Image:
    """
    Function that opens an image given its path, or an augmented copy given "<image_path>#aug<k>".
    Augmented copies are deterministic: the same key always gives the same image.
    """
    image_path = image_key.split(AUGMENTATION_TAG)[0]
    image = Image.open(image_path).convert('RGB') # force RGB instead of RGBA / grayscale
    if AUGMENTATION_TAG in image_key:
        # Seed derived from "<style>/<filename>#aug<k>" only, so the augmented copies are identical
        # no matter where the data folder is or how its path is written (relative, absolute, ...)
        seed_key = "/".join(os.path.normpath(image_key).replace("\\", "/").split("/")[-2:])
        rng = random.Random(zlib.crc32(seed_key.encode()))
        image = augment_image(image, rng)
    return image

def add_augmentations(image_paths: list, labels: list, n_augmentations: int) -> tuple:
    """
    Function that adds n_augmentations augmented copies of every training image (the originals are kept).
    """
    if n_augmentations <= 0:
        return list(image_paths), list(labels)
    new_paths, new_labels = [], []
    for image_path, label in zip(image_paths, labels):
        new_paths += [image_path] + [f"{image_path}{AUGMENTATION_TAG}{k}" for k in range(n_augmentations)]
        new_labels += [label] * (n_augmentations + 1)
    return new_paths, new_labels

class StyleDataset:
    def __init__(self, data_dir: str, styles: list, metadata: list = None, verbose: bool = False):
        self.data_dir = data_dir
        self.styles = styles
        self.verbose = verbose

        # Extract the metadata
        if metadata is not None:
            self.metadata = metadata
        else:
            self.metadata = self.extract_metadata(self.data_dir, self.styles)
        if self.verbose:
            logger.info(f"Loaded a dataset from {self.data_dir} with {len(self)} images: {self.label_dist()}")

    def extract_metadata(self, data_dir: str, styles: list) -> list:
        """
        Function that collects the image paths and labels from data_dir/<style>/.
        """
        image_formats = ['.jpg', '.jpeg', '.png']
        metadata = []
        for category, style in enumerate(styles):
            style_dir = os.path.join(data_dir, style)
            if not os.path.exists(style_dir):
                logger.warning(f"Style directory not found: {style_dir}")
                continue
            for image_path in sorted(glob.glob(os.path.join(style_dir, "*"))):
                if os.path.splitext(image_path)[1].lower() in image_formats:
                    metadata.append({
                        "image_path": image_path,
                        "category": category
                    })
        return metadata

    def __getitem__(self, idx):
        data = self.metadata[idx]
        return (data['image_path'], data['category'])

    def __len__(self):
        return len(self.metadata)

    def get_image_paths(self) -> list:
        return [data['image_path'] for data in self.metadata]

    def get_labels(self) -> list:
        return [data['category'] for data in self.metadata]

    def label_dist(self) -> dict:
        """
        Return the label distribution.
        """
        dist = {style: 0 for style in self.styles}
        for data in self.metadata:
            dist[self.styles[data['category']]] += 1
        return dist

    def subsample(self, n_per_class: int, seed: int = 42):
        """
        Return a new dataset with at most n_per_class randomly selected images per class.
        """
        rng = random.Random(seed)
        metadata = []
        for category in range(len(self.styles)):
            class_metadata = [data for data in self.metadata if data['category'] == category]
            metadata += rng.sample(class_metadata, min(n_per_class, len(class_metadata)))
        return StyleDataset(self.data_dir, self.styles, metadata=metadata)
