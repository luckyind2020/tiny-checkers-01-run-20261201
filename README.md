# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/luckyind2020/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/luckyind2020/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Size](https://img.shields.io/badge/main.py-4078%20bytes-green)](#)

The strongest checkers engine in 4 KB of Python — a make.fun bounty entry.

## Engine

`main.py` (4,078 bytes, stdlib only) plays 8x8 English draughts against the
house ladder over HTTP (`MAKEFUN_ENV_URL`). No model calls, no clock in the
search: fully deterministic, so a replay plays the same moves.

- Negamax alpha-beta with iterative deepening (max depth 12) and a fixed
  node budget per move (25k opening / 45k middlegame / 90k endgame)
- Transposition table with best-move ordering, killer moves, MVV capture
  ordering, quiescence search through forced captures
- Evaluation: material (man 100, king 250), man advancement, king
  centrality, back-rank guard
- Rules: OpenSpiel English draughts — compulsory capture, multi-jump must
  continue, crowning ends the move, no flying kings

## Run

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
