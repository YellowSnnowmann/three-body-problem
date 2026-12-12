"""Scalar parts of notes 37 and 38.

Hand joins include the radial and vector equations, enclosure of the
ellipsoid prefix, first-exit and continuation proofs, differentiation
with respect to initial data, asymptotic estimates and integrations.
The variable names in each theorem correspond to that particular formula.
"""

from chemlean import *


@theorem
def the_radial_defect_has_only_two_terms():
    """B with h frozen at its initial square j. The actual square is k."""
    r = unknown("R", above=0)
    v, j, k, mass, w = [unknown(s) for s in ("v", "j", "k", "K", "radial perturbation")]
    acc = k / r**3 - mass / r**2 + w
    rate = change(v**2 / 2 + j / (2 * r**2) - mass / r, [(r, v), (v, acc)])
    return show(rate == v * ((k - j) / r**3 + w))


@theorem
def the_two_error_terms_integrate_on_a_monotone_leg():
    """Integrate B after dividing its rate by radial speed."""
    r = unknown("radius", above=0)
    a, b = unknown("spin squared error"), unknown("force coefficient")
    return show(change(-a / (2 * r**2) - b / (3 * r**3), [(r, 1)]) == a / r**3 + b / r**4)


@theorem
def the_pair_radius_lies_between_roots():
    """Factor the transverse energy inequality using the discriminant."""
    p, a = unknown("binding", above=0), unknown("pair product", above=0)
    m, r, z = unknown("moment term"), unknown("radius"), unknown("root", above=0)
    low, high = m / (a + z), (a + z) / (2 * p)
    with given(z**2 == a**2 - 2 * p * m):
        return show(2 * p * (r - low) * (r - high) == 2 * p * r**2 - 2 * a * r + m)


@theorem
def the_radial_comparison_factors():
    """Squared radial speed multiplied by R², with M the maximum."""
    r, m, k = unknown("R", above=0), unknown("M", above=0), unknown("K", above=0)
    j = unknown("coefficient")
    with given(j < k * m):
        low = m * j / (2 * k * m - j)
        speed2 = 2 * k * (1 / r - 1 / m) - j * (1 / r**2 - 1 / m**2)
        return show((m + low) * r**2 * speed2 == 2 * k * (m - r) * (r - low))


@theorem
def the_elapsed_time_integral_has_the_required_derivative():
    """At y=sin²θ drop the common square root and put z=sin θ cos θ."""
    m, low, angle, z, y = [unknown(s) for s in ("M", "low", "angle", "z", "y")]
    area = (m + low) * angle - (m - low) * z
    return show(change(area, [(angle, 1), (z, 1 - 2 * y)]) == 2 * (low + (m - low) * y))


@theorem
def the_spin_integral_in_the_departure_test():
    """Substitute u²=w²+(b²-w²)x in the integral of 3x/(2u)."""
    b, w = unknown("b", above=0), unknown("w", above=0)
    return show(b**3 - 3 * b * w**2 + 2 * w**3 == (b - w) ** 2 * (b + 2 * w)) and show(
        (b**2 - w**2) ** 2 * (b + 2 * w) / (b + w) ** 2 == (b - w) ** 2 * (b + 2 * w)
    )


@theorem
def the_growth_comparison_beats_the_force_derivative():
    """(r^(9/4))'' times r^(3/4), with x=r p² and a=-r² r''."""
    x, a = unknown("x"), unknown("a")
    with given(x >= 9 / 5, a <= 11 / 10):
        return show(45 * x / 16 - 9 * a / 4 >= 5 / 2)


@theorem
def the_phase_term_is_a_total_derivative_and_slow_terms():
    """One component of the integration by parts in note 38."""
    v, lmb, w, acc, rate, dw = [unknown(s) for s in ("v", "lambda", "W", "a", "rate", "dW")]
    product = change(v * lmb * w, [(v, acc), (lmb, rate), (w, dw)])
    return show(v * lmb * dw == product - (acc * lmb + v * rate) * w)
