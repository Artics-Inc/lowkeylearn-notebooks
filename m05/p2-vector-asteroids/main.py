"""P2 Vector Asteroids: run with `python main.py`."""
import random
import sys
from pathlib import Path

import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402

W, H = 900, 640


def spawn_rocks(n):
    rocks = []
    for _ in range(n):
        pos = (random.uniform(0, W), random.uniform(0, H))
        vel = L.vec_scale(L.heading_vector(random.uniform(0, 360)), random.uniform(0.5, 2.0))
        rocks.append({"pos": pos, "vel": vel, "r": random.choice([18, 28, 40])})
    return rocks


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Vector Asteroids")
    font = pygame.font.SysFont(None, 30)
    clock = pygame.time.Clock()
    ship = {"pos": (W / 2, H / 2), "vel": (0.0, 0.0), "angle": 0.0}
    bullets, rocks, score, lives = [], spawn_rocks(5), 0, 3
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                d = L.heading_vector(ship["angle"])
                bullets.append({"pos": L.vec_add(ship["pos"], L.vec_scale(d, 20)), "vel": L.vec_scale(d, 9), "ttl": 60})
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            ship["angle"] -= 4
        if keys[pygame.K_RIGHT]:
            ship["angle"] += 4
        if keys[pygame.K_UP]:
            ship["vel"] = L.vec_add(ship["vel"], L.vec_scale(L.heading_vector(ship["angle"]), 0.15))
        ship["vel"] = L.vec_scale(ship["vel"], 0.99)  # friction
        ship["pos"] = L.wrap_position(L.vec_add(ship["pos"], ship["vel"]), W, H)
        for b in bullets:
            b["pos"] = L.wrap_position(L.vec_add(b["pos"], b["vel"]), W, H)
            b["ttl"] -= 1
        bullets = [b for b in bullets if b["ttl"] > 0]
        for r in rocks:
            r["pos"] = L.wrap_position(L.vec_add(r["pos"], r["vel"]), W, H)
        for r in rocks[:]:
            for b in bullets[:]:
                if L.collides(r["pos"], r["r"], b["pos"], 3):
                    rocks.remove(r)
                    bullets.remove(b)
                    score += 10
                    break
            else:
                if L.collides(r["pos"], r["r"], ship["pos"], 14):
                    lives -= 1
                    rocks.remove(r)
                    ship.update(pos=(W / 2, H / 2), vel=(0.0, 0.0))
        if not rocks:
            rocks = spawn_rocks(6)
        screen.fill(C["bg"])
        d = L.heading_vector(ship["angle"])
        side = (-d[1], d[0])
        nose = L.vec_add(ship["pos"], L.vec_scale(d, 18))
        left = L.vec_add(L.vec_add(ship["pos"], L.vec_scale(d, -12)), L.vec_scale(side, 10))
        right = L.vec_add(L.vec_add(ship["pos"], L.vec_scale(d, -12)), L.vec_scale(side, -10))
        pygame.draw.polygon(screen, C["accent"], [nose, left, right], 2)
        for b in bullets:
            pygame.draw.circle(screen, C["warn"], b["pos"], 3)
        for r in rocks:
            pygame.draw.circle(screen, C["accent2"], r["pos"], r["r"], 2)
        speed = L.vec_length(ship["vel"])
        screen.blit(font.render(f"score {score}   lives {lives}   speed {speed:.2f}", True, C["muted"]), (16, 12))
        if lives <= 0:
            screen.blit(font.render("GAME OVER: close the window to quit", True, C["bad"]), (W // 2 - 200, H // 2))
            ship["vel"] = (0.0, 0.0)
        pygame.display.flip()
        clock.tick(60)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
