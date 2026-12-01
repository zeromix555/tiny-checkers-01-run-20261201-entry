# tiny-checkers-01 — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zeromix555/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zeromix555/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

[Play the bounty on make.fun](https://make.fun/c/tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers) engine in a single `main.py` of 4,092
bytes, Python 3.13 standard library only. It plays the house ladder through
the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play,
`POST /move` plays a move, and the trial ends when the env answers `done`.

## The engine

- Bitboard move generation (32 dark squares), compulsory captures with full
  multi-jump sequences, crowning ends the move, no-move loses.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (15,000 nodes a depth), so every move is deterministic: no wall clock,
  no unseeded randomness. A replay plays the same moves.
- Transposition table, two killer moves a ply, history heuristic, capture
  ordering by kings taken, quiescence on captures only.
- Evaluation: material (man 100, king 175) plus piece-square terms —
  advancement for men, centrality for kings.
- The 40-ply no-capture draw and the 400-ply cap are scored as draws in
  the search, so a winning line never shuffles into a draw.

## Layout

- `main.py` — the whole engine (4,092 bytes, the only code file)
- `LICENSE` — MIT
