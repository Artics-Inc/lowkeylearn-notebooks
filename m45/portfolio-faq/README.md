# FAQ Matcher

Match customer questions to a bike shop's FAQ with embeddings, and say "no match" when nothing is close enough,
so a person picks those up instead of the bot answering with the wrong policy.

## Files

- `logic.py`: the code you submit. Keep the function names.
- Data: `datasets/portfolio/faq.json` (12 FAQ entries) and `datasets/portfolio/faq_questions.csv` (labelled
  questions; an empty `faq_id` means off-topic). Regenerate with `python datasets/generators/practice.py`.

## Steps

1. Improve `normalize` so different wordings of the same question end up with similar embeddings.
2. Decide what to embed for each FAQ in `build_index` (the question alone is a weak signal).
3. Make `match` return `None` below the threshold.
4. Write `choose_threshold` to pick the cut-off that gets the most labelled rows right.

The grader writes **new wordings** of the same 12 questions plus new off-topic questions. It needs at least 90%
of real questions matched to the right FAQ and at least 85% of off-topic questions answered with "no match".

## Run it

```bash
pip install numpy
python logic.py
```

## Make it portfolio-ready

Add a README with a table of matches and misses, a chart of accuracy against threshold, and a note on how a real
embedding model (Module 45) would change things. The data is synthetic: generated from templates so the grader
can make fresh questions.
