"""Scalar checks for the shared join h6-shared-join-17-h-physical-energy-lower-bound.

The join is the physical-energy lower bound of note 185 sections 2 and 6.  The outer
Kepler energy in physical coordinates is B_phys = |V|^2/2 - K/R_phys (note 95 section 1),
with R_phys = |Y|.  The exterior chart (note 185 section 2) writes the same outer state
as xi = 1/(p^2 R), N = Y/R and zeta = V/p, so B_phys = p^2 (|zeta|^2/2 - K xi).  Drop
the nonnegative kinetic term |zeta|^2/2:

    B_phys >= -K/R_phys = -K xi_ph p^2,
    -rho B_phys/p^2 <= rho K xi_ph                              (rho > 0).

Equality holds exactly when |zeta| = 0.  The consumer h4-k4-cnew-traverse-end-energy-tests
uses the right-hand inequality at section 3 (L) to turn a bound on B_phys into a bound on
D := -rho B_phys/p^2.

This program checks the exact algebra and the one real inequality the proof uses, that a
squared length is not negative.  It proves no analysis: there is none in the proof.  There
is no named sorry and no float run.
"""

from chemlean import *


@theorem
def the_exterior_chart_energy_is_p_squared_times_the_xi_form():
    """B = |V|^2/2 - K/R is the outer energy in physical coordinates (note 95 section 1).
    The exterior chart sets V = p zeta and xi = 1/(p^2 R).  Then B = p^2 (|zeta|^2/2 - K xi):
    the two definitions are substituted, and K/R = K xi p^2 clears the p^2."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    R = unknown("R", above=0)
    xi = unknown("xi", above=0)
    zeta = unknown("|zeta|")
    V = p * zeta
    B = V**2 / 2 - K / R
    with given(xi * p**2 * R == 1):
        return show(p**2 * (zeta**2 / 2 - K * xi) == B) and show(K * xi * p**2 == K / R)


@theorem
def the_physical_energy_is_at_least_minus_k_over_r():
    """|zeta|^2/2 >= 0, so p^2 (|zeta|^2/2 - K xi) >= -K xi p^2 = -K/R.  This is the whole
    inequality: the kinetic term is a square, and the rest is multiplied by -K xi p^2."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    R = unknown("R", above=0)
    xi = unknown("xi", above=0)
    zeta = unknown("|zeta|")
    B = p**2 * (zeta**2 / 2 - K * xi)
    with given(xi * p**2 * R == 1):
        return show(B >= -K / R)


@theorem
def the_lower_bound_reads_as_minus_k_xi_p_squared():
    """The two forms of the same bound agree: -K/R_phys = -K xi_ph p^2, so B >= -K xi_ph p^2."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    R = unknown("R", above=0)
    xi = unknown("xi", above=0)
    zeta = unknown("|zeta|")
    B = p**2 * (zeta**2 / 2 - K * xi)
    with given(xi * p**2 * R == 1):
        return show(-K * xi * p**2 <= B)


@theorem
def the_weighted_lower_bound():
    """Multiply B >= -K xi p^2 by -rho/p^2, which is negative because rho > 0 and p^2 > 0.
    The inequality flips: -rho B/p^2 <= rho K xi."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    xi = unknown("xi", above=0)
    rho = unknown("rho", above=0)
    B = unknown("B")
    with given(-K * xi * p**2 <= B):
        return show(-rho * B / p**2 <= rho * K * xi)


@theorem
def the_shared_lower_bound():
    """The shared statement in one line, resting only on the definition xi p^2 R = 1:
    -rho B_phys/p^2 <= rho K xi_ph, for rho > 0."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    R = unknown("R", above=0)
    xi = unknown("xi", above=0)
    rho = unknown("rho", above=0)
    zeta = unknown("|zeta|")
    B = p**2 * (zeta**2 / 2 - K * xi)
    with given(xi * p**2 * R == 1):
        return show(-rho * B / p**2 <= rho * K * xi)


@theorem
def the_bound_is_an_equality_only_at_rest():
    """|zeta| != 0 makes the kinetic term strictly positive, so B > -K/R.  The bound is sharp:
    it is attained exactly at |zeta| = 0."""
    p = unknown("p", above=0)
    K = unknown("K", above=0)
    R = unknown("R", above=0)
    xi = unknown("xi", above=0)
    zeta = unknown("|zeta|")
    B = p**2 * (zeta**2 / 2 - K * xi)
    with given(xi * p**2 * R == 1, zeta != 0):
        return show(B > -K / R)


@theorem
def the_consumer_low_end_uses_the_bound():
    """The consumer's instance at section 3 (L): with P = p^2, from -rho B_phys/P <= rho K xp
    and D <= -rho B_phys/P + A x^3, it concludes D <= rho K xp + A x^3."""
    P = unknown("P", above=0)
    rho = unknown("rho", above=0)
    K = unknown("K", above=0)
    xp = unknown("xp", above=0)
    A = unknown("A", above=0)
    x = unknown("x", above=0)
    B = unknown("B")
    D = unknown("D")
    with given(-rho * B / P <= rho * K * xp, -rho * B / P + A * x**3 >= D):
        return show(rho * K * xp + A * x**3 >= D)


@theorem
def the_bound_is_sharp_at_zero_velocity():
    """A sample in exact rationals.  p = 1, K = 1, R = 1, xi = 1: at zeta = 0, B = -1 = -K/R
    (equality), and at zeta = 1, B = 1/2 - 1 = -1/2 > -1 (strict)."""
    p = 1
    K = 1
    R = 1
    xi = 1
    at_rest = p**2 * (0**2 / 2 - K * xi)
    moving = p**2 * (1**2 / 2 - K * xi)
    return (
        show(xi * p**2 * R == 1)
        and show(at_rest == -K / R)
        and show(moving > -K / R)
        and show(moving == -1 / 2)
    )
