# P2 · Vector Asteroids

Fly a ship and blast rocks. Every movement is vector math from Module 5.

**Controls:** ← → rotate, ↑ thrust, Space shoot.

## Your job
Implement `logic.py` (pure Python, vectors are 2-tuples `(x, y)`; screen y grows **downward**):

| Function | Meaning |
|---|---|
| `vec_add(a, b)` | `(a0 + b0, a1 + b1)` |
| `vec_scale(v, k)` | `(k·v0, k·v1)` |
| `vec_length(v)` | √(v0² + v1²) |
| `normalize(v)` | unit vector; `(0, 0)` stays `(0, 0)` |
| `heading_vector(angle_deg)` | unit vector the ship faces: 0° = up `(0, -1)`, 90° = right `(1, 0)` (clockwise) |
| `wrap_position(pos, w, h)` | wrap off-screen positions to the other side (use `%`) |
| `collides(p1, r1, p2, r2)` | `True` if the circles overlap (distance < r1 + r2) |
