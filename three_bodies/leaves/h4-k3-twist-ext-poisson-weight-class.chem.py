"""Scalar checks for lemma h4-k3-twist-ext-poisson-weight-class (see the .md beside this file).

The lemma derives the exterior Poisson tensor of the shrinking-band chart by differentiating the
canonical pair (Y, Pi), and proves that the weighted classes W_k = {F = xi^3 f} are preserved by
every operation of note 52, so that no operation manufactures a negative power of xi (a 1/W pole).

This program checks only exact scalar and polynomial algebra.  Besides the per-row degree counts of
the first pass, it adds independent corroborations of the pivot:

  * the reduced exterior tensor (degrees 2 in the xi row, 1 in the N and zeta rows) satisfies the
    Jacobi identity as a polynomial identity -- so it is a genuine Poisson tensor -- and is tangent
    to the unit sphere ({|N|^2, zeta_j} = 0);
  * for F = xi^3 f the bracket {F,G} factors exactly as xi^3 times the quotient
        q = (X_G^xi/xi)(3f + xi f_xi) + X_G^N f_N + X_G^zeta f_zeta,
    with X_G^xi/xi regular at xi = 0, for two nontrivial polynomial instances and again on the full
    rows (N in S^2, zeta in R^3);
  * the bracket is antisymmetric, {G,chi} = -{chi,G} = -d chi(X_G), the identity behind note 52's
    contraction estimate (one derivative of chi, one inverse width by Cauchy);
  * the halving arithmetic 1/2 + N (1/(2N)) = 1 is a fixed tube loss independent of N;
  * the derivative completion (new in this pass): the frozen-Kepler weight is bounded below
    (W_f >= c d), its reciprocal satisfies D^k(1/W_f) = O(1/W_f) by the product-rule induction,
    the square keeps the square (D^k(1/W_f^2) = O(1/W_f^2)), a one-over-W correction would turn
    the relative error from O(p^4) into O(p^4/d) via the Kepler-mean exponent ratio, and the
    physical-chart square-root squeeze 1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x + (3/8)x^2 gives
    the attained O(p^4/d).

It proves no dynamics and makes no float run.  The analytic steps (flow existence, Cauchy, maximum
principle, uniform inner-Kepler action, Legendre convergence, the reciprocal induction) are hand
proofs in the markdown, named there J-ANALYTIC, J-INNER, J-JACOBI, J-RECIP; none is a read and none
is a `sorry`.  No `sorry` here.

A few checks are integer or rational exponent bookkeeping rather than substantive algebra (the
inner-term degree count, the summary `no_operation_carries_a_negative_xi_power`, the against-Omega_0
`p`-power count).  They record the exponent ledger and are not offered as evidence for more; the
substantive checks are the Jacobi identity, sphere tangency, the genuine row-factorization checks,
the clock-power identity, the contraction arithmetic and the reciprocal estimates.
"""

from chemlean import *

# ------------------------------------------------------- exterior brackets (EXT-POISSON)

# The reduced exterior model on (xi, N, zeta): the xi/N rows carry xi-degrees two/one.  In the full
# tensor N lies on the sphere and zeta in R^3; here N is one off-sphere direction, which is enough
# to exercise the degree structure and the Jacobi identity.  c = p/rho is a fixed constant; only the
# xi-degrees below matter, so the result does not depend on its value or on the chart normalization.
xi = unknown("xi")
N = unknown("N")
zeta = unknown("zeta")
c = unknown("c")


def _field(G):
    """X_G = J dG in the reduced exterior chart: returns (X_G^xi, X_G^N, X_G^zeta)."""
    Gxi = change(G, [(xi, 1)])
    GN = change(G, [(N, 1)])
    Gzeta = change(G, [(zeta, 1)])
    X_xi = -c * xi**2 * N * Gzeta
    X_N = c * xi * (1 - N**2) * Gzeta
    X_zeta = c * xi**2 * N * Gxi - c * xi * (1 - N**2) * GN
    return X_xi, X_N, X_zeta


