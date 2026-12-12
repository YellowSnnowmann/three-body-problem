"""Scalar checks for the phase sign in Leaf B.

Joins by reading: the Kepler normalization gives S=12 n^2 and the speed
choice below; the next phase correction has the displayed coefficient; and
the analytic remainder and tuning error obey the stated bounds. This file
checks the scalar algebra and sign margin only, not those dynamical estimates.
"""

from chemlean import *


@theorem
def speed_tuning_has_the_claimed_energy_residual():
    """For S=12 n^2, the tuned speed leaves the stated positive residual."""
    n = unknown("n", above=0)
    S = 12 * n**2
    v = (1 + 3 / (128 * S**2)) / n
    return S * v**2 / 12 - 1 - 3 / (64 * S**2) == 9 / (16384 * S**4)


@theorem
def mass_ratio_gives_the_phase_coefficient():
    """For nu=3/16 and e=(3/5, +/-4/5), the correction is +/-81/800 in magnitude."""
    nu = 3 / 16
    ex, ey = 3 / 5, 4 / 5
    coefficient = -9 * nu * ex * ey / 8
    return coefficient == -81 / 800 and -9 * nu * ex * (-ey) / 8 == 81 / 800


@theorem
def bounded_errors_cannot_flip_either_phase_sign():
    """Two errors of at most 1/100 leave the +/-81/800 signs strict."""
    leading = 81 / 800
    error = 1 / 100
    return leading > 2 * error and -leading + 2 * error < 0 and leading - 2 * error > 0


@theorem
def filtration_orders_and_integral_exponent_are_consistent():
    """For m>=6, m+3 fits both stated order bounds, with the stated exponent shift."""
    m = unknown("m")
    with given(m >= 6):
        return show(m + 3 <= 2 * m) and show(m + 3 <= m + 6) and show(m / 2 - 3 / 2 == (m - 3) / 2)


@theorem
def the_elliptic_estimates_fit():
    """Bounds for delta, c, B, eccentricity and the radial displacement in note 19."""
    return (
        25 * 3**3 < 27**2
        and 12 * 3 * 27 * 2 < 2000
        and 300 * 36 * 2 + 8 * 1200 * (6 * 3 / 16) * 27 * 2 / 10**40 < 10**5
        and 16 / 9 * (10**5 + 2 * 1000) < 3 * 10**5
        and 3 / 2 * 3 * 10**5 < 5 * 10**5
        and 4 * 5 * 10**5 + 7 / 2 * 2000**2 < 2 * 10**7
        and 420**2 * 3**7 * 27**2 < 4 * (3 * 10**5) ** 2
    )


@theorem
def the_outer_derivative_constants_fit():
    """Fifth derivative, Taylor residual, C derivatives and Q third derivative."""
    return (
        945 + 10 * 105 + 15 * 15 < 3000
        and 6 * 6**4 * 3000 / (24 * (3 / 4) ** 6) < 10**7
        and 204 * 8 < 2000
        and 3000 * 8**2 + 204 * 12 < 3 * 10**5
        and 6 * 2 * (8 + 3) / (3 / 4) ** 3 < 400
        and 3000 * 8**3 + 3 * 204 * 8 * 12 + 24 * 400 < 10**7
    )


@theorem
def the_cubic_primitive():
    """For projections x and u, the perturbation f is the projection of q''+4q."""
    x, u, f = (unknown(t) for t in ("x", "u", "f"))
    primitive = -(x**2) * u / 4 - u**3 / 24
    derivative = change(primitive, [(x, u), (u, -4 * x + f)])
    return show(derivative == x**3 - (x**2 / 4 + u**2 / 8) * f) and (6**2 / 4 + 3**2 / 8 < 20)


@theorem
def the_phase_budget_fits():
    """Replace each inverse power of S in the table by S^-5 since S>=1."""
    total = (
        2 * 300 * 2 * 10**7
        + 2 * 300 * 3 * 10**5
        + 2 * 10**4 * 10**8
        + (2 * 10**4 + 2 * 10**7) * 36 / 16
        + 2 * 2000 * 2 * 10**7
        + (2 * 2000 + 2 * 3 * 10**5) * 30
        + 2 * 8 * 10**7
    )
    return total < 10**15 and 10**15 < 10**20 / 100 and 9 / 16384 < 10**20 / 100
