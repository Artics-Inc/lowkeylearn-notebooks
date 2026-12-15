"""P8 Q-Learning Maze: run with `python main.py`. Watch an agent learn the maze from nothing but rewards."""
import sys
from pathlib import Path

import numpy as np
import pygame

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _common import PALETTE as C, smoke_frames  # noqa: E402

import logic as L  # noqa: E402
from grid import MAZE, MOVES, GridWorld, greedy_path  # noqa: E402

CELL = 96
W, H = 5 * CELL + 280, 5 * CELL + 80


def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("LowkeyLearn · Q-Learning Maze")
    font = pygame.font.SysFont(None, 24)
    small = pygame.font.SysFont(None, 18)
    clock = pygame.time.Clock()
    env = GridWorld(MAZE)
    rng = np.random.default_rng(0)
    Q = np.zeros((env.n_states, env.n_actions))
    episode, rewards, auto, show_values = 0, [], False, True
    frames, limit, running = 0, smoke_frames(), True
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    rewards.append(L.run_episode(env, Q, L.epsilon_at(episode), 0.5, 0.95, rng)[0]); episode += 1
                elif e.key == pygame.K_a:
                    auto = not auto
                elif e.key == pygame.K_v:
                    show_values = not show_values
                elif e.key == pygame.K_r:
                    Q[:] = 0; episode, rewards = 0, []
        if auto:
            for _ in range(5):
                rewards.append(L.run_episode(env, Q, L.epsilon_at(episode), 0.5, 0.95, rng)[0]); episode += 1
        screen.fill(C["bg"])
        path = set(greedy_path(env, Q, limit=30)) if episode else set()
        for s in range(env.n_states):
            r, c = divmod(s, env.w)
            rect = pygame.Rect(20 + c * CELL, 50 + r * CELL, CELL - 4, CELL - 4)
            kind = env.cell(s)
            color = {"#": C["muted"], "G": C["accent2"], "P": C["bad"]}.get(kind, C["card"])
            pygame.draw.rect(screen, color, rect, border_radius=6)
            if s in path and kind in ".S":
                pygame.draw.rect(screen, C["warn"], rect, 3, border_radius=6)
            if kind in ".S" and show_values:
                best = int(np.argmax(Q[s]))
                cx, cy = rect.center
                for a, (dr, dc) in enumerate(MOVES):
                    length = max(0.0, min(1.0, (Q[s, a] + 2) / 12)) * CELL * 0.4
                    col = C["warn"] if a == best and Q[s].max() != 0 else C["muted"]
                    pygame.draw.line(screen, col, (cx, cy), (cx + dc * length, cy + dr * length), 3 if a == best else 1)
                screen.blit(small.render(f"{Q[s].max():.1f}", True, C["text"]), (rect.x + 4, rect.bottom - 16))
            if kind in "SGP":
                screen.blit(font.render(kind, True, C["text"]), (rect.x + 6, rect.y + 4))
        recent = np.mean(rewards[-20:]) if rewards else 0.0
        info = [f"episode {episode}", f"epsilon {L.epsilon_at(episode):.2f}", f"avg reward (last 20) {recent:.1f}",
                "", "SPACE one episode", "A auto-train", "V show values", "R reset"]
        for i, line in enumerate(info):
            screen.blit(font.render(line, True, C["text"] if i < 3 else C["muted"]), (5 * CELL + 40, 60 + i * 28))
        screen.blit(font.render("Q-learning: rewards spread back from the goal, one square at a time", True, C["muted"]), (20, 16))
        pygame.display.flip()
        clock.tick(30)
        frames += 1
        if limit and frames >= limit:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()