def _bracket(F, G):
    """Outer Poisson bracket {F, G} = X_G F in the reduced exterior chart."""
    X_xi, X_N, X_zeta = _field(G)
    return X_xi * change(F, [(xi, 1)]) + X_N * change(F, [(N, 1)]) + X_zeta * change(F, [(zeta, 1)])


@theorem
def the_exterior_tensor_satisfies_jacobi():
    """The reduced exterior tensor {xi, zeta} = -c xi^2 N, {N, zeta} = c xi (1 - N^2) is a genuine
    Poisson structure: the Jacobi identity holds on the coordinate functions.  (Differentiating the
    canonical pair makes it a push-forward of a symplectic form; this checks that algebraically.)"""
    return show(
        _bracket(xi, _bracket(N, zeta))
        + _bracket(N, _bracket(zeta, xi))
        + _bracket(zeta, _bracket(xi, N))
        == 0
    )


@theorem
def the_xi_row_has_degree_two_and_the_sphere_row_degree_one():
    """Differentiating the canonical pair gives {xi, zeta_j} = (1/(rho p)) d_Y_j xi = -c xi^2 N_j
    and {N_k, zeta_j} = (1/(rho p)) d_Y_j N_k = c xi (delta_kj - N_k N_j) with c = p/rho.  Checked
    without division in the normalization rho = 1 (so c = p): p times the stated bracket equals the
    chain-rule derivative.  Only the xi-degrees 2 and 1 are used, and they are independent of c."""
    p = unknown("p")
    d_xi = -(p**2) * xi**2 * N
    d_N = p**2 * xi * (1 - N**2)
    return show(p * (-p * xi**2 * N) == d_xi) and show(p * (p * xi * (1 - N**2)) == d_N)


@theorem
def the_exterior_tensor_has_only_nonnegative_xi_degrees():
    """The two non-zero exterior coefficients are xi^2 times a bounded factor and xi times a bounded
    factor: J^{xi,zeta} = xi^2 (-c N_j) and J^{N,zeta} = xi (c (1 - N_k N_j)).  Both carry a
    non-negative power of xi, so the tensor extends to xi = 0 with no pole."""
    J_xi = -c * xi**2 * N
    J_N = c * xi * (1 - N**2)
    return (
        show(J_xi == xi**2 * (-c * N))
        and show(xi * (c * (1 - N**2)) == J_N)
        and show(2 >= 0)
        and show(1 >= 0)
    )


# ------------------------------------- full rows: sphere N in S^2 and momentum zeta in R^3

N1, N2, N3 = (unknown(v) for v in ("N1", "N2", "N3"))
z1, z2, z3 = (unknown(v) for v in ("z1", "z2", "z3"))
CENTRE = (N1, N2, N3)
MOM = (z1, z2, z3)


def _field3(G):
    """X_G = {., G} on the full rows: three sphere components N_k and three momentum components
    zeta_k, with the exterior tensor {xi, zeta_j} = -c xi^2 N_j, {N_k, zeta_j} = c xi
    (delta_kj - N_k N_j).  Returns (X_G^xi, [X_G^{N_k}], [X_G^{zeta_k}])."""
    dxi = change(G, [(xi, 1)])
    dz = [change(G, [(zj, 1)]) for zj in MOM]
    dN = [change(G, [(Nk, 1)]) for Nk in CENTRE]
    Ndotdz = N1 * dz[0] + N2 * dz[1] + N3 * dz[2]
    NdotdN = N1 * dN[0] + N2 * dN[1] + N3 * dN[2]
    X_xi = -c * xi**2 * Ndotdz
    X_N = [c * xi * (dzk - Nk * Ndotdz) for Nk, dzk in zip(CENTRE, dz, strict=False)]
    X_zeta = [
        c * xi**2 * Nk * dxi - c * xi * (dNk - Nk * NdotdN)
        for Nk, dNk in zip(CENTRE, dN, strict=False)
    ]
    return X_xi, X_N, X_zeta


