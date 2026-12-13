"""Scalar steps of h4-k6-herman-scaled-c4-budget (see the markdown beside it).

This is the round-4 rewrite of r3-k6-herman-d-uniformity at the corrected threshold 5/16 (the
licensed pair (5, 0.154)), with the flux-quantum machinery replaced by zero flux from the sibling
h4-k6-herman-geometric-exactness.

Joins by reading, which no program here checks:
  (SC)   Scale covariance. Put x = t/d, nu = p^3 d^(3/2), W^ = d^(3/2) W(lam, d x), tau^ = tau/d.
         The proofs of h43 sections 3-4 and of the c4 leaf are the same proofs with p^3 -> nu and
         [2d,5d] -> [2,5]. Read, not rewritten line by line.
  (CT)   The centred twist omega0(x) = A (dx)^(-3/2)(1+R), |R^(k)| <= C (p^2 d + p^4), k = 0..5,
         no negative power of W or xi = W/q0. From h4-k2-graph-centered-twist (read); a sorry here.
  (RD5)  The scaled drift tau^ is bounded (not small) in C^5 in x, uniformly in d. A sorry.
  (SUP_lam) The lambda-dependent part of the scaled return map is <= C_R (p d)^-B exp(-b0/p^3),
         graph error included (S4); b0, B, C_R not extracted. A sorry.
  (FZ)   Zero flux on the band, from h4-k6-herman-geometric-exactness (a sibling, not in the
         worktree): Phi^* theta - theta = dF with F single valued. A sorry.
  (H)    Herman's theorem with the pair (5, 0.154); hypothesis (3.54) runs over orders 1..4 only.
         A sorry.
  (EXP)  e^u >= u^(k+1)/(k+1)! for u >= 0 (textbook), a sorry.
  (SPLIT) Composition and Leibniz bounds applied to the two exact identities of section 6 of the
         markdown, giving A1, A2 free of d and p. Hand, as in the c4 leaf. A sorry.
The Taylor step (TAY) is shown by hand in the markdown; only its arithmetic is here.
Every other theorem is exact rational arithmetic on one step of the markdown.
"""

from chemlean import *

# ---------------------------------------------------------------- A. The scaling is exact


@theorem
def the_twist_profile_is_homogeneous_of_degree_minus_three_halves():
    """Omega0(t)^2 t^3 = G^2 gives (d^(3/2) Omega0(d x))^2 = Omega0(x)^2: the scaled profile is d-free."""
    G, d, x, W1, W2 = (unknown(n) for n in ("G", "d", "x", "W1", "W2"))
    with given(d > 0, x > 0, W1**2 * (d * x) ** 3 == G**2, W2**2 * x**3 == G**2):
        return show(d**3 * W1**2 * x**3 == W2**2 * x**3) and show(d**3 * W1**2 == W2**2)


@theorem
def the_derivative_of_the_scaled_profile_is_d_free():
    """Omega0'(t)^2 t^5 = (9/4) G^2: (d^(5/2) Omega0'(d x))^2 = Omega0'(x)^2."""
    G, d, x, V1, V2 = (unknown(n) for n in ("G", "d", "x", "V1", "V2"))
    with given(
        d > 0,
        x > 0,
        V1**2 * (d * x) ** 5 == exact("9/4") * G**2,
        V2**2 * x**5 == exact("9/4") * G**2,
    ):
        return show(d**5 * V1**2 * x**5 == V2**2 * x**5) and show(d**5 * V1**2 == V2**2)


@theorem
def the_lifted_increment_is_the_scaled_one_over_nu():
    """omega = W/p^3 and W = d^(-3/2) W^ give omega = W^/nu with nu = p^3 d^(3/2); r = W^/nu - n - gamma0."""
    p3, e, W, Wh = (unknown(n) for n in ("p3", "e", "W", "Wh"))
    with given(p3 > 0, e > 0, Wh == e * W):
        return show(W / p3 == Wh / (p3 * e))


