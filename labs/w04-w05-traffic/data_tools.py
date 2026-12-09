"""Data preparation supplied by CAI101; no network access on import."""

import hashlib
import json
from collections import defaultdict
from pathlib import Path
import random

import torch
import torchvision
from torch.utils.data import DataLoader, Subset
from torchvision import transforms
from torchvision.datasets import GTSRB

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RUNS = ROOT / "runs"
SPLIT_SEED = 101
CLASSES = 43


def dataset(split, augment=False):
    operations = [transforms.Resize((32, 32))]
    if augment:
        operations.append(transforms.RandomRotation(8))
    operations.append(transforms.ToTensor())
    try:
        return GTSRB(DATA, split=split, transform=transforms.Compose(operations), download=True)
    except (OSError, RuntimeError) as error:
        raise RuntimeError(
            f"GTSRB {split} unavailable in {DATA.name}/gtsrb. "
            "Check the network and disk space, or place the official archives listed in the lab manual "
            "in data/gtsrb and rerun. Preserve successfully downloaded archives."
        ) from error


def track_split(samples, profile):
    """Assign whole (class, capture-track) groups before capping each class."""
    tracks = defaultdict(lambda: defaultdict(list))
    for index, (name, label) in enumerate(samples):
        track, separator, frame = Path(name).stem.partition("_")
        if not separator or not (track.isdecimal() and frame.isdecimal()):
            raise ValueError(f"Unrecognized GTSRB training track name: {Path(name).name}")
        tracks[label][track].append(index)

    rng = random.Random(SPLIT_SEED)
    train, val = [], []
    for label, groups in sorted(tracks.items()):
        keys = sorted(groups)
        if len(keys) < 2:
            raise ValueError(f"Class {label} has fewer than two tracks")
        rng.shuffle(keys)
        cutoff = max(1, round(len(keys) * 0.2))
        validation = [i for k in keys[:cutoff] for i in groups[k]]
        training = [i for k in keys[cutoff:] for i in groups[k]]
        rng.shuffle(validation)
        rng.shuffle(training)
        val.extend(validation[:16] if profile == "small" else validation)
        train.extend(training[:48] if profile == "small" else training)
    return sorted(train), sorted(val)


def sample_keys(samples):
    return [(Path(name).name, label) for name, label in samples]


def loaders(profile, batch_size, seed, augment):
    if profile not in {"small", "full"}:
        raise ValueError("profile must be small or full")
    train_data, val_data = dataset("train", augment), dataset("train")
    # torchvision 0.21 stores a list of (path, class) pairs for GTSRB.
    # Canonical order avoids dependence on filesystem enumeration order.
    key = lambda item: (item[1], Path(item[0]).name)
    train_data._samples.sort(key=key)
    val_data._samples.sort(key=key)
    samples = sample_keys(val_data._samples)
    if sample_keys(train_data._samples) != samples or len({label for _, label in samples}) != CLASSES:
        raise ValueError("GTSRB training files or class coverage do not match.")
    train, val = track_split(val_data._samples, profile)
    manifest = {
        "source": "torchvision.datasets.GTSRB official train",
        "torchvision": torchvision.__version__,
        "seed": SPLIT_SEED,
        "profile": profile,
        "grouping": "label and filename prefix (capture track)",
        "sample_digest": hashlib.sha256(json.dumps(samples).encode()).hexdigest(),
        "train": train,
        "val": val,
    }
    encoded = json.dumps(manifest, sort_keys=True).encode()
    split_id = hashlib.sha256(encoded).hexdigest()
    RUNS.mkdir(exist_ok=True)
    (RUNS / f"split-{split_id}.json").write_bytes(encoded)
    return (
        DataLoader(Subset(train_data, train), batch_size, shuffle=True, num_workers=0,
                   generator=torch.Generator().manual_seed(seed)),
        DataLoader(Subset(val_data, val), batch_size, num_workers=0),
        split_id,
    )


def test_loader(batch_size):
    return DataLoader(dataset("test"), batch_size, num_workers=0)


def show_batch(images, labels):
    import matplotlib.pyplot as plt

    figure, axes = plt.subplots(1, 4, figsize=(8, 2.4))
    for axis, image, label in zip(axes, images[:4], labels[:4]):
        axis.imshow(image.permute(1, 2, 0).cpu())
        axis.set_title(str(label.item()))
        axis.axis("off")
    figure.tight_layout()
    return figure
