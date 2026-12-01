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

- **Bitboards** — 32-square board as Python ints; precomputed step / jump /
  mid-square tables; capture-first move generation with recursive multi-jumps
  (crowning ends a move, per the rules).
- **Iterative deepening with a fixed node budget** (8,000 nodes/move) — never a
  clock, so the search is fully deterministic: same position + same trial seed =
  same move, every time.
- **Transposition table** (exact / lower / upper bounds, mate-score ply
  adjustment), **PVS** (null windows), **LMR** (late-move reductions),
  **2 killer moves per ply** + **history heuristic** for move ordering.
- **Quiescence** through all forced captures (no horizon effect on capture lines).
- **Evaluation** — material (man 100, king 130) + piece-square tables (advance,
  centre, back-rank) + a trade term favouring trading when ahead
  (`mat * (24 - pieces) / 96`), matching the house engine's shape.
- **Determinism** — no clock in the search, no unseeded randomness; all
  tie-breaks come from the fixed node budget and the trial seed. Verified: 4
  full practice games replayed in two fresh processes each — 233 moves,
  byte-identical.

## Results (local practice trials, Node env + official scorer)

| Trial | Elo | W / D / L | Wall |
|-------|-----|-----------|------|
| trial-0 | 1277 | 5 / 14 / 5 | 240 s |
| trial-0 (re-run) | 1216 | 2 / 19 / 3 | 225 s |
| trial-1 | 1223 | 4 / 14 / 6 | 223 s |
| trial-2 | 1208 | 2 / 16 / 6 | 215 s |
| **mean** | **1231** | | |

Practice ladder (calibrated): random 0, depth-1 594, depth-2 697, depth-4 911,
depth-6 1087, depth-8 1235, nodes-32k 1285, nodes-125k 1385. Baseline
(checkers-lite port, fixed depth 7) is ~1160 Elo. Worst single move sampled:
373 ms (limit 10 s); total think ~222 s of the 360 s budget.

## Files

- `main.py` — the whole engine (3,887 bytes, Python 3.13 stdlib only). It reads
  no other file in this repo.
- `README.md` — this file.
- `LICENSE` — MIT.

## Credits

- Starting point: **checkers-lite** by ljiang9 (MIT) — the baseline engine this
  entry improves on (fixed depth 7, no packing). This entry is a fresh
  re-implementation with iterative deepening, a node budget, PVS/LMR, a
  transposition table and a stronger evaluation.
- The bounty starter (`starter/`) in the make.fun kit.
- The house engine in the kit (MIT) for the evaluation shape and the practice
  ladder.

## License

MIT — see `LICENSE`.
