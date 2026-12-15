"""A tiny grid maze for Q-learning. Shared by the m51 assignment and the Q-learning maze project.

Layout characters: S start, G goal (+10, ends), P pit (-10, ends), # wall, . floor.
Actions: 0 up, 1 down, 2 left, 3 right. Every move costs 0.1, so shorter paths score higher.
Bumping into a wall or the edge leaves you where you are.
"""
from __future__ import annotations

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class GridWorld:
    n_actions = 4

    def __init__(self, layout: list[str]):
        self.layout = [list(row) for row in layout]
        self.h, self.w = len(layout), len(layout[0])
        self.n_states = self.h * self.w
        self.start = next(r * self.w + c for r in range(self.h) for c in range(self.w) if layout[r][c] == "S")
        self.state = self.start

    def cell(self, s: int) -> str:
        return self.layout[s // self.w][s % self.w]

    def reset(self) -> int:
        self.state = self.start
        return self.state

    def step(self, action: int):
        r, c = divmod(self.state, self.w)
        dr, dc = MOVES[int(action)]
        nr, nc = r + dr, c + dc
        if 0 <= nr < self.h and 0 <= nc < self.w and self.layout[nr][nc] != "#":
            self.state = nr * self.w + nc
        kind = self.cell(self.state)
        if kind == "G":
            return self.state, 10.0, True
        if kind == "P":
            return self.state, -10.0, True
        return self.state, -0.1, False


def greedy_path(env: GridWorld, Q, limit: int = 50) -> list[int]:
    """Follow the best action from the start; return the visited states."""
    s = env.reset()
    path = [s]
    for _ in range(limit):
        s, _, done = env.step(int(Q[s].argmax()))
        path.append(s)
        if done:
            break
    return path


MAZE = [
    "S..#.",
    ".#...",
    ".#.#.",
    "..P..",
    "#..#G",
]
