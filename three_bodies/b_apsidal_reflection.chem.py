"""Scalar identities for the apsidal reflection calculation.

Joins by reading: the orbit reduction gives D(u)=u+u^3/3 and the apsidal
quantity R=1+u^2 at B=1; the two reflected equations have the displayed
quadratic forms; and the highest-pole linear system has diagonal A and
conjugate off-diagonal entries. This file checks the resulting real
polynomial identities only, not those reductions or their use in the orbit
argument.
"""

from chemlean import *


@theorem
def apsidal_scalar_is_odd_and_radius_is_reflection_even():
    """D(u)=u+u^3/3 is odd and R=1+u^2 is even under u -> -u."""
    u = unknown("u")
    D = u + u**3 / 3
    R = 1 + u**2
    return show((-u) + (-u) ** 3 / 3 == -D) and show(1 + (-u) ** 2 == R)


@theorem
def reflected_quadratic_cross_multiplications():
    """The equations give k*(1-u^2)=d*G+ + b*G- and 2*k*u=c*G+ - a*G-."""
    a, b, c, d, u = (unknown(name) for name in ("a", "b", "c", "d", "u"))
    s = 1 - u**2
    k = a * d + b * c
    G_plus = a * s + 2 * b * u
    G_minus = c * s - 2 * d * u
    return show(k * s == d * G_plus + b * G_minus) and show(k * 2 * u == c * G_plus - a * G_minus)


@theorem
def nonzero_cross_multiplier_cancels_positive_factor():
    """If k>0 and k*s=0, then s=0."""
    k, s = unknown("k"), unknown("s")
    with given(k > 0, k * s == 0):
        return show(s == 0)


@theorem
def nonzero_cross_multiplier_cancels_u_factor():
    """If k is positive and k*2u=0, then u=0."""
    k, u = unknown("k"), unknown("u")
    with given(k > 0, k * 2 * u == 0):
        return show(u == 0)


@theorem
def nonzero_cross_multiplier_cancels_for_negative_multiplier():
    """If k<0 and k*s=0, then s=0."""
    k, s = unknown("k"), unknown("s")
    with given(k < 0, k * s == 0):
        return show(s == 0)


@theorem
def negative_cross_multiplier_cancels_u_factor():
    """If k<0 and k*2u=0, then u=0."""
    k, u = unknown("k"), unknown("u")
    with given(k < 0, k * 2 * u == 0):
        return show(u == 0)


@theorem
def the_forced_root_factors_cannot_both_vanish():
    """For real u, (1-u^2)^2+u^2 is strictly positive."""
    u = unknown("u")
    return show((1 - u**2) ** 2 + u**2 == (u**2 - 1 / 2) ** 2 + 3 / 4) and show(
        (u**2 - 1 / 2) ** 2 + 3 / 4 > 0
    )


@theorem
def highest_pole_determinant_real_part_is_zero():
    """For A=(n+li)^2, A^2-conj(A)^2 has zero real part."""
    n, transverse = unknown("n"), unknown("l")
    x = n**2 - transverse**2
    y = 2 * n * transverse
    return show((x**2 - y**2) - (x**2 - y**2) == 0)


@theorem
def highest_pole_determinant_imaginary_part_factors():
    """The imaginary part of A^2-conj(A)^2 is 8*n*l*(n^2-l^2)."""
    n, transverse = unknown("n"), unknown("l")
    x = n**2 - transverse**2
    y = 2 * n * transverse
    return show(4 * x * y == 8 * n * transverse * (n**2 - transverse**2))