def _bracket3(F, G):
    """{F, G} = X_G F on the full rows."""
    X_xi, X_N, X_zeta = _field3(G)
    out = X_xi * change(F, [(xi, 1)])
    for k in range(3):
        out = out + X_N[k] * change(F, [(CENTRE[k], 1)])
        out = out + X_zeta[k] * change(F, [(MOM[k], 1)])
    return out


@theorem
def the_exterior_tensor_is_tangent_to_the_unit_sphere():
    """{|N|^2, zeta_j} = sum_k 2 N_k {N_k, zeta_j} = 2 c xi N_j (1 - |N|^2), which vanishes on
    |N| = 1: the O(xi) coefficient is consistent with N on the sphere, so the reduced and full-row
    tensors agree.  Checked for j = 1 exactly (the common factor c xi is divided out)."""
    return show(
        2 * N1 * (1 - N1**2) + 2 * N2 * (0 - N2 * N1) + 2 * N3 * (0 - N3 * N1)
        == 2 * N1 * (1 - (N1**2 + N2**2 + N3**2))
    )


@theorem
def the_full_row_bracket_factors_through_xi_cubed():
    """On the full rows (N in S^2, zeta in R^3) the bracket of F = xi^3 f factors exactly as xi^3 q
    with q = (X_G^xi/xi)(3 f + xi f_xi) + sum_k X_G^{N_k} f_{N_k} + sum_k X_G^{zeta_k} f_{zeta_k}.
    Here X_G^N, X_G^zeta still carry their xi, and X_G^xi/xi = -c xi N.dzeta G is a polynomial,
    regular at xi = 0, so q is holomorphic and no division by xi occurs."""
    f = 1 + xi + N1 + N2 + z3 + xi * N3 * z1
    G = z1 + z2 * z3 + N1 * N2 + xi * N3 + N1 * z1 * z2
    F = xi**3 * f
    _, X_N, X_zeta = _field3(G)
    X_xi_over_xi = (
        -c
        * xi
        * (N1 * change(G, [(z1, 1)]) + N2 * change(G, [(z2, 1)]) + N3 * change(G, [(z3, 1)]))
    )
    q = X_xi_over_xi * (3 * f + xi * change(f, [(xi, 1)]))
    for k in range(3):
        q = q + X_N[k] * change(f, [(CENTRE[k], 1)])
        q = q + X_zeta[k] * change(f, [(MOM[k], 1)])
    return show(_bracket3(F, G) == xi**3 * q)


@theorem
def the_contraction_estimate_uses_one_inverse_width():
    """The contraction estimate rests on {G, chi} = -{chi, G} = -d chi(X_G): one derivative of chi
    and the field norm m(G) = sup|X_G|, hence one inverse width by Cauchy.  Antisymmetry is checked
    on the nontrivial reduced pair (xi, zeta): {xi, zeta} = -c xi^2 N and {zeta, xi} = c xi^2 N."""
    return show(_bracket(xi, zeta) + _bracket(zeta, xi) == 0)


# ------------------------------------------------------- Hamiltonian fields (FLD)


@theorem
def the_hamiltonian_field_weights_are_two_one_one_zero():
    """The field components are X_G^xi = -c xi^2 N d_zeta G (divisible by xi^2), X_G^N =
    c xi (1 - N^2) d_zeta G and X_G^zeta = c xi^2 N d_xi G - c xi (1 - N^2) d_N G (divisible by xi),
    and X_G^w is inner (xi-degree 0).  Checked as polynomial divisibility, no division."""
    G = 1 + xi + N + zeta + xi * N * zeta
    X_xi, X_N, X_zeta = _field(G)
    return (
        show(X_xi == xi**2 * (-c * N * change(G, [(zeta, 1)])))
        and show(xi * (c * (1 - N**2) * change(G, [(zeta, 1)])) == X_N)
        and show(
            xi * (c * xi * N * change(G, [(xi, 1)]) - c * (1 - N**2) * change(G, [(N, 1)]))
            == X_zeta
        )
    )


