# Model Service

Put a moderation model behind a small, production-shaped web service (Module 52): validated input, a health
check, a version endpoint, prediction logs you can trace without storing private text, and a drift check.

## Files

- `logic.py`: the code you submit (the FastAPI `app`). Keep the names.
- `support_practice.py`: makes the synthetic messages (a copy of `datasets/generators/practice.py`).

## Steps

1. Validate requests in `Message`: 1 to 2,000 characters of text, a channel of `chat`, `forum` or `email`, no
   extra fields. Bad requests must get a 422, never a prediction.
2. Add `GET /version`.
3. Make `/predict` return `request_id`, `flagged`, `score` and `model_version`, and log each prediction with the
   request id, time, model version and score, but **not** the message text.
4. Write `drift_check`: the population stability index of live message lengths against the training data's.
5. Keep `train_model()` at start-up only. The grader breaks it after import and checks requests still work.

## Run it

```bash
pip install numpy fastapi uvicorn httpx
uvicorn logic:app --reload          # then open http://127.0.0.1:8000/docs
```

## Make it portfolio-ready

Add a Dockerfile, deploy it to Cloud Run (Module 27), and write a short model card (Module 52): intended use,
out-of-scope uses, data, metrics, limitations. The messages are synthetic.
