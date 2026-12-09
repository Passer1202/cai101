"""Shared orchestration for W4 and W5; student learning logic lives in model.py."""

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import random
from time import perf_counter
from uuid import uuid4

import torch
from torch import nn

from data_tools import ROOT, RUNS, loaders, test_loader
from model import TrafficCNN, evaluate, load_model, save_model, train_epoch


@dataclass(frozen=True)
class Config:
    profile: str = "small"
    seed: int = 101
    epochs: int = 3
    batch_size: int = 64
    learning_rate: float = 0.001
    augment: bool = False
    device: str = "cpu"


def source_digest():
    digest = hashlib.sha256()
    for name in ("model.py", "experiment.py", "data_tools.py"):
        digest.update(name.encode())
        digest.update((ROOT / name).read_bytes())
    return digest.hexdigest()


def run(name, config, change="baseline"):
    device = torch.device(config.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable. Set device='cpu'.")
    if device.type == "mps" and not torch.backends.mps.is_available():
        raise RuntimeError("MPS unavailable. Set device='cpu'.")
    if device.type == "cpu":
        torch.set_num_threads(min(4, torch.get_num_threads()))
    random.seed(config.seed)
    torch.manual_seed(config.seed)
    train, val, split_id = loaders(config.profile, config.batch_size, config.seed, config.augment)
    model = TrafficCNN().to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=config.learning_rate)
    criterion = nn.CrossEntropyLoss()
    history = []
    started = perf_counter()
    for epoch in range(1, config.epochs + 1):
        train_loss, train_acc = train_epoch(model, train, optimizer, criterion, device)
        val_loss, val_acc = evaluate(model, val, criterion, device)
        row = dict(epoch=epoch, train_loss=train_loss, train_accuracy=train_acc,
                   val_loss=val_loss, val_accuracy=val_acc)
        history.append(row)
        print(row)
    seconds = perf_counter() - started
    folder = RUNS / uuid4().hex[:12]
    folder.mkdir()
    save_model(model, folder / "model.pt")
    restored = load_model(folder / "model.pt", device)
    expected = evaluate(model, val, criterion, device)
    actual = evaluate(restored, val, criterion, device)
    torch.testing.assert_close(torch.tensor(actual), torch.tensor(expected))
    result = dict(name=name, change=change, config=asdict(config), split_id=split_id,
                  code_digest=source_digest(), torch=torch.__version__, history=history,
                  training_seconds=seconds, restored_validation=list(actual), run_id=folder.name)
    (folder / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def read_run(run_id):
    if len(run_id) != 12 or any(char not in "0123456789abcdef" for char in run_id):
        raise ValueError("Enter the 12-character ID printed by a completed run.")
    return json.loads((RUNS / run_id / "result.json").read_text(encoding="utf-8"))


def compare(baseline, lr_run, augment_run):
    for candidate, expected_key in ((lr_run, "learning_rate"), (augment_run, "augment")):
        changes = {key for key in baseline["config"]
                   if baseline["config"][key] != candidate["config"][key]}
        if changes != {expected_key}:
            raise ValueError(f"Expected only {expected_key} to differ, found {sorted(changes)}")
        for key in ("split_id", "code_digest", "torch"):
            if candidate[key] != baseline[key]:
                raise ValueError(f"Comparison requires the same {key}.")
    return [
        dict(name=row["name"], change=row["change"], run_id=row["run_id"],
             **row["history"][-1], training_seconds=round(row["training_seconds"], 2))
        for row in (baseline, lr_run, augment_run)
    ]


def final_test(selected):
    run_id = selected["run_id"]
    if read_run(run_id) != selected or selected["code_digest"] != source_digest():
        raise ValueError("Use the unchanged code and original record for the selected run.")
    path = RUNS / run_id / "test.json"
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    config = Config(**selected["config"])
    device = torch.device(config.device)
    model = load_model(RUNS / run_id / "model.pt", device)
    batches = test_loader(config.batch_size)
    loss, accuracy = evaluate(model, batches, nn.CrossEntropyLoss(), device)
    metrics = dict(run_id=run_id, n=len(batches.dataset), loss=loss, accuracy=accuracy)
    path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics
