# Tiny checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/taigedi123/tiny-checkers-01-run-20261201-silver-kestrel/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/taigedi123/tiny-checkers-01-run-20261201-silver-kestrel/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A checkers engine in one 4 KB Python file (`main.py`, standard library
only). Bitboard alpha-beta search with a transposition table, killer moves
and history ordering, quiescence through forced captures, and iterative
deepening to a fixed 15,000-node budget per move. Deterministic: no clock,
no randomness, no model calls. Evaluation: material (man 100, king 130),
piece-square terms and a trade bonus.

It plays every game through the env at `MAKEFUN_ENV_URL`: `POST /game {}`
serves the game in play, `POST /move {"game": n, "move": "c3d4"}` plays a
move, and the loop ends when the env answers status `"done"`. Practice
trials score around 1,300 Elo on the house ladder (depth-8 / nodes-32k
level).

## Licence

MIT — see LICENSE.
