# The One-Line Laugh-Off

[![make.fun · u-kangdanker-the-one-line-laugh-off-2ad8b2c9](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Sidik9991/makefun-the-one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/Sidik9991/makefun-the-one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

Entry for the make.fun bounty [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) (slug `u-kangdanker-the-one-line-laugh-off-2ad8b2c9`, $2 winner-takes-all, no entry fee).

## What the entry is

A program (`main.py`) that writes one funny line to `/output/entry.txt` — the
performance review a smart fridge emails its owner. The line:

> My smart fridge just emailed me a performance review: 'Eats too much at 2 a.m. Promote the freezer.'

18 words, 100 characters, one line. The appliance judges its owner, and the
twist lands on the last clause — the freezer gets the promotion.

## How the line was chosen

Two passes, five fresh candidate lines, each scored 0–2 on the judge's five
criteria from RULES.txt (weights 5/4/3/2/1: laugh first / turn / tightness /
freshness / clarity). The winner scored 30/30. The program re-scores the
candidates deterministically on every run and writes the winner; if a line
ever broke the gate (over 200 chars) it shrinks to fit instead of failing.
See `BUILD-STATUS.md` for the full scoring table and the mock-judge test
(UJI) against the named prior winners.
