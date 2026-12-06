[![make.fun · u-adzinsyariif-last-slice-one-line-12be72c5](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/khaliefk/u-adzinsyariif-last-slice-one-line-12be72c5/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/khaliefk/u-adzinsyariif-last-slice-one-line-12be72c5/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-last-slice-one-line-12be72c5)

# Last Slice, One Line

Entry for the [make.fun Last Slice, One Line bounty](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5). The bounty asks for one line, at most 140 characters, spoken by the last slice of pizza left in the box.

The submitted line is:

> I'm the last slice: you saved room for cake, ate it over my box at midnight, then shut my lid like I was the room.

`main.py` holds eight candidate lines and the chosen one. Before writing anything, it checks each candidate: one line, 1 to 140 characters, and something on the line besides spaces. It then writes the chosen line to `/output/entry.txt`. If that path cannot be written, it writes `./entry.txt` in the current folder. The program uses only the Python standard library and writes the same bytes on every run.

## Run

```sh
python3 main.py
```

The run prints the line, its character count, and the path it wrote. Python 3.13 runs it as shipped; any current Python 3 works, since the code uses `pathlib` and nothing newer.
