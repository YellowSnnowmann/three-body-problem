"""Scalar checks for the H44 finite-traverse shadow comparison in note 184.

Joins by reading: the weighted coordinates and the stable/unstable row
inequalities in note 184, section 5, are supplied by its hand argument; the
exact return map has the stated small remainder; and the invariant graph and
its intersection barrier exist. This file checks only consequences of those
row bounds and the scalar geometric shadow estimate. It proves no dynamical
claim and does not certify the hand joins.
"""

from chemlean import *


@theorem
def diagonal_rate_gap_gives_strict_contraction_factor():
    """For a>b>=0, q=(1+b)/(1+a) lies in [0,1)."""
    a, b = unknown("a"), unknown("b")
    with given(a > b, b >= 0):
        q = (1 + b) / (1 + a)
        return show(q >= 0) and show(q < 1)


@theorem
def one_row_dominates_under_componentwise_coupling():
    """If X>=Y>=0, the expanding row grows strictly past X."""
    a, b, X, Y = (unknown(name) for name in ("a", "b", "X", "Y"))
    with given(a > b, b >= 0, X >= Y, X > 0, Y >= 0):
        expanding_lower = (1 + a) * X - b * Y
        return show(expanding_lower > X)


@theorem
def geometric_shadow_injection_is_bounded():
    """The recurrence e_next<=q*e+b preserves B=b/(1-q)."""
    a, b, e = (unknown(name) for name in ("a", "b", "e"))
    with given(a - b > 0), given(a > b, b >= 0, e >= 0, e <= b * (1 + a) / (a - b)):
        q = (1 + b) / (1 + a)
        bound = b * (1 + a) / (a - b)
        return show(q * e + b <= bound)


@theorem
def row_error_after_normalization_has_the_shadow_factor():
    """Dividing a b-growth row by a-growth gives factor q and injected b/(1+a)."""
    a, b, d = (unknown(name) for name in ("a", "b", "d"))
    with given(a > b, b >= 0, d >= 0):
        q = (1 + b) / (1 + a)
        row_error = ((1 + b) * d + b) / (1 + a)
        return show(row_error == q * d + b / (1 + a)) and show(b / (1 + a) <= b)


@theorem
def every_length_of_the_normalized_comparison_has_the_same_bound():
    """Start with zero error and allow a different error at every step."""
    q, b, e, after = (unknown(name) for name in ("q", "b", "e", "after"))
    with given(q >= 0, q < 1, b >= 0):
        return repeats(
            [(e, after)],
            start=[(e, 0)],
            keeps=[(1 - q) * e <= b],
            new=[after],
            each=[after <= q * e + b],
        )