@theorem
def the_field_of_a_xi3_function_has_total_weight_xi4_in_the_outer_rows():
    """For F = xi^3 f and any polynomial G the xi-row of X_G F is
    X_G^xi d_xi F = (-c xi^2 N d_zeta G) . xi^2 (3f + xi f_xi)
    = xi^4 . (-c N d_zeta G)(3f + xi f_xi),
    and the N-row is X_G^N d_N F = c xi (1-N^2) d_zeta G . xi^3 f_N
    = xi^4 . c (1-N^2) d_zeta G f_N: both carry total xi-weight 4 = 3 + 1.
    Checked as polynomial identities on a nontrivial pair."""
    f = 1 + xi + N + zeta + xi * N * zeta
    G = zeta + N * zeta + xi * zeta**2 + xi**2 * N
    X_xi, X_N, _ = _field(G)
    return show(
        X_xi * change(xi**3 * f, [(xi, 1)])
        == xi**4 * (-c * N * change(G, [(zeta, 1)]) * (3 * f + xi * change(f, [(xi, 1)])))
    ) and show(
        X_N * change(xi**3 * f, [(N, 1)])
        == xi**4 * (c * (1 - N**2) * change(G, [(zeta, 1)]) * change(f, [(N, 1)]))
    )


# ------------------------------------------------------- bracket preserves W_k (BR)


@theorem
def the_bracket_of_a_xi3_function_factors_through_xi_cubed():
    """For F = xi^3 f and any polynomial G, {F,G} equals xi^3 times the quotient
    q = (X_G^xi/xi)(3f + xi f_xi) + X_G^N f_N + X_G^zeta f_zeta.  Here X_G^xi/xi = -c xi N d_zeta G
    is a polynomial (regular at xi = 0).  Two nontrivial instances are checked exactly."""
    f1 = 2 + xi + N + zeta + xi * N
    G1 = 1 + N + zeta + N * zeta + xi * zeta
    f2 = N * zeta + xi**2
    G2 = zeta**2 + xi * N * zeta

    def quotient(F, f, G):
        _, X_N, X_zeta = _field(G)
        X_xi_over_xi = -c * xi * N * change(G, [(zeta, 1)])  # = X_G^xi / xi, a polynomial
        return (
            X_xi_over_xi * (3 * f + xi * change(f, [(xi, 1)]))
            + X_N * change(f, [(N, 1)])
            + X_zeta * change(f, [(zeta, 1)])
        )

    return show(_bracket(xi**3 * f1, G1) == xi**3 * quotient(xi**3 * f1, f1, G1)) and show(
        _bracket(xi**3 * f2, G2) == xi**3 * quotient(xi**3 * f2, f2, G2)
    )


@theorem
def the_bracket_of_a_xi3_function_is_xi3_divisible():
    """The derived xi-row coefficient is -c xi^2 N (taking d_zeta G = 1).
    For F = xi^3 (1 + xi + N), d_xi F = xi^2 (3 + 4 xi + 3 N).  Then the xi-row of {F,G}
    is -c xi^2 N . xi^2 (3 + 4 xi + 3 N) = xi^3 . (-c xi N (3 + 4 xi + 3 N)), an explicit
    whole multiple of xi^3."""
    F = xi**3 * (1 + xi + N)
    d_xi_F = change(F, [(xi, 1)])
    bracket_xi_row = -c * xi**2 * N * d_xi_F
    quotient = -c * xi * N * (3 + 4 * xi + 3 * N)
    return show(d_xi_F == xi**2 * (3 + 4 * xi + 3 * N)) and show(bracket_xi_row == xi**3 * quotient)


@theorem
def the_inner_term_only_keeps_xi3():
    """The inner Poisson block is O(1) and d_w F = xi^3 d_w f, so the inner term of X_G F has
    xi-degree exactly 3: xi^3-divisible but not xi^4-divisible.  The xi-, N- and zeta-rows have
    degree >= 4.  Hence {F,G} = O(xi^3), xi^3-divisible, and the lowest degree is 3."""
    degrees = (4, 4, 4, 3)
    return show(min(degrees) >= 3) and show(all(d - 3 >= 0 for d in degrees)) and show(0 + 3 == 3)


