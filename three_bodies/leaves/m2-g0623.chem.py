"""Leaf m2-g0623: under p > 0, l == y*p and l >= p, conclude y >= 1.

Canonical micro-obligation g0623, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-07"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g0623.

Exact hypotheses: p > 0; l == y*p; l >= p.
Exact conclusion: y >= 1.
Single step: divide l >= p by p > 0 and substitute l = y*p.

Joins made by reading (no program checks them): none. Every step is exact rational
arithmetic over the real unknowns `p`, `l` and `y`. The division by `p` is exact, and
`p > 0` both makes it defined and keeps the direction of the inequality. There is no
flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition. No float is used. The antecedents are exactly those of the
micro-implication: `p > 0`, `l == y*p` and `l >= p`, with no `given` added and no case
dropped. The desired conclusion `y >= 1` is not among the givens.
"""

from chemlean import *

p = unknown("p")
ell = unknown("l")
y = unknown("y")


@theorem
def g0623():
    """p > 0, l == y*p and l >= p give y >= 1, for real p, l, y.

    Divide `l >= p` by the positive number `p`: `l / p >= 1`. Substitute `l = y*p`:
    `y*p / p = y`, so `y >= 1`.
    """
    with given(p > 0, ell == y * p, ell >= p):
        return show(y >= 1)
