"""Leaf m2-g1807: the wider-band endpoints for `t = f + off`.

Canonical micro-obligation g1807, consumer H16-11 of child
`h16-action-coordinate-identity` (a child of parent H16).  The ledger row H16-11 is in
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md`; the program is
[m2-g1807.totum.py](m2-g1807.totum.py).  One file, three theorems, no `sorry`.

Exact hypotheses: d > 0, -d/2 <= off <= d/2, d <= f <= 6d, t = f + off.
Exact conclusion: d/2 <= t and t <= 13d/2.
Single step: substitute t = f + off; d - d/2 = d/2 and 6d + d/2 = 13d/2.

The antecedents written in every `given` below are exactly those of the micro-implication:
`d > 0`, the two halves of `-d/2 <= off <= d/2`, the two halves of `d <= f <= 6d`, and
the defining equality `t = f + off`.  Nothing else is assumed and no case is dropped.

Joins made by reading (no program checks them): none.  Every step is exact linear
arithmetic over the four real unknowns `d`, `f`, `off`, `t`.  The equality `t = f + off`
is an explicit antecedent of the micro-implication, not a hidden desired conclusion, and
the program substitutes it before adding the two bound pairs.  No source is used, no float
is used, and there is no integral (A06), trigonometry (A15), or composition with another
leaf.  This leaf does not touch the existing `h16-action-coordinate-identity.totum.py`; it
re-derives only this scalar row.
"""

from totum import *

d = unknown("d")
f = unknown("f")
off = unknown("off")
t = unknown("t")


@theorem
def lower_endpoint():
    """Given the four antecedents, t >= d/2.

    Substitute t = f + off.  From f >= d and off >= -d/2:
    t = f + off >= d - d/2 = d/2.  This is the lower half of the conclusion.
    """
    with given(d > 0, off >= -d / 2, off <= d / 2, f >= d, f <= 6 * d, t == f + off):
        return show(t >= d / 2)


@theorem
def upper_endpoint():
    """Given the four antecedents, t <= 13d/2.

    Substitute t = f + off.  From f <= 6d and off <= d/2:
    t = f + off <= 6d + d/2 = 13d/2.  This is the upper half of the conclusion.
    """
    with given(d > 0, off >= -d / 2, off <= d / 2, f >= d, f <= 6 * d, t == f + off):
        return show(t <= 13 * d / 2)


@theorem
def g1807():
    """The micro-implication: the stated hypotheses give both band endpoints.

    With t = f + off, the lower end is d - d/2 = d/2 and the upper end is
    6d + d/2 = 13d/2.  Both halves are the exact conclusion of g1807.
    """
    with given(d > 0, off >= -d / 2, off <= d / 2, f >= d, f <= 6 * d, t == f + off):
        return show(t >= d / 2) and show(t <= 13 * d / 2)


@main
def show_it():
    print("g1807 checked")
