# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Melissaa-source-droid/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Melissaa-source-droid/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong English-draughts engine in one 4 KB Python file (`main.py`), built for the [make.fun tiny checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

- Own move generator: compulsory captures, multi-jumps, crowning ends the move.
- Alpha-beta search with a transposition table, quiescence through forced captures, and capture/crowning move ordering.
- Material + piece-square evaluation (advancement, centre, back-rank guard, king centralisation).
- Iterative deepening to a fixed depth (9 in the middlegame, deeper in the endgame) under a fixed node budget — never a clock, so replays reproduce every move.

`main.py` talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays the whole trial. Standard library only.

## License

MIT — see [LICENSE](LICENSE).
