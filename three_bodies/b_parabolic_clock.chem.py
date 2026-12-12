"""Scalar clocks for the scaled parabolic radial equation.

Joins by reading: the scaled radius x is at least 1; its derivative v is
nonnegative until a turn; and its acceleration satisfies
-2/x^2 <= v' <= -1/(2x^2). The interval argument also assumes x remains
between 1 and H during the elapsed time. This file proves consequences of
those scalar bounds, not that a trajectory satisfies the joins. Joining by
reading: the chain rule gives (u^3)' = 3 sqrt(x) v / 2; integrating the bound
on v' over an interval with x <= H gives v_end <= v_start - elapsed/(2H^2).
If no turn or crossing of H occurs, the interval assumptions hold throughout.
"""

from chemlean import *


@theorem
def scaled_speed_bounds():
    """For x >= 1 and 1/x <= v^2 <= 4/x with v >= 0, 1 <= sqrt(x)v <= 2."""
    x, v = unknown("x", above=0), unknown("v", above=0)
    with given(x >= 1, 1 / x <= v**2, v**2 <= 4 / x):
        return show(sqrt(x) * v >= 1) and show(sqrt(x) * v <= 2)


@theorem
def cubic_clock_rate_bounds():
    """For u=sqrt(x), u'=v/(2u), the derivative of u^3 lies in [3/2, 3]."""
    scaled_speed = unknown("sqrt(x) v", above=0)
    cubic_rate = unknown("(u^3)'", above=0)
    with given(scaled_speed >= 1, scaled_speed <= 2, cubic_rate == 3 * scaled_speed / 2):
        return show(cubic_rate >= 3 / 2) and show(cubic_rate <= 3)


@theorem
def upper_clock_for_any_unresolved_ascent():
    """The finite-prefix argument needs no lower bound on v apart from zero."""
    u, v = unknown("sqrt radius", above=0), unknown("speed")
    with given(v >= 0, v**2 * u**2 <= 4):
        return show(change(u**3, [(u, v / (2 * u))]) <= 3, using=[u * v <= 2])


@theorem
def interval_elapsed_time_bound():
    """If x stays in [1,H] and v>=0 with v'<=-1/(2H^2), elapsed time is <=4H^2."""
    H, elapsed = unknown("H", above=0), unknown("elapsed", above=0)
    v_start, v_end = unknown("v at start", above=0), unknown("v at end", above=0)
    with given(H >= 1, v_start <= 2, v_end <= v_start - elapsed / (2 * H**2)):
        return show(elapsed <= 4 * H**2)
