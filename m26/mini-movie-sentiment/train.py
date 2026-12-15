"""Fine-tune DistilBERT on IMDB movie reviews with a plain PyTorch training loop.

    python train.py --train-size 4000 --test-size 1000 --epochs 1
"""
import argparse
import json
import random
import time

import torch
from datasets import load_dataset
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL_NAME = "distilbert-base-uncased"


class ReviewDataset(Dataset):
    """Custom dataset: tokenizes once up front and serves tensors."""

    def __init__(self, texts, labels, tokenizer, max_len):
        self.enc = tokenizer(texts, truncation=True, padding="max_length", max_length=max_len, return_tensors="pt")
        self.labels = torch.tensor(labels)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, i):
        return {"input_ids": self.enc["input_ids"][i], "attention_mask": self.enc["attention_mask"][i], "labels": self.labels[i]}


def pick_device():
    if torch.cuda.is_available():
        return torch.device("cuda")
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def sample(split, n, seed):
    idx = list(range(len(split)))
    random.Random(seed).shuffle(idx)
    rows = split.select(idx[:n])
    return rows["text"], rows["label"]


def evaluate(model, loader, device):
    model.eval()
    correct = total = 0
    with torch.no_grad():
        for batch in loader:
            batch = {k: v.to(device) for k, v in batch.items()}
            logits = model(input_ids=batch["input_ids"], attention_mask=batch["attention_mask"]).logits
            correct += (logits.argmax(dim=1) == batch["labels"]).sum().item()
            total += len(batch["labels"])
    return correct / total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train-size", type=int, default=4000)
    ap.add_argument("--test-size", type=int, default=1000)
    ap.add_argument("--epochs", type=int, default=1)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--lr", type=float, default=3e-5)
    ap.add_argument("--max-len", type=int, default=256)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    torch.manual_seed(args.seed)
    device = pick_device()
    print(f"device: {device}")

    data = load_dataset("stanfordnlp/imdb")
    tok = AutoTokenizer.from_pretrained(MODEL_NAME)
    tr_x, tr_y = sample(data["train"], args.train_size, args.seed)
    te_x, te_y = sample(data["test"], args.test_size, args.seed)
    train_loader = DataLoader(ReviewDataset(tr_x, tr_y, tok, args.max_len), batch_size=args.batch_size, shuffle=True)
    test_loader = DataLoader(ReviewDataset(te_x, te_y, tok, args.max_len), batch_size=64)

    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=2).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr)
    start = time.time()
    for epoch in range(args.epochs):
        model.train()
        running = 0.0
        for step, batch in enumerate(train_loader, 1):
            batch = {k: v.to(device) for k, v in batch.items()}
            optimizer.zero_grad()                       # 1
            out = model(**batch)                        # 2 forward (+ 3 loss, computed inside when labels are passed)
            out.loss.backward()                         # 4
            optimizer.step()                            # 5
            running += out.loss.item()
            if step % 25 == 0:
                print(f"epoch {epoch + 1} step {step}/{len(train_loader)} loss {running / 25:.4f}")
                running = 0.0

    acc = evaluate(model, test_loader, device)
    metrics = {"accuracy": round(acc, 4), "train_size": args.train_size, "test_size": args.test_size,
               "epochs": args.epochs, "lr": args.lr, "model": MODEL_NAME, "minutes": round((time.time() - start) / 60, 1)}
    print(json.dumps(metrics, indent=2))
    with open("metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)
    model.save_pretrained("model")
    tok.save_pretrained("model")
    print("saved model/ and metrics.json")


if __name__ == "__main__":
    main()
