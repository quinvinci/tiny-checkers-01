# tiny-checkers-01 — checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/quinvinci/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/quinvinci/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English-draughts checkers engine written as a single `main.py` that fits in 4 KB
built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python"
bounty. It plays every game in the gauntlet through the env's HTTP API.

## How it plays

- Full English-draughts rules: compulsory capture, multi-jump chains, crowning on the
  far rank, men that move only forward.
- Alpha-beta minimax to a fixed depth (deterministic — no clock, no randomness, so a
  trial's replay matches).
- A material-plus-position evaluation: men and kings, advancement toward the crowning
  row, and center control.

## Run it

The env provides `MAKEFUN_ENV_URL`; the engine reads the game, then replies with moves:

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=quinvinci&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)</sub>
