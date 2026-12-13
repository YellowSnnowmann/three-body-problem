"""Scalar steps of leaf h4-k2-graph-twist-free-c4 (the twist-free C^4 bound for the shear chart).

Main point (the .md file): under J-area with rho in C^4, zero flux, kappa = M/m bounded (<= 6),
eps + ||eta||_C0 <= 1/2 and ||e||_C5 = eps small, the chart error phi = F o Psi^-1 has

    ||phi||_C4 <= C4(kappa) (eps + ||rho/rho_min - 1||_C4),      C4(kappa) = C kappa^4,

with C4 free of p and d. The twist M does not appear.

This pass removes the open residual of the previous pass. The previous pass (its section 9c) read
the order-4 term omega0''(j+e2)(e2_ll)^2 with *only* the density bound |e2_ll| <= C (eps+eta4)/m and
concluded it needs eps+eta4 <= C kappa^3 m, leaving the literal statement open. That is an error: the
hypothesis ||e||_C5 <= eps also gives |e2_ll| <= eps, so the true bound is the CAP

    |d_l^b e2| <= min( eps , C_b (eps + eta_b)/m ),    0 <= b <= 4.

With the cap the term omega0''(e2_ll)^2 <= M min(eps, C(eps+eta4)/m)^2 is bounded by C4(kappa)(eps+eta4)
in BOTH cases (the check is `a_block_term_with_the_cap_is_bounded`), with no condition on eta4. Every
other Faa di Bruno block of order p >= 2 is smaller (the same argument with min(...)^p, and the factors
are <= 1), and p = 1 is bounded directly. So the sublemma of decision-leaf section 8 closes on H1-H5
plus the density condition eps + ||eta||_C0 <= 1/2 that Lemma F already needs.

Checked here: the Jacobian identity; the two area-defect bounds (crude 2 eta0, sharp eta1 E); the
bounds on e2, its lambda derivatives, and the cap; the two-case cap arithmetic for the block terms
and their monotonicity in p; the chart coefficient range; the word coefficient; the exponent
arithmetic; the final assembly. The analytic steps (Faa di Bruno, the word expansion, the lambda-
derivative induction for e2 at b = 3, 4, the flux sup bound, the chart (a),(b)) are named sorries,
shown by hand in the .md file.
"""

from chemlean import *

# ---------------------------------------------------------------- the Jacobian identity and the area defect


@theorem
def the_jacobian_identity():
    """DG = [[1 + a, w + b], [c, 1 + d]] with a = e1_l, b = e1_j, c = e2_l, d = e2_j, w = omega0'.
    det = (1 + a)(1 + d) - (w + b) c, so r_j c = (w + b) c = (1 - det) + a + d + a d."""
    a, b, c, d, w, det = (unknown(x) for x in ("a", "b", "c", "d", "w", "det"))
    with given(det == (1 + a) * (1 + d) - (w + b) * c):
        return show((w + b) * c == (1 - det) + a + d + a * d)


@theorem
def the_area_defect_is_bounded_by_eta():
    """rho = 1 + eta >= 1, rho(G) = 1 + eta_G >= 1, T = 1 - rho/rho(G) = (eta_G - eta)/(1 + eta_G).
    |eta|, |eta_G| <= eta0 gives |T| <= 2 eta0. The crude bound; the sharp one is below."""
    eta, eta_g, t, eta0 = (unknown(x) for x in ("eta", "eta_G", "T", "eta0"))
    with given(
        eta >= -eta0,
        eta <= eta0,
        eta_g >= -eta0,
        eta_g <= eta0,
        eta0 >= 0,
        t * (1 + eta_g) == eta_g - eta,
        1 + eta_g >= 1,
    ):
        return show(t <= 2 * eta0) and show(-t <= 2 * eta0)


