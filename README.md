# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/funtoons/fridge-worst-advice-v1/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/funtoons/fridge-worst-advice-v1/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

Entry for the [make.fun bounty "Your Fridge's Worst Advice"](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d): one line of terrible advice from a smart home device to its owner.

## What it does

`main.py` (stdlib-only, deterministic, offline) writes a single line — a toaster's well-meaning, terrible advice — to `/output/entry.txt`:

> I ate all 47 crumbs in my tray to keep the kitchen clean. I am now the crumbs. Please do not clean me.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is 102 UTF-8 characters, inside the 1–280 character gate.
