"""Leaf m2-g1957: a positive scaled radial speed is not zero.

Canonical micro-obligation g1957 for the consumer `H71-E15` of child `H71`.  Ledger entry:
omitted (the shard gives the exact text; the task names the same claim and step).  The
obligation is the real implication

    mu > 0,  mu <= abs(w)   =>   abs(w) > 0  and  w != 0.

Single step: `0 < mu <= abs(w)`, and a positive absolute value is a nonzero number.

The first conjunct, `abs(w) > 0`, is read straight off the chain `0 < mu <= abs(w)`.  For the
second, `w != 0`, the sign of `w` is taken, which is the only case split.  Where `w >= 0` the
language writes `abs(w)` as `w`, so `mu <= w` with `mu > 0` gives `w > 0`; where `w < 0` the
number is already below zero.  Either way `w` has a known sign, and a number with a known sign
is not zero.  Both paths cover every real `w`: `w >= 0` and `w < 0` are all of them.

Joins made by reading (no program checks them): none.  No source is cited, no float is used,
there is no definite integral (A06), no trigonometry (A15), no wave-integral composition, and
no dependency on another leaf.  The desired conclusion `w != 0` is not an antecedent: the only
givens are `mu > 0` and `mu <= abs(w)`.  No `sorry`.
"""

from chemlean import *


@theorem
def g1957():
    """The micro-implication: `mu > 0` and `mu <= abs(w)` give `abs(w) > 0` and `w != 0`.

    The first conjunct follows from the chain `0 < mu <= abs(w)`.  The second takes the sign of
    `w`: where `w >= 0`, `abs(w)` is `w`, so `mu <= w` and `mu > 0` give `w > 0`; where `w < 0`,
    `w` is below zero.  In either path `w` has a sign, hence is not zero.  These two paths are
    every real `w`, so no case is dropped.
    """
    w = unknown("w")
    mu = unknown("mu")
    with given(mu > 0, mu <= abs(w)):
        if w >= 0:
            return show(abs(w) > 0) and show(w != 0)
        return show(abs(w) > 0) and show(w != 0)


@main
def run():
    print("m2-g1957: a positive scaled radial speed is not zero; checked.")
