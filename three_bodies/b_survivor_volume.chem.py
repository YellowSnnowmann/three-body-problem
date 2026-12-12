"""Scalar identities for note 48 at negative energy and fixed spin.

The force comparison, directions of integration, coordinate changes,
volume bounds, flow on a regular level and use of the past certificates
are hand joins. I read the scalar work estimates in b_departure.
"""

from chemlean import *


@theorem
def the_radial_test_changes_sign_with_the_direction():
    """extra stands for R'' + 4M/R²."""
    r, m = unknown("R", above=0), unknown("M", above=0)
    v, extra = unknown("radial speed"), unknown("extra")
    rates = [(r, v), (v, extra - 4 * m / r**2)]
    return show(change(v**2 - 8 * m / r, rates) == 2 * v * extra)


@theorem
def slow_radial_motion_bounds_the_growth_of_the_three_halves_power():
    """Write z = sqrt(R) and v = R'. The speed cap is z v <= sqrt(8M)."""
    z, v, cap = unknown("z", above=0), unknown("v"), unknown("cap", above=0)
    rate = change(z**3, [(z, v / (2 * z))])
    with given(z * v <= cap):
        return show(rate == 3 * z * v / 2) and show(rate <= 3 * cap / 2)


@theorem
def the_spin_determinant_is_trace_times_squared_area():
    """a and b are squared singular values, s their sum."""
    a, b = unknown("a"), unknown("b")
    s = a + b
    return show((s - a) * (s - b) * s == a * b * s)


@theorem
def the_remaining_velocity_annulus_has_constant_area_density():
    """Suppress the common angular factor of 2π."""
    r = unknown("kernel radius", above=0)
    return show(change(r**2 / 2, [(r, 1)]) == r)


@theorem
def disjoint_images_give_the_two_thirds_power():
    """At j = z³ steps, the slow region costs at most C z in volume."""
    z = unknown("z", above=0)
    volume, bound = unknown("volume", above=0), unknown("C", above=0)
    with given((z**3 + 1) * volume <= bound * z):
        return show(volume <= bound / z**2)
