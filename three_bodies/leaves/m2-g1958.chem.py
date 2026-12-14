"""Micro-obligation g1958 for consumer H74-E02.

Canonical micro-obligation g1958.  Exact hypotheses: t_0 < -h_*; |t - t_0| <= h_*/2;
h_* > 0.  Exact conclusion: t <= -h_*/2.  Single step: the absolute-value bound gives
t <= t_0 + h_*/2; then t < -h_* + h_*/2 = -h_*/2.

This is a scalar real-implication step, isolated as its own micro-obligation and serving the
H74-E02 row of the child H74.  The route is that micro-implication: the absolute-value bound
on t - t_0 gives the one-sided upper bound on t, and the strict lower bound on t_0 places it
strictly below -h_*/2.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the three real unknowns below, from the stated antecedents.  No source is
used, no float is used, no definite integral (A06), no trigonometry (A15), and no other leaf
is composed in.
"""

from chemlean import *


@theorem
def a_number_is_at_most_its_absolute_value():
    """For every real x: x <= |x|.

    The absolute value is the size of x, so it is at least x, whichever side of zero x is on.
    """
    x = unknown("x")
    return show(x <= abs(x))


@theorem
def the_absolute_value_bound_gives_an_upper_bound():
    """With |t - t_0| <= h_*/2: t - t_0 <= h_*/2.

    A number is at most its size, so t - t_0 <= |t - t_0| <= h_*/2.
    """
    t, t_0, h = (unknown(x) for x in ("t", "t_0", "h_ times"))
    with given(abs(t - t_0) <= h / 2):
        return show(t - t_0 <= h / 2)


@theorem
def minus_h_star_plus_half_is_minus_half():
    """For every real h_*: -h_* + h_*/2 = -h_*/2.

    Halving h_* and adding it to -h_* leaves the negative of the half, since
    -h_* + h_*/2 = (-2 h_* + h_*) / 2 = -h_*/2.
    """
    h = unknown("h_ times")
    return show(-h + h / 2 == -h / 2)


@theorem
def the_strict_lower_bound_places_t_below_minus_half():
    """With t_0 < -h_*, |t - t_0| <= h_*/2 and h_* > 0: t <= -h_*/2.

    The first bound gives t <= t_0 + h_*/2.  The strict bound gives t_0 + h_*/2 <
    -h_* + h_*/2 = -h_*/2.  Chaining, t < -h_*/2, so t <= -h_*/2.  It holds for every
    choice of the three reals under these bounds; no case is split off and none is dropped.
    """
    t, t_0, h = (unknown(x) for x in ("t", "t_0", "h_ times"))
    with given(t_0 < -h, abs(t - t_0) <= h / 2, h > 0):
        return show(t <= -h / 2)
