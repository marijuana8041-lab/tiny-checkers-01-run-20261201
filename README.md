[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/marijuana8041-lab/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/marijuana8041-lab/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[Bounty: tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers engine

A checkers (8x8 English draughts) engine in one Python file, under 4 KB.
It plays a trial against the house ladder through the env at
`MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move`
plays a move, and it exits when the env answers `status: "done"`.

## Search

Negamax alpha-beta with iterative deepening to a fixed node budget
(20,000 nodes a move, never a clock, so a replay plays the same moves),
a transposition table, capture-only quiescence to 30 plies, and move
ordering by the table move, then by captures taken.

## Evaluation

From the side to move: material (man 100, king 135), advancement
(+6 a rank for a man), centralisation (+3 central files, +2 central
ranks), and a +3 tempo term. A side with no legal move loses.

## Rules

Compulsory captures (multi-jumps with the same piece), crowning ends
the move, no flying kings — the OpenSpiel dialect the env referees.
