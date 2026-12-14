"""Leaf m2-g2329: `d > 0` and `-d/2 <= off <= d/2` give `6d + off > 5d`.

Canonical micro-obligation g2329, consumer H16-12 of `h16-action-coordinate-identity`
(a child of parent H1).  Ledger entry: OMITTED-LEDGER, with the exact text in
`shard-1.json` at gid g2329.  In the child's own program this row is the theorem
`top_endpoint_lands_above_five_d` of `h16-action-coordinate-identity.chem.py`; this
leaf re-proves the same scalar implication in isolation.

Exact hypotheses: d > 0, -d/2 <= off <= d/2.
Exact conclusion: 6d + off > 5d.
Single step: off >= -d/2 gives 6d + off >= 11d/2 > 5d.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic and order arithmetic on the two real unknowns `d` and `off` below.  There is
no flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave
composition.  No float is used: the unknowns are symbolic and the constants are exact
fractions.  The antecedents are exactly those of the micro-implication, all three carried
explicitly in the `given` of the final theorem: `d > 0`, `-d/2 <= off` and `off <= d/2`.
Nothing else is assumed, and the desired conclusion is not among the givens.
"""

from chemlean import *

d = unknown("d")
off = unknown("off")


@theorem
def lower_bound_gives_eleven_halves():
    """off >= -d/2  ==>  6d + off >= 11d/2.

    Add `d/2` to both sides of the lower bound on `off`: `off + d/2 >= 0`, so
    `6d + off = 5d + (d/2 + off)` is at least `5d + d/2 = 11d/2`.
    """
    with given(-d / 2 <= off):
        return show(6 * d + off >= 11 * d / 2)


@theorem
def eleven_halves_exceeds_five():
    """d > 0  ==>  11d/2 > 5d.

    `11/2 - 5 = 1/2 > 0`, and multiplying by `d > 0` keeps the strict order.
    """
    with given(d > 0):
        return show(11 * d / 2 > 5 * d)


@theorem
def g2329():
    """d > 0, -d/2 <= off <= d/2  ==>  6d + off > 5d.

    The lower bound gives `6d + off >= 11d/2`, and `11d/2 > 5d`, so `6d + off > 5d`.
    This is the exact conclusion of g2329.  The upper bound `off <= d/2` is part of
    the micro-implication's hypotheses and is carried in the `given`; the chain shown
    here needs only the lower bound, but no antecedent is dropped from the statement.
    """
    with given(d > 0, -d / 2 <= off, off <= d / 2):
        return show(
            6 * d + off > 5 * d,
            using=[6 * d + off >= 11 * d / 2, 11 * d / 2 > 5 * d],
        )
