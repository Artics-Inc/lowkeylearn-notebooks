"""P5 Snake with Stats: run with `python main.py`."""
import json
import random
import sys
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402

COLS, ROWS, CELL = 24, 18, 30
SCORES = Path(__file__).with_name("scores.json")
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}


def load_scores():
    try:
        return json.loads(SCORES.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def show_chart(scores):
    import matplotlib.pyplot as plt

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
    a1.plot(range(1, len(scores) + 1), scores, marker="o")
    a1.set_title("Score per game"); a1.set_xlabel("game"); a1.set_ylabel("score")
    a2.hist(scores, bins=min(10, max(1, len(scores))))
    a2.set_title("Score distribution"); a2.set_xlabel("score"); a2.set_ylabel("games")
    fig.tight_layout()
    plt.show()


def main():
    pygame.init()
    screen = pygame.display.set_mode((COLS * CELL, ROWS * CELL + 40))
    pygame.display.set_caption("LowkeyLearn · Snake with Stats")
    font = pygame.font.SysFont(None, 28)
    clock = pygame.time.Clock()
    scores = load_scores()

    def reset():
        body = [(5, ROWS // 2), (4, ROWS // 2), (3, ROWS // 2)]
        return body, "R", L.next_food(body, COLS, ROWS, random.randint(0, 999)), False

    body, direction, food, over = reset()
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                keymap = {pygame.K_UP: "U", pygame.K_DOWN: "D", pygame.K_LEFT: "L", pygame.K_RIGHT: "R"}
                if e.key in keymap and keymap[e.key] != OPPOSITE[direction]:
                    direction = keymap[e.key]
                elif e.key == pygame.K_r and over:
                    body, direction, food, over = reset()
                elif e.key == pygame.K_s and over and scores:
                    show_chart(scores)
        if not over and frames % 6 == 0:
            grow = L.move_head(body[0], direction) == food
            body = L.step(body, direction, grow)
            if grow:
                food = L.next_food(body, COLS, ROWS, random.randint(0, 999))
            if L.hits_wall(body[0], COLS, ROWS) or L.hits_self(body):
                over = True
                scores.append(len(body) - 3)
                SCORES.write_text(json.dumps(scores))
        screen.fill(C["bg"])
        fx, fy = food
        pygame.draw.rect(screen, C["warn"], (fx * CELL + 4, fy * CELL + 4, CELL - 8, CELL - 8), border_radius=6)
        for i, (cx, cy) in enumerate(body):
            pygame.draw.rect(screen, C["accent"] if i else C["accent2"], (cx * CELL + 1, cy * CELL + 1, CELL - 2, CELL - 2), border_radius=5)
        stats = L.score_stats(scores)
        hud = f"score {len(body) - 3}   games {stats['games']}   best {stats['best']}   mean {stats['mean']}"
        if over:
            hud = "GAME OVER: R restart | S stats chart   " + hud
        screen.blit(font.render(hud, True, C["text"]), (10, ROWS * CELL + 10))
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
