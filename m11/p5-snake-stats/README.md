# P5 · Snake with Stats

Classic Snake on a grid, built on **lists, tuples and dicts** (Modules 10–11). Every game's score is saved to `scores.json`, and pressing **S** on the game-over screen opens a Matplotlib chart of your score history (Module 18).

**Controls:** arrow keys · S = stats chart · R = restart.

## Your job: `logic.py`
The snake body is a list of `(col, row)` tuples, **head first**. Directions are `"U" "D" "L" "R"`.

| Function | Meaning |
|---|---|
| `move_head(head, direction)` | new head position (row grows downward) |
| `step(body, direction, grow)` | new body: new head in front; drop the tail unless `grow` |
| `hits_wall(head, cols, rows)` | True if outside the grid |
| `hits_self(body)` | True if the head overlaps another segment |
| `next_food(body, cols, rows, index)` | the free cells sorted (col, then row); return `free[index % len(free)]` |
| `score_stats(scores)` | `{"games", "best", "mean" (2 decimals), "median"}`; for an empty list return games 0 and None for the rest |
