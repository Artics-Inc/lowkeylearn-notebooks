"""P6 Perceptron Painter: run with `python main.py`."""
import sys
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402

W, H = 760, 640
PLOT = 560  # square plot area


def to_px(x, y):
    return (100 + (x + 1) / 2 * PLOT, 40 + (1 - (y + 1) / 2) * PLOT)


def to_world(px, py):
    return ((px - 100) / PLOT * 2 - 1, 1 - (py - 40) / PLOT * 2)


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Perceptron Painter")
    font = pygame.font.SysFont(None, 26)
    clock = pygame.time.Clock()
    points = [((0.5, 0.6), 1), ((0.7, -0.1), 1), ((-0.6, -0.4), 0), ((-0.2, -0.8), 0)]
    w, b, epoch, auto, last_mistakes = [0.1, -0.2], 0.0, 0, False, None
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.MOUSEBUTTONDOWN and e.button in (1, 3):
                x, y = to_world(*e.pos)
                if -1 <= x <= 1 and -1 <= y <= 1:
                    points.append(((x, y), 1 if e.button == 1 else 0))
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    w, b, last_mistakes = L.train_epoch(w, b, points, 0.1)
                    epoch += 1
                elif e.key == pygame.K_a:
                    auto = not auto
                elif e.key == pygame.K_c:
                    points = []
                elif e.key == pygame.K_r:
                    w, b, epoch, last_mistakes = [0.1, -0.2], 0.0, 0, None
        if auto and frames % 15 == 0 and points:
            w, b, last_mistakes = L.train_epoch(w, b, points, 0.1)
            epoch += 1
            if last_mistakes == 0:
                auto = False
        screen.fill(C["bg"])
        pygame.draw.rect(screen, C["card"], (100, 40, PLOT, PLOT), border_radius=8)
        y1, y2 = L.boundary_y(w, b, -1), L.boundary_y(w, b, 1)
        if y1 is not None and y2 is not None:
            pygame.draw.line(screen, C["warn"], to_px(-1, y1), to_px(1, y2), 3)
        for (x, y), label in points:
            px, py = to_px(x, y)
            ok = L.predict(w, b, (x, y)) == label
            color = C["accent"] if label else C["accent2"]
            if label:
                pygame.draw.rect(screen, color, (px - 7, py - 7, 14, 14))
            else:
                pygame.draw.circle(screen, color, (px, py), 7)
            if not ok:
                pygame.draw.circle(screen, C["bad"], (px, py), 12, 2)
        acc = L.accuracy(w, b, points)
        hud = f"epoch {epoch}   w = [{w[0]:.2f}, {w[1]:.2f}]  b = {b:.2f}   accuracy {acc:.0%}   mistakes {last_mistakes}"
        screen.blit(font.render(hud, True, C["text"]), (16, 10))
        help_text = "L-click = class 1 (square) | R-click = class 0 (circle) | SPACE epoch | A auto | C clear | R reset"
        screen.blit(font.render(help_text, True, C["muted"]), (16, H - 30))
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