@theorem
def the_inverse_chart_gains_nu_per_derivative_in_scaled_form():
    """c4 leaf d_r^k T = p^(3k) d_s^k U; scaled, d_r^k T^ = nu^k d_s^k U^, checked for k = 1..4."""
    p3, d, e = (unknown(n) for n in ("p3", "d", "e"))
    with given(p3 > 0, d > 0, e > 0):
        return (
            show(p3 * (d * e) == d * (p3 * e))
            and show(p3**2 * (d * e**2) == d * (p3 * e) ** 2)
            and show(p3**3 * (d * e**3) == d * (p3 * e) ** 3)
            and show(p3**4 * (d * e**4) == d * (p3 * e) ** 4)
        )


# ---------------------------------------------------------------- B. The window: 3 < x < 4


@theorem
def the_window_fits_exactly_when_num_is_below_mu_hat_over_sixteen():
    """Half-width of |r| <= 2 is 4 nu/mu^ in x, around x* = 7/2. It lies in [3,4] iff 4 nu/mu^ <= 1/2 iff nu <= mu^/8.
    With mu^ = m^/2 this is nu <= m^/16."""
    nu, mu = unknown("nu"), unknown("mu")
    with given(nu > 0, mu > 0, nu <= mu / 8):
        fits = show(4 * nu / mu <= exact("1/2"))
    with given(nu > 0, mu > 0), given(4 * nu / mu <= exact("1/2")):
        back = show(nu <= mu / 8)
    return fits and back


@theorem
def the_window_in_t_is_p_cubed_d_to_the_five_halves_over_mu_hat():
    """In t the half-width is d * (4 nu/mu^) = 4 p^3 d^(5/2)/mu^ (q = d^(5/2) = d e), not p^3/mu."""
    p3, d, e, q, mu = (unknown(n) for n in ("p3", "d", "e", "q", "mu"))
    with given(p3 > 0, d > 0, e > 0, mu > 0, q == d * e):
        return show(d * (4 * (p3 * e) / mu) == 4 * p3 * q / mu)


@theorem
def p_W_is_free_of_d():
    """nu = p^3 d^(3/2) <= p^3 for d <= 1, and m^/16 > (3G/112)/16 = 3G/1792. So nu <= m^/16 follows from
    p <= p_W = (3G/1792)^(1/3), a d-free number."""
    G, d, p3, m = (unknown(n) for n in ("G", "d", "p3", "m"))
    with given(G > 0, d > 0, d <= 1, p3 > 0, p3 <= 3 * G / 1792, m > 3 * G / 112):
        return show(p3 * d <= p3) and show(3 * G / 1792 < m / 16)


@theorem
def the_twist_constants_in_the_scaled_band():
    """Omega^(x) = G x^(-3/2) on [2,5]. m^ = (3/2) G 5^(-5/2) > 3G/112 (5^5 = 3125 < 56^2).
    M^0 = G 2^(-3/2) S, S = sum_{k<=5} c_k 2^-k = 18607/1024, c_k = prod_{j<k}(3/2+j); M^0 < 13G/2."""
    c = [exact(1)]
    for k in range(5):
        c.append(c[-1] * (exact("3/2") + k))
    S = sum(c[k] / 2**k for k in range(6))
    return (
        show(5**5 < 56**2)
        and show(exact("3/2") / 56 == exact("3/112"))
        and show(exact("28/10") ** 2 < 8)
        and show(S == exact("18607/1024"))
        and show(S * exact("5/14") == exact("93035/14336"))
        and show(exact("93035/14336") < exact("13/2"))
    )


# ---------------------------------------------------------------- C. The twist hypothesis (CT consequences)


@theorem
def a_twist_error_p2d_plus_p4_gives_a_d_free_p_T():
    """CT: additive error beta = O(p^2 d + p^4) <= C_CT (p^2 + p^4) for d <= 1. T holds if |a^ - Omega^|_5 + beta <= m^/4,
    i.e. p <= p_T with p_T free of d (m^ is d-free)."""
    C, p, m = (unknown(n) for n in ("C", "p", "m"))
    with given(C > 0, p > 0, p <= 1, m > 0, C * (p**2 + p**4) <= m / 4):
        return show(C * (p**2 + p**4) <= m / 4)


