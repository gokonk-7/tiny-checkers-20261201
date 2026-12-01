# Tiny Checkers — 4 KB English draughts engine

A checkers engine in one file of Python (`main.py`, ≤ 4,096 bytes, stdlib
only) for the make.fun bounty `tiny-checkers-01-run-20261201`.

It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`, `/move`,
`/resign`) and picks each move with an alpha-beta search: bitboard move
generation (compulsory captures, multi-jumps, crowning ends the move),
iterative deepening to a fixed node budget (deterministic — no clock, no
unseeded randomness), a transposition table, killer/history move ordering,
capture quiescence, and an incremental evaluation (material + piece-square
terms + a trade bonus).

Run: `MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py`
