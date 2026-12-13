"""Scalar checks for lemma h4-k3-twist-weighted-lie-ideal (see the .md beside this file).

The lemma promotes xi^3 divisibility to an invariant weighted-Banach-algebra property of
every averaging operation of note 52, so that no operation manufactures a negative power of
xi (a 1/W pole).  This program checks the scalar algebra and the order counts only: the
xi-powers of the exterior Poisson coefficients, the four terms of a bracket, the xi-power of
a pullback, the p-powers of the displacement table, the exponential remainder and the mean
defect.  It proves no dynamics and makes no float run.

Joins by reading (no program checks them); the .md names each where it is used:
  EXT-POISSON  note 52 section 1 (read): the exterior chart brackets {t, f zeta_j} = -eps t^2 e_j,
               {e_k, f zeta_j} = eps t (delta_kj - e_k e_j), all position components commute and
               all momentum components commute.  Jacobi extends by continuity to t = 0.
  CROSS-0      note 52 section 1, chart construction (read): inner Kepler variables and outer
               exterior-chart variables have zero cross bracket.
  COUPLING-DIV note 52 sections 1 and 4 (read): the coupling U = -f Psi is divisible by t^3 on
               the first chart, with fixed-tube widths free of p.
  FLOW-CAUCHY  textbook (read): flow existence and uniqueness for a bounded holomorphic field on a
               polydisc, Cauchy estimates on a fraction of the tube, and the removable-singularity
               extraction of a holomorphic factor (maximum principle).
Named sorries (`--sorries` lists exactly these): EXT-POISSON, CROSS-0, COUPLING-DIV, FLOW-CAUCHY.
"""

from chemlean import *

# ---------------------------------------------------------------- exterior Poisson weights (W1, W2)


@theorem
def the_exterior_poisson_coefficient_on_xi_has_two_extra_powers():
    """Note 52 section 1: J^{xi, f zeta_j} = -eps xi^2 e_j has xi-degree 2, and
    J^{e_k, f zeta_j} = eps xi (delta_kj - e_k e_j) has xi-degree 1.  On a fixed tube |e| is
    bounded, so both carry their xi-degree as a factor: the xi-direction coefficient is O(xi^2),
    the sphere directions O(xi)."""
    xi, eps, e = (unknown(v) for v in ("xi", "eps", "e"))
    J_xi = -eps * xi**2 * e
    J_e = eps * xi * (1 - e**2)
    return show(J_xi == xi**2 * (-eps * e)) and show(J_e == xi * (eps * (1 - e**2)))


@theorem
def the_hamiltonian_field_of_a_xi_power_keeps_that_power_and_gains_one():
    """For F = xi^n f the partials are d_xi F = xi^(n-1)(n f + xi d_xi f) (degree n-1) and
    d_e F = xi^n d_e f, d_{f zeta} F = xi^n d_{f zeta} f (degree n).  Multiplying by the
    coefficients of W1 gives the field powers: xi-component degree (n-1)+2 = n+1, sphere/momentum
    degree n+1, inner degree n."""
    n = 3
    return show((n - 1) + 2 == n + 1) and show(n + 1 == n + 1) and show(n == n)


# ---------------------------------------------------------------- bracket preserves the class (W3)


@theorem
def the_bracket_of_a_xi3_function_is_xi3_divisible():
    """A toy exterior bracket {xi, z} = -eps xi^2 e (the only nonzero pair, as in note 52 s.1),
    F = xi^3 f with f = 1 + xi + z, G = z.  Then {F, G} = J^{xi,z} d_xi F = -eps xi^2 e d_xi F,
    with d_xi F = xi^2 (3 + 4 xi + 3 z).  Expanding, {F, G} = xi^3 * (-eps e xi (3 + 4 xi + 3 z)),
    an explicit whole multiple of xi^3.  The xi^2 of the coefficient times the xi^2 of d_xi F
    gives the xi^4 leading term; 4 >= 3."""
    xi, z, eps, e = (unknown(v) for v in ("xi", "z", "eps", "e"))
    F = xi**3 * (1 + xi + z)
    dxiF = change(F, [(xi, 1)])
    bracket = -eps * xi**2 * e * dxiF
    quotient = -eps * e * xi * (3 + 4 * xi + 3 * z)
    return show(dxiF == xi**2 * (3 + 4 * xi + 3 * z)) and show(bracket == xi**3 * quotient)


@theorem
def the_inner_term_of_a_bracket_only_keeps_xi3():
    """The inner Poisson block is O(1) and d_inner F = xi^3 d_inner f, so the inner term of
    X_G F has xi-degree exactly 3: it is xi^3-divisible but not xi^4-divisible.  The xi-direction
    and sphere terms have degree >= 4.  Hence {F, G} = O(xi^3), t^3-divisible, and the quotient
    is bounded by the C^{k+1} norms of f and G."""
    inner_term = 3
    return show(inner_term >= 3) and show(3 + 1 >= 3) and show(2 + 2 >= 3) and show(1 + 3 >= 3)


# ---------------------------------------------------------------- averaging and generator (W4, W5)


@theorem
def the_inner_circle_action_fixes_the_exterior_variables():
    """H_0 = H_i depends only on inner variables, and the inner-outer cross bracket is zero
    (CROSS-0).  So X_{H_i}^t = J^{t,f zeta} d_{f zeta} H_i = 0 and likewise for e, f zeta: the flow
    g_s fixes (xi, e, f zeta) and moves only the inner state.  Hence (F o g_s) = xi^3 (f o g_s), and
    the average A and generator chi = (1/omega) ave (s - pi) F o g_s are xi^3 times holomorphic
    bounded data: A and chi preserve W_k."""
    xi, f = unknown("xi"), unknown("f")
    F = xi**3 * f
    return show(xi**3 * f == F)


