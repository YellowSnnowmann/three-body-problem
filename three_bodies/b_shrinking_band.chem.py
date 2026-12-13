"""Scalar steps of the shrinking interval and rational launch arguments.

Notes 185 and 186 supply the physical coordinates, the angular and clock
estimates and the arithmetic descent by hand. These checks do not supply
those joins, the invariant circle or the distance floor. No external sources.
"""

from chemlean import *


@theorem
def centering_the_inner_action_retains_the_factor_of_binding():
    """I = I_infinity + p^2 t gives the exact relative energy difference."""
    p, base, t = unknown("p", above=0), unknown("base", above=0), unknown("t")
    action = base + p**2 * t
    with given(action > 0):
        difference = (1 / (2 * base**2) - 1 / (2 * action**2)) / p**2
        return show(difference == t * (action + base) / (2 * action**2 * base**2))


@theorem
def the_leading_period_has_strict_twist_after_rescaling():
    """The leading period is proportional to the negative 3/2 power of I^2 D/d."""
    p, base, d, j = (unknown(name, above=0) for name in ("p", "base", "d", "j"))
    action = base + p**2 * d * j
    scaled = j * (action + base) / (2 * base**2)
    slope = change(scaled, [(j, 1)])
    return show(slope == action / base**2) and show(slope > 0)


@theorem
def one_circle_derivative_reduces_the_squared_denominator():
    """For W=1+e cos(psi), reduce the integral of 1/W^2 to that of 1/W."""
    x, y, e = (unknown(name) for name in ("x", "y", "e"))
    w = 1 + e * x
    with given(x**2 + y**2 == 1, w > 0, example=[x == 1, y == 0, e == 0]):
        rate = change(y / w, [(x, -y), (y, x)])
        return show(1 / w - e * rate == (1 - e**2) / w**2)


@theorem
def a_remote_maximum_has_binding_proportional_to_inverse_radius():
    """The spin ratio Q/M at most 4/3 suffices for a third of K/M."""
    ratio, scale = unknown("ratio"), unknown("scale", above=0)
    with given(ratio <= 4 / 3):
        return show(scale * (1 - ratio / 2) >= scale / 3)


@theorem
def a_positive_apocentre_factor_forces_positive_binding():
    """The cubic tide error after factoring W costs less than half the linear term."""
    w, e, scale, error = (unknown(name) for name in ("w", "e", "scale", "error"))
    with given(w > 0, e >= 0, scale > 0, error >= -scale / 2):
        return show(w * (scale * (1 + e) + error) > 0)


@theorem
def the_launch_projection_keeps_the_exact_energy_error():
    """K A.N = T-K where T is squared transverse speed and w is radial speed."""
    k, t, w = (unknown(name) for name in ("K", "T", "w"))
    return show(k**2 - (t - k) ** 2 == t * w**2 - t * (t + w**2 - 2 * k))


@theorem
def the_rational_spin_example_starts_on_a_parabola():
    """Note 186 has A=(1,0,0), B=0 and a unit binary normal."""
    n = unknown("n", above=0)
    radius = 4 * n**2 / 3
    k = 4 / 3
    spin = radius / n
    a = 9 / (64 * n) + 1 / (2 * n**2)
    x = (1 - a**2) / (1 + a**2)
    z = 2 * a / (1 + a**2)
    return show(x**2 + z**2 == 1) and show(1 / n**2 - k / radius == 0) and show(spin / (n * k) == 1)


@theorem
def the_next_spin_term_survives_the_rational_parametrization():
    """Separate the projection terms of orders 1/n and 1/n^2 from smaller errors."""
    index = unknown("l", above=0)
    n = index**2
    g = 1 + 1 / index**5
    rho_h = 16 * n / 9
    a = 9 / (64 * n) + 1 / (2 * n**2)
    z = 2 * a / (1 + a**2)
    c = g * z + (g**2 - 1) / (2 * rho_h)
    error = z / index**5 - a**2 * z + (g**2 - 1) / (2 * rho_h)
    return show(c - 1 / (2 * rho_h) == 1 / n**2 + error)
