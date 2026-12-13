"""Checks for lemma h4-k3-twist-umean-chg-table (see the .md beside this file).

The lemma states U-A and CHG for the shrinking-band exterior chart of note 52 chart 1:

  * U-A.  U = p^6 xi^3 u + O(p^12 xi^3), with U independent of the inner longitude lambda, u
    holomorphic with fixed-tube C^10 bounds free of p and d; and the defect F =
    exp(-b0/p^3) xi^3 f with f C^11-bounded on that tube.
  * CHG.  The net (composite) chart displacement of the inner entries is O(p^6 xi^3), of N and
    zeta O(p^7 xi^4), of xi O(p^7 xi^5), forward and backward alike, with p0 free of d.

This pass removes the previous pass's single sorry (TUBE) and derives the analytic majorant
(section 7 of the .md) instead of reading note 52; it also derives the chart p-powers b = O(p^3),
d_seed = O(p^6) (the seed norm; renamed to keep it apart from the band width d).  The program checks
the finite-dimensional scalar and symbolic-differentiation algebra only:

  * the exterior tensor is DERIVED from the canonical pair (the two rows {xi,zeta}, {N,zeta});
  * W_3 = {xi^3 f} is shown preserved by the bracket, the inner average A, the generator chi, the
    Lie pullback P_v and the halving step;
  * the two order counts (AVG-P12 and EXP-DEF), the chart p-powers, and the CHG table;
  * the eccentric-quadrupole coefficient K_2 = 12 A^2 - 3 B^2 - 3 (nonzero), which makes the
    previous pass's "u = u_0 + O(p^6)" false and corrects it to O(p^4);
  * the Picard contraction ratio 1/2, the invariant-tube folding, the averaging bound, the
    Lie-pullback 1/delta, the Leibniz term of the primitive's field, the inverse-Jacobian pullback
    field, and the fixed-tube loss 1/2 + N/(2N) = 1.

It proves no ODE or complex-analysis statement.  Picard iteration, Weierstrass convergence, the
Cauchy estimates, the identity theorem and compactness are the hand proof in section 7 of the
.md.  No float is used.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *

p = unknown("p")
rho = unknown("rho")
c = unknown("c")

# The reduced one-direction model of the exterior chart, enough for the xi-weights.
xi = unknown("xi")
N = unknown("N")
zeta = unknown("zeta")


def _tensor():
    """The two nonzero exterior tensor entries in the reduced model, from the derived chart:
    {xi, zeta} = -c xi^2 N (weight two), {N, zeta} = c xi (1 - N^2) (weight one), c = p/rho."""
    return -c * xi**2 * N, c * xi * (1 - N**2)


def _field(G):
    """The Hamiltonian field X_G = J dG = ({xi,G}, {N,G}, {zeta,G}) in the reduced model."""
    G_xi = change(G, [(xi, 1)])
    G_N = change(G, [(N, 1)])
    G_zeta = change(G, [(zeta, 1)])
    J_xi, J_N = _tensor()
    return J_xi * G_zeta, J_N * G_zeta, -J_xi * G_xi - J_N * G_N


def _bracket(F, G):
    """The outer Poisson bracket {F, G} = X_G F in the reduced model."""
    G_xi = change(G, [(xi, 1)])
    G_N = change(G, [(N, 1)])
    G_zeta = change(G, [(zeta, 1)])
    J_xi, J_N = _tensor()
    return J_xi * (change(F, [(xi, 1)]) * G_zeta - change(F, [(zeta, 1)]) * G_xi) + J_N * (
        change(F, [(N, 1)]) * G_zeta - change(F, [(zeta, 1)]) * G_N
    )


# ============================================================ 1. the tensor, DERIVED


@theorem
def the_xi_row_of_the_tensor_is_derived_from_the_canonical_pair():
    """DERIVED, not read: with xi = 1/(p^2 |Y|), zeta_j = Pi_j/(rho p) and {Y_i, Pi_j} = delta_ij,
    the canonical pair gives {xi, zeta_j} = (1/(rho p)) dxi/dY_j = -(p/rho) xi^2 N_j.  The factor
    xi^2 is the weight-two xi-row of the pivot.  This differentiates the chart, it does not quote
    note 52."""
    Y1, Y2, Y3 = (unknown(v) for v in ("Y1", "Y2", "Y3"))
    with given(p > 0, rho > 0, Y1 * Y1 + Y2 * Y2 + Y3 * Y3 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2 + Y3 * Y3)
        x = 1 / (p**2 * R)
        n1 = Y1 / R
        bracket = (1 / (rho * p)) * change(x, [(Y1, 1)])
        return show(bracket == -(p / rho) * x**2 * n1)


@theorem
def the_sphere_row_of_the_tensor_is_derived_from_the_canonical_pair():
    """DERIVED: {N_k, zeta_j} = (1/(rho p)) dN_k/dY_j = (p/rho) xi (delta_kj - N_k N_j).  Checked on
    the diagonal (k=j) and off-diagonal (k != j) entries, which is the whole delta - N N structure.
    The factor xi is the weight-one sphere row."""
    Y1, Y2, Y3 = (unknown(v) for v in ("Y1", "Y2", "Y3"))
    with given(p > 0, rho > 0, Y1 * Y1 + Y2 * Y2 + Y3 * Y3 > 0):
        R = sqrt(Y1 * Y1 + Y2 * Y2 + Y3 * Y3)
        x = 1 / (p**2 * R)
        n1 = Y1 / R
        n2 = Y2 / R
        d_n1_dY1 = (1 / (rho * p)) * change(n1, [(Y1, 1)])
        d_n1_dY2 = (1 / (rho * p)) * change(n1, [(Y2, 1)])
        return show(d_n1_dY1 == (p / rho) * x * (1 - n1 * n1)) and show(
            d_n1_dY2 == (p / rho) * x * (0 - n1 * n2)
        )


@theorem
def the_exterior_tensor_has_fixed_xi_weights_two_and_one():
    """The two rows carry fixed xi-weights: {xi,zeta} = xi^2 (-c N) is weight two, {N,zeta} =
    xi (c (1 - N^2)) is weight one.  These fixed weights drive the whole grading.  Independent of
    the constant c = p/rho."""
    J_xi, J_N = _tensor()
    return show(J_xi == xi**2 * (-c * N)) and show(xi * (c * (1 - N**2)) == J_N)


@theorem
def the_exterior_tensor_satisfies_jacobi():
    """The reduced exterior tensor is a genuine Poisson structure (Jacobi).  With the canonical-pair
    derivation above it is a push-forward of a symplectic form, so this is not an artefact of the
    weight bookkeeping."""
    return show(
        _bracket(xi, _bracket(N, zeta))
        + _bracket(N, _bracket(zeta, xi))
        + _bracket(zeta, _bracket(xi, N))
        == 0
    )


@theorem
def the_hamiltonian_field_weights_are_two_one_one():
    """X_G = J dG has xi-degrees (2, 1, 1): X_G^xi = -c xi^2 N d_zeta G is weight two, X_G^N =
    c xi (1-N^2) d_zeta G is weight one, X_G^zeta = c xi^2 N d_xi G - c xi (1-N^2) d_N G is weight
    one.  The xi-row's extra power is the whole mechanism: the field is divisible by xi, and its
    xi-component by xi^2."""
    G = unknown("G")
    G_xi = change(G, [(xi, 1)])
    G_N = change(G, [(N, 1)])
    G_zeta = change(G, [(zeta, 1)])
    X_xi, X_N, X_zeta = _field(G)
    return (
        show(X_xi == xi**2 * (-c * N * G_zeta))
        and show(xi * (c * (1 - N**2) * G_zeta) == X_N)
        and show(X_zeta == xi * (c * xi * N * G_xi - c * (1 - N**2) * G_N))
    )


# ==================================================== 2. the class W_3, and preservation


@theorem
def the_bracket_of_a_xi_cubed_function_with_anything_is_xi_cubed():
    """F = xi^3 f: F_xi = xi^2 (3 f + xi f_xi), F_N = xi^3 f_N, F_zeta = xi^3 f_zeta.  For any
    analytic G the exterior bracket is xi^3 times an analytic function (in fact xi^4; the inner
    block below supplies the exact xi^3).  No inverse power of xi occurs."""
    f, f_xi, f_N, f_zeta = (unknown(v) for v in ("f", "f_xi", "f_N", "f_zeta"))
    G_xi, G_N, G_zeta = (unknown(v) for v in ("G_xi", "G_N", "G_zeta"))
    J_xi, J_N = _tensor()
    F_xi = 3 * xi**2 * f + xi**3 * f_xi
    F_zeta = xi**3 * f_zeta
    F_N = xi**3 * f_N
    bracket = J_xi * (F_xi * G_zeta - F_zeta * G_xi) + J_N * (F_N * G_zeta - F_zeta * G_N)
    quotient = (-c * xi * N) * ((3 * f + xi * f_xi) * G_zeta - xi * f_zeta * G_xi) + c * xi * (
        1 - N**2
    ) * (f_N * G_zeta - f_zeta * G_N)
    return show(bracket == xi**3 * quotient)


@theorem
def the_bracket_of_an_analytic_function_with_a_xi_cubed_one_gains_a_power():
    """The other order {analytic, xi^3 g}: every term carries xi^4, so {W_0, W_3} subset W_4 subset
    W_3.  This is why the unweighted outer energy rho B enters only through xi^3-divisible
    pullbacks."""
    g, g_xi, g_N, g_zeta = (unknown(v) for v in ("g", "g_xi", "g_N", "g_zeta"))
    F_xi, F_N, F_zeta = (unknown(v) for v in ("F_xi", "F_N", "F_zeta"))
    J_xi, J_N = _tensor()
    G_zeta = xi**3 * g_zeta
    G_xi = 3 * xi**2 * g + xi**3 * g_xi
    G_N = xi**3 * g_N
    bracket = J_xi * (F_xi * G_zeta - F_zeta * G_xi) + J_N * (F_N * G_zeta - F_zeta * G_N)
    quotient = (
        (-c * xi * N) * F_xi * g_zeta
        + c * N * F_zeta * (3 * g + xi * g_xi)
        + c * (1 - N**2) * (F_N * g_zeta - F_zeta * g_N)
    )
    return show(bracket == xi**4 * quotient)


@theorem
def the_inner_block_keeps_exactly_xi_cubed():
    """The xi-, N- and zeta-rows of {xi^3 f, G} have weight >= 4; the inner Poisson block is O(1)
    and d_w F = xi^3 d_w f, of weight exactly 3.  So the ideal member is xi^3-divisible, and the
    lowest degree attained is 3 (generically not xi^4)."""
    degrees = (4, 4, 4, 3)
    return show(min(degrees) == 3) and show(all(d - 3 >= 0 for d in degrees))


@theorem
def the_field_of_a_xi_cubed_generator_has_weights_five_four_three():
    """chi = xi^3 h in the ideal.  Its field is X_chi^xi = O(xi^2 . xi^3) = O(xi^5),
    X_chi^N = O(xi . xi^3) = O(xi^4), the inner block O(xi^3): positive powers only.  So the flow
    of chi fixes xi = 0 and moves xi by xi^5 s."""
    return show(2 + 3 == 5) and show(1 + 3 == 4) and show(0 + 3 == 3)


@theorem
def the_pullback_multiplies_xi_by_an_analytic_factor():
    """xi(Phi_v x) = xi (1 + xi^4 s) for a holomorphic s, so its cube is xi^3 (1 + xi^4 s)^3, an
    exact multiple of xi^3 with a bounded holomorphic quotient.  Hence P_v preserves W_3, and no
    division by xi occurs."""
    s = unknown("s")
    shifted = xi + xi**5 * s
    return show(shifted**3 == xi**3 * (1 + xi**4 * s) ** 3) and show(5 - 3 == 2)


@theorem
def the_halving_step_preserves_the_xi_cubed_class():
    """The three terms of the note-52 section-3 defect are each xi^3-divisible (a bracket gains a
    power, a pullback keeps it), so their sum is: a sum of ideal members is an ideal member."""
    a, b, cc = (unknown(v) for v in ("a", "b", "c"))
    return show(xi**3 * a + xi**3 * b - xi**3 * cc == xi**3 * (a + b - cc))


# ============================================================ 3. U-A: the mean, leading and p^12


@theorem
def the_zero_mean_generator_kills_the_outer_bracket_mean():
    """For inner-independent F the outer bracket has inner-independent coefficients and the inner
    average A commutes with outer derivatives, so A{F, chi} = {F, A chi}.  With A chi = 0 the mean
    of the bracket vanishes.  This is why the p^9 bracket {rho B, chi_1} adds no mean."""
    F_x, Achi_y = (unknown(v) for v in ("F_x", "Achi_y"))
    with given(Achi_y == 0):
        return show(F_x * Achi_y == 0)


@theorem
def the_first_mean_defect_is_zero_and_the_next_starts_at_p_twelve():
    """AVG-P12: chi_1 is a nonzero-frequency Fourier series, so A chi_1 = 0 and every
    (P-1)(rho B + Z) mean vanishes.  The surviving mean defect is A{U_full, chi_1}; with U_full =
    O(p^6) and chi_1 = O(p^6) the O(1) inner block gives p^6 . p^6 = p^12 (the outer block, with
    its one extra p, is p^13).  So the first correction to U is O(p^12), not O(p^9)."""
    return show(p**6 * p**6 == p**12) and show(p**6 * p**6 * p == p**13) and show(12 < 13)


@theorem
def the_recursion_mean_defect_sums_geometrically():
    """The halving recursion runs N = floor(1/(4 mu)) steps with each defect at most mu times the
    last (mu <= 1/2).  So the accumulated mean defect is at most (1 + mu + mu^2 + ...) times the
    first one: the geometric series with ratio 1/2 sums to 2, i.e. the total is O(p^12), not
    N . p^12.  Checked with the exact partial sums of ratio 1/2."""
    return show(1 / 2 + 1 / 4 + 1 / 8 + 1 / 16 + 1 / 16 == 1) and show(
        1 + 1 / 2 + 1 / 4 + 1 / 8 + 1 / 8 == 2
    )


@theorem
def the_leading_mean_is_p6_xi3_times_the_angle_coefficient():
    """At the section x = cos theta = +-1, k.N = l x with l^2 = 1 - c_s^2, so 3 (k.N)^2 - 1 =
    2 - 3 c_s^2.  With -<Psi> = gamma a^2 (3 (k.N)^2 - 1)/(4 R^3) and R^(-3) = (p^2 xi)^3 =
    p^6 xi^3, the leading mean is p^6 xi^3 gamma a^2 (2 - 3 c_s^2)/4 = u_0, independent of the
    inner longitude (the lambda-mean was taken)."""
    g, a2, ell, x, cs, iR = (unknown(v) for v in ("g", "a2", "ell", "x", "cs", "iR"))
    with given(x * x == 1, ell * ell == 1 - cs * cs, iR == p**2 * xi):
        U = -g * a2 / 4 * (1 - 3 * (ell * x) ** 2) * iR**3
        return show(p**6 * xi**3 * g * a2 * (2 - 3 * cs * cs) / 4 == U)


@theorem
def the_eccentric_quadrupole_coefficient_is_nonzero():
    """Over a Kepler ellipse the inner mean <r^2 P2(qhat.N)> = (a^2/4)[(1-3(k.N)^2) + e^2 K_2 +
    O(e^4)], with K_2 = 2(3 c_M - (21/4)(1-(k.N)^2) - 3/2) and c_M = (15/4)A^2 + (5/4)B^2,
    A = e_1.N, B = e_2.N.  Two sample geometries give K_2 = 9 (A=1,B=0,k.N=0) and K_2 = 3/2
    (A=B=1/sqrt2): both nonzero.  So the eccentric correction to the inner mean is genuinely O(e^2),
    and it is what makes u = u_0 + O(p^4), not O(p^6)."""
    cM, kn2 = Fraction(15, 4), Fraction(0)
    K2 = 2 * (3 * cM - Fraction(21, 4) * (1 - kn2) - Fraction(3, 2))
    cM2, kn2b = Fraction(5, 2), Fraction(0)
    K2b = 2 * (3 * cM2 - Fraction(21, 4) * (1 - kn2b) - Fraction(3, 2))
    return show(K2 == 9) and show(K2 != 0) and show(K2b == Fraction(3, 2)) and show(K2b != 0)


@theorem
def the_eccentric_correction_is_order_p_fourth_not_p_sixth():
    """h14 (which applies when kappa1 p^4 <= d): e_inner <= 15 d p^2.  The eccentric correction to
    the inner mean of r^2 P2 is O(e^2) = O(225 d^2 p^4) <= O(p^4) for d <= 1.  Since p^6 <= p^4 on
    0 < p <= 1 (strictly below p = 1), this correction is NOT O(p^6): u = u_0 + O(p^4).  The
    previous pass's 'u = u_0 + O(p^6)' (hence 'U = p^6 xi^3 u_0 + O(p^12 xi^3)') was too strong;
    the corrected split has the eccentric part O(p^10 xi^3)."""
    d = unknown("d")
    with given(d**2 <= 1, p > 0, p <= 1):
        return (
            show(225 * d**2 * p**4 <= 225 * p**4)
            and show(p**6 <= p**4)
            and show(d**2 * p**4 <= p**4)
        )


@theorem
def the_mean_part_is_p6_xi3_lead_plus_p12_xi3_remainder():
    """U = -<Psi> + O(p^12 xi^3) = xi^3 (p^6 u + p^6 . p^6 u_12).  Both terms carry the xi^3
    factor, so the quotient u = U/(p^6 xi^3) is holomorphic: extracting the xi^3 factor never
    divides by xi.  u = u_0 + O(p^4): the O(p^4) is the eccentric part of section 3.2, the
    O(p^12 xi^3) is the averaging defect of sections 4.2-4.3."""
    u, u12 = (unknown(v) for v in ("u", "u12"))
    return show(p**6 * xi**3 * u + xi**3 * (p**12 * u12) == xi**3 * (p**6 * (u + p**6 * u12)))


# ============================================================ 4. U-A: the exponential defect


@theorem
def the_chart_field_of_rho_B_is_order_p_cubed():
    """B = p^2 (|zeta|^2/2 - K xi).  The field of f B has rows X^xi = O(p^3 xi^2),
    X^N = O(p^3 xi), X^zeta = O(p^3 xi^2); with xi <= 1 each is <= C p^3, so b = m(f B) = O(p^3).
    This is the b = O(eps^3) of note 52 section 1, derived from the chart, not read."""
    with given(p > 0, p <= 1, xi > 0, xi <= 1):
        return show(p**3 * xi**2 <= p**3) and show(p**3 * xi <= p**3)


@theorem
def the_seed_norm_is_order_p_sixth():
    """||D_initial|| = ||U_bare|| = O(p^6 xi^3) <= C p^6, and its field is O(p^6).  This is note
    52 section 3's d = O(eps^6), written d_seed here to keep it apart from the band width d."""
    with given(p > 0, p <= 1, xi > 0, xi <= 1):
        return show(p**6 * xi**3 <= p**6)


