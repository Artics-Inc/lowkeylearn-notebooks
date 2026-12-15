# Mini-project (Phase E) · Transformers for Movie Review Sentiment

Fine-tune a small pre-trained Transformer (DistilBERT) to classify movie reviews as positive or negative. **Target: ≥ 75% test accuracy.** (A decent run gets 85–90%.)

## Setup (once)
```bash
pip install -r requirements.txt
```
A GPU is optional. On a laptop CPU, the default settings (4k train / 1k test examples, 1 epoch) take roughly 15–40 minutes. On Apple Silicon the script uses `mps` automatically.

## Run
```bash
python train.py --train-size 4000 --test-size 1000 --epochs 1
```
The script writes `metrics.json` (e.g. `{"accuracy": 0.87, ...}`) and saves the model to `model/`.

## What to understand (you'll write about it)
- the **custom Dataset** class (tokenize → tensors)
- the **training loop** (zero_grad → forward → loss → backward → step), the same 5 steps as Module 23
- why we **fine-tune** a pre-trained model instead of training from scratch (Module 26)

## Submit
- Paste the contents of `metrics.json` (must include `"accuracy"` ≥ 0.75)
- Your GitHub repo URL (include README, `train.py`, `metrics.json`; **don't** commit `model/`, it's large)
- A 150–300 word write-up: data prep, model, training setup, results, one error you analyzed, one improvement idea
