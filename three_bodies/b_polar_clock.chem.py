"""Scalar identities for the desingularized polar clock.

Joins by reading: w is the scaled inverse radius, p the scaled radial
velocity, j the scaled angular momentum, and K the positive central
parameter. The desingularized polar-time equations are w'=-p and
p'=j^2*w-K, with j and K constant. The displayed conic parametrization
uses c=cos(φ), s=sin(φ), c'=-j*s and s'=j*c, hence φ'=j. This file
checks consequences of those scalar equations, not
their derivation from a physical trajectory.
"""

from chemlean import *

w, p, j, K = (unknown(name) for name in ("w", "p", "j", "K"))
_rates = [(w, -p), (p, j**2 * w - K)]


@theorem
def polar_clock_energy_is_constant():
    """B=(p²+j²w²)/2-Kw has zero derivative under the polar-clock rates."""
    energy = (p**2 + j**2 * w**2) / 2 - K * w
    return change(energy, _rates) == 0


e, c, s = (unknown(name) for name in ("e", "cos(phi)", "sin(phi)"))


@theorem
def conic_parametrization_solves_the_polar_clock_equations():
    """For c'=-js and s'=jc, the conic formulas solve both rates."""
    with given(j > 0):
        conic_w = K * (1 + e * c) / j**2
        conic_p = K * e * s / j
        rates = [(c, -j * s), (s, j * c)]
        return show(change(conic_w, rates) == -conic_p) and show(
            change(conic_p, rates) == j**2 * conic_w - K
        )


@theorem
def conic_energy_is_the_kepler_energy():
    """The conic formulas give B=K²(e²-1)/(2j²)."""
    with given(j > 0, c**2 + s**2 == 1):
        conic_w = K * (1 + e * c) / j**2
        conic_p = K * e * s / j
        energy = (conic_p**2 + j**2 * conic_w**2) / 2 - K * conic_w
        return show(energy == K**2 * (e**2 - 1) / (2 * j**2))


@theorem
def small_inverse_radius_gives_negative_radial_acceleration():
    """If j²w <= K/2, then p'=j²w-K <= -K/2."""
    with given(j**2 * w <= K / 2):
        return show(j**2 * w - K <= -K / 2)


@theorem
def a_zero_inverse_radius_state_is_allowed_by_small_p_and_energy():
    """At w=p=0, B=0 but p'=-K, so small p and B do not force p' >= 0."""
    zero_energy = (p**2 + j**2 * w**2) / 2 - K * w
    with given(w == 0, p == 0, j > 0, K > 0):
        return show(zero_energy == 0) and show(j**2 * w - K == -K) and show(j**2 * w - K < 0)


@theorem
def periapsis_can_have_positive_radial_acceleration_at_small_w_and_energy():
    """At periapsis, p'=Ke>0 while w and |B| scale as j^-2."""
    with given(K > 0, j > 0, e > 0, e < 1, c == 1, s == 0):
        periapsis_w = K * (1 + e * c) / j**2
        periapsis_p = K * e * s / j
        periapsis_energy = (periapsis_p**2 + j**2 * periapsis_w**2) / 2 - K * periapsis_w
        rates = [(c, -j * s), (s, j * c)]
        return (
            show(periapsis_w > 0)
            and show(periapsis_p == 0)
            and show(periapsis_energy == -(K**2) * (1 - e**2) / (2 * j**2))
            and show(change(periapsis_p, rates) == K * e)
            and show(K * e > 0)
        )
