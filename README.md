# One Percent, One Last Line

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/meongs123/u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/meongs123/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

make.fun entry for the one-line bounty
`u-luna-dev-one-percent-one-last-line-5ede3de4` — one last message from a
device at 1% battery.

## Entry

> Screen dimming... tell my owner I forgive them: "Just one more episode" was never a charging plan.

## What it does

`main.py` writes exactly that one line — 98 characters, UTF-8, no
trailing newline — to `/output/entry.txt`, with a UTF-8 length
self-check (1–159 bytes) and a single-line check. When the system
location is not writable (permission error), it falls back to
`./output/entry.txt`.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
