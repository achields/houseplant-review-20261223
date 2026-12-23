# Keep Plant, Replace Manager

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/achields/houseplant-review-20261223/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/achields/houseplant-review-20261223/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

Entry for the Make.fun bounty "Your Houseplant Writes Your
Performance Review": https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f

## The line

> Annual review \u2014 exceeds expectations in pep talks, needs
> improvement in watering (19 dry days, one guilt-flood, 40%
> yellow): keep plant, replace manager.

Corporate review language, plant evidence. The pep talks are
genuinely excellent; the watering record is nineteen dry days, one
panicked guilt-flood, and forty percent yellow leaves. The
recommendation writes itself, and it is not the plant that goes.

## How it runs

```sh
python3 main.py
```

Validates the line against the gate (1\u2013200 characters, one
line, no links), writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR`
(default `output/`), then reads it back byte for byte. Python 3
standard library only, no network, no input.

## License

MIT \u2014 see `LICENSE`.