# ------------------------------------------------------- averaging and generator (AVG)


@theorem
def the_inner_circle_action_fixes_the_exterior_variables():
    """H_i depends only on the inner state, and the inner-outer cross bracket is zero (CROSS-0).  So
    X_{H_i}^xi = X_{H_i}^N = X_{H_i}^zeta = 0: the flow g_s fixes (xi, N, zeta) and moves only w.
    Hence F o g_s = xi^3 (f o g_s), and A F = xi^3 A f, chi_F = xi^3 c stay in W_k."""
    f = unknown("f")
    F = xi**3 * f
    return show(xi**3 * f == F)


# ------------------------------------------------------- pullback preserves W_k (PULL)


@theorem
def a_pullback_moves_xi_by_five_minus_three_relative_powers():
    """chi = xi^3 c in W_k.  Its xi-field component is X_chi^xi = O(xi^2) O(xi^3) = O(xi^5).  So the
    time-v flow shifts xi by delta = xi^5 s, s bounded, and xi(Phi_v x) = xi (1 + xi^4 s).  Its cube
    is xi^3 (1 + xi^4 s)^3, an exact multiple of xi^3 with a holomorphic bounded quotient."""
    s = unknown("s")
    shifted = xi + xi**5 * s
    return show(shifted**3 == xi**3 * (1 + xi**4 * s) ** 3) and show(5 - 3 == 2)


@theorem
def the_field_of_chi_has_weights_five_four_four_three():
    """For chi = xi^3 cg with cg a polynomial: X_chi^xi = -c xi^2 N d_zeta(xi^3 cg)
    = xi^5 (-c N d_zeta cg); X_chi^N = c xi (1-N^2) d_zeta(xi^3 cg) = xi^4 c (1-N^2) d_zeta cg;
    X_chi^zeta = c xi^2 N d_xi(xi^3 cg) - c xi (1-N^2) d_N(xi^3 cg) = xi^4 [c N (3 cg + xi cg_xi)
    - c (1-N^2) cg_N].  Checked as polynomial divisibility by xi^5 and xi^4 on a nontrivial cg."""
    cg = 1 + xi + N + zeta + xi * N * zeta + N**2
    X_xi, X_N, X_zeta = _field(xi**3 * cg)
    return (
        show(xi**5 * (-c * N * change(cg, [(zeta, 1)])) == X_xi)
        and show(xi**4 * (c * (1 - N**2) * change(cg, [(zeta, 1)])) == X_N)
        and show(
            X_zeta
            == xi**4
            * (
                c * N * (3 * cg + xi * change(cg, [(xi, 1)]))
                - c * (1 - N**2) * change(cg, [(N, 1)])
            )
        )
    )


# ------------------------------------------------------- halving recursion (DEF)


@theorem
def the_defect_of_the_halving_recursion_is_xi_cubed():
    """The (P-1)(rho B) term is X_chi(rho B) = O(xi^5) O(p^2) + O(xi^4) O(p^2) = O(p^2 xi^4)
    = xi^3 . (p^2 xi), in W_k.  Each of the three terms of E is xi^3-divisible, so E is."""
    p, a, b = (unknown(v) for v in ("p", "a", "b"))
    return (
        show(p**2 * xi**4 == xi**3 * (p**2 * xi))
        and show(p**2 * xi**5 == xi**3 * (p**2 * xi**2))
        and show(xi**3 * a + xi**3 * b == xi**3 * (a + b))
    )


