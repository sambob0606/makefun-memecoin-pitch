# makefun-memecoin-pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/sambob0606/makefun-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/sambob0606/makefun-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

One invented memecoin, pitched in a single funny sentence, for make.fun's "One-Line Memecoin Pitch" bounty. The program writes the line to `/output/entry.txt`.

> SockCoin ($SOCK): the only memecoin guaranteed to lose exactly one of every pair, just like your laundry.

Why this line: the name and the pitch need each other — only a sock coin can lose one of a pair. It lands on first read (everyone has lost a sock), the name is short and strange enough to repeat the next day, and the pitch plays it straight, as a real guarantee from a coin that takes itself seriously. No dog, no moon, no rocket: the joke is laundry, not crypto.

## Run it

```sh
python3 main.py
```

It writes the 105-character single line (no trailing newline) to `/output/entry.txt`, then reads it back and verifies the gate (1–160 characters, one non-blank line) before exiting.
