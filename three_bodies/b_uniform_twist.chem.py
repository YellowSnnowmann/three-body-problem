"""Exterior scalar majorants for the C1 phase estimate in note 26.

Hand joins: the exterior variational bounds for delta-ell and its R
derivative, the lower bound on |ell_R|, and the phase-skipping derivative
estimates come from the ODE argument in note 26. This file checks their
products and tail primitives using dr/dR=1/(2r). The first product is used
as a decreasing boundary term, not integrated. No uniform variational
estimate beyond the stated exterior range is inferred here.
"""

from chemlean import *


@theorem
def the_phase_shift_product_expands_exactly():
    """(epsilon/r^6)(r+epsilon r^5)=epsilon/r^5+epsilon^2/r."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    return show(e / r**6 * (r + e * r**5) == e / r**5 + e**2 / r)


@theorem
def the_phase_skipped_derivative_product_expands_exactly():
    """The two derivative products sum to 2epsilon/r^7+2epsilon²/r^3."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    bound = (e / r**8) * (r + e * r**5) + (e / r**6) * (1 / r + e * r**3)
    return show(bound == 2 * e / r**7 + 2 * e**2 / r**3)


@theorem
def the_b_row_product_expands_exactly():
    """R^-4(1+r+epsilon r^5)=r^-8+r^-7+epsilon r^-3 for R=r²."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    return show((1 / r**2) ** 4 * (1 + r + e * r**5) == 1 / r**8 + 1 / r**7 + e / r**3)


@theorem
def the_phase_shift_product_decreases_with_radius():
    """The first product is positive and decreasing as R increases."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    product = e / r**5 + e**2 / r
    rate = change(product, [(r, 1 / (2 * r))])
    return show(product > 0) and show(rate == -exact("5/2") * e / r**7 - e**2 / (2 * r**3))


@theorem
def the_phase_skipped_derivative_product_has_an_integrable_tail():
    """The derivative product has tail 4epsilon/(5r^5)+4epsilon²/r after r=sqrt(R)."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    primitive = -4 * e / (5 * r**5) - 4 * e**2 / r
    integrand_dR = 2 * e / r**7 + 2 * e**2 / r**3
    return show(change(primitive, [(r, 1 / (2 * r))]) == integrand_dR)


@theorem
def the_b_row_product_has_an_integrable_tail():
    """The b-row product has tail 1/(3r^6)+2/(5r^5)+2epsilon/r."""
    e, r = unknown("epsilon", above=0), unknown("r", above=0)
    primitive = -1 / (3 * r**6) - 2 / (5 * r**5) - 2 * e / r
    integrand_dR = 1 / r**8 + 1 / r**7 + e / r**3
    return show(change(primitive, [(r, 1 / (2 * r))]) == integrand_dR)
