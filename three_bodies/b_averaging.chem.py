"""Scalar identities for note 52, read together with b_averaging.py.

I read note 19. The analytic estimates, symplectic changes of variables,
integrals and application to orbits are by hand. No external paper is used.
"""

from chemlean import *


@theorem
def the_average_is_the_only_first_order_term_left():
    """Use P(H0)-H0 = -integral of P_t(D-A), with excess r over D-A."""
    h, f, z, d, a, r, u, v = [
        unknown(s)
        for s in ("H0", "F", "Z", "D", "mean", "r", "P F plus Z minus F plus Z", "P D minus D")
    ]
    total = h - (d - a + r) + f + z + u + d + v
    return show(total == h + f + z + a + (u + v - r))


@theorem
def the_four_costs_fit():
    """Budget in units of K M d / delta, with d bounded by the initial D."""
    m, b, d = [unknown(s) for s in ("M", "b", "D")]
    return show(b + 2 * m * d + d + (1 + m) * d == b + (2 + 3 * m) * d)


@theorem
def two_reserves_pay_for_all_future_steps():
    """If the defect halves, 2 M d pays for the mean or displacement series."""
    m, d = unknown("M", above=0), unknown("d", above=0)
    return show(m * d + 2 * m * (d / 2) == 2 * m * d)


@theorem
def weighted_outer_brackets():
    """In scaled coordinates t=S/R, e=Y/R and z=V/epsilon."""
    s, e, y = unknown("S", above=0), unknown("component"), unknown("Y component")
    r, eps = unknown("R", above=0), unknown("epsilon", above=0)
    t = s / r
    # Differentiate at fixed velocities. The derivative of R is e.
    return show(change(t, [(r, e)]) / eps == -(t**2) * e / (s * eps)) and show(
        change(y / r, [(y, 1), (r, e)]) / eps == t * (1 - y / r * e) / (s * eps)
    )


@theorem
def derivative_of_the_flight_time_at_fixed_binding():
    """Derivative in the lower turning radius, after removing the common factor."""
    b, w = unknown("difference of radii", above=0), unknown("root", above=0)
    low, y, a = unknown("lower"), unknown("fraction"), unknown("angle")
    d = b + 2 * low
    dy = (2 * y - 1) / b
    dw = (1 - 2 * y) * dy / (2 * w)
    half = -d * a + b * w
    derivative = change(half, [(b, -2), (low, 1), (a, dy / (2 * w)), (w, dw)])
    return show(b * w * derivative == low - d * y - 2 * b * (w**2 - y * (1 - y)))