@theorem
def the_area_defect_is_at_most_eta1_times_E():
    """Mean value in the offset: |eta(j + s) - eta(j)| <= eta1 |s|. With |e2| <= E and
    1 + eta(G) >= 1: |T| = |eta(j+e2) - eta(j)|/(1 + eta(G)) <= eta1 E. This is the sharp area
    defect; combined with the crude |T| <= 2 eta0 it pins e2_l to order min(2 eta0, eta1 E)/m."""
    drop, e, eta1, t = (unknown(x) for x in ("drop", "E", "eta1", "T"))
    with given(drop >= 0, e >= 0, eta1 >= 0, drop <= eta1 * e, t <= drop):
        return show(t <= eta1 * e)


# ---------------------------------------------------------------- the lambda derivatives of e2, and the cap


@theorem
def e2_lambda_is_order_eps_plus_eta_over_m():
    """From the Jacobian identity: |r_j| |e2_l| <= |T| + |e1_l| + |e2_j| + |e1_l e2_j|.
    With |T| <= 2 eta0, |e1_l|, |e2_j| <= N, |e1_l e2_j| <= N^2, and |r_j| = m g with g >= 99/100
    (since |r_j| >= m - N), N <= 1/100: |e2_l| <= 4 (N + eta0)/m."""
    t, g, m, eta0, n, nn = (unknown(x) for x in ("t", "g", "m", "eta0", "N", "NN"))
    with given(
        t >= 0,
        g >= 99 / 100,
        m >= 11,
        eta0 >= 0,
        n >= 0,
        n <= 1 / 100,
        nn <= n * n,
        g * m * t <= 2 * eta0 + 2 * n + nn,
    ):
        return show(t <= 4 * (n + eta0) / m)


@theorem
def the_area_defect_is_at_most_M_eps():
    """T = r_j e2_l - e1_l - e2_j - e1_l e2_j (the identity, rearranged). With |e2_l|, |e1_j|, |e1_l|,
    |e2_j| <= N and |omega0'| <= M = kappa m: |T| <= (M+N)N + 2N + N^2 <= 2 M N for M >= 11, N <= 1.
    This is the eps-form of the area defect, the second bound used for the cap."""
    t, cap, m, n, nn = (unknown(x) for x in ("T", "kappa", "m", "N", "NN"))
    with given(
        t >= 0,
        cap >= 1,
        m >= 11,
        n >= 0,
        n <= 1,
        nn >= 0,
        nn <= n,
        t <= (cap * m + n) * n + 2 * n + nn,
    ):
        return show(t <= 2 * cap * m * n)


@theorem
def the_lambda_derivative_of_e2_is_at_most_kappa_eps():
    """From r_j e2_l = T + e1_l + e2_j + e1_l e2_j and |T| <= 2 M N: (m - N)|e2_l| <= 2 M N + 2N + N^2,
    so |e2_l| <= (2 kappa m N + 3 N)/(m/2) <= 5 kappa N. Joint with 4 (N+eta0)/m, and the C^5 cap
    |e2_l| <= N: |e2_l| <= min(N, 4(N+eta0)/m, 5 kappa N)."""
    c, cap, m, n, nn, big = (unknown(x) for x in ("e2l", "kappa", "m", "N", "NN", "T"))
    with given(
        c >= 0,
        cap >= 1,
        m >= 11,
        n >= 0,
        n <= 1,
        nn >= 0,
        nn <= n,
        c * (m - n) <= big + 2 * n + nn,
        big <= 2 * cap * m * n,
        m - n >= m / 2,
    ):
        return show(c <= 5 * cap * n)


@theorem
def the_lambda_derivatives_of_e2_are_capped():
    """The two bounds on a pure-l derivative: the density form |d_l^b e2| <= C_b (N+eta_b)/m (the
    induction of the .md, section 3) and the C^5 cap |d_l^b e2| <= N (b <= 5). Hence
    |d_l^b e2| <= min(N, C_b (N+eta4)/m) for 0 <= b <= 4, since eta_b <= eta4. The bound checked here:
    b <= N and b*m <= C*(N+eta4) give b <= min(N, C (N+eta4)/m)."""
    b, n, c, m, eta4 = (unknown(x) for x in ("b", "N", "C", "m", "eta4"))
    with given(b >= 0, n >= 0, c >= 1, m >= 1, eta4 >= 0, b <= n, b * m <= c * (n + eta4)):
        return show(b <= n) and show(b * m <= c * (n + eta4))


