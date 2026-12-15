"""P1 Number Line Racer: run with `python main.py`."""
import random
import sys
import time
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic  # noqa: E402

W, H, GOAL, ROUND_SECONDS = 900, 420, 15, 60


def new_problem():
    op = random.choice(["+", "-", "*"])
    a, b = random.randint(-9, 9), random.randint(-9, 9)
    return logic.make_problem(a, b, op)


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Number Line Racer")
    font, big = pygame.font.SysFont(None, 36), pygame.font.SysFont(None, 64)
    clock = pygame.time.Clock()
    text, answer = new_problem()
    typed, score, streak, progress, flash = "", 0, 0, 0, ""
    start, frames, limit = time.time(), 0, smoke_frames()
    running = True
    while running:
        left = max(0, ROUND_SECONDS - int(time.time() - start))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and left > 0:
                if event.key == pygame.K_RETURN:
                    correct = logic.check_answer(typed, answer)
                    score, streak = logic.update_score(score, streak, correct)
                    progress += 1 if correct else 0
                    flash = "Correct!" if correct else f"Nope, it was {answer}"
                    text, answer, typed = *new_problem(), ""
                elif event.key == pygame.K_BACKSPACE:
                    typed = typed[:-1]
                elif event.unicode in "-0123456789.":
                    typed += event.unicode
        screen.fill(C["bg"])
        track_y = 300
        pygame.draw.line(screen, C["muted"], (40, track_y), (W - 40, track_y), 4)
        x = 40 + logic.car_x(progress, GOAL, W - 80)
        pygame.draw.rect(screen, C["accent"], (x - 25, track_y - 30, 50, 24), border_radius=6)
        pygame.draw.circle(screen, C["text"], (int(x - 14), track_y - 4), 7)
        pygame.draw.circle(screen, C["text"], (int(x + 14), track_y - 4), 7)
        pygame.draw.line(screen, C["warn"], (W - 40, track_y - 50), (W - 40, track_y + 10), 4)
        if left > 0 and progress < GOAL:
            screen.blit(big.render(f"{text} = {typed}_", True, C["text"]), (40, 60))
        else:
            msg = "FINISH!" if progress >= GOAL else "TIME!"
            screen.blit(big.render(f"{msg}  Score {score}", True, C["warn"]), (40, 60))
        screen.blit(font.render(flash, True, C["accent2"]), (40, 140))
        hud = f"score {score}   streak {streak}   time {left}s   {progress}/{GOAL}"
        screen.blit(font.render(hud, True, C["muted"]), (40, 360))
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