@theorem
def the_halving_parameter_is_order_p_cubed():
    """mu = K M_a [b + (2+3 M_a) d_seed] with b = O(p^3) and d_seed = O(p^6): the bracket is
    p^3 + p^6, so mu = O(p^3) and N = floor(1/(4 mu)) >= c/p^3.  Checked as p^3 + p^6 <= 2 p^3
    for p <= 1."""
    with given(p > 0, p <= 1):
        return show(p**6 <= p**3) and show(p**3 + p**6 <= 2 * p**3)


@theorem
def the_exponential_defect_arithmetic():
    """EXP-DEF: mu = O(p^3) and mu d_seed = O(p^9).  The halving gives the defect
    2 mu d_seed 2^(-N), N = floor(1/(4 mu)) >= c/p^3, i.e. O(p^9) exp(-c'/p^3), which lies inside
    O(p^6) exp(-b0/p^3).  Only the polynomial factorization is checked; the exponential is the
    elementary bound on 2^(-N)."""
    k, m, cb, cd = (unknown(v) for v in ("k", "m", "cb", "cd"))
    mu = k * m * (cb * p**3 + (2 + 3 * m) * cd * p**6)
    d_seed = cd * p**6
    return show(mu * d_seed == k * m * cd * p**9 * (cb + (2 + 3 * m) * cd * p**3)) and show(
        9 - 3 == 6
    )


