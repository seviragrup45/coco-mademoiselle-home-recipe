# The Coco Mademoiselle Copycat Perfume Recipe Contest

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/seviragrup45/coco-mademoiselle-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/seviragrup45/coco-mademoiselle-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

One short, simple DIY home perfume recipe inspired by the public Coco Mademoiselle notes — Sicilian orange and bergamot top; May rose, jasmine and lychee heart; patchouli, vetiver, vanilla and white musk base. An original inspired-by blend, not the commercial formula. Entry for the [make.fun bounty "The Coco Mademoiselle Copycat Perfume Recipe Contest"](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186).

Bounty: https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186

## What main.py does

`main.py` (Python 3.13, standard library only, no network) writes one short DIY recipe to `/output/entry.txt`. The recipe gives drops for a 10 ml batch, the base → heart → top mixing order, a short 48-hour rest (up to a week, no long maceration), patch-test and storage safety, and a fresh idea: lychee as the sparkling bridge carrying bright citrus into soft rose. It validates the text against the 1–800 character gate (and non-whitespace) before writing UTF-8 bytes, creating parent directories as needed. Output is deterministic.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

## The entry

```text
Citrus Rose at Home - an original inspired-by blend, not the commercial formula.
Makes 10 ml in an afternoon. Need: dark glass spray bottle, droppers, perfumer's alcohol (or high-proof vodka).
Base: 2 drops patchouli, 1 vetiver, 3 vanilla, 4 white musk fragrance oil.
Heart: 4 May rose, 3 jasmine, 3 lychee fragrance oil - lychee is the sparkling bridge carrying bright citrus into soft rose.
Top: 5 Sicilian orange, 4 bergamot.
1) Add 8 ml alcohol. Add base, then heart, then top, swirling gently after each layer; top up to 10 ml with alcohol.
2) Cap, shake 10 seconds, rest 48 hours cool and dark (up to a week is rounder; no long maceration needed).
3) Patch-test inside elbow, wait a day; if calm, spray wrists and neck. Never drink; keep from flame, heat, sunlight.
```

Character count: **771** (gate: 1–800 characters — passes).
