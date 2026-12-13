import torch
import open_clip
import numpy as np
from dataset import open_image, add_augmentations
from sklearn.linear_model import LogisticRegression

class CLIPEncoder:
    """
    Frozen pretrained CLIP encoder. Image embeddings are cached, since the encoder never changes.
    """
    def __init__(self, model_name='ViT-B-32-quickgelu', pretrained='openai', cache_dir='.cache/open_clip', batch_size=32, device='cuda:0'):
        self.model_name = model_name
        self.pretrained = pretrained
        self.batch_size = batch_size
        self.device = device

        # Load the model
        self.model, _, self.preprocess = open_clip.create_model_and_transforms(model_name, pretrained=pretrained, cache_dir=cache_dir)
        self.model = self.model.to(device).eval()
        self.tokenizer = open_clip.get_tokenizer(model_name)

        # Cache of image embeddings: image path -> embedding
        self.cache = {}

    @torch.no_grad()
    def encode_images(self, image_paths: list) -> np.ndarray:
        # Encode only the images that are not in the cache yet
        new_paths = [image_path for image_path in dict.fromkeys(image_paths) if image_path not in self.cache]
        for i in range(0, len(new_paths), self.batch_size):
            batch_paths = new_paths[i:i + self.batch_size]
            images = torch.stack([self.preprocess(open_image(image_path)) for image_path in batch_paths]).to(self.device)
            embeddings = self.model.encode_image(images)
            embeddings = embeddings / embeddings.norm(dim=-1, keepdim=True) # L2-normalize
            for image_path, embedding in zip(batch_paths, embeddings.cpu().numpy()):
                self.cache[image_path] = embedding

        return np.stack([self.cache[image_path] for image_path in image_paths])

    @torch.no_grad()
    def encode_text(self, prompts: list) -> np.ndarray:
        tokens = self.tokenizer(prompts).to(self.device)
        embeddings = self.model.encode_text(tokens)
        embeddings = embeddings / embeddings.norm(dim=-1, keepdim=True) # L2-normalize
        return embeddings.cpu().numpy()

class CLIPLinearProbe:
    """
    Logistic regression on frozen CLIP image embeddings.
    """
    def __init__(self, n_classes: int, encoder: CLIPEncoder, C: float = 1.0, n_augmentations: int = 0):
        self.n_classes = n_classes
        self.encoder = encoder
        self.C = C
        self.n_augmentations = n_augmentations          # number of augmented copies added per training image
        self.classifier = None

    def fit(self, image_paths: list, labels: list):
        image_paths, labels = add_augmentations(image_paths, labels, self.n_augmentations)
        X = self.encoder.encode_images(image_paths)
        self.classifier = LogisticRegression(C=self.C, max_iter=5000).fit(X, labels)

    def predict_proba(self, image_paths: list) -> np.ndarray:
        X = self.encoder.encode_images(image_paths)
        proba = np.zeros((len(X), self.n_classes))
        proba[:, self.classifier.classes_] = self.classifier.predict_proba(X) # NOTE: handles classes missing from tiny training sets
        return proba

    def state_dict(self) -> dict:
        return {"C": self.C, "classifier": self.classifier}

    def load_state_dict(self, state: dict):
        self.C = state["C"]
        self.classifier = state["classifier"]

class CLIPZeroShot:
    """
    Zero-shot CLIP: each image gets the style whose text prompts are most similar to it. No training images are used.
    """
    def __init__(self, n_classes: int, encoder: CLIPEncoder, class_names: list, templates: list):
        self.n_classes = n_classes
        self.encoder = encoder
        self.class_names = class_names
        self.templates = templates
        self.text_embeddings = self.build_text_embeddings()

    def build_text_embeddings(self) -> np.ndarray:
        """
        Function that averages the text embeddings of all prompt templates for each class (prompt ensembling).
        """
        text_embeddings = []
        for class_name in self.class_names:
            embeddings = self.encoder.encode_text([template.format(class_name) for template in self.templates])
            embedding = embeddings.mean(axis=0)
            text_embeddings.append(embedding / np.linalg.norm(embedding))
        return np.stack(text_embeddings)

    def fit(self, image_paths: list, labels: list):
        pass # nothing to train

    def predict_proba(self, image_paths: list) -> np.ndarray:
        X = self.encoder.encode_images(image_paths)
        logits = 100.0 * X @ self.text_embeddings.T     # 100 is CLIP's logit scale
        logits -= logits.max(axis=1, keepdims=True)
        proba = np.exp(logits)
        return proba / proba.sum(axis=1, keepdims=True)

    def state_dict(self) -> dict:
        return {"class_names": self.class_names, "templates": self.templates}

    def load_state_dict(self, state: dict):
        self.class_names = state["class_names"]
        self.templates = state["templates"]
        self.text_embeddings = self.build_text_embeddings()
