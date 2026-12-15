"""P3 Matrix Warp: run with `python main.py`."""
import sys
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402

W, H, UNIT = 800, 640, 50
SHAPE = [(0, 0), (0, 3), (2, 3), (0, 3), (0, 1.5), (1.4, 1.5)]  # the letter F


def to_screen(p):
    return (W / 2 + p[0] * UNIT, H / 2 - p[1] * UNIT)


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Matrix Warp")
    font = pygame.font.SysFont(None, 28)
    clock = pygame.time.Clock()
    M = [[1, 0], [0, 1]]
    moves = {
        pygame.K_1: L.rotation_matrix(15), pygame.K_2: [[1.1, 0], [0, 1.1]],
        pygame.K_3: [[1, 0.3], [0, 1]], pygame.K_4: [[-1, 0], [0, 1]],
    }
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key in moves:
                    M = L.mat_mul(moves[e.key], M)  # new move applied AFTER the old ones
                elif e.key == pygame.K_r:
                    M = [[1, 0], [0, 1]]
        screen.fill(C["bg"])
        for k in range(-8, 9):
            for a, b in (((k, -8), (k, 8)), ((-8, k), (8, k))):
                pa, pb = L.transform_points(M, [a, b])
                pygame.draw.line(screen, C["card"] if k else C["muted"], to_screen(pa), to_screen(pb), 1)
        pts = [to_screen(p) for p in L.transform_points(M, SHAPE)]
        pygame.draw.lines(screen, C["warn"], False, pts, 5)
        i_hat, j_hat = L.mat_vec(M, (1, 0)), L.mat_vec(M, (0, 1))
        pygame.draw.line(screen, C["accent"], to_screen((0, 0)), to_screen(i_hat), 4)
        pygame.draw.line(screen, C["accent2"], to_screen((0, 0)), to_screen(j_hat), 4)
        info = f"M = [[{M[0][0]:.2f}, {M[0][1]:.2f}], [{M[1][0]:.2f}, {M[1][1]:.2f}]]   det = {L.determinant(M):.2f}"
        screen.blit(font.render(info, True, C["text"]), (16, 12))
        screen.blit(font.render("1 rotate | 2 scale | 3 shear | 4 flip | R reset", True, C["muted"]), (16, H - 34))
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
