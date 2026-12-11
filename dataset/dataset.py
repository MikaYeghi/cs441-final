import os
import glob
import random

from logger import get_logger
logger = get_logger("Dataset logger")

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
