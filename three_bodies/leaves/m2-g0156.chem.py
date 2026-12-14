"""Leaf m2-g0156: from a < b and b < c, conclude a < c.

Canonical micro-obligation g0156, consumer
{"child": "s2-switch-certificate-carry (under parent S2)", "id": "S2C-05"}.
Ledger: exact text read from shard-1.json at gid g0156, and it agrees with row S2C-05 of
m1-extract-s2-switch-certificate-carry.md.

Exact hypotheses: a < b; b < c.
Exact conclusion: a < c.
Single step: transitivity of strict order.

Joins made by reading (no program checks them): none.  The whole claim is a single
transitivity step of strict order over the reals on the three unknowns `a`, `b` and `c`.
There is no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition.  The chain `l < t p < p` that this row supplies to S2C-06 is external to
this row: here the hypotheses are exactly `a < b` and `b < c`, with no `given` added and
no case dropped.  No float is used.  The desired conclusion `a < c` is not among the
givens; the givens are the two adjacent strict orders.
"""

from chemlean import *

a = unknown("a")
b = unknown("b")
c = unknown("c")


@theorem
def g0156():
    """a < b and b < c give a < c, for real a, b, c.

    Strict order on the reals is transitive: the two adjacent strict inequalities
    a < b and b < c chain to the strict inequality a < c.  No case is dropped.
    """
    with given(a < b), given(b < c):
        return show(a < c)
