# P3 · Matrix Warp

A shape and a grid on screen. Number keys apply matrices (rotate, scale, shear, flip) and they **compose**, so you see matrix multiplication happen live.

**Controls:** `1` rotate 15° · `2` scale ×1.1 · `3` shear · `4` flip · `R` reset.

## Your job: `logic.py` (pure Python, matrices are lists of rows)
| Function | Meaning |
|---|---|
| `mat_vec(M, v)` | 2×2 matrix × 2-vector |
| `mat_mul(A, B)` | 2×2 × 2×2 (**A applied after B**) |
| `rotation_matrix(deg)` | counter-clockwise rotation (math axes) |
| `determinant(M)` | ad − bc |
| `transform_points(M, pts)` | apply M to every (x, y) point; return a list of tuples |