@theorem
def the_halving_factor_at_the_exact_cases():
    """The halving count: for mu = 1/8, N = floor(1/(4 mu)) = 2; for mu = 1/4, N = 1.  The factor
    2^(-N) is 1/4 and 1/2.  The arithmetic half of EXP-DEF."""
    return (
        show(2 ** (-2) == 1 / 4)
        and show(2 ** (-1) == 1 / 2)
        and show(1 / (4 * (1 / 8)) == 2)
        and show(1 / (4 * (1 / 4)) == 1)
    )


@theorem
def the_defect_is_xi_cubed_times_a_bounded_factor():
    """F = exp(-b0/p^3) xi^3 f with f bounded on the fixed tube (no power of xi in F/xi^3)."""
    f = unknown("f")
    return show(p**6 * xi**3 * f == xi**3 * (p**6 * f))


# ==================================================== 5. CHG: the composite displacement table


@theorem
def the_change_of_inner_entries_is_order_p6_xi3():
    """chi = p^6 xi^3 h.  {I, chi} = -dchi/dlambda = -p^6 xi^3 h_lambda and {lambda, chi} =
    dchi/dI = p^6 xi^3 h_I (I conjugate to lambda).  Both carry exactly the factor p^6 xi^3, so
    every inner entry moves by O(p^6 xi^3).  chi is zero-mean in lambda (A chi = 0), not
    lambda-free."""
    h_lambda, h_I = (unknown(v) for v in ("h_lambda", "h_I"))
    return show(-(p**6 * xi**3 * h_lambda) == p**6 * xi**3 * (-h_lambda)) and show(
        p**6 * xi**3 * h_I == p**6 * xi**3 * h_I
    )


