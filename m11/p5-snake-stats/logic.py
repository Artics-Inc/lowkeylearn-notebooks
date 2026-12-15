"""P5 Snake with Stats: grid logic + score statistics."""

DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def move_head(head, direction):
    return head


def step(body, direction, grow):
    return list(body)


def hits_wall(head, cols, rows):
    return False


def hits_self(body):
    return False


def next_food(body, cols, rows, index):
    return (0, 0)


def score_stats(scores):
    return {"games": 0, "best": None, "mean": None, "median": None}
