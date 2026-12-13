"""Algebra behind the near-coincident minor lemma (leaf r2-g6b-near-coincident-minor).

Joins by reading, not checked here (also listed in the .md):
(J1) the quadratics G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du and AD+JC = -nl/2
     are those of note 187 sec 2, taken as read;
(J2) the Taylor matrices and their 7x7 minors (K = 10 rows) were computed with
     sympy, outside chemlean; the no-common-zero fact below is a named sorry;
(J3) analytic steps (compactness, the order-in-eps expansion of a minor) are by
     hand in the .md.
This file checks only the polynomial identities used by the hand proof.
"""

from chemlean import *


@theorem
def second_quadratic_is_the_first_one_scaled_plus_nl_u():
    """A*F = C*G + nl*u, i.e. F = (C/A)G + (nl/A)u. Gives F = kappa*(G + eps*u), kappa = C/A, eps = nl/C."""
    A, C, J, D, u, nl = (unknown(s) for s in ("A", "C", "J", "D", "u", "nl"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == -nl / 2):
        return show(A * F == C * G + nl * u)


@theorem
def power_differences_carry_a_factor_eps_times_u():
    """E = G + eps*u: E^a - G^a = eps*u*S_a with S_1 = 1, S_2 = E+G, S_3 = E^2+EG+G^2.

    So psi_a = R^(2a-2) (E^-a - G^-a) = -eps*u*R^(2a-2)*S_a / (G^a E^a),
    and psi_a / eps -> -a*u*R^(2a-2)/G^(a+1) as eps -> 0 (S_a -> a G^(a-1))."""
    G, E, eps, u = (unknown(s) for s in ("G", "E", "eps", "u"))
    with given(E == G + eps * u):
        return (
            show(E - G == eps * u)
            and show(E**2 - G**2 == eps * u * (E + G))
            and show(E**3 - G**3 == eps * u * (E**2 + E * G + G**2))
        )


@theorem
def limit_numerators_are_a_times_G_to_the_a_minus_one():
    """At eps = 0 (E = G): S_1 = 1, S_2 = 2G, S_3 = 3G^2; the signs and factors give prod(-a) = -6."""
    G = unknown("G")
    return show(G + G == 2 * G) and show(G**2 + G * G + G**2 == 3 * G**2) and show((-1) * (-2) * (-3) == -6)


@theorem
def zeros_of_G_are_swapped_by_z_to_minus_one_over_z():
    """If z*w = -1 then z^2*G(w) = -G(z)  (so G(z)=0 iff G(w)=0, and the product of the two zeros is -1)."""
    A, J, z, w = (unknown(s) for s in ("A", "J", "z", "w"))
    Gz = A * (1 - z**2) + 2 * J * z
    Gw = A * (1 - w**2) + 2 * J * w
    with given(z * w == -1):
        return show(z**2 * Gw == -Gz)


@theorem
def the_pole_ratio_separates_the_two_zeros():
    """rho(z) = z/R(z)^2 with R = 1+z^2. For z*w = -1: z^3*(z*R(w)^2 - w*R(z)^2) = R(z)^3.

    So rho(z) != rho(w) whenever R(z) != 0 (zeros of G are not +-i)."""
    z, w = unknown("z"), unknown("w")
    with given(z * w == -1):
        return show(z**3 * (z * (1 + w**2) ** 2 - w * (1 + z**2) ** 2) == (1 + z**2) ** 3)


@theorem
def radial_factor_at_the_swapped_zero():
    """If z*w = -1 then z^2*(1+w^2) = 1+z^2 (R(w) = R(z)/z^2), used for the pole coefficients."""
    z, w = unknown("z"), unknown("w")
    with given(z * w == -1):
        return show(z**2 * (1 + w**2) == 1 + z**2)


@theorem
def scaling_exponents_of_the_leading_minor():
    """The factor of c_S in A and C: A^6 (columns kappa^-a, a=1..3) times A^-15 (M0 homogeneity)
    times C^-3 (eps = nl/C) times C^-6 gives (AC)^-9. Exponent bookkeeping only."""
    return show(6 - 15 == -9) and show(-3 - 6 == -9) and show(1 + 2 + 3 == 6) and show(1 + 2 + 3 + 2 + 3 + 4 == 15)


@theorem
def rank_of_minor_family_has_no_exceptional_t():
    """The 120 seven-by-seven minors D_S(t) of the 10x7 Taylor matrix M0(1,t) have no common complex zero."""
    return sorry(
        "J2: gcd over Q[t] of the numerators of all 120 minors is the constant 4 (sympy, K=10);"
        " so M0(A,J) has rank 7 for every complex t = J/A, including t^2 = -1"
    )
