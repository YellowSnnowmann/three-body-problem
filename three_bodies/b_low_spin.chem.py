"""A small-spin obstruction on a long outward crossing.

Joins by reading: the radial equation is r'' = s^2/(n^2 r^3) - k/r^2 + delta;
the torque bound makes s <= 2 sigma throughout the interval; and integrating
the uniform radial acceleration bound gives the endpoint speed drop. The
scalar inequalities and the contradiction with the speed bound are checked
below. No force or torque estimate is proved here.
"""

from chemlean import *


@theorem
def torque_budget_bounds_the_spin():
    """If the initial spin is at most sigma and it changes by at most sigma, s<=2 sigma."""
    s, s0, sigma = (unknown(name) for name in ("s", "s0", "sigma"))
    with given(s >= 0, s0 >= 0, sigma >= 0, s0 <= sigma, s - s0 <= sigma):
        return show(s <= 2 * sigma)


@theorem
def small_spin_forces_negative_radial_acceleration():
    """For d<=r<=a, s<=2 sigma, and |delta|<=k/(4a^2), r''<=-k/(2a^2)."""
    r, d, a, n, k = (unknown(name, above=0) for name in ("r", "d", "a", "n", "k"))
    sigma, s = unknown("sigma"), unknown("s")
    delta = unknown("delta")
    with given(
        d <= r,
        r <= a,
        sigma >= 0,
        s >= 0,
        s <= 2 * sigma,
        4 * sigma**2 / n**2 <= k * d / 4,
        delta <= k / (4 * a**2),
    ):
        centrifugal = s**2 / (n**2 * r**3)
        radial = centrifugal - k / r**2 + delta
        return show(centrifugal <= k / (4 * r**2)) and show(
            radial <= -k / (2 * a**2),
            using=[centrifugal <= k / (4 * r**2), -k / r**2 <= -k / a**2],
        )


@theorem
def a_long_interval_exceeds_the_available_speed_change():
    """A uniform acceleration bound and |r'|<=V imply T k/(2a^2)<=2V."""
    T, k, a, V = (unknown(name, above=0) for name in ("T", "k", "a", "V"))
    start, end = unknown("r' at start"), unknown("r' at end")
    with given(
        start >= -V,
        start <= V,
        end >= -V,
        end <= V,
        end <= start - T * k / (2 * a**2),
    ):
        return show(T * k / (2 * a**2) <= 2 * V)