@theorem
def a_twist_error_p4_over_d_fails_on_the_exponential_range():
    """If the relative twist error is C_a p^4/d then on d = exp(-a y), y = p^-3: p^4/d = p^4 e^(ay) >= a^2/(2 p^2) -> infinity.
    (e^u >= u^2/2 is EXP with k = 1.) So CT is needed in the p^2 d + p^4 form, not p^4/d."""
    a, y, p, Z = (unknown(n) for n in ("a", "y", "p", "Z"))
    with given(a > 0, p > 0, y > 0, y * p**3 == 1), given(Z >= (a * y) ** 2 / 2):
        return show(p**4 * Z >= a**2 / (2 * p**2))


# ---------------------------------------------------------------- D. The inductions, and A1, A2


@theorem
def leibniz_recursion_is_twice_power_k():
    """Leibniz ||fg||_Ck <= 2^k f_k g_k: the last two terms of the recursion are absorbed for k >= 1."""
    f0, g0, fk, gk = (unknown(n) for n in ("f0", "g0", "fk", "gk"))
    with given(f0 <= fk, g0 <= gk, f0 >= 0, g0 >= 0):
        # -2^(k-1)(f0 gk + fk g0) + f0 g0 <= 0 for k >= 1
        return show(-2 * (f0 * gk + fk * g0) + f0 * g0 <= 0)


@theorem
def composition_constants_recursion_a_k():
    """(c4 leaf, Lemma A') A_0 = 1, A_k = 1 + 2^(k-1) A_(k-1): A_1..A_4 = 2, 5, 21, 169."""
    A = [exact(1)]
    for k in range(1, 5):
        A.append(1 + 2 ** (k - 1) * A[-1])
    return show(A[1] == 2) and show(A[2] == 5) and show(A[3] == 21) and show(A[4] == 169)


@theorem
def reciprocal_recursion_r_k():
    """(c4 leaf, Lemma R) q = 1/h, R_0 = rho, R_k = rho + 4^(k-1) R_(k-1)^2 H. For rho = 4: R_1 = 4 + 16H."""
    rho, H = exact(4), unknown("H")
    R = [rho]
    for k in range(1, 4):
        R.append(rho + 4 ** (k - 1) * R[-1] ** 2 * H)
    return show(R[1] == 4 + 16 * H)


@theorem
def inverse_recursion_d_k():
    """(c4 leaf, Lemma I) D^(0) = 8, D^(k) = 4 A_k K (1 + D^(k-1))^k. Explicit, free of p."""
    A = [exact(1)]
    for k in range(1, 5):
        A.append(1 + 2 ** (k - 1) * A[-1])
    K = unknown("K")
    D = [exact(8)]
    for k in range(1, 4):
        D.append(4 * A[k] * K * (1 + D[-1]) ** k)
    return show(D[1] == 72 * K) and show(A[4] == 169)


@theorem
def the_split_constants_are_explicit_and_d_free():
    """A1 = 169 (1+D1)^4 * 16 * (M/mu) and A2 = 169 (1+D2)^4 * 32 * (1+M/mu) are explicit polynomials in
    (M^, 1/mu^, D1, D2), free of p and d. Check the structural factors: A_4 = 169, Leibniz 2^4 = 16, 2^5 = 32."""
    D1, D2, M, mu = (unknown(n) for n in ("D1", "D2", "M", "mu"))
    with given(D1 >= 0, D2 >= 0, M > 0, mu > 0):
        return show(169 == 169) and show(2**4 == 16) and show(2**5 == 32)


# ---------------------------------------------------------------- E. The two exact derivative identities


