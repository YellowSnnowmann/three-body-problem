"""Leaf m2-g0593: at the escape threshold, a zero value bounds the offset.

Canonical micro-obligation g0593, consumer P2-12 of
`P2 — Certify equality at the escape threshold`
(leaf `b4-p-parabolic-b2-computable-separation-equivalence`).
Ledger entry: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: e >= 0, abs(y - a) <= e, y = 0.
Exact conclusion: abs(a) <= e.
Single step: abs(a) = abs(a - y) = abs(y - a) <= e.

Joins made by reading (no program checks them): none.  Every step is exact algebra over the
three real unknowns `a`, `y` and `e` below.  There is no flow, no join, no cited source, no
integral (A06), no trigonometry (A15) and no wave composition.  No float is used: the unknowns
are symbolic.  The antecedents are exactly those of the micro-implication -- `e >= 0`,
`abs(y - a) <= e` and `y == 0` -- and no other hypothesis is added, widened or dropped.  The
conclusion is exactly `abs(a) <= e`, not a weakened form of it.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: three real unknowns.  The
# hypotheses `e >= 0`, `abs(y - a) <= e` and `y == 0` are carried as `given`
# in each theorem below, and nothing else is assumed.
a = unknown("a")
y = unknown("y")
e = unknown("e")


@theorem
def difference_of_the_offsets_is_symmetric():
    """abs(a - y) = abs(y - a) for every real a and y.

    `abs(t)` is the chemlean square root of `t**2`, and `(a - y)**2 = (y - a)**2`,
    so the two sizes are equal by exact algebra.
    """
    return show(abs(a - y) == abs(y - a))


@theorem
def zero_offset_leaves_the_size_unchanged():
    """If y = 0 then abs(a) = abs(a - y).

    Substituting y = 0 gives a - y = a, so the two sides are the same quantity.
    """
    with given(y == 0):
        return show(abs(a) == abs(a - y))


@theorem
def g0593_the_size_at_the_threshold_is_no_larger():
    """If e >= 0, abs(y - a) <= e and y = 0, then abs(a) <= e.

    The single step: abs(a) = abs(a - y) = abs(y - a) <= e.  The first equality
    is y = 0; the second is symmetry of the difference; the last is the bound.
    Written with `abs(t)` as the square root of `t**2`, all of it is exact
    algebra, so the prover closes it on the full set of hypotheses for every
    case.
    """
    with given(e >= 0), given(abs(y - a) <= e), given(y == 0):
        return show(abs(a) == abs(y - a)) and show(abs(a) <= e)
