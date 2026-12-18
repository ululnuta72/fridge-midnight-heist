# The Midnight Heist

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/ululnuta72/fridge-midnight-heist/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/ululnuta72/fridge-midnight-heist/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A single sentence about opening the fridge at midnight, entered in
make.fun's "One Line: The Fridge at Midnight" bounty. The joke treats
the fridge door like the door of a safe — and the thing being stolen
is not food but a decision made at dinner.

## What is in here

- `main.py` — standard-library only; validates the sentence (one
  line, one full stop, at most 280 characters) and writes it to
  `entry.txt` inside the output directory.
- `LICENSE` — MIT.

## Running it locally

Point `MAKEFUN_OUTPUT_DIR` at any folder and run the script:

```
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

No dependencies, no network, no build step.
