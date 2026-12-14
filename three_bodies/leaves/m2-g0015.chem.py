"""Micro-obligation g0015 for consumer O1-01 (see m2-g0015.md).

The task: with q > 0 and s > 0, and

    x = p1/q,   y = p2/q,   vx = r1/s,   vy = r2/s,

show the angular-momentum bilinear form of the rational state is rational:

    x*vy - y*vx = (p1*r2 - p2*r1)/(q*s).

The single step is substitution and one combination over the common denominator q*s:

    (p1/q)(r2/s) - (p2/q)(r1/s) = (p1*r2 - p2*r1)/(q*s).

This is micro-obligation g0015, the O1-01 fragment of the rational-start level arithmetic. Its
dependency `angular_momentum_of_a_rational_state_is_rational` in
`b4-o-oscillatory-cycle-rational-entry.chem.py` proves the same implication in exact form and is
marked CHECKED(dep) in `m1-extract-o1.md`; this file isolates it with exactly the stated
antecedents.

Joins made by reading: none. The whole claim is exact rational algebra on the eight unknowns
below, from the six stated antecedents. There is no flow, no hand join, no cited source, no
integral (A06), no trigonometry (A15) and no wave composition. No float run is used; every step
is exact.
"""

from chemlean import *

p1, p2, r1, r2 = (unknown(n) for n in ("p1", "p2", "r1", "r2"))
q = unknown("q", above=0)
s = unknown("s", above=0)
x, y, vx, vy = (unknown(n) for n in ("x", "y", "vx", "vy"))


@theorem
def x_times_vy_is_p1_r2_over_q_s():
    """With q > 0, s > 0 and x = p1/q, vy = r2/s: x*vy = (p1*r2)/(q*s).

    Substitute both rationals and multiply the fractions:
    (p1/q)(r2/s) = (p1*r2)/(q*s).
    """
    with given(q > 0, s > 0, x == p1 / q, vy == r2 / s):
        return show(x * vy == p1 * r2 / (q * s))


@theorem
def y_times_vx_is_p2_r1_over_q_s():
    """With q > 0, s > 0 and y = p2/q, vx = r1/s: y*vx = (p2*r1)/(q*s).

    Substitute both rationals and multiply the fractions:
    (p2/q)(r1/s) = (p2*r1)/(q*s).
    """
    with given(q > 0, s > 0, y == p2 / q, vx == r1 / s):
        return show(y * vx == p2 * r1 / (q * s))


@theorem
def g0015_angular_momentum_of_a_rational_state_is_rational():
    """The micro-obligation under its exact antecedents.

    q > 0, s > 0, x = p1/q, y = p2/q, vx = r1/s and vy = r2/s give

        x*vy - y*vx = (p1*r2 - p2*r1)/(q*s).

    The two products share the denominator q*s, so subtracting them combines the numerators:
    (p1*r2)/(q*s) - (p2*r1)/(q*s) = (p1*r2 - p2*r1)/(q*s).
    """
    with given(
        q > 0,
        s > 0,
        x == p1 / q,
        y == p2 / q,
        vx == r1 / s,
        vy == r2 / s,
    ):
        return show(
            x * vy - y * vx == (p1 * r2 - p2 * r1) / (q * s),
            using=[
                x_times_vy_is_p1_r2_over_q_s(),
                y_times_vx_is_p2_r1_over_q_s(),
            ],
        )
