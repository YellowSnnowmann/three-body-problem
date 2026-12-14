"""Leaf m2-g0051: from a > P/e and e > 0, conclude a e > P.

Canonical micro-obligation g0051, consumer
{"child": "m0-confinement-bound (under parent M0)", "id": "CB-09"}.
Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g0051.

Exact hypotheses: a > P/e; e > 0.
Exact conclusion: a e > P.
Single step: multiply a > P/e by e > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the real unknowns `a`, `P` and `e`.  The division `P/e` is exact, and
`e > 0` makes it defined.  There is no flow, no join, no cited source, no integral
(A06), no trigonometry (A15) and no wave composition.  No float is used.  The
antecedents are exactly those of the micro-implication: `a > P/e` and `e > 0`, with no
`given` added and no case dropped.  The desired conclusion `a e > P` is not among the
givens.
"""

from chemlean import *

a = unknown("a")
P = unknown("P")
e = unknown("e")


@theorem
def g0051():
    """a > P/e and e > 0 give a e > P, for real a, P, e.

    Multiply the positive difference a - P/e by the positive number e:
    (a - P/e) e = a e - P > 0, which is a e > P.
    """
    with given(e > 0), given(a > P / e):
        return show(a * e > P)
