# LoRA Sentiment Tuner

A small network was trained to read **product** reviews. On **movie** reviews it's a coin flip. Adapt it with LoRA
(Module 49): train two thin matrices on the hidden layer and leave every original weight frozen.

## Files

- `logic.py`: the code you submit. Keep the class and method names.
- `support_practice.py`: makes the reviews and the frozen base model (a copy of `datasets/generators/practice.py`).

## Steps

1. Initialise A small and random, and decide how B must start so the model begins exactly as the base model.
2. Write `effective_H`: H plus `alpha / r` times `B @ A`.
3. Write `grads`: back-propagate the cross-entropy loss through V, tanh and the effective H to A and B.
   Check them against finite differences before you train.
4. Write `merge` and `trainable_params`.

The grader checks your gradients numerically, that training never changes H, c, V or d, that movie-review
accuracy reaches 0.85 on fresh reviews, and that the merged model gives exactly the adapter's outputs.

## Run it

```bash
pip install numpy
python logic.py        # needs lowkey_llm from the LowkeyLearn repo on your path
```

## Optional: the real thing

On a computer with a GPU, Hugging Face's `peft` library does the same to a real language model:
`LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"])`. Compare its trainable-parameter count with
the full model's in your write-up. Not graded.

## Make it portfolio-ready

Add a README with a table (base accuracy, LoRA accuracy, trainable numbers versus the full layer) and a chart of
accuracy against rank r. The reviews are synthetic.
