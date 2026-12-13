"""Algebra behind the merged-limit kernel lemma (leaf r2-g6b-merged-limit-kernel).

Joins by reading, not checked here (also listed in the .md):
(J1) G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, AD+JC = -nl/2 are those of note 187 sec 2, as read;
(J2) the form of the scalars of note 130 sec 2 ((e.g_sigma)^p E_sigma^a) is quoted from the
     skim of note 130, not re-derived;
(J3) independence of the seven functions at nl = 0 is the pole argument of the leaf
     r2-g6b-near-coincident-minor (hand), and its sympy rank check (t^2 = -1) is a sorry there;
(J4) the linear algebra on d = B c (sec 3 of the .md) is by hand.
This file checks the polynomial identities used.
"""

from chemlean import *


@theorem
def normalised_quadratics_differ_by_delta_u():
    """With Gh = G/A and Fh = F/C (both 1 at u = 0), A*F - C*G = nl*u is Fh - Gh = delta*u, delta = nl/(A*C) (dividing by A*C)."""
    A, C, J, D, u, nl = (unknown(s) for s in ("A", "C", "J", "D", "u", "nl"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == -nl / 2):
        return show(A * F - C * G == nl * u)


@theorem
def merged_limit_functions_are_equal_after_normalising():
    """At nl = 0, Fh = Gh, so the normalised functions R^(2a-2)/Fh^a and R^(2a-2)/Gh^a coincide.
    Hence the kernel of M(0) is c_F = -c_G in the normalised basis (no kappa^a factor)."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == 0):
        return show(A * F == C * G)


@theorem
def unnormalised_kernel_relation_carries_kappa_to_the_a():
    """In the unnormalised basis phi_F^a = kappa^-a phi_G^a at nl = 0 (kappa = C/A), so the
    kernel is c_F^a = -kappa^a c_G^a. For a = 1,2,3 this is -c_G only if kappa = 1, i.e. A = C."""
    k, a1 = unknown("k"), unknown("a1")
    with given(a1 == 1):
        return show(k**2 - 1 == (k - 1) * (k + 1)) and show(k**3 - 1 == (k - 1) * (k**2 + k + 1))


@theorem
def difference_column_is_delta_times_a_derivative_in_the_pole_location():
    """Gh + delta*u = Gh(u + shift): the difference of the two poles is a shift of the zero by
    delta*u/Gh'. E^a - G^a = delta*u*S_a (a = 1,2,3), so the weighted difference is a
    function with a HIGHER pole (a+1) at each zero of G, not a lower one."""
    G, E, d, u = (unknown(s) for s in ("G", "E", "d", "u"))
    with given(E == G + d * u):
        return (
            show(E - G == d * u)
            and show(E**2 - G**2 == d * u * (E + G))
            and show(E**3 - G**3 == d * u * (E**2 + E * G + G**2))
        )


@theorem
def pole_order_table_of_the_extended_family():
    """f_a = R^(2a-2)/G^a has pole order a and g_a = u R^(2a-2)/G^(a+1) has a+1. Top order P+1 is
    g_P alone; order k (2 <= k <= P) is f_k and g_(k-1); order 1 is f_1 alone. Arithmetic only."""
    return show(3 + 1 == 4) and show(2 + 1 == 3) and show(1 + 1 == 2)


@theorem
def pole_ratio_separates_the_two_zeros():
    """rho(z) = z/R(z)^2: for z*w = -1, z^3*(z*R(w)^2 - w*R(z)^2) = R(z)^3 != 0 when R(z) != 0.
    So f_k and g_(k-1), whose leading coefficients at z have ratio rho(z), cannot cancel at both zeros."""
    z, w = unknown("z"), unknown("w")
    with given(z * w == -1):
        return show(z**3 * (z * (1 + w**2) ** 2 - w * (1 + z**2) ** 2) == (1 + z**2) ** 3)


@theorem
def sum_and_difference_coordinates_invert():
    """Change of basis c -> d: s = cG + cF and d_psi = delta*cF. cF = d_psi/delta, cG = s - d_psi/delta.
    So cG + cF = s exactly, cF is of size |d_psi|/|delta|."""
    cG, cF, s, dp, de = (unknown(x) for x in ("cG", "cF", "s", "dp", "de"))
    with given(s == cG + cF, dp == de * cF):
        return show(de * (cG + cF) == de * s) and show(de * cF == dp)


@theorem
def sum_over_cF_is_delta_times_ratio_of_coordinates():
    """cG + cF = s, cF = dp/de: cG + cF = (s/dp) * de * cF. So cG + cF = O(de) * cF iff s/dp = O(1)."""
    cG, cF, s, dp, de = (unknown(x) for x in ("cG", "cF", "s", "dp", "de"))
    with given(s == cG + cF, dp == de * cF):
        return show(dp * (cG + cF) == s * de * cF)


@theorem
def independence_of_the_seven_functions_for_every_t():
    """M0(A,J) (columns f_1..3, g_1..3, 1/R^3) has rank 7 for every complex t = J/A.
    Hand pole argument for t^2 != -1; the case t^2 = -1 is the sympy gcd computation."""
    return sorry(
        "J3: rank of M0 at t^2 = -1 (G has a double zero; the pole argument is not redone);"
        " sympy gcd of the 120 minors for K = 10 is the constant 4 (leaf r2-g6b-near-coincident-minor sec 5)"
    )


@theorem
def scalars_of_note_130_sec_2_are_not_tied_to_nl():
    """The scalar of sign sigma at degree a is lambda_a (e.g_sigma)^p E_sigma^a with lambda_a independent
    of sigma (note 130 sec 2, quoted). The ratio of the two signs is r_a = mu^p nu^a with
    mu = (e.g_-)/(e.g_+), nu = E_-/E_+. Nothing here depends on nl, so r_a = -1 + O(nl) for
    a = 1,2,3 is an extra condition on the orbit, not an identity."""
    return sorry(
        "J2: form of the scalars is quoted from the skim of note 130 sec 2; sign convention of the"
        " signed-time derivative (+- a/R d/du) and its effect on lambda_a is not re-derived"
    )
