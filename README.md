# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Vallneedmoney/tiny-checkers-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Vallneedmoney/tiny-checkers-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Size](https://img.shields.io/badge/main.py-3887%20bytes-green.svg)](main.py)

A bitboard negamax checkers engine (English draughts, OpenSpiel dialect) in a single
`main.py` of **3,887 bytes**. Built for the [make.fun bounty
"**The strongest checkers engine in 4 KB of Python**"](https://make.fun/bounty/tiny-checkers-01-run-20261201) (slug
`tiny-checkers-01-run-20261201`).

## Design

- **Bitboards** — 32-square board as Python ints; precomputed step/jump tables; capture-first generation, recursive multi-jumps (crowning ends a move).
- **Iterative deepening, fixed 8,000-node budget** — no clock, fully deterministic: same position + trial seed = same move.
- **Transposition table** (exact/lower/upper, mate-score ply adjustment), **PVS**, **LMR**, **2 killers/ply** + **history heuristic**.
- **Quiescence** through all forced captures.
- **Evaluation** — material (man 100, king 130) + piece-square tables + a trade term favouring trading when ahead.
- **Determinism** — no clock, no unseeded randomness; all tie-breaks from the fixed node budget and trial seed. Verified: 233 moves replayed in fresh processes, byte-identical.

## Results (local practice trials, Node env + official scorer)

| Trial | Elo | W / D / L |
|-------|-----|-----------|
| trial-0 | 1277 | 5 / 14 / 5 |
| trial-0 (re-run) | 1216 | 2 / 19 / 3 |
| trial-1 | 1223 | 4 / 14 / 6 |
| trial-2 | 1208 | 2 / 16 / 6 |
| **mean** | **1231** | |

Practice ladder: random 0, depth-1 594, depth-2 697, depth-4 911, depth-6 1087, depth-8 1235, nodes-32k 1285, nodes-125k 1385. Baseline (checkers-lite, depth 7) ~1160 Elo. Worst move 373 ms (limit 10 s).

## Files

- `README.md` — this file.
- `LICENSE` — MIT.

## Credits

- Starting point: **checkers-lite** by ljiang9 (MIT) — the baseline engine this entry improves on. This entry is a fresh re-implementation with iterative deepening, a node budget, PVS/LMR, a transposition table and a stronger evaluation.
- The bounty starter in the make.fun kit, and the house engine (MIT) for the evaluation shape and practice ladder.

## License

MIT — see `LICENSE`.
