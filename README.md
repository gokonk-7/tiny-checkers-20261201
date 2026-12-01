# Tiny Checkers — 4 KB English draughts engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gokonk-7/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gokonk-7/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one file of readable Python (`main.py`, 4,086 bytes,
stdlib only) for the make.fun bounty `tiny-checkers-01-run-20261201`.

It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`,
`/resign`) and picks each move with an alpha-beta search: bitboard move
generation (compulsory captures, multi-jumps, crowning ends the move),
iterative deepening to a fixed node budget of 3,000 nodes a move
(deterministic — no clock, no unseeded randomness), a transposition table,
killer move ordering, capture quiescence, and an evaluation (material +
piece-square terms + a trade bonus). A move packs as
`from | to<<5 | crown<<10`, captures as a bitmask of jumped squares.

Local checks: perft from the start matches the oracle through depth 6
(7, 49, 302, 1469, 7361, 36768); the root move is deterministic (same
position, same move, every time); worst root move 0.16 s at the 3,000-node
budget. A full local run of practice trial-0 against the kit env, scored
with the kit scorer, gave Elo 1040 (W5 D12 L7 over 24 games, clock to
spare); the pre-rewrite engine scored Elo 1113 (W3 D15 L6) on the same
instance.

## Run

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

`main.py` reads no other file of this repository and uses only the Python
standard library.

---

<sub>Entered on [make.fun](https://make.fun/?ref=sqj6a0rx&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