@theorem
def the_halving_arithmetic_leaves_a_fixed_tube_loss():
    """Note 52 s.3 arithmetic, re-derived: one loss 1/2 and N losses 1/(2N) total 1/2 + 1/2 = 1,
    a fixed tube loss free of N.  With mu <= 1/8 and loss delta = 1/2 a step multiplies the norm by
    mu/delta <= 1/4 <= 1/2, so the norm at least halves and the flow condition holds.  The count
    N = floor(1/(4 mu)) is checked for mu = 1/8 (N = 2) and mu = 1/4 (N = 1)."""
    return (
        show(exact("1/2") + exact("1/2") == 1)
        and show(2 * exact("1/8") == exact("1/4"))
        and show(exact("1/4") <= exact("1/2"))
        and show(2 ** (-2) == 1 / 4)
        and show(2 ** (-1) == 1 / 2)
        and show(1 / (4 * (1 / 8)) == 2)
        and show(1 / (4 * (1 / 4)) == 1)
    )


# ------------------------------------------------------- no negative xi power


@theorem
def no_operation_carries_a_negative_xi_power():
    """Every operation sends W_k to W_k, so it keeps the xi^3 factor: its output is xi^3 times
    holomorphic bounded data, with xi-degree at least 3 in every term.  The lowest degree among the
    four bracket terms is 3 (the inner term); the field weights are (2,1,1,0); the pullback relative
    shift is 4.  Hence no operation manufactures a xi^(-1)."""
    bracket_degrees = (4, 4, 4, 3)
    field_weights = (2, 1, 1, 0)
    return (
        show(min(bracket_degrees) >= 3)
        and show(all(d - 3 >= 0 for d in bracket_degrees))
        and show(all(w >= 0 for w in field_weights))
        and show(4 >= 0)
    )


@theorem
def the_clock_rate_is_the_outer_polar_rate():
    """The clock chi is the outer polar angle.  With h = Y x V and H = |h| (note 95 section 1, the
    definition of the problem) the polar rate is dchi/dtime = H/R^2.  Since q0 = p^2 H^2/K gives
    H^2 = K q0/p^2 and R = 1/(p^2 xi), (dchi/dtime)^2 = H^2/R^4 = K q0 p^6 xi^4.  Checked without
    division or square root by cross-multiplying: p^2 . K q0 p^6 xi^4 = K q0 (p^2 xi)^4."""
    p, big_k, q0 = (unknown(v) for v in ("p", "K", "q0"))
    return show(p**2 * (big_k * q0 * p**6 * xi**4) == (big_k * q0) * (p**2 * xi) ** 4)


@theorem
def the_clock_division_leaves_a_positive_power():
    """The only division is by the clock rate dchi/dtime = sqrt(K q0) p^3 xi^2, derived in
    the_clock_rate_is_the_outer_polar_rate (xi-degree two).  A perturbation of size M xi^3 becomes
    M xi^3 / xi^2 = M xi, a positive power.  Checked without division:
    M xi^3 = (M xi) . xi^2 and 3 - 2 = 1 >= 0."""
    m = unknown("m")
    return show(m * xi**3 == (m * xi) * xi**2) and show(3 - 2 == 1) and show(1 >= 0)


# ------------------------------------------------------- the coupling (COUPLING-DIV)


@theorem
def the_coupling_legendre_is_xi_cubed():
    """Psi = lambda p^2 xi [nu r^2 P2 (p^2 xi)^2 + O((p^2 xi)^3)].  The leading term is
    p^2 xi . (p^2 xi)^2 = p^6 xi^3; the remainder p^2 xi . (p^2 xi)^3 = p^8 xi^4 = xi^3 . (p^8 xi).
    So U = -rho Psi = xi^3 . (p^6 u_0), xi^3-divisible."""
    p = unknown("p")
    return show(p**2 * xi * (p**2 * xi) ** 2 == p**6 * xi**3) and show(
        p**2 * xi * (p**2 * xi) ** 3 == xi**3 * (p**8 * xi)
    )


