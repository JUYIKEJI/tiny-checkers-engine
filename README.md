# tiny-checkers-01-run-20261201 — entry v3r2
[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/JUYIKEJI/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/JUYIKEJI/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

8x8 English draughts engine in a single Python file (at most 4096 bytes,
standard library only). Written from scratch for the make.fun checkers
bounty; every line is authored here.

- Negamax + alpha-beta with PVS, a transposition table, killer moves and
iterative deepening on a fixed node budget: 20k nodes with 20+ pieces,
30k with 12-19, 40k with fewer than 12. Capture-only quiescence, so a
leaf never stands on a forced capture.
- Evaluation: man 100, king 150, plus piece-square terms (men score for
advancing and for holding the back rank; kings score for the centre).
- Deterministic: fixed node counts, no clock, no randomness, so a replay
plays the same moves.
- Talks to the env at MAKEFUN_ENV_URL: POST /game, /move. A move is the
squares its piece stands on, run together (c3d4, a3c5e7).

## Local grade

Practice trials 0-2, `grade-local --driver process --instances 3`
(2026-12-01, after fixing the import-alias bug): mean Elo **1085.7**
(90% interval 1017–1154): trial-0 Elo 1042 (6 won, 16 drawn, 2 lost),
trial-1 Elo 1093 (3 won, 17 drawn, 4 lost), trial-2 Elo 1122
(5 won, 14 drawn, 5 lost). Live times 247.1 / 275.3 / ~252 s, all inside
the 360 s trial clock. No model calls, 0 gateway requests. The 3 trials
all replay nondeterministic, which is the practice instances' own property
(the env draws a fresh house seed every trial); on scored instances the
house seed is sealed, so the replay reproduces.