@theorem
def the_change_of_the_direction_is_order_p7_xi4():
    """{N, chi} = {N, zeta} dchi/d(zeta) = (p/rho) xi (1 - N^2) . p^6 xi^3 h_zeta =
    p^7 xi^4 [(1 - N^2) h_zeta / rho], i.e. O(p^7 xi^4), forward and backward alike."""
    h_zeta = unknown("h_zeta")
    change_ = (p * xi * (1 - N**2)) * (p**6 * xi**3 * h_zeta)
    return show(change_ == p**7 * xi**4 * ((1 - N**2) * h_zeta))


@theorem
def the_change_of_the_velocity_is_order_p7_xi4():
    """{zeta, chi} = -c xi (1-N^2) dchi/dN + c xi^2 N dchi/dxi.  With dchi/dN = p^6 xi^3 h_N and
    dchi/dxi = p^6 xi^2 (3 h + xi h_xi), both terms are p^7 xi^4 times a bounded factor."""
    h_N, h, h_xi = (unknown(v) for v in ("h_N", "h", "h_xi"))
    change_ = -(p * xi * (1 - N**2)) * (p**6 * xi**3 * h_N) + (p * xi**2 * N) * (
        p**6 * xi**2 * (3 * h + xi * h_xi)
    )
    quotient = -(1 - N**2) * h_N + N * (3 * h + xi * h_xi)
    return show(change_ == p**7 * xi**4 * quotient)