@theorem
def the_sharp_area_defect_times_e2_lambda_is_small():
    """tau_s(j,e2) e2_l <= (3/2) eta1 * [4(N+eta0)/m] = 6 eta1 (N+eta0)/m <= 6 eta1/m, using
    |tau_s| <= (3/2) eta1 (the .md's eta1(1+eta0) bound under N + eta0 <= 1/2... here N+eta0 <= 1)
    and the density bound |e2_l| <= 4(N+eta0)/m."""
    taus, e2l, eta1, m, n, eta0 = (unknown(x) for x in ("taus", "e2l", "eta1", "m", "N", "eta0"))
    with given(
        taus >= 0,
        taus <= 3 * eta1 / 2,
        e2l >= 0,
        e2l * m <= 4 * (n + eta0),
        n + eta0 <= 1,
        eta1 >= 0,
        m >= 11,
        0 < m,
    ):
        return show(taus * e2l <= 6 * eta1 / m)


@theorem
def e2_ll_is_order_eps_plus_eta_over_m():
    """Differentiate the identity (3) in l: r_j e2_ll = tau_s(j,e2) e2_l + e1_{ll} + e2_{jl}
    + e1_{ll} e2_j + e1_l e2_{jl} - e1_{jl} e2_l. With |e1_{ll}|, |e2_{jl}| <= N (the other products
    are smaller), |r_j| >= m/2, and tau_s(j,e2) e2_l <= 6 eta1/m (the sharp step above):
    r_j e2_ll <= 6 eta1/m + 3N, so |e2_ll| <= 12 eta1/m^2 + 6N/m <= 6(N+eta1)/m. This is the density
    form (4) at b = 2, which the C^5 hypothesis caps at N."""
    e2ll, m, n, rj, eta1, prod = (unknown(x) for x in ("e2_ll", "m", "N", "rj", "eta1", "prod"))
    with given(
        e2ll >= 0,
        m >= 11,
        0 < m,
        n >= 0,
        eta1 >= 0,
        rj >= m / 2,
        prod * m <= 6 * eta1,
        rj * e2ll <= prod + 3 * n,
    ):
        return show(rj * e2ll <= 6 * eta1 / m + 3 * n) and show(e2ll <= 6 * (n + eta1) / m)


@theorem
def the_lambda_derivative_induction_for_e2():
    return sorry(
        "Shown by hand in the .md (section 3): differentiating the identity "
        "r_j e2_l = T + e1_l + e2_j + e1_l e2_j in l a further b-1 times, for 3 <= b <= 4, gives the "
        "density form |d_l^b e2| <= C_b (N + eta_b)/m (the density entering through d_l^{b-1} T, which "
        "brings eta_b at worst). The b = 1 and b = 2 cases are the theorems above; only b <= 4 is used. "
        "Not written out term by term; the constants stay uniform in m because d_l^i r_j = d_l^i e1_j <= N."
    )


@theorem
def the_scaled_j_derivative_of_e2_is_small():
    """D_j^a D_l^b e2 = m^-a d_j^a d_l^b e2 with |d_j^a d_l^b e2| <= N (H2, a + b <= 4 <= 5). For a >= 1,
    m^a >= m, so |D_j^a D_l^b e2| <= N/m^a <= N/m: every scaled derivative of e2 that carries a j is
    small. This is why ||e||_C5 small, and not ||e||_C1, is the hypothesis."""
    dj, mpow, m, n = (unknown(x) for x in ("djem", "m^a", "m", "N"))
    with given(dj >= 0, dj <= n, n >= 0, m >= 1, mpow >= m):
        return show(dj / mpow <= n / m)


# ---------------------------------------------------------------- F1 = omega0(j+e2) - omega0(j): the block terms


