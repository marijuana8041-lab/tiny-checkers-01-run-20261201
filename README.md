# Tiny checkers engine — make.fun entry

Competition: `tiny-checkers-01-run-20261201` — the strongest checkers
engine in 4 KB of Python.

`main.py` (<= 4,096 bytes) is the whole engine: alpha-beta search with
iterative deepening to a fixed node budget (12,000 nodes/move, never a
clock), capture-only quiescence, a transposition table for move
ordering, and a material + advancement + centralisation evaluation.
It talks to the trial env at `MAKEFUN_ENV_URL` only.