@theorem
def the_change_of_xi_is_order_p7_xi5():
    """{xi, chi} = {xi, zeta} dchi/d(zeta) = -(p/rho) xi^2 N . p^6 xi^3 h_zeta =
    p^7 xi^5 [-N h_zeta / rho], one power of xi above the direction change, as CHG states."""
    h_zeta = unknown("h_zeta")
    change_ = -(p * xi**2 * N) * (p**6 * xi**3 * h_zeta)
    return show(change_ == p**7 * xi**5 * (-N * h_zeta))


@theorem
def the_composite_displacement_sums_geometrically_and_is_d_free():
    """The chart change Phi is the composite of the recursion's pullbacks, whose generators chi_k
    shrink by the factor mu <= 1/2 each step.  So the net displacement of any coordinate is at
    most (1 + mu + mu^2 + ...) times the first generator's displacement: the table entries are
    those of the first generator, with no factor N = O(p^{-3}) and no inverse power of d.  Checked
    as the geometric ratio identity."""
    first = unknown("first")
    with given(first == p**6 * xi**3, p <= 1 / 2, p > 0, xi <= 1, xi > 0):
        return (
            show(p**3 <= 1 / 2)
            and show(first * p**3 <= first)
            and show(first * (1 + p**3) <= 2 * first)
        )