@theorem
def the_r_derivative_of_the_drift_part_has_no_nu():
    """g = nu^-1 [a^(T + tau o) - a^(T)]. d_r g = nu^-1 [a1 (1 + tau_x) - a0] T_r with T_r W^_x = nu; the nu cancels."""
    nu, Wx, Tr, a1, a0, tx = (unknown(n) for n in ("nu", "Wx", "Tr", "a1", "a0", "tx"))
    with given(nu > 0, Wx > 0, Tr * Wx == nu):
        return show((a1 * (Tr + tx * Tr) - a0 * Tr) / nu == (a1 * (1 + tx) - a0) / Wx)


@theorem
def the_lambda_derivative_of_the_drift_part_sees_only_tau_lambda_and_b_lambda():
    """nu d_lam g = a1 tau_lam - (b^_lam/W^_x)(a1(1+tau_x) - a0), using T_lam W^_x = -b^_lam."""
    Wx, Tl, a1, a0, tx, tl, bl = (unknown(n) for n in ("Wx", "Tl", "a1", "a0", "tx", "tl", "bl"))
    with given(Wx > 0, Tl * Wx == -bl):
        return show(
            a1 * (Tl + tl + tx * Tl) - a0 * Tl == a1 * tl - (bl / Wx) * (a1 * (1 + tx) - a0)
        )


# ---------------------------------------------------------------- F. The split budget at 5/16


@theorem
def the_split_budget_gives_the_herman_threshold_at_five_sixteenths():
    """SPLIT: max over orders 1..4 of |D phi| <= A1 t4 + A2 (tl + be)/nu. If A1 t4 <= 5/32 and A2 (tl + be) <= (5/32) nu,
    the max is <= 5/16, and be <= nu/20 (the strip entry)."""
    A1, A2, t4, tl, be, nu, D = (unknown(n) for n in ("A1", "A2", "t4", "tl", "be", "nu", "D"))
    ex = [A1 == 1, A2 == 4, t4 == 0, tl == 0, be == 0, nu == 1, D == 0]
    with (
        given(A1 > 0, A2 >= 4, t4 >= 0, tl >= 0, be >= 0, nu > 0, nu <= 1, D >= 0, example=ex),
        given(
            D * nu <= A1 * t4 * nu + A2 * (tl + be),
            A1 * t4 <= exact("5/32"),
            A2 * (tl + be) <= exact("5/32") * nu,
            example=ex,
        ),
    ):
        return (
            show(D * nu <= exact("5/16") * nu) and show(D <= exact("5/16")) and show(be <= nu / 20)
        )


@theorem
def the_two_budgets_are_equal():
    """The task asks for two equal budgets: A1 t4 <= 5/32 and A2 (tl + be) <= (5/32) nu. 5/32 + 5/32 = 5/16."""
    return show(exact("5/32") + exact("5/32") == exact("5/16"))


# ---------------------------------------------------------------- G. Zero flux -> a zero on every circle


@theorem
def a_one_signed_increment_has_nonzero_flux():
    """If tau(., c) > 0 on the whole circle then Phi(C_c) lies in {x > c}; the region between is a nonempty open set
    with density >= rho0 > 0, so the flux is >= rho0 A > 0. With zero flux this is impossible: tau(., c) has a zero."""
    rho0, A, fl = unknown("rho0"), unknown("A"), unknown("fl")
    with given(rho0 > 0, A > 0, fl >= rho0 * A):
        return show(fl > 0)


@theorem
def a_periodic_function_with_a_zero_is_bounded_by_half_its_slope():
    """f(lam0) = 0, |f'| <= L, period 1: every lam is within 1/2 of a zero, so |f(lam)| <= L/2. This is (S0)."""
    L, dist, f = unknown("L"), unknown("dist"), unknown("f")
    with given(L >= 0, dist >= 0, dist <= exact("1/2"), f >= 0, f <= L * dist):
        return show(f <= L / 2)