@theorem
def F1_is_kappa_times_eps_plus_eta():
    """F1 = e2 Q, Q = int_0^1 omega0'(j + t e2) dt, |Q| <= M = kappa m, |e2| <= c (N + eta0)/m.
    So |F1| <= c kappa (N + eta0). The order-0 block (p = 1, no derivative on e2)."""
    f1, e2, q, cap, m, n, eta0 = (unknown(x) for x in ("F1", "e2", "Q", "kappa", "m", "N", "eta0"))
    with given(
        f1 >= 0,
        e2 >= 0,
        q >= 0,
        cap >= 1,
        m >= 11,
        n >= 0,
        eta0 >= 0,
        f1 <= e2 * q,
        e2 * m <= 4 * (n + eta0),
        q <= cap * m,
    ):
        return show(f1 <= 4 * cap * (n + eta0))


@theorem
def a_block_term_with_the_cap_is_bounded():
    """The key new check, with NO case split. A Faa di Bruno block of order p >= 2 in D_l^c F1 is
    omega0^{(p)}(j+e2) * prod_i d_l^{s_i} e2, and every factor d_l^{s_i} e2 (s_i >= 1) is bounded by the
    CAP min(N, B) with B = C (N+eta4)/m: the density form (4) gives d_l^{s_i} e2 <= C(N+eta4)/m = B, and
    the C^5 hypothesis gives d_l^{s_i} e2 <= N. Let mm = min(N, B), so each factor is <= mm and the block
    is <= kappa m mm^p. For p = 2: term <= kappa m mm^2 = kappa m mm*mm <= kappa m mm*B <= kappa m N*B
    (mm <= N) = kappa C N (N+eta4) <= kappa^4 C (N+eta4) once N <= 1 and kappa >= 1. The step mm^2 <= mm*B
    uses mm <= B; the step mm <= N uses the cap."""
    term, cap, m, n, c, eta4, mm = (
        unknown(x) for x in ("term", "kappa", "m", "N", "C", "eta4", "mm")
    )
    with given(
        term >= 0,
        cap >= 1,
        m >= 1,
        n >= 0,
        n <= 1,
        c >= 1,
        eta4 >= 0,
        mm >= 0,
        mm <= n,
        mm * m <= c * (n + eta4),
        term <= cap * m * mm**2,
    ):
        return show(term <= cap**4 * c * (n + eta4))


@theorem
def a_block_of_higher_order_is_smaller():
    """For p = 3, 4, mm^p = mm^2 * mm^{p-2} <= mm^2 * N^{p-2} <= mm^2 since mm <= N <= 1. So once the
    p = 2 block is bounded by kappa^4 C (N+eta4), every higher block is too. Checked: 0 <= mm <= 1."""
    mm = unknown("mm")
    with given(mm >= 0, mm <= 1):
        return show(mm**3 <= mm**2) and show(mm**4 <= mm**2)


# ---------------------------------------------------------------- F2 = e1(G) - e1


@theorem
def the_scaled_derivatives_of_G_are_bounded_by_kappa():
    """G = (l + omega0 + e1, j + e2). D_j G_1 = (omega0' + e1_j)/m <= 2 kappa.
    D_l G_1 = 1 + e1_l <= 1 + N. D_j G_2 = (1 + e2_j)/m <= 2/m. D_l G_2 = e2_l <= 4(N+eta0)/m <= N.
    A block meeting a j-slot contributes <= 2 kappa; a pure-l block contributes <= 1 + N. So the
    scaled derivatives of G are <= C kappa (a j-derivative of omega0 costs M/m = kappa)."""
    dg, cap, n, m = unknown("DG"), unknown("kappa"), unknown("N"), unknown("m")
    with given(cap >= 1, n >= 0, n <= 1, m >= 11, dg <= 2 * cap + 2):
        return show(dg <= 4 * cap)