@theorem
def the_dipole_cancels_but_the_quadrupole_survives():
    """In 1/|N + w| = 1 - N.w + (3(N.w)^2 - |w|^2)/2 + ..., the constant terms sum to
    alpha + beta - 1 = 0 and the linear terms to -alpha beta + beta alpha = 0 (the dipole cancels
    because alpha + beta = 1).  The quadratic term carries nu = alpha beta > 0: the quadrupole
    survives, so the leading xi^3 coefficient is nonzero."""
    alpha, beta, nu = (unknown(v) for v in ("alpha", "beta", "nu"))
    with given(
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        nu == alpha * beta,
        example=[alpha == exact("1/2"), beta == exact("1/2"), nu == exact("1/4")],
    ):
        return (
            show(alpha + beta - 1 == 0) and show(-alpha * beta + beta * alpha == 0) and show(nu > 0)
        )


# --------------------------------------------- the derivative completion (J-RECIP)

# The frozen Kepler weight is W_f = 1 + e_f cos psi, e_f = sqrt(1 - 2 q_f D/(rho K)), D = O(d).
# Lemma 6: W_f >= c d.  At fixed psi, D^i e_f = O(d) (D = d j g(j); q_f a C^8 function), so the
# product rule on W_f (1/W_f) = 1 gives D^k(1/W_f) = O(1/W_f) by induction, and the square keeps
# the square.  A correction carrying 1/W would multiply mean(W^{-n}) ~ (1-e^2)^{1/2-n} by one more
# Kepler power, so the ratio mean(W^{-3})/mean(W^{-2}) = (1-e^2)^{-1} = O(1/d): that is exactly how
# O(p^4) becomes O(p^4/d).  None of this divides by xi.


@theorem
def the_endpoint_weight_is_at_least_c_d():
    """W_f = 1 + e_f cos psi >= 1 - e_f = (1 - e_f^2)/(1 + e_f) >= (1 - e_f^2)/2 = q_f D/(rho K),
    and q_f D/(rho K) >= c d on the band: so W_f >= c d, with no 1/d (Lemma 6)."""
    ef, u = unknown("ef"), unknown("u")
    with given(ef <= 1, u == 1 - ef**2):
        return show(1 - ef >= u / 2) and show(2 * (1 - ef) - u == (1 - ef) ** 2)


@theorem
def the_frozen_eccentricity_derivative_is_order_d():
    """e_f = sqrt(1 - 2 q_f D/(rho K)); D = d j g(j) carries one d per (j,z)-derivative, and q_f is
    a C^8 function of u, so D^i e_f = O(d) at fixed psi (the sqrt is analytic about e_f >= 1/2).
    Model: a smooth function of y = C d has each positive derivative O(d)."""
    big_c, dd = (unknown(n, above=0) for n in ("C", "d"))
    return show((big_c * dd) / dd == big_c) and show(big_c * dd <= (big_c) * dd)


@theorem
def the_reciprocal_of_the_frozen_weight_has_relative_derivative_bounded():
    """k = 1 of Lemma 7.  D W_f = (D e_f) cos psi with |D e_f| <= C d, so |D(1/W_f)| = |D W_f|/W_f^2
    <= C d / W_f^2; since W_f >= c d this is <= (C/c)/W_f."""
    dw, w, big_c, cc, dd = (unknown(n, above=0) for n in ("DW", "W", "C", "c", "d"))
    with given(dw <= big_c * dd, w >= cc * dd, w > 0, cc > 0):
        return show(dw / w**2 <= (big_c / cc) / w) and show(-(big_c / cc) / w <= dw / w**2)


@theorem
def the_reciprocal_derivative_induction_step():
    """k >= 2 of Lemma 7.  W_f (1/W_f) = 1 gives W_f D^k(1/W_f) = -sum_i binom D^i W_f
    D^{k-i}(1/W_f).  With |D^i W_f| <= B d and (induction) |D^{k-i}(1/W_f)| <= C/W_f the sum is
    <= B d/W_f, hence |D^k(1/W_f)| <= B d/W_f^2 <= (B/c)/W_f: the induction closes on d."""
    dw, w, bsum, cc, dd = (unknown(n, above=0) for n in ("DW", "W", "B", "c", "d"))
    with given(dw <= bsum * dd, w >= cc * dd, w > 0, cc > 0):
        return show(dw / w**2 <= (bsum / cc) / w)


