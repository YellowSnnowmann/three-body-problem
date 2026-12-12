"""Scalar identities for the scattering argument of note 46.

I read b_free_flight. The choice of analytic branches, the tail construction,
integrals, contours, rank arguments and transfer of polynomial equations are
by hand. The identities below use one pair or one spatial component at a time.
"""

from chemlean import *


@theorem
def one_pair_force_on_a_line_has_a_primitive():
    """Use x = u e + h f with e,f orthonormal and du/ds = speed."""
    u, h = unknown("along"), unknown("across", above=0)
    speed, r = unknown("speed", above=0), unknown("radius", above=0)
    rates = [(u, speed), (r, speed * u / r)]
    along = -1 / (speed * r)
    across = u / (speed * h * r)
    return show(change(along, rates) == u / r**3) and show(
        change(across, rates) - h / r**3 == (r**2 - u**2 - h**2) / (h * r**3)
    )


@theorem
def the_normal_impulse_has_the_same_denominator():
    """A constant normal shift eta gives eta times the integral of 1/r³."""
    u, h = unknown("along"), unknown("across", above=0)
    speed, r = unknown("speed", above=0), unknown("radius", above=0)
    eta = unknown("normal")
    rates = [(u, speed), (r, speed * u / r)]
    return show(
        change(eta * u / (speed * h**2 * r), rates) - eta / r**3
        == eta * (r**2 - u**2 - h**2) / (h**2 * r**3)
    )


@theorem
def returning_to_the_same_time_subtracts_the_moment():
    """The intercept of the tangent line changes by minus time times force."""
    t, x, v, f = [unknown(s) for s in ("time", "place", "speed", "force")]
    return show(change(x - t * v, [(t, 1), (x, v), (v, f)]) == -t * f)


@theorem
def the_third_body_gives_the_transverse_difference():
    """Wedge with the pair velocity. The third velocity differences differ by it."""
    x, y, u, v = [unknown(s) for s in ("x", "y", "u", "v")]
    a, b, c = [unknown(s) for s in ("pair", "first", "second")]
    fx = a * x + b * u - c * (u - x)
    fy = a * y + b * v - c * (v - y)
    return show(x * fy - y * fx == (b - c) * (x * v - y * u))
