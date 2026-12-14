"""Leaf m2-g1589: `R > r`, `u_*(R-r) <= B_k`, `u >= u_*`, `B_k <= B_max`, `u_* > 0`
give `R - r <= B_max/u_*`.

Canonical micro-obligation g1589, consumer child
`b4-m1-margin-a2-margin-iff-bounded-diameter`, obligation `B4A2-02`.  Ledger entry:
undefined (no ledger row was supplied with the task); the obligation is the scalar
inequality read off the turn step of that child's Theorem A.

Exact hypotheses (all of them, and nothing else):

    R > r;
    u(R - r) <= B_k;
    u >= u_*;
    B_k <= B_max;
    u_* > 0.

Exact conclusion:

    R - r <= B_max/u_*.

Single step (as in the task): from `u >= u_*` and `R - r > 0`,

    u_*(R - r) <= u(R - r) <= B_k <= B_max,

using the first given `u(R - r) <= B_k`, and dividing by `u_* > 0` gives
`R - r <= B_max/u_*`.  In symbols the middle chain is
the same as

    B_max - u_*(R - r)
        = (B_max - B_k) + (B_k - u(R - r)) + (u - u_*)(R - r) >= 0,

a sum of three products of nonnegative factors: `B_max - B_k >= 0` and
`B_k - u(R - r) >= 0` are two givens, and `(u - u_*)(R - r) >= 0` is the product of
the givens `u - u_* >= 0` and `R - r > 0`.  This file proves that chain, then divides.

Joins made by reading (no program checks them): none.  Every step is exact order
arithmetic over the five real unknowns below.  There is no flow, no join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No float is
used: the unknowns are symbolic and only the exact integer `0` appears.  The
antecedents are exactly those of the micro-implication, all five carried explicitly in
the `given` of the final theorem.  Nothing else is assumed, and the desired conclusion
is not among the givens.
"""

from chemlean import *


@theorem
def g1589_cross_multiplied():
    """R > r, u(R - r) <= B_k, u >= u_*, B_k <= B_max  ==>  u_*(R - r) <= B_max.

    The chain `u_*(R-r) <= u(R-r) <= B_k <= B_max`, written as the sum
    `(B_max - B_k) + (B_k - u(R-r)) + (u - u_*)(R - r) >= 0`.
    """
    R = unknown("R")
    r = unknown("r")
    u = unknown("u")
    ustar = unknown("u_ times")
    Bk = unknown("B_k")
    Bmax = unknown("B_max")
    with given(r < R, u * (R - r) <= Bk, u >= ustar, Bk <= Bmax):
        return show(ustar * (R - r) <= Bmax)


@theorem
def g1589():
    """R > r, u(R - r) <= B_k, u >= u_*, B_k <= B_max, u_* > 0
    ==>  R - r <= B_max/u_*.

    The cross-multiplied bound holds, and `u_* > 0` lets the division through.
    This is the exact conclusion of g1589.
    """
    R = unknown("R")
    r = unknown("r")
    u = unknown("u")
    ustar = unknown("u_ times")
    Bk = unknown("B_k")
    Bmax = unknown("B_max")
    with given(r < R, u * (R - r) <= Bk, u >= ustar, Bk <= Bmax, ustar > 0):
        return show(
            R - r <= Bmax / ustar,
            using=[ustar * (R - r) <= Bmax, ustar > 0],
        )