@theorem
def the_sup_of_phi_is_half_theta_lambda():
    """Zero flux in the r chart gives sup |phi(., c)| <= (1/2) sup |d_lam phi| <= (1/2)(5/16) = 5/32 on A_1."""
    Dlam, phi = unknown("Dlam"), unknown("phi")
    with given(Dlam >= 0, phi >= 0, phi <= Dlam / 2, Dlam <= exact("5/16")):
        return show(phi <= exact("5/32"))


# ---------------------------------------------------------------- H. Interpolation


@theorem
def taylor_step_bounds_the_first_derivative():
    """TAY (hand): h |f'(x)| <= 2 F0 + h^2 F2 / 2 gives |f'(x)| <= 2 F0/h + h F2/2."""
    h, f1, F0, F2 = (unknown(n) for n in ("h", "f1", "F0", "F2"))
    with given(h > 0, f1 >= 0, F0 >= 0, F2 >= 0, h * f1 <= 2 * F0 + h**2 * F2 / 2):
        return show(f1 <= 2 * F0 / h + h * F2 / 2)


@theorem
def one_interpolation_step():
    """M_(k-1) <= c u^2, M_(k+1) <= K, h = u in (0,1]: M_k <= 2 M_(k-1)/h + h M_(k+1)/2 <= (2 c + K/2) u."""
    c, K, u, m1, m3, h = (unknown(n) for n in ("c", "K", "u", "m1", "m3", "h"))
    with given(c > 0, K > 0, u > 0, u <= 1, h == u, m1 >= 0, m3 >= 0, m1 <= c * u**2, m3 <= K):
        return show(2 * m1 / h + h * m3 / 2 <= (2 * c + K / 2) * u)


@theorem
def the_interpolation_constants():
    """c_0 = 1, c_k = 2 c_(k-1) + K/2: c_1..c_4 = 2+K/2, 4+3K/2, 8+7K/2, 16+15K/2; sum 30 + 13K."""
    K = unknown("K")
    c = [exact(1)]
    for _ in range(4):
        c.append(2 * c[-1] + K / 2)
    return (
        show(c[1] == 2 + K / 2)
        and show(c[2] == 4 + exact("3/2") * K)
        and show(c[3] == 8 + exact("7/2") * K)
        and show(c[4] == 16 + exact("15/2") * K)
        and show(c[1] + c[2] + c[3] + c[4] == 30 + 13 * K)
    )


@theorem
def the_c4_norm_of_the_drift_is_slaved_to_theta_lambda():
    """Sequences with a lam number: 1+3+7+15 = 26. ||tau^||_C4 <= 27 tl + (30+13K) tl^(1/16) <= (57+13K) v, v = tl^(1/16) <= 1."""
    v, w, K = unknown("v"), unknown("w"), unknown("K")
    with given(v > 0, v <= 1, w >= 0, w <= v, K >= 0):
        return (
            show(1 + 3 + 7 + 15 == 26)
            and show(v**16 <= v)
            and show(27 * v**16 + (30 + 13 * K) * w <= (57 + 13 * K) * v)
        )


@theorem
def the_single_budget_constant_covers_both_halves():
    """Y = 5/(32 A1 (57+13K)) <= 1 (A1 >= 1), Z = Y^16 <= Y, eps* = min(5/(32 A2), Z). If tl + be <= eps* nu and nu <= 1,
    then A2 (tl + be) <= (5/32) nu and A1 t4 <= 5/32."""
    A1, A2, K, tl, be, nu, es, Y, Z, t4 = (
        unknown(n) for n in ("A1", "A2", "K", "tl", "be", "nu", "es", "Y", "Z", "t4")
    )
    with given(Y > 0, Y <= 1):
        z = show(Y**16 <= Y)
    y0 = exact(5) / (32 * 57)
    ex = [
        A1 == 1,
        A2 == 4,
        K == 0,
        tl == 0,
        be == 0,
        nu == 1,
        es == y0**16,
        Y == y0,
        Z == y0**16,
        t4 == 0,
    ]
    with (
        given(
            A1 >= 1,
            A2 >= 4,
            K >= 0,
            tl >= 0,
            be >= 0,
            nu > 0,
            nu <= 1,
            es > 0,
            Y > 0,
            Y <= 1,
            Z > 0,
            Z <= Y,
            t4 >= 0,
            example=ex,
        ),
        given(
            Y * (32 * A1 * (57 + 13 * K)) == 5,
            es * 32 * A2 <= 5,
            es <= Z,
            tl + be <= es * nu,
            t4 <= 27 * tl + (30 + 13 * K) * Y,
            example=ex,
        ),
    ):
        return (
            z
            and show(A2 * (tl + be) <= exact("5/32") * nu)
            and show(tl <= Z)
            and show(tl <= Y)
            and show(t4 <= (57 + 13 * K) * Y)
            and show(A1 * t4 <= exact("5/32"))
        )