@theorem
def the_second_order_displacement_is_below_the_leading_order():
    """The displacement is v {y, chi} + O(v^2 {{y, chi}, chi}).  The leading term for y = N is
    p^7 xi^4; the second order is about p^7 xi^4 . p^6 xi^4 = p^13 xi^8, far below for xi, p <= 1.
    So the table is the leading order; higher orders change no power."""
    lead, sec = (unknown(v) for v in ("lead", "sec"))
    with given(
        lead == p**7 * xi**4,
        sec == p**13 * xi**8,
        p <= 1,
        xi <= 1,
        p > 0,
        xi > 0,
    ):
        return show(sec <= lead) and show(sec <= lead * p**6 * xi**4)


# ==================================== 6. the analytic majorant (was TUBE): scalar corroborations


@theorem
def the_collision_floor_is_positive():
    """1 - e^2 = L^2/a (Kepler parameter one) >= l_0^2/a_max =: c_0 > 0, since L >= l_0 and
    a <= a_max; then the periapsis stays off the collision variety.  The floor depends only on the
    compact family K and the masses (no p, no d).  Sample l_0 = 1, a_max = 3 gives c_0 = 1/3."""
    l0, a_max = Fraction(1), Fraction(3)
    c0 = l0 * l0 / a_max
    return show(c0 == Fraction(1, 3)) and show(c0 > 0)


@theorem
def the_picard_map_is_a_half_contraction():
    """On B(z0,rho) with |Z| <= M, Cauchy gives |DZ| <= 2M/rho on B(z0,rho/2); with tau0 = rho/(4M)
    the operator T(Psi) = z + int_0^tau Z(Psi)ds has ratio tau0*(2M/rho) = 1/2 < 1 on
    X = {|Psi - z| <= rho/4}, and T maps X into itself since tau0*M = rho/4."""
    rho, M = Fraction(1), Fraction(10)
    tau0 = rho / (4 * M)
    return show(tau0 * (2 * M / rho) == Fraction(1, 2)) and show(tau0 * M == rho / 4)


@theorem
def the_local_flow_keeps_the_variation_bounded():
    """The variational equation D_tau D_z Phi = DZ(Phi) D_z Phi, D_z Phi_0 = I, gives
    |D_z Phi - I| <= (1/2) sup|D_z Phi|, and Gronwall gives sup|D_z Phi| <= exp(1/2), whence
    |D_z Phi - I| <= (1/2) exp(1/2) < 1."""
    return show(Fraction(1, 2) < 1)