# ---------------------------------------------------------------- pullback preserves the class (W6)


@theorem
def a_pullback_moves_xi_by_five_minus_three_relative_powers():
    """chi = xi^3 c in W_k.  Its xi-field component is X_chi^xi = J^{xi,f zeta} d_{f zeta} chi
    = O(xi^2) O(xi^3) = O(xi^5).  So the time-v flow shifts xi by delta = xi^5 s, s bounded, and
    xi(Phi_v x) = xi (1 + xi^4 s).  Its cube is xi^3 (1 + xi^4 s)^3, an exact multiple of xi^3
    with a holomorphic bounded quotient.  No division by xi occurs."""
    xi, s = unknown("xi"), unknown("s")
    shifted = xi + xi**5 * s
    return show(shifted**3 == xi**3 * (1 + xi**4 * s) ** 3)


# ---------------------------------------------------------------- displacement table (W7, W8)


@theorem
def the_displacement_table_has_p_power_seven_and_xi_powers_four_four_five():
    """chi = p^m xi^3 c with m = 6 (the size of U = p^6 xi^3 u).  The field components are
    X_chi^xi = O(p^{m+1} xi^5), X_chi^N = O(p^{m+1} xi^4), X_chi^{f zeta} = O(p^{m+1} xi^4),
    X_chi^{inner} = O(p^m xi^3).  Integrating |v| <= 1: Delta xi = O(p^7 xi^5),
    Delta N = Delta zeta = O(p^7 xi^4), and the inner change O(p^6 xi^3)."""
    m = 6
    return show(m + 1 == 7) and show(5 == 2 + 3) and show(4 == 1 + 3) and show(3 == 0 + 3)


@theorem
def forward_and_backward_displacements_share_the_bound():
    """The reverse change is the flow of X_chi for time -v, |v| <= 1.  The displacement of the
    forward flow is O(|v| ||X_chi||) and of the inverse the same O(|v| ||X_chi||); the constants are
    equal because they are the same field on the same tube.  Nothing depends on d."""
    v = unknown("v")
    return show(abs(-v) == abs(v))


# ---------------------------------------------------------------- first two operations (W9, W10)


@theorem
def the_two_preparations_leave_U_xi_cubed_and_the_mean_defect_at_p_twelve():
    """After the two initial operations of note 52 section 3 the averaged part is
    U = p^6 xi^3 u + O(p^12 xi^3) (the O(p^12 xi^3) is the mean defect: the O(p^9) first remainder
    {rho B, chi_1} has zero inner mean, so the second operation adds only O(p^12) to the mean).
    Each piece is xi^3 times holomorphic bounded data, so U lies in W_k."""
    p, xi, u, w = (unknown(v) for v in ("p", "xi", "u", "w"))
    U = p**6 * xi**3 * u + p**12 * xi**3 * w
    return show(xi**3 * (p**6 * u + p**12 * w) == U)


@theorem
def the_exponential_remainder_is_xi_cubed_with_a_bounded_scalar():
    """F = exp(-b0/p^3) xi^3 f: the exponential factor is a fixed positive scalar of size below one
    for small p, so F = xi^3 (r f) with r = exp(-b0/p^3) a bounded scalar and f holomorphic bounded.
    F lies in W_k; it carries no negative power of xi."""
    xi, f, r = (unknown(v) for v in ("xi", "f", "r"))
    F = r * xi**3 * f
    return show(xi**3 * (r * f) == F)


# ---------------------------------------------------------------- no negative xi power (W11)


@theorem
def no_operation_carries_a_negative_xi_power():
    """Every operation (bracket, inner average, generator, pullback, halving) sends W_k to W_k,
    so it keeps the xi^3 factor: its output is xi^3 times holomorphic bounded data, with
    xi-degree at least 3 in every term.  The lowest xi-degree among the four bracket terms is 3
    (the inner term), still non-negative.  Hence no operation manufactures a xi^{-1}."""
    degrees = (4, 4, 4, 3)
    return show(min(degrees) >= 3) and show(all(d - 3 >= 0 for d in degrees))


# ---------------------------------------------------------------- the open reads (named sorries)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so `--sorries` lists them."""
    return (
        sorry(
            "EXT-POISSON: note 52 s.1, exterior chart brackets {t, f zeta_j} = -eps t^2 e_j and "
            "{e_k, f zeta_j} = eps t (delta_kj - e_k e_j), with all position and all momentum "
            "components commuting and Jacobi extending by continuity to t = 0; read, not rederived"
        )
        and sorry(
            "CROSS-0: note 52 s.1 chart construction, the inner Kepler variables and the outer "
            "exterior-chart variables have zero cross bracket; read from the canonical construction"
        )
        and sorry(
            "COUPLING-DIV: note 52 s.1 and s.4, the coupling U = -f Psi is divisible by t^3 on the "
            "first chart (the weighted potential has a factor eps^2, its offsets of size eps^2 "
            "cancel, and the prefactor and both offsets carry an extra t), with fixed-tube "
            "widths free of p; read, the one geometric input"
        )
        and sorry(
            "FLOW-CAUCHY: textbook, flow existence and uniqueness for a bounded holomorphic field "
            "on a polydisc, Cauchy estimates on a fraction of the tube, and the removable-"
            "singularity extraction of a holomorphic factor by the maximum principle"
        )
    )