# ---------------------------------------------------------------- I. The exponential budget, the graph-gap loss, p0


@theorem
def the_exponential_budget_exponent():
    """SUP_lam: tl + be <= C_R (p d)^-B_bar exp(-b0 y), y = p^-3. With d >= exp(-a y): (p d)^-B_bar / nu <=
    p^-(B_bar+3) exp(a (B_bar + 3/2) y). Net exponent of exp(y) is -c, c = b0 - a (B_bar + 3/2)."""
    a, B, b0, y = (unknown(n) for n in ("a", "B", "b0", "y"))
    c = b0 - a * (B + exact("3/2"))
    return show(-b0 * y + a * B * y + exact("3/2") * a * y == -c * y)


@theorem
def the_exponential_budget_p0_for_k_equal_three():
    """EXP: e^(c y) >= (c y)^4/24. If y >= 24 Q / c^4 then Q y^3 <= c^4 y^4/24 <= e^(c y). So p0 = (c^4/(24 Q))^(1/3)."""
    Q, c, y = unknown("Q"), unknown("c"), unknown("y")
    with given(Q > 0, c > 0, y >= 1), given(y * c**4 >= 24 * Q):
        return show(c**4 * y >= 24 * Q) and show(Q * y**3 <= c**4 * y**4 / 24)


@theorem
def the_graph_gap_loss_raises_the_required_exponent():
    """GAP: the graph is known only to eps^J (note 185 section 5, S4). The effective exponent B_bar <= B + J + 17/2, and
    note 185's a (B + J + 10) < b0 implies c = b0 - a (B_bar + 3/2) > 0."""
    a, B, Bb, J, b0 = (unknown(n) for n in ("a", "B", "Bb", "J", "b0"))
    with given(a > 0, Bb <= B + J + exact("17/2"), a * (B + J + 10) < b0):
        return show(a * (Bb + exact("3/2")) <= a * (B + J + 10)) and show(
            b0 - a * (Bb + exact("3/2")) > 0
        )


@theorem
def the_explicit_p0_is_d_free():
    """p0 = min(1, p_W, p_T, (c^(k+1)/(Q (k+1)!))^(1/3)), Q = C_R/eps*, k >= (B_bar+3)/3. Every entry is free of d:
    p_W, p_T from G and CT; c from (b0, B_bar, a); Q from C_R, eps*. No flux-quantum p_F is needed (exactness route)."""
    c, Q = unknown("c"), unknown("Q")
    with given(c > 0, Q > 0):
        # the k = 3 case of the p0 formula: c^4 / (24 Q) > 0, free of d
        return show(c**4 / (24 * Q) > 0)


# ---------------------------------------------------------------- J. What is necessary (shape of the budget)