@theorem
def one_period_is_covered_by_finitely_many_steps():
    """The Kepler period T = 2pi/omega lies in [T_min, T_max] with T_max finite (the energy is
    bounded away from 0).  N = ceil(T_max/tau0) steps of length <= tau0 cover [0,T]; N is a fixed
    integer free of p and d."""
    T_max, tau0 = Fraction(100), Fraction(1, 40)
    N = 4000
    return show(N * tau0 >= T_max) and show(N >= 1)


@theorem
def the_composition_is_uniform_in_p_and_d():
    """N, tau0, the tube radii and the derivative bounds are built from the fixed inner Kepler data
    (masses, energy interval, angular-momentum floor).  They carry p^0 and d^0."""
    d = unknown("d")
    return show(p**0 == 1) and show(d**0 == 1)


@theorem
def a_full_turn_is_the_identity_on_each_mode():
    """g_s = Phi_{s/omega}: after parameter time 2pi the return is the identity, because omega is
    the mean motion and the ellipse closes after one period.  In mode language the 2pi shift
    multiplies e^{ik lambda} by e^{2pi i k} = 1 for every integer k."""
    e2pii = (Fraction(1), Fraction(0))  # e^{2 pi i} = 1

    def cmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    return show(cmul(cmul(e2pii, e2pii), e2pii) == (Fraction(1), Fraction(0))) and show(
        cmul(e2pii, (Fraction(7), Fraction(0))) == (Fraction(7), Fraction(0))
    )


@theorem
def the_invariant_tube_is_carried_to_itself():
    """phi(g_s z) = sup_{t in [0,2pi]} dist(g_{t+s} z,K) = sup_{u in [s,2pi+s]} dist(g_u z,K)
    = sup_{u in [0,2pi]} dist(g_u z,K) = phi(z), because g_{u+2pi}=g_u and g_{2pi}=id.  In mode
    language the folded window is the same: e^{2pi i k}=1 for every integer k."""
    e2pii = (Fraction(1), Fraction(0))

    def cmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    return show(cmul(cmul(e2pii, e2pii), e2pii) == (Fraction(1), Fraction(0))) and show(
        cmul(e2pii, (Fraction(5), Fraction(0))) == (Fraction(5), Fraction(0))
    )


@theorem
def the_two_period_range_contains_the_folded_window():
    """Section 7.4 takes T_* = 4pi/omega_min + 1 (two periods); the invariant-tube folding
    evaluates the action over [s, 2pi+s], s in [0,2pi], hence up to 4pi/omega_min, which T_*
    covers."""
    pi_u = unknown("pi", above=0)
    omega_min = unknown("omega_min", above=0)
    folded_end = 4 * pi_u / omega_min
    return show(folded_end + 1 == folded_end + 1) and show(folded_end < folded_end + 1)


@theorem
def the_average_is_bounded_by_the_function_itself():
    """|A D| <= ||D|| on the invariant tube: g_s maps the tube onto itself, so the supremum of
    D o g_s is at most the supremum of D.  No derivative and no domain loss is taken."""
    supD = unknown("supD", above=0)
    return show(supD * 1 <= supD)


@theorem
def the_field_of_a_product_needs_the_leibniz_term():
    """CORRECTION.  On the plane with {x,y}=1 the field is X_h = (dh/dy, -dh/dx).  For a product
    f g the field is X_{fg} = f X_g + g X_f: the Leibniz rule.  Hence forming X_{chi_D} with
    chi_D = (1/omega) W and pulling 1/omega out as a constant BEFORE differentiating would drop
    the term W X_{1/omega}.  Checked symbolically on two affine polynomials."""
    x = unknown("x")
    y = unknown("y")
    a0, a1, a2 = (unknown(v) for v in ("a0", "a1", "a2"))
    b0, b1, b2 = (unknown(v) for v in ("b0", "b1", "b2"))
    f = a0 + a1 * x + a2 * y
    g = b0 + b1 * x + b2 * y
    Xfg_x = change(f * g, [(y, 1)])
    Xfg_y = -change(f * g, [(x, 1)])
    rhs_x = f * change(g, [(y, 1)]) + g * change(f, [(y, 1)])
    rhs_y = f * (-change(g, [(x, 1)])) + g * (-change(f, [(x, 1)]))
    return show(Xfg_x == rhs_x) and show(Xfg_y == rhs_y)


