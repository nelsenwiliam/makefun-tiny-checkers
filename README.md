# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nelsenwiliam/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nelsenwiliam/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts, 8x8) engine in a single `main.py` of at most
4,096 bytes, written for make.fun's
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
bounty ($250). It plays up to 24 games against the house ladder, from a
random mover up to alpha-beta engines giving a man or two of odds.

## The engine

- Negamax alpha-beta with iterative deepening under a fixed node budget
  (18,000 nodes a move in games 1-8, 12,000 after, doubled with 12 pieces
  or fewer), so every trial replays deterministically — no clock, no
  randomness.
- Transposition table with exact/lower/upper bounds, capture-first move
  ordering with crowning and advancement bonuses, and quiescence search
  through forced captures.
- Evaluation: material (man 100, king 140) plus piece-square terms —
  accelerating advancement, centre bonus, edge penalty, back-rank guards,
  king centralisation — and a trade term that makes a material lead count
  more as pieces come off the board.
- Full move generator for OpenSpiel's dialect: compulsory captures with
  free choice, multi-jumps, crowning ends the move, no flying kings.
- Pure Python standard library, talks to the env over HTTP only.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

`POST /game` serves the game in play; while it is your move, the engine
answers with `POST /move`. It exits when the env answers `status: done`.

## Testing

Validated locally against the kit's own env referee: the move generator
matched the env's legal moves on 1,200+ served positions with zero
mismatches, and the same position always gets the same move (checked on
1,353 replayed positions). Practice trials on the kit's instances score
around 1,050-1,180 Elo on the ladder's calibrated scale — the final
configuration scored 1,152 on trial-0 (4 wins, 15 draws, 5 losses,
mostly against the depth-8 house engine) — with a full trial using
roughly 230 of the 360 seconds of clock.

## Size

`main.py` is 4,038 bytes as committed, inside the 4,096-byte cap; the whole
repository is under the 8,192-byte snapshot cap. MIT licensed.