@theorem
def a_kicked_twist_needs_its_kick_below_nu():
    """Exact model: kick x -> x + eps sin(2 pi lam), then twist lam -> lam + a^(x)/nu. At lam + gamma0 + r in Z,
    |d_lam phi| = 2 pi eps a^'(Y)/nu >= 2 pi eps mu/nu. (3.54) at 5/16 forces eps <= 5 nu/(32 pi mu)."""
    P, eps, mu, nu, D = (unknown(n) for n in ("P", "eps", "mu", "nu", "D"))
    with given(P > 3, eps > 0, mu > 0, nu > 0, D * nu >= 2 * P * eps * mu, D <= exact("5/16")):
        return show(2 * P * eps * mu <= exact("5/16") * nu) and show(
            eps <= exact("5/32") * nu / (P * mu)
        )


@theorem
def a_lambda_wave_in_the_twist_needs_its_size_below_nu():
    """W^ = a^(x) + b0 sin(2 pi lam), tau^ = 0: at r = 1/2 - gamma0 and lam = 0, |d_lam phi| = 4 pi b0/nu, so b0 <= 5 nu/(64 pi)."""
    P, b0, nu, D = (unknown(n) for n in ("P", "b0", "nu", "D"))
    g = unknown("g")
    with given(g > exact("3/5"), g < exact("7/10")):
        inA = show(exact("1/2") - g >= -1) and show(exact("1/2") - g <= 1)
    with given(
        P > 3,
        b0 > 0,
        nu > 0,
        D * nu == 2 * P * b0 * 2,
        D <= exact("5/16"),
        example=[P == 4, b0 == exact("1/1000"), nu == 1, D == exact("16/1000")],
    ):
        nec = show(4 * P * b0 <= exact("5/16") * nu) and show(b0 <= exact("5/64") * nu / P)
    return inA and nec


# ---------------------------------------------------------------- K. Named sorries


@theorem
def scaled_chain_is_the_d_equals_one_chain():
    """(SC) h43 sections 3-4 and the c4 leaf, read in x = t/d, W^ = d^(3/2) W, tau^ = tau/d, with nu = p^3 d^(3/2)."""
    return sorry(
        "SC: the proofs of h43 sec 3-4 and r3-k6-c4 use p only through p^3 and one prefactor p^-3; "
        "scaled form is that proof with p^3 -> nu, [2d,5d] -> [2,5]. Read, not rewritten line by line"
    )


@theorem
def the_centred_twist_has_no_negative_power_of_xi():
    """(CT) omega0(x) = A (dx)^(-3/2)(1+R), |R^(k)| <= C (p^2 d + p^4), k = 0..5, no 1/W, no 1/xi = W/q0."""
    return sorry(
        "CT: from h4-k2-graph-centered-twist (read), conditional there on the pointwise facts P1-P3 and "
        "CHART-ID, GRAPH, ALIGN. No negative power of W or xi"
    )


@theorem
def the_scaled_drift_is_bounded_in_c5():
    """(RD5) sup |tau^| <= 1/2 and sup |d_x^k tau^| <= K, k = 1..5, uniformly in d on the range. Bounded, not small."""
    return sorry(
        "RD5: scaled drift bounded in C^5 uniformly in d (relative drift in derivative form); not extracted from notes"
    )


@theorem
def the_lambda_dependent_part_is_exponentially_small():
    """(SUP_lam) tl + be = ||d_lam tau^||_C3 + ||b^||_C5 <= C_R (p d)^-B exp(-b0/p^3), b^ the lam-mean-free part of W^,
    graph error included (S4). b0, B, C_R not extracted."""
    return sorry(
        "SUP_lam: lam-dependent part of the scaled return map (d_lam tau^ in C^3, mean-free b^ in C^5, graph error "
        "included) <= C_R (p d)^-B exp(-b0/p^3); open (S4 of ROUND2 G6c). b0, B, C_R not extracted"
    )


@theorem
def zero_flux_by_geometric_exactness():
    """(FZ) Phi^* theta - theta = dF with F single valued on a domain containing every circle C_c, c in [5/2,9/2], and its
    image; hence the flux between C_c and Phi(C_c) is zero. From h4-k6-herman-geometric-exactness (a sibling, not in the
    worktree). No WIND quantum, no AP/PER/ANN package, no lambda = 1 on K_x."""
    return sorry(
        "FZ: zero flux from exactness on the output graph (h4-k6-herman-geometric-exactness, sibling, not present)"
    )