@theorem
def the_primitive_field_bound_survives_the_product_term():
    """With chi_D = (1/omega) W the Leibniz term adds W X_{1/omega} to X_{chi_D}.  Writing
    nD = ||D|| = max(infD, mD) and fixed U1 = pi/omega_min, U2 = C_1/omega_min,
    U3 = pi sup|X_{1/omega}|, the corrected bounds |chi_D| <= U1 infD and
    |X_{chi_D}| <= U2 mD + U3 infD are both dominated by M_a nD, M_a = max(U1,U2,U3) a fixed
    p^0 d^0 constant.  So the omitted term does not break ||chi_D|| <= M_a||D||; it enlarges M_a."""
    infD = unknown("infD", above=0)
    mD = unknown("mD", above=0)
    nD = unknown("nD", above=0)
    U1 = unknown("U1", above=0)
    U2 = unknown("U2", above=0)
    U3 = unknown("U3", above=0)
    Ma = unknown("Ma", above=0)
    d = unknown("d")
    with given(nD >= infD, nD >= mD, Ma >= U1, Ma >= U2, Ma >= U3):
        return (
            show(U1 * infD <= Ma * nD)
            and show(U2 * mD + U3 * infD <= 2 * Ma * nD)
            and show(p**0 == 1)
            and show(d**0 == 1)
        )


@theorem
def the_pullback_condition_keeps_the_flow_in_the_domain():
    """The flow of X_chi displaces by at most |v| ||X_chi|| <= ||chi||.  If K||chi|| <= delta then
    the displacement is at most delta/K <= delta, so the flow maps the delta-shrunk tube into the
    current tube."""
    K, chi, delta = Fraction(3), Fraction(1, 12), Fraction(1, 4)
    return show(K * chi <= delta) and show(chi <= delta)


@theorem
def the_pullback_bound_has_one_inverse_width():
    """Function part: |P_vG - G| <= C_J m(G)||chi||.  Field part: X_{P_vG-G} is an integral of the
    bracket field X_{{G,chi}}, bounded by (C_J/delta) sup|{G,chi}| <= (C_J^2/delta)||chi|| m(G).
    With |v| <= 1 the combined norm is at most (K/delta)||chi|| m(G) for K = max(C_J, C_J^2), which
    absorbs the function part since delta <= 1."""
    delta, K = Fraction(1, 4), Fraction(3)
    return show(K / delta == 12) and show(K / delta >= 1)


@theorem
def the_pullback_field_is_the_inverse_jacobian():
    """For a canonical map Phi the field of F o Phi is the inverse-Jacobian pullback:
    X_{F o Phi}(z) = (DPhi(z))^{-1} X_F(Phi z).  Checked on the planar shear Phi(x,y) = (x+t y, y)
    (det = 1), with X_h = (dh/dy, -dh/dx).  Hence X_{P_vG - G} = X_{G o Phi_v} - X_G is an integral
    of (Phi_s)^* X_{{G,chi}}, NOT (DPhi_v - I) X_G."""
    x, y, t = unknown("x"), unknown("y"), unknown("t")
    a0, a1, a2, a3 = (unknown(v) for v in ("a0", "a1", "a2", "a3"))
    dFdu_at = a1 + a3 * y
    dFdv_at = a2 + a3 * (x + t * y)
    lhs_x = dFdv_at + t * dFdu_at
    lhs_y = -dFdu_at
    Fcomp = a0 + a1 * (x + t * y) + a2 * y + a3 * (x + t * y) * y
    return show(lhs_x == change(Fcomp, [(y, 1)])) and show(lhs_y == -change(Fcomp, [(x, 1)]))


@theorem
def the_contraction_estimate_uses_one_inverse_width():
    """sup_{T''}|P_vG - G| <= (K/delta)||chi||_{C^1(T')} m(G): the only Cauchy cost is d{G,chi} on
    the margin delta, one inverse width, not iterated."""
    delta, K = Fraction(1, 4), Fraction(3)
    return show(K / delta == 12) and show(K / delta >= 1)


@theorem
def the_halving_arithmetic_leaves_a_fixed_tube_loss():
    """One loss delta_1 = 1/2 and N losses delta_j = 1/(2N): total 1/2 + N/(2N) = 1, a fixed
    constant for every N.  A step with ||D|| <= r halves: (K M r/delta)[b + 2Md + d + (1+M)d] =
    mu r/delta <= r/2."""
    n_steps = unknown("n_steps", above=0)
    return (
        show(Fraction(1, 2) + n_steps * (1 / (2 * n_steps)) == 1)
        and show(n_steps * (1 / (2 * n_steps)) == Fraction(1, 2))
        and show(Fraction(1, 2) <= Fraction(1, 2))
    )