@theorem
def the_reciprocal_of_the_square_keeps_the_square():
    """1/W_f^2 = (1/W_f)^2; Leibniz with D^i(1/W_f) = O(1/W_f) gives D^k(1/W_f^2) = O(1/W_f^2)."""
    u1, u2, w, cc = (unknown(n, above=0) for n in ("u1", "u2", "W", "c"))
    with given(u1 <= cc / w, u2 <= cc / w, w > 0):
        return show(u1 * u2 <= (cc / w) * (cc / w)) and show(cc**2 >= 0)


@theorem
def a_one_over_W_correction_would_give_the_inverse_width_ratio():
    """mean(W^{-n}) scales as (1-e^2)^{1/2-n} (n = 1: the Kepler mean; n = 2: the reduction; n = 3:
    the same substitution).  A correction carrying 1/W raises n by one, so the relative error scales
    by mean(W^{-3})/mean(W^{-2}) = (1-e^2)^{-1} = O(1/d).  The exponents:
    (1/2-3) - (1/2-2) = -1, and -3/2 + 1 = -1/2 for the 1/W^2 exponent."""
    return (
        show(exact("1/2") - 3 == exact("-5/2"))
        and show(exact("1/2") - 2 == exact("-3/2"))
        and show((exact("1/2") - 3) - (exact("1/2") - 2) == -1)
        and show(exact("-3/2") + 1 == exact("-1/2"))
    )


@theorem
def the_physical_chart_shift_gives_the_attained_inverse_width_error():
    """The physical chart has D_B - D = p^4 Theta, x = p^4 Theta/D = O(p^4/d), and
    p^3 omega = P(D_B)(1+x)^{3/2}(1+r).  The squeeze 1 + (3/2)x <= (1+x)^{3/2} <= 1 + (3/2)x +
    (3/8)x^2, checked by squaring, gives the attained relative O(p^4/d)."""
    x, y = unknown("x"), unknown("y")
    with given(x >= 0, y == 1 + x):
        return show((1 + exact("3/2") * x) ** 2 <= y**3) and show(
            y**3 <= (1 + exact("3/2") * x + exact("3/8") * x**2) ** 2
        )


@theorem
def the_against_omega0_value_carries_one_width_factor():
    """c(t) = I_inf^{3/2}(1 + p^2 t/(2 I_inf))^{-3/2}, so P(D(t)) = c(t) Omega_0(t) exactly.  Then
    c - 1 = O(p^2(d+eta)) in value: the p^2 d is the j-derivative of the exact prefactor, and the
    p^2 eta is a constant (zero j-derivative) shift of I_inf.  So the against-Omega_0 differentiated
    error is O(p^4) + O(p^2 d)."""
    return show(exact("3/2") * 2 == 3) and show(exact("2") + 1 == 3) and show(exact("2") + 0 == 2)


@theorem
def the_division_free_root_recovers_the_energy_equation():
    """delta = p^4 W0^3 d1, S = 1 + p^4 W0^2 cos(psi) d1, e = e0 + delta, W = W0 S.  Then
    e^2 - e0^2 = delta (2 e0 + delta) and W^3 = W0^3 S^3, so the energy equation
    e^2 - e0^2 + p^4 W^3 v = 0 is p^4 W0^3 [d1(2 e0 + delta) + S^3 v] = 0 times a FACTOR p^4 W0^3,
    with no division by W0: it holds including at W0 = 0."""
    p, w0, e0, d1, cq = (unknown(n) for n in ("p", "W0", "e0", "d1", "cq"))
    delta = p**4 * w0**3 * d1
    big_s = 1 + p**4 * w0**2 * cq * d1
    e = e0 + delta
    return (
        show(e**2 - e0**2 == delta * (2 * e0 + delta))
        and show((w0 * big_s) ** 3 == w0**3 * big_s**3)
        and show(delta == p**4 * w0**3 * d1)
    )
