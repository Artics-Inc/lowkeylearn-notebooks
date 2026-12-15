"""P4 Gradient Golf: run with `python main.py`."""
import sys
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402

W, H = 900, 560
XMIN, XMAX, YMIN, YMAX = -3.2, 3.2, -0.5, 4.5


def px(x, y):
    return ((x - XMIN) / (XMAX - XMIN) * W, H - (y - YMIN) / (YMAX - YMIN) * H)


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Gradient Golf")
    font = pygame.font.SysFont(None, 28)
    clock = pygame.time.Clock()
    x0, lr, path, shown, strokes = -2.8, 0.05, [], 0, 0
    hole = min((x / 100 for x in range(-300, 300)), key=L.course)
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_LEFT:
                    x0 = max(XMIN + 0.1, x0 - 0.1)
                elif e.key == pygame.K_RIGHT:
                    x0 = min(XMAX - 0.1, x0 + 0.1)
                elif e.key == pygame.K_UP:
                    lr = min(2.0, round(lr + 0.01, 2))
                elif e.key == pygame.K_DOWN:
                    lr = max(0.01, round(lr - 0.01, 2))
                elif e.key == pygame.K_SPACE:
                    path, shown, strokes = L.run_descent(L.course, x0, lr, 80), 0, strokes + 1
                elif e.key == pygame.K_r:
                    path, shown = [], 0
        screen.fill(C["bg"])
        pts = [px(x / 50, L.course(x / 50)) for x in range(int(XMIN * 50), int(XMAX * 50))]
        pygame.draw.lines(screen, C["accent"], False, pts, 3)
        hx, hy = px(hole, L.course(hole))
        pygame.draw.line(screen, C["text"], (hx, hy), (hx, hy - 50), 2)
        pygame.draw.polygon(screen, C["bad"], [(hx, hy - 50), (hx + 24, hy - 42), (hx, hy - 34)])
        if path:
            shown = min(len(path) - 1, shown + 1) if frames % 4 == 0 else shown
            for a, b in zip(path[:shown], path[1:shown + 1]):
                if XMIN < a < XMAX and XMIN < b < XMAX:
                    pygame.draw.line(screen, C["muted"], px(a, L.course(a)), px(b, L.course(b)), 1)
            ball = path[shown]
        else:
            ball = x0
        if XMIN < ball < XMAX:
            pygame.draw.circle(screen, C["warn"], px(ball, min(YMAX, L.course(ball))), 10)
        status = ""
        if path and shown == len(path) - 1:
            if abs(path[-1] - hole) < 0.05:
                status = "HOLE IN ONE!" if strokes == 1 else f"In the hole in {strokes} strokes!"
            elif not (XMIN < path[-1] < XMAX) or abs(path[-1]) > 50:
                status = "Diverged: learning rate too big"
            elif L.converged(path):
                status = "Stuck in a local minimum. Try another start"
            else:
                status = "Still rolling: learning rate too small?"
        hud = f"start x0 = {x0:.1f}   learning rate = {lr:.2f}   strokes = {strokes}   {status}"
        screen.blit(font.render(hud, True, C["text"]), (16, 12))
        screen.blit(font.render("LEFT/RIGHT start | UP/DOWN learning rate | SPACE putt | R reset", True, C["muted"]), (16, H - 34))
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
