# AI Support Desk

A first-pass assistant for a bike shop's support inbox. It combines four patterns from the AI engineering phase:

- **Routing:** one cheap call labels each email `order`, `returns`, `product` or `complaint`.
- **RAG with an evaluator loop:** returns and product questions are answered only from `help_centre/`, with
  citations; an answer that cites no real source is rejected and retried, then escalated.
- **A tool-using agent** for order questions, with a step budget, and a refund tool it can never run alone.
- **Escalation:** complaints and anything uncertain go straight to a person.

## Files

- `logic.py`: your graded code.
- `help_centre/`: the documents answers must come from.
- `inbox.jsonl`: ten labelled sample emails (message 9 contains a prompt-injection attempt).
- `DESIGN.md`: the design note for the rubric part.

## Eval suite

Write at least 15 routing cases of your own in `EVAL_CASES` (every route at least twice, one prompt-injection
attempt, none copied from `inbox.jsonl`) and `run_evals(route_fn)`, which returns the pass rate and the ids that
failed. Run it before and after every prompt or model change: a case that passed and now fails is a regression
(Module 53).

## Run it

```bash
pip install -e ../..   # or copy the lowkey_llm folder next to logic.py
python logic.py
```

## Use a real model (optional)

The graded tests always use `FakeLLM`. To try a real model, set your own key and swap the model:

```bash
export LOW_KEY_LEARNING_LLM=claude ANTHROPIC_API_KEY=...   # or gemini + GEMINI_API_KEY
```

then use `lowkey_llm.get_llm()` instead of `FakeLLM(...)` in the `__main__` block. Never commit a key.

## Make it portfolio-ready

Add your eval results (router accuracy, hit rate) as a table, a diagram of the paths, and the design note.