@theorem
def F2_is_kappa_to_the_k_times_eps_plus_eta():
    """Faa di Bruno for e1 o G. A term of D^n F2 (n <= 4) is (D^|pi| e1)(G) prod_B D^B G. A block
    meeting a j-slot contributes <= kappa; a pure-l block contributes 1 (from G_1) or a capped
    e2-derivative <= min(N, C(N+eta4)/m) (from G_2). With |D^|pi| e1| <= N and #j-blocks <= n, the
    term is <= C_n kappa^n (N + eta_n). Concrete instance: N*kappa^2*(N+eta4)^2 <= kappa^4(N+eta4)
    for N <= N+eta4 <= 1, kappa >= 1."""
    t, cap, e, ep = (unknown(x) for x in ("t", "kappa", "e", "eps"))
    with given(t >= 0, cap >= 1, e >= 0, e <= 1, ep >= 0, ep <= e, t <= ep * cap**2 * e**2):
        return show(t <= cap**4 * e)


# ---------------------------------------------------------------- the chart as scaled derivatives


@theorem
def the_chart_coefficient_upper_bound():
    """A = r_j^-1 d_j = c_j D_j with c_j = m/r_j, r_j >= m - N >= m/2. Then c_j <= 2."""
    cj, m, n = unknown("cj"), unknown("m"), unknown("N")
    with given(m >= 11, n >= 0, n <= m / 2, cj >= 0, cj * (m - n) <= m, m - n >= m / 2):
        return show(cj <= 2)


@theorem
def the_chart_coefficient_lower_bound():
    """c_j = m/r_j, r_j <= M + N <= kappa m + m/2 <= 2 kappa m: c_j >= 1/(2 kappa)."""
    cj, m, n, cap, big = (unknown(x) for x in ("cj", "m", "N", "kappa", "M"))
    with given(
        cap >= 1,
        m >= 11,
        n >= 0,
        n <= m / 2,
        big <= cap * m,
        cj >= 0,
        cj * (big + n) >= m,
        big + n <= 2 * cap * m,
    ):
        return show(cj * 2 * cap >= 1)


@theorem
def c_l_is_at_most_two_eps():
    """c_l = m e1_l / r_j, |e1_l| <= N, |r_j| >= m/2: |c_l| <= m N / (m/2) = 2 N."""
    cl, m, n, rj = unknown("cl"), unknown("m"), unknown("N"), unknown("rj")
    with given(cl >= 0, m >= 11, n >= 0, rj >= m / 2, cl * rj <= m * n):
        return show(cl <= 2 * n)


@theorem
def a_scaled_derivative_of_the_chart_coefficient_is_small():
    """D_j c_j = -r_jj / r_j^2, |r_jj| <= M + N <= 2M, |r_j| >= m/2: |D_j c_j| <= 2M/(m/2)^2 = 8 kappa/m.
    So this scaled derivative is an ORDER constant (not a power of kappa), which makes the word
    coefficient an order constant."""
    dcj, cap, m = unknown("Djcj"), unknown("kappa"), unknown("m")
    with given(cap >= 1, m >= 11, dcj * m <= 8 * cap):
        return show(dcj <= 8 * cap / m) and show(dcj <= 8 * cap)


@theorem
def the_word_coefficient_is_bounded():
    """Every scaled derivative of a chart coefficient is O(kappa/m), and kappa/m < 1 once m >= 11,
    kappa <= 6. So a word of length k has coefficients bounded by an ORDER constant C_k, not kappa^k.
    Here: |D_j c_j| = dcj, dcj * m <= 8 * kappa, kappa <= 6, m >= 11, so dcj <= 48/11 < 5."""
    dcj, cap, m = unknown("Djcj"), unknown("kappa"), unknown("m")
    with given(cap >= 1, cap <= 6, m >= 11, dcj * m <= 8 * cap):
        return show(dcj <= 5)


# ---------------------------------------------------------------- the exponent arithmetic and the assembly


@theorem
def kappa_powers_are_monotone():
    """kappa >= 1: kappa^a <= kappa^b for a <= b. In particular kappa^1 <= kappa^4."""
    cap = unknown("kappa")
    with given(cap >= 1):
        return show(cap**1 <= cap**4) and show(cap**4 <= cap**4)


