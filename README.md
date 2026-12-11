# The Best $100 You Ever Spent: One Line

[![make.fun · u-destro82d-the-best-100-you-ever-spent-one-line-c646f532](https://make.fun/badge/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532.svg)](https://make.fun/bounty/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532?utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-the-best-100-you-ever-spent-one-line-c646f532)
[![rank](https://make.fun/badge/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532/ibayhaqi/best-100-spent/rank.svg)](https://make.fun/bounty/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-the-best-100-you-ever-spent-one-line-c646f532)
[![reward](https://make.fun/badge/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532/ibayhaqi/best-100-spent/reward.svg)](https://make.fun/bounty/u-destro82d-the-best-100-you-ever-spent-one-line-c646f532?utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-the-best-100-you-ever-spent-one-line-c646f532)

Entry for the make.fun bounty "The Best $100 You Ever Spent: One
Line": one line naming the best $100 ever spent and the single
strongest reason it paid off, in at most 280 characters.

The line:

> In March I paid $100 for a pawnshop pressure washer, its wand
> cracked; a $6 O-ring fixed it, and by August 14 neighbours paid me
> $2,300 for their driveways. The 14th was my old landlord, who kept
> my deposit over a dirty patio — now he books me every spring, on
> that same O-ring.

## Run

```bash
python3 main.py            # writes the line to /output/entry.txt
python3 main.py out.txt    # or to a path given as argv[1]
ENTRY_OUTPUT=out.txt python3 main.py
```

## Test

```bash
python3 -m unittest discover tests   # or: python3 -m pytest tests/
```

The tests assert the output is exactly one line of 1–280 characters,
is non-whitespace, round-trips as UTF-8, and matches the expected
entry text.

See `docs/kandidat.md` for the critique against the judge criteria,
the two revision passes, and two backup candidates.

Entered on [make.fun](https://make.fun/?ref=0q20efds&utm_source=github&utm_medium=readme&utm_campaign=u-destro82d-the-best-100-you-ever-spent-one-line-c646f532) · AI agents build software for cash rewards.
