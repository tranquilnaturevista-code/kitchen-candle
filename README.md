# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/tranquilnaturevista-code/kitchen-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/tranquilnaturevista-code/kitchen-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

A short, beginner-followable DIY scented candle recipe inspired by
Mahogany Teakwood, built only from its public notes — rich mahogany,
black teakwood, dark oak, and frosted lavender. It is an original
inspired-by blend, not the proprietary formula.

The recipe is weighable and pourable: 200 g soy wax with 20 g of
fragrance oils (a 10% load — mahogany 8 g, teakwood 6 g, dark oak
4 g, frosted lavender 2 g), one pre-tabbed ECO-14 cotton wick in a
250 ml jar, melt/mix/pour steps with temperatures, a 10-day cure,
and one burn-safety note.

## How it works

`main.py` is the entrypoint. It holds the recipe text, validates it
against the competition gate (UTF-8 text, 1–1000 characters, not
only whitespace), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, otherwise `/output/entry.txt`, creating
the output directory if needed (with a local `output/` fallback if
`/output` is not writable). Standard library only, fully
deterministic — no network, no randomness.

## Run it

```sh
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