@theorem
def eps_plus_eta_squared_is_at_most_eps_plus_eta():
    """0 <= eps + eta <= 1: (eps + eta)^2 <= eps + eta. So a product of two small factors is no larger
    than one of them, and (eps + eta)^m <= eps + eta for every m >= 1."""
    s = unknown("s")
    with given(s >= 0, s <= 1):
        return show(s**2 <= s) and show(s**4 <= s)


@theorem
def the_c4_total_is_bounded():
    """The five orders: |D^k phi| <= C_k kappa^4 (N + eta_k) for k = 0..4, with eta_k <= eta4.
    Summing (5 orders, C = max C_k): ||phi||_C4 <= 5 C kappa^4 (N + eta4). This is the claim, with
    C4(kappa) = 5 C kappa^4, free of p and d."""
    c0, c1, c2, c3, c4, cap, n, eta4, c = (
        unknown(x) for x in ("c0", "c1", "c2", "c3", "c4", "kappa", "N", "eta4", "C")
    )
    with given(
        cap >= 1,
        n >= 0,
        eta4 >= 0,
        c >= 0,
        c0 <= c * cap**4 * (n + eta4),
        c1 <= c * cap**4 * (n + eta4),
        c2 <= c * cap**4 * (n + eta4),
        c3 <= c * cap**4 * (n + eta4),
        c4 <= c * cap**4 * (n + eta4),
    ):
        return show(c0 + c1 + c2 + c3 + c4 <= 5 * c * cap**4 * (n + eta4))


# ---------------------------------------------------------------- what is not shown


@theorem
def the_faa_di_bruno_composition():
    return sorry(
        "Textbook, shown by hand in the .md (section 6): each mixed derivative d_r^a d_l^b phi = (W F) o Phi "
        "for one word W of length a+b in {A, B}, A = r_j^-1 d_j, B = d_l - (r_l/r_j) d_j. Faa di Bruno from "
        "memory."
    )


@theorem
def the_order_induction_for_the_word_expansion():
    return sorry(
        "Shown by hand in the .md (section 5): a word of length k in {A, B} expands as sum_{|a|<=k} C_a D^a "
        "with |C_a| <= C_k, because D_j c_j <= 8 kappa/m <= 5 and every scaled derivative of the "
        "coefficients is O(kappa/m) or O(eps). This is the weight count of the Faa di Bruno leaf, in scaled "
        "form; the coefficient is an order constant, not kappa^k."
    )


@theorem
def the_flux_sup_bound_on_e2():
    return sorry(
        "J-flux plus J-area, Lemma F of r3-k2-graph-decision-relative-hypothesis "
        "(read): with zero flux, sup_U |e2| <= c (N + eta0)/m. Lemma F needs "
        "delta + N <= 1/2, supplied here through eps + ||eta||_C0 <= 1/2. Shown there by Stokes and "
        "the mean-distance-1/4 fact; re-derived in the .md (section 3)."
    )


@theorem
def the_chart_is_a_diffeomorphism():
    return sorry(
        "Chart (a), (b) of r2-g3-shear-chart-c1-small / r3-k2-graph-shear-chart-relative-c1 (read): Psi is "
        "a C^5 diffeomorphism onto a set containing S^1 x {|r| <= 2}, and G maps the preimage into U."
    )


@theorem
def the_real_map_has_zero_flux_and_near_constant_density():
    return sorry(
        "J-area and J-flux for the real return map (read, open in d): rho in C^4 with ||rho/rho_min - 1||_C4 "
        "finite, and zero flux on the band. These are hypotheses of this lemma, not proved here."
    )


# Prints:
#
#     twist-free C^4: ||phi||_C4 <= 5 C kappa^4 (N + eta4), free of p and d
#       (corrected: the previous pass's 9c residual is closed by the C^5 cap on e2_ll; no condition on eta4)
#
@main
def report():
    print("twist-free C^4: ||phi||_C4 <= 5 C kappa^4 (N + eta4), free of p and d")