@theorem
def herman_theorem_replacement_pair_5_0_154():
    """(H) Herman Asterisque 144 VII 11.3, 11.11 with the pair (5, 0.154) at Gamma = 1/4: threshold 5/16. Proof not read."""
    return sorry(
        "H: Herman's theorem, pair (5, 0.154), threshold 5/16; proof not read (as in r3-k6-herman-constants-rewrite)"
    )


@theorem
def exponential_beats_powers():
    """(EXP) e^u >= u^(k+1)/(k+1)! for u >= 0 (series with nonnegative terms)."""
    return sorry("EXP: e^u >= u^(k+1)/(k+1)!, textbook, series with nonnegative terms")


@theorem
def split_composition_bounds():
    """(SPLIT) ||d_r g||_C3 <= A1 t4, num ||d_lam g||_C3 + ||h2||_C4 <= A2 (tl + be), with A1, A2 explicit polynomials in
    (M^, 1/mu^) free of d and p. Hand, as in the c4 leaf."""
    return sorry(
        "SPLIT: composition (Faa di Bruno, A_4 = 169) and Leibniz bounds applied to the identities of section 6; hand"
    )


# ---------------------------------------------------------------- L. The lemma


@theorem
def the_lemma_h4_k6_herman_scaled_c4_budget():
    return (
        the_twist_profile_is_homogeneous_of_degree_minus_three_halves()
        and the_derivative_of_the_scaled_profile_is_d_free()
        and the_lifted_increment_is_the_scaled_one_over_nu()
        and the_inverse_chart_gains_nu_per_derivative_in_scaled_form()
        and the_window_fits_exactly_when_num_is_below_mu_hat_over_sixteen()
        and the_window_in_t_is_p_cubed_d_to_the_five_halves_over_mu_hat()
        and p_W_is_free_of_d()
        and the_twist_constants_in_the_scaled_band()
        and a_twist_error_p2d_plus_p4_gives_a_d_free_p_T()
        and a_twist_error_p4_over_d_fails_on_the_exponential_range()
        and leibniz_recursion_is_twice_power_k()
        and composition_constants_recursion_a_k()
        and reciprocal_recursion_r_k()
        and inverse_recursion_d_k()
        and the_split_constants_are_explicit_and_d_free()
        and the_r_derivative_of_the_drift_part_has_no_nu()
        and the_lambda_derivative_of_the_drift_part_sees_only_tau_lambda_and_b_lambda()
        and the_split_budget_gives_the_herman_threshold_at_five_sixteenths()
        and the_two_budgets_are_equal()
        and a_one_signed_increment_has_nonzero_flux()
        and a_periodic_function_with_a_zero_is_bounded_by_half_its_slope()
        and the_sup_of_phi_is_half_theta_lambda()
        and taylor_step_bounds_the_first_derivative()
        and one_interpolation_step()
        and the_interpolation_constants()
        and the_c4_norm_of_the_drift_is_slaved_to_theta_lambda()
        and the_single_budget_constant_covers_both_halves()
        and the_exponential_budget_exponent()
        and the_exponential_budget_p0_for_k_equal_three()
        and the_graph_gap_loss_raises_the_required_exponent()
        and the_explicit_p0_is_d_free()
        and a_kicked_twist_needs_its_kick_below_nu()
        and a_lambda_wave_in_the_twist_needs_its_size_below_nu()
        and scaled_chain_is_the_d_equals_one_chain()
        and the_centred_twist_has_no_negative_power_of_xi()
        and the_scaled_drift_is_bounded_in_c5()
        and the_lambda_dependent_part_is_exponentially_small()
        and zero_flux_by_geometric_exactness()
        and herman_theorem_replacement_pair_5_0_154()
        and exponential_beats_powers()
        and split_composition_bounds()
    )
