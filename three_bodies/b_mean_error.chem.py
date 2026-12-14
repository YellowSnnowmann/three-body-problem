"""Exact scalar constants for the mean-error estimate.

Joins by reading: the Taylor, tidal, Q-dot, Q-double-dot, P, W-perturbation,
and M-drift estimates in note 18 have the stated forms. This file
checks their rational coefficients, combines them under 0<=b<=1/8 and
0<=z<=1/100, and checks the final S-dependent comparisons. It does not prove
the analytic estimates that supply those terms.
"""

from chemlean import *


@theorem
def taylor_residual_constant():
    """The Taylor residual coefficient is below 1200, giving 14400 after 3*4."""
    return show(204 * 8 / (6 * (3 / 4) ** 5) < 1200) and show(1200 * 3 * 4 == 14400)


@theorem
def tidal_and_g_derivative_constants():
    """The tidal, Q-dot, and Q-double-dot coefficients are 5, 36, and 942."""
    tidal = show(2 / (3 / 4) ** 3 <= 5)
    g_dot = show(24 / 2 * 3 == 36)
    g_double_dot = show(204 / 2 * 9 + 24 / 2 * 2 == 942)
    return tidal and g_dot and g_double_dot


@theorem
def P_norm_and_perturbation_constants():
    """P<=10 gives W-perturbation coefficient 420 and M-prime coefficient 72."""
    p_norm = show(1 / 2 + 2 + 4 + 1 + 5 / 3 <= 10)
    w_perturbation = show((36 + 6) * 10 == 420)
    m_prime = show(3 * 24 == 72)
    return p_norm and w_perturbation and m_prime


@theorem
def z_error_cost_constants():
    """Endpoint, G-double-dot, M-drift, and W-perturbation costs are exact."""
    return (
        show(2 * 36 * 10 == 720)
        and show(942 * 10 * 4 == 37680)
        and show(72 * 5 * 4 == 1440)
        and show(36 * 420 * 5 * 4 == 302400)
    )


@theorem
def combine_mean_error_terms():
    """Under z<=1/100, the terms sum to at most 14400*b+43000*z."""
    b, z = unknown("b"), unknown("z")
    with given(b >= 0, b <= 1 / 8, z >= 0, z <= 1 / 100):
        z_square = show(302400 * z**2 <= 3024 * z)
        z_linear = show((720 + 37680 + 1440) * z + 3024 * z <= 43000 * z)
        return (
            z_square
            and z_linear
            and show(
                14400 * b + (720 + 37680 + 1440) * z + 302400 * z**2 <= 14400 * b + 43000 * z,
                using=[302400 * z**2 <= 3024 * z, (720 + 37680 + 1440) * z + 3024 * z <= 43000 * z],
            )
        )


@theorem
def final_dimensionless_bound():
    """A=3 and nu=3/16 reduce the error to at most 310000/S^3."""
    S = unknown("S", above=0)
    return show((3 / 16) * 9 * 60000 * 3 / S**3 <= 310000 / S**3)


@theorem
def error_is_below_both_inertia_shifts():
    """For S>=10^8, 310000/S^3 is strictly below each stated inverse-square shift."""
    scale = unknown("S over 10^8")
    with given(scale >= 1):
        positive_shift = show((3 / 64) * 10**8 * scale > 310000)
        negative_shift = show((3 / 32) * 10**8 * scale > 310000)
        return positive_shift and negative_shift
