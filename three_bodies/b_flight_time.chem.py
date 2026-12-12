"""Scalar estimates for the time spent on a distant outward flight.

Hand joins to note 23: on the comparison Kepler trajectory, freeze the far
body's specific angular momentum at its value at maximum radius, where
h² <= S/2. The actual outer angular momentum may vary during flight. The
estimate that the actual and Kepler squared speeds differ by C d/R², and use
of this time bound in the excursion argument, are analytic/mechanical joins
not proved by this file.
"""

from chemlean import *


@theorem
def the_kepler_parameters_and_radial_speed_have_the_stated_bounds():
    """With K=1, S<=R<M and h²<=S/2, b>0 and the Kepler speed squared z>=d."""
    s, r, m, h2 = (
        unknown("S", above=0),
        unknown("R", above=0),
        unknown("M", above=0),
        unknown("h squared", above=0),
    )
    with given(s <= r, r < m, h2 <= s / 2):
        d = 1 / r - 1 / m
        b = 1 / m - h2 / (2 * m**2)
        z = 2 * (1 / r - b) - h2 / r**2
        return show(b > 0) and show(z == d * (2 - h2 * (1 / r + 1 / m))) and show(z >= d)


@theorem
def reciprocal_speed_error_is_bounded():
    """Positive squared speeds >=d give the stated bound on reciprocal speeds."""
    r, d, c, t, w, q = (
        unknown("R", above=0),
        unknown("d", above=0),
        unknown("C", above=0),
        unknown("sqrt d", above=0),
        unknown("actual speed", above=0),
        unknown("Kepler speed", above=0),
    )
    with given(
        t**2 == d,
        w**2 >= d,
        q**2 >= d,
        abs(w**2 - q**2) <= c * d / r**2,
    ):
        return (
            show(w >= t)
            and show(q >= t)
            and show(w * q * (w + q) >= 2 * t**3)
            and show(abs(1 / w - 1 / q) == abs(w**2 - q**2) / (w * q * (w + q)))
            and show(
                abs(w**2 - q**2) / (w * q * (w + q)) <= c * d / r**2 / (2 * t**3),
                using=[abs(w**2 - q**2) <= c * d / r**2, w * q * (w + q) >= 2 * t**3],
            )
            and show(
                abs(1 / w - 1 / q) <= c / (2 * r**2 * t),
                using=[
                    abs(1 / w - 1 / q) == abs(w**2 - q**2) / (w * q * (w + q)),
                    abs(w**2 - q**2) / (w * q * (w + q)) <= c * d / r**2 / (2 * t**3),
                    t**2 == d,
                ],
            )
        )


@theorem
def the_integrated_time_error_has_a_primitive():
    """For d=1/R-1/M, the integral of 1/(R² sqrt(d)) from R to M is 2 sqrt(d)."""
    r, m, d = unknown("R", above=0), unknown("M", above=0), unknown("d", above=0)
    with given(r < m, d == 1 / r - 1 / m):
        primitive = 2 * sqrt(d)
        return show(change(primitive, [(d, -1 / r**2)]) == -1 / (r**2 * sqrt(d)))
