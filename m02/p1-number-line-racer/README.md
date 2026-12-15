# P1 · Number Line Racer

Answer arithmetic questions to move your car along a number line. Correct answers build a streak that gives bonus points. Wrong answers cost points and reset the streak.

**Concepts:** negative numbers, order of operations, parsing input (Modules 1–2).

## Run it
```bash
pip install pygame-ce
python main.py
```
Type an answer and press **Enter**. You have 60 seconds.

## Your job
Fill in the functions in `logic.py`. Submit **the whole `logic.py` file** on the project page. The grader unit-tests those functions without opening a window.

| Function | What it does |
|---|---|
| `make_problem(a, b, op)` | Returns `(text, answer)`. Negative right-hand numbers go in parentheses: `make_problem(3, -2, "+")` → `("3 + (-2)", 1)` |
| `check_answer(user_text, answer)` | `True` if the text is a number equal to the answer (ignore spaces; junk → `False`) |
| `update_score(score, streak, correct)` | Correct: `streak + 1` and `score + 10 + 5 * streak` (the bonus uses the OLD streak). Wrong: streak → 0, score − 5 but never below 0 |
| `car_x(progress, goal, width)` | Pixel x of the car: `progress / goal * width`, clamped to `[0, width]` |
