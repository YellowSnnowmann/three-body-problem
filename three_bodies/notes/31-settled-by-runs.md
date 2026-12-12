# 31. Open starts settled by longer runs

**The question.** 89 sampled starts in `data/any_start_longer.csv` had no answer: 70 late and 19
never ended. One of them, 1991, was since proved to leave (note 10). Can exact runs end more of
them, so that they stop waiting on the open claim?

**How.** `settle_starts_run.py` asks `any_start.chem.py` the same question as before,
`what_happens_to(rows, "1/1000")`, with no time. No program that proves anything was changed. A final
answer is *leaves* (one body leaves for good, and the other two never come within 1/1000 m) or *hit*
(two come within 1/1000 m, give or take 1%). A run that reached its limit proves nothing.

The rows are in `data/settle_starts.csv`, with each time as an exact fraction. For a late row,
`reached (s)` and `steps` are those of the last try only, as a run starts over when it needs more
bits.

## What came out

23 starts that had no answer now have one, and 1991 has its answer again. **9 hit and 14 leave.**

| Start | Answer | Who | Sure at (s) |
| --- | --- | --- | --- |
| 317 | hit | bodies 0 and 2 | 1486.932 |
| 829 | hit | bodies 0 and 1 | 1382.625 |
| 1129 | hit | bodies 1 and 2 | 4227.335 |
| 1147 | hit | bodies 0 and 1 | 7655.983 |
| 1484 | hit | bodies 0 and 1 | 4771.578 |
| 1639 | hit | bodies 0 and 2 | 61345.744 |
| 1743 | hit | bodies 0 and 1 | 4596.526 |
| 1867 | hit | bodies 1 and 2 | 3384.298 |
| 1996 | hit | bodies 0 and 2 | 5749.200 |
| 100 | leaves | body 1 | 6426.182 |
| 350 | leaves | body 2 | 23785.536 |
| 380 | leaves | body 1 | 19518.653 |
| 1181 | leaves | body 1 | 89679.487 |
| 1390 | leaves | body 2 | 1373.448 |
| 1614 | leaves | body 0 | 41832.363 |
| 1625 | leaves | body 2 | 8323.695 |
| 1739 | leaves | body 0 | 13768.456 |
| 1769 | leaves | body 2 | 12484.584 |
| 1790 | leaves | body 2 | 17872.396 |
| 1799 | leaves | body 0 | 26625.251 |
| 1835 | leaves | body 0 | 2247.233 |
| 1922 | leaves | body 1 | 59821.333 |
| 1965 | leaves | body 2 | 12746.814 |
| 1991 (note 10 had it) | leaves | body 2 | 535.786 |

Bodies are numbered from 0. All but start 100 are in the case *any pair* of note 14. Of its 71
open starts, 9 hit and 14 leave (13 new), and 48 stay open. Of the 11 whose exact runs were stopped
there with no result, 8 are now ended: 1790, 1799, 1835, 1922, 1965, and 1991 leave, and 1867 and
1996 hit.

Of the 88 starts that were open before these runs, 65 are left.

## What was not settled, and why

65 runs reached their limit: 43 at 90 minutes and 22 at 3 hours.

```text
71, 89, 98, 101, 124, 179, 192, 220, 237, 262, 292, 300, 306, 341, 376, 379, 386, 422,
460, 470, 530, 554, 646, 663, 707, 722, 726, 785, 837, 882, 893, 1059, 1072, 1098, 1101,
1102, 1126, 1149, 1185, 1265, 1288, 1296, 1306, 1320, 1329, 1452, 1492, 1502, 1505, 1522,
1532, 1544, 1557, 1564, 1609, 1641, 1652, 1665, 1680, 1749, 1772, 1916, 1947, 1955, 1987
```

The likely causes, read from the rows and not tested one by one:

- **More bits.** A run that needs more bits starts again from time 0, with half as many again: 160,
  240, 360, 540, 810, 1215. Many late runs were on 540 bits or more when they stopped. Each step
  costs more there, and the earlier tries are lost.
- **Long times.** Other runs need few bits and are just long. They had not yet come to a body that
  leaves.

So late does not mean that the start stays.

## Floats were often wrong about the fate

Floats only chose the order of the runs. They are not results. Note 14 had floats that saw 33 open
any-pair starts fly off, and two hit (317 and 1743). The two hits are now proved. Of the 33, 12 are
proved to leave, 5 are proved to **hit** (829, 1484, 1639, 1867, 1996), and 16 stay open. So a float
guess of *leaves* is not safe to build on.

## Speed

- The programs need no packages, so PyPy 3.11 runs them. On one start it took 44 s where CPython took
  66 s, for the same 8,000 steps.
- Start 829 reached a time of 190 s in about 90 s when its first try had 360 bits. With the ladder
  from 160 bits it took over 1,200 s to pass 150 s. `--bits` sets the first try. It changes cost and
  not truth. The batch did not use it, as it makes easy starts 3 to 4 times dearer.

## How far to trust the rows

The answers are those of the existing programs, on exact numbers. The batch ran them under PyPy,
which the project does not use otherwise. So ten answers were run again under CPython 3.12: 100,
317, 350, 829, 1390, 1625, 1769, 1835, 1867, and 1965. All ten gave the same answer, body, exact
time, steps, and bits (`data/settle_starts_cpython.csv`). The other 14 answers were run under PyPy
only. Before the batch, PyPy also gave the earlier CPython answers for 35 and 394, to the step.

The joins are those that `any_start.chem.py` lists at its top. That its programs compute the formulas
was checked by reading. chemlean was at commit `4146822`.

## Reproduce

One start, with the project's own Python:

```sh
uv run python three_bodies/settle_starts_run.py --one 317 --seconds 20000
```

Many, with a queue file of numbers, one to a line:

```sh
PYTHONPATH=../chemlean/src PYTHONDONTWRITEBYTECODE=1 nice pypy3.11 \
    three_bodies/settle_starts_run.py --queue queue.txt --workers 32 --seconds 10800 \
    --out three_bodies/data/settle_starts.csv --logs logs
```

This batch used at most 40 runs at once: a limit of 3 hours a run for the first 45 starts, and 90
minutes for the other 44.
