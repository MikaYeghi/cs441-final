import cv2
import numpy as np
from dataset import open_image, add_augmentations
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits
from sklearn.neighbors import KNeighborsClassifier

def load_image(image_path: str, max_side: int) -> np.ndarray:
    """
    Function that loads an image as an RGB numpy array, resized so that its longest side is max_side.
    """
    image = open_image(image_path)
    image.thumbnail((max_side, max_side))
    return np.array(image)

class ColorHistogram:
    """
    HSV color histogram features.
    """
    def __init__(self, bins=(8, 8, 8), max_side=256):
        self.bins = bins
        self.max_side = max_side

    def fit(self, image_paths: list):
        pass # nothing to learn

    def extract(self, image_path: str) -> np.ndarray:
        image = load_image(image_path, self.max_side)
        hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
        hist = cv2.calcHist([hsv], [0, 1, 2], None, list(self.bins), [0, 180, 0, 256, 0, 256]).flatten()
        hist /= hist.sum()
        return np.sqrt(hist) # Hellinger kernel: Euclidean distance on sqrt-histograms

    def state_dict(self) -> dict:
        return {}

    def load_state_dict(self, state: dict):
        pass

class SIFTBoW:
    """
    SIFT bag-of-words features. The visual vocabulary is built with k-means on the training descriptors.
    """
    def __init__(self, vocab_size=100, max_side=512, max_descriptors=200000, seed=42):
        self.vocab_size = vocab_size
        self.max_side = max_side
        self.max_descriptors = max_descriptors
        self.seed = seed
        self.sift = cv2.SIFT_create()
        self.vocab = None

    def get_descriptors(self, image_path: str) -> np.ndarray:
        image = load_image(image_path, self.max_side)
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        _, descriptors = self.sift.detectAndCompute(gray, None)
        if descriptors is None:
            descriptors = np.zeros((0, 128), dtype=np.float32)
        return descriptors

    def fit(self, image_paths: list):
        # Collect the descriptors of all training images
        descriptors = np.concatenate([self.get_descriptors(image_path) for image_path in image_paths])

        # Subsample the descriptors to keep k-means fast
        rng = np.random.default_rng(self.seed)
        if len(descriptors) > self.max_descriptors:
            descriptors = descriptors[rng.choice(len(descriptors), self.max_descriptors, replace=False)]

        # Build the vocabulary
        n_clusters = min(self.vocab_size, len(descriptors)) # NOTE: tiny training sets may have fewer descriptors than words
        with threadpool_limits(limits=1):               # NOTE: multi-threaded k-means is not bit-reproducible (summation order), so use a single thread
            kmeans = KMeans(n_clusters=n_clusters, n_init=3, random_state=self.seed).fit(descriptors.astype(np.float64))
        self.vocab = kmeans.cluster_centers_.astype(np.float32)

    def extract(self, image_path: str) -> np.ndarray:
        assert self.vocab is not None, "The vocabulary has not been built. Call fit() first."
        descriptors = self.get_descriptors(image_path)
        hist = np.zeros(len(self.vocab), dtype=np.float32)
        if len(descriptors) > 0:
            # Assign each descriptor to its nearest visual word
            distances = ((descriptors[:, None, :] - self.vocab[None, :, :]) ** 2).sum(axis=2)
            words = distances.argmin(axis=1)
            hist = np.bincount(words, minlength=len(self.vocab)).astype(np.float32)
            hist /= hist.sum()
        return np.sqrt(hist) # Hellinger kernel

    def state_dict(self) -> dict:
        return {"vocab": self.vocab}

    def load_state_dict(self, state: dict):
        self.vocab = state["vocab"]

class KNN:
    """
    k-nearest-neighbors classifier on handcrafted features (color histograms or SIFT bag-of-words).
    """
    def __init__(self, n_classes: int, feature: str = 'color', k: int = 1, n_augmentations: int = 0, **feature_kwargs):
        self.n_classes = n_classes
        self.feature = feature
        self.k = k
        self.n_augmentations = n_augmentations          # number of augmented copies added per training image
        if feature == 'color':
            self.extractor = ColorHistogram(**feature_kwargs)
        elif feature == 'sift':
            self.extractor = SIFTBoW(**feature_kwargs)
        else:
            raise NotImplementedError(f"Unknown feature: {feature}")
        self.X_train = None
        self.y_train = None

    def extract_features(self, image_paths: list) -> np.ndarray:
        return np.stack([self.extractor.extract(image_path) for image_path in image_paths])

    def fit(self, image_paths: list, labels: list):
        image_paths, labels = add_augmentations(image_paths, labels, self.n_augmentations)
        self.extractor.fit(image_paths)
        self.X_train = self.extract_features(image_paths)
        self.y_train = np.array(labels)

    def predict_proba(self, image_paths: list) -> np.ndarray:
        X = self.extract_features(image_paths)

        # Vote of the k nearest neighbors (distance-weighted)
        k = min(self.k, len(self.X_train))
        knn = KNeighborsClassifier(n_neighbors=k, weights='distance').fit(self.X_train, self.y_train)
        proba = np.zeros((len(X), self.n_classes))
        proba[:, knn.classes_] = knn.predict_proba(X)

        # Break ties (e.g. for the top-2 prediction when k=1) using the distance to the nearest image of each class
        distances = np.sqrt(((X[:, None, :] - self.X_train[None, :, :]) ** 2).sum(axis=2))
        nearest = np.full((len(X), self.n_classes), np.inf)
        for c in range(self.n_classes):
            if (self.y_train == c).any():
                nearest[:, c] = distances[:, self.y_train == c].min(axis=1)
        tie_breaker = 1e-6 * np.exp(-nearest)           # NOTE: small enough to never change the top-1 vote
        return proba + tie_breaker

    def state_dict(self) -> dict:
        return {
            "feature": self.feature,
            "k": self.k,
            "extractor": self.extractor.state_dict(),
            "X_train": self.X_train,
            "y_train": self.y_train
        }

    def load_state_dict(self, state: dict):
        self.k = state["k"]
        self.extractor.load_state_dict(state["extractor"])
        self.X_train = state["X_train"]
        self.y_train = state["y_train"]
