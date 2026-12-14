"""Micro-obligation g1546 for h16-action-coordinate-identity (see m2-g1546.md).

Exact hypotheses: d > 0, -d/4 <= Z <= d/4, -d/4 <= e <= d/4.
Exact conclusion: -d/2 <= Z + e <= d/2.
Single step: add the two lower bounds and the two upper bounds.

Joins made by reading: none.  Every step is exact order arithmetic on the three unknowns
`d`, `Z` and `e`.  The two lower bounds add to -d/2, the two upper bounds add to d/2, and
the comparison reaches `Z + e`.  No source is used, no float is used, there is no case split
to drop, and there is no integral (A06), trigonometry (A15), or composition with another
leaf.
"""

from chemlean import *

d = unknown("d")
Z = unknown("Z")
e = unknown("e")


@theorem
def lower_bounds_add():
    """From -d/4 <= Z and -d/4 <= e: -d/2 <= Z + e."""
    with given(-d / 4 <= Z, e >= -d / 4):
        return show(Z + e >= -d / 2)


@theorem
def upper_bounds_add():
    """From Z <= d/4 and e <= d/4: Z + e <= d/2."""
    with given(d / 4 >= Z, e <= d / 4):
        return show(Z + e <= d / 2)


@theorem
def g1546():
    """The micro-implication: the five stated hypotheses give both halves of the bound."""
    with given(d > 0, -d / 4 <= Z, d / 4 >= Z, e >= -d / 4, e <= d / 4):
        return show(
            Z + e >= -d / 2,
            using=[-d / 4 <= Z, e >= -d / 4],
        ) and show(
            Z + e <= d / 2,
            using=[d / 4 >= Z, e <= d / 4],
        )
