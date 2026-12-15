"""P8 Q-Learning Maze: your graded logic. `python main.py` shows the agent learning; this file is what's graded.

The grader trains your agent on a maze it has never seen and checks its greedy path reaches the goal by (nearly)
the shortest route. `run_episode` is written for you; fill in the rest. Keep the function names.
"""
import numpy as np


def choose_action(q_row, epsilon, rng):
    """Epsilon-greedy: a random action with probability epsilon, otherwise the best one (ties: lowest index)."""
    return 0


def q_update(Q, s, a, r, s_next, done, alpha, gamma):
    """Q-learning update in place; no bootstrap after a terminal step. Returns Q."""
    return Q


def epsilon_at(episode, start=1.0, end=0.05, decay_episodes=300):
    """Exploration that starts high and falls linearly to `end` over `decay_episodes`, then stays there."""
    return end


def run_episode(env, Q, epsilon, alpha, gamma, rng, max_steps=200):
    """Play one episode, learning as you go. Returns (total reward, steps taken)."""
    s, total = env.reset(), 0.0
    for step in range(1, max_steps + 1):
        a = choose_action(Q[s], epsilon, rng)
        s2, r, done = env.step(a)
        q_update(Q, s, a, r, s2, done, alpha, gamma)
        total += r
        s = s2
        if done:
            return total, step
    return total, max_steps


def train(env, episodes=800, alpha=0.5, gamma=0.95, seed=0):
    """Train from scratch with decaying epsilon. Returns (Q, list of episode rewards)."""
    Q = np.zeros((env.n_states, env.n_actions))
    return Q, []
