# P8 · Q-Learning Maze

An agent starts knowing nothing about a maze. It wanders, falls into pits (−10), and finds the goal (+10).
Every move costs 0.1, so shorter routes score higher. Watch Q-learning (Module 51) turn those rewards into a plan.

**Controls:** Space one episode · A auto-train · V show or hide values · R reset.

## Your job: `logic.py`

| Function | Meaning |
|---|---|
| `choose_action(q_row, epsilon, rng)` | epsilon-greedy: random with probability epsilon, otherwise the best action (lowest index on ties) |
| `q_update(Q, s, a, r, s_next, done, alpha, gamma)` | the Q-learning update, in place; no bootstrap after a terminal step |
| `epsilon_at(episode)` | starts at 1.0 and falls linearly to 0.05 over 300 episodes, then stays |
| `train(env, episodes, alpha, gamma, seed)` | fresh Q-table, decaying epsilon, `run_episode` each episode; return `(Q, rewards)` |

`grid.py` is the maze (`GridWorld`) and `greedy_path`. The grader trains your agent on a **different, bigger
maze** and checks the greedy path reaches the goal in no more than two moves over the shortest route.

## Run it

```bash
pip install numpy pygame-ce
python main.py
```

## Make it portfolio-ready

Record a short GIF of the agent learning, plot reward per episode, and try a bigger maze of your own. What
happens with epsilon fixed at 0? With the discount at 0.5?
