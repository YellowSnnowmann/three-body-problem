"""Scalar steps of r3-k6-herman-d-uniformity (see the markdown beside it).

Joins by reading, which no program here checks:
  (SC)  The scaled chain. Put x = t/d, nu = p^3 d^(3/2), W^(lam,x) = d^(3/2) W(lam, d x), tau^ = tau/d. Then
        the proofs of h43-herman-normal-form sections 3 and 4 and of r3-k6-herman-c4-estimates-explicit are the
        same proofs with p^3 replaced by nu and the band [2d,5d] by [2,5]. Read, not re-derived line by line.
  (H)   Herman's theorem with the pair 5.8, 0.081; its hypothesis (3.54) runs over derivative orders 1..4 only
        (read in r2-g4-herman-statement-read). A sorry. Its constants are absolute; this leaf only uses that.
  (FZQ) The flux is -2 pi |l| w with w an integer and |l| = s/p; the density is 2 pi p^2 (1+e) dt^dlam with
        0 < 1+e <= 2; the flux does not depend on the essential loop. Quoted from r3-k6-herman-flux-zero-slice
        and r2-g4-exactness-period-join. A sorry.
  (SPLIT) Composition and Leibniz bounds that turn the two exact identities of section J into C^3 / C^4 bounds
        with constants A1, A2 free of d and p. Same shape as the c4 leaf. A sorry.
  (RD5) The scaled drift tau^ is bounded (not small) in C^5 in x, uniformly in d. A sorry (hypothesis).
  (SUP_lam) The lam-dependent part of the scaled return map is <= C_R (p d)^-B exp(-b0/p^3). Open. A sorry.
  (EXP) e^u >= u^(k+1)/(k+1)! for u >= 0 (textbook, positive series), a sorry.
The Taylor step (TAY) is shown by hand in the markdown; only its arithmetic is here.
Every other theorem is exact rational arithmetic on one step of the markdown.
"""

from chemlean import *

# ---------------------------------------------------------------- A. The scaling is exact


@theorem
def the_twist_profile_is_homogeneous_of_degree_minus_three_halves():
    """Omega0(t)^2 t^3 = G^2 (G = K (rho/2)^(3/2)) gives (d^(3/2) Omega0(d x))^2 = Omega0(x)^2: the scaled profile is d-free."""
    G, d, x, W1, W2 = (unknown(n) for n in ("G", "d", "x", "W1", "W2"))
    # W1 = Omega0(d x), W2 = Omega0(x), squared profile: W1^2 (d x)^3 = G^2 = W2^2 x^3
    with given(d > 0, x > 0, W1**2 * (d * x) ** 3 == G**2, W2**2 * x**3 == G**2):
        return show(d**3 * W1**2 * x**3 == W2**2 * x**3) and show(d**3 * W1**2 == W2**2)


@theorem
def the_derivative_of_the_scaled_profile_is_d_free():
    """Omega0'(t)^2 t^5 = (9/4) G^2: (d^(5/2) Omega0'(d x))^2 = Omega0'(x)^2. One factor d^(3/2) from W^ and one d from x = t/d."""
    G, d, x, V1, V2 = (unknown(n) for n in ("G", "d", "x", "V1", "V2"))
    with given(d > 0, x > 0, V1**2 * (d * x) ** 5 == exact("9/4") * G**2, V2**2 * x**5 == exact("9/4") * G**2):
        return show(d**5 * V1**2 * x**5 == V2**2 * x**5) and show(d**5 * V1**2 == V2**2)


@theorem
def the_lifted_increment_is_the_scaled_one_over_nu():
    """omega = W/p^3 and W = d^(-3/2) W^ give omega = W^/nu with nu = p^3 d^(3/2). Hence r = W^/nu - n - gamma0."""
    p3, e, W, Wh = (unknown(n) for n in ("p3", "e", "W", "Wh"))
    # e = d^(3/2); W^ = e W; omega = W / p3
    with given(p3 > 0, e > 0, Wh == e * W):
        return show(W / p3 == Wh / (p3 * e))


@theorem
def the_inverse_chart_gains_nu_per_derivative_in_scaled_form():
    """c4 leaf: d_r^k T = p^(3k) d_s^k U (T = t-chart). In scaled form d_r^k T^ = nu^k d_s^k U^. Check k = 1..4 on the powers:
    p^(3k) d^(1 + 3k/2) = d (p^3 d^(3/2))^k, with e = d^(3/2) and q_k = d^(1 + 3k/2) = d e^k."""
    p3, d, e = (unknown(n) for n in ("p3", "d", "e"))
    with given(p3 > 0, d > 0, e > 0):
        return (
            show(p3 * (d * e) == d * (p3 * e))
            and show(p3**2 * (d * e**2) == d * (p3 * e) ** 2)
            and show(p3**3 * (d * e**3) == d * (p3 * e) ** 3)
            and show(p3**4 * (d * e**4) == d * (p3 * e) ** 4)
        )


# ---------------------------------------------------------------- B. The window (item b of the task)


@theorem
def the_window_fits_exactly_when_nu_is_below_mu_over_eight():
    """Half-width of the window |r| <= 2 is delta^ = 4 nu / mu^ in x. It lies in [3,4] around x* = 7/2 iff delta^ <= 1/2 iff nu <= mu^/8."""
    nu, mu = unknown("nu"), unknown("mu")
    with given(nu > 0, mu > 0, nu <= mu / 8):
        fits = show(4 * nu / mu <= exact("1/2"))
    with given(nu > 0, mu > 0), given(4 * nu / mu <= exact("1/2")):
        back = show(nu <= mu / 8)
    return fits and back


@theorem
def the_window_in_t_is_p_cubed_d_to_the_five_halves_over_mu_hat():
    """In t the half-width is d delta^ = 4 p^3 d^(5/2) / mu^ (q = d^(5/2) = d e). Not p^3 / mu (a d-free quantity)."""
    p3, d, e, q, mu = (unknown(n) for n in ("p3", "d", "e", "q", "mu"))
    with given(p3 > 0, d > 0, e > 0, mu > 0, q == d * e):
        return show(d * (4 * (p3 * e) / mu) == 4 * p3 * q / mu)


@theorem
def p_cubed_much_larger_than_d_does_not_break_the_window():
    """The task wrote 'so p^3 << d'. Counter-example to that being needed: d = 1/100, p^3 = 1/10 (so p^3 = 10 d),
    G = 1. Then d^(3/2) = 1/1000, nu = 1/10^4 and mu^/8 >= (3/224)/8 = 3/1792 > nu. The window fits."""
    d, p3, e = exact("1/100"), exact("1/10"), exact("1/1000")
    nu = p3 * e
    mu_lower = exact("3/224")  # mu^ = m^/2 > (3 G/112)/2, from 5^(5/2) < 56
    return (
        show(e**2 == d**3)
        and show(p3 > d)
        and show(p3 == 10 * d)
        and show(nu == exact("1/10000"))
        and show(nu <= mu_lower / 8)
        and show(mu_lower / 8 == exact("3/1792"))
    )


@theorem
def the_twist_constants_in_the_scaled_band():
    """Omega^(x) = G x^(-3/2) on [2,5]. m^ = min |Omega^'| = (3/2) G 5^(-5/2) > 3G/112 (5^5 = 3125 < 56^2 = 3136, so 5^(5/2) < 56).
    M^0 = ||Omega^||_{C^5} = G 2^(-3/2) S, S = sum_{k<=5} c_k 2^-k = 18607/1024, c_k = prod_{j<k}(3/2 + j); 2^(3/2) > 2.8 (2.8^2 = 7.84 < 8),
    so M^0 < G (18607/1024)(5/14) = G 93035/14336 < 13 G / 2."""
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


# ---------------------------------------------------------------- C. The error budget in one line


@theorem
def the_phi_bound_has_one_power_of_nu_inverse():
    """phi = nu^-1 (P1 + P2); ||P1|| <= 16 A_c A_Q theta, ||P2|| <= 2 A_c beta (c4 leaf, Leibniz 2^4 = 16, composition A_c).
    With A* = 16 A_c A_Q + 2 A_c and theta, beta >= 0: ||phi|| <= A* (theta + beta)/nu. If A*(theta+beta) <= (29/80) nu then ||phi|| <= 29/80."""
    Ac, AQ, th, be, nu, P1, P2 = (unknown(n) for n in ("Ac", "AQ", "th", "be", "nu", "P1", "P2"))
    Astar = 16 * Ac * AQ + 2 * Ac
    ex = [Ac == 169, AQ == 1, th == 0, be == 0, nu == 1, P1 == 0, P2 == 0]
    with given(Ac >= 169, AQ >= 1, th >= 0, be >= 0, nu > 0, P1 >= 0, P2 >= 0, example=ex), given(
        P1 * nu <= 16 * Ac * AQ * th,
        P2 * nu <= 2 * Ac * be,
        Astar * (th + be) <= exact("29/80") * nu,
        example=ex,
    ):
        return show((P1 + P2) * nu <= Astar * (th + be)) and show((P1 + P2) * nu <= exact("29/80") * nu) and show(P1 + P2 <= exact("29/80"))


@theorem
def the_smallness_of_the_phi_bound_forces_the_side_conditions():
    """A* >= 338 (A_c >= 169, A_Q >= 1). Then theta + beta <= 29 nu / (80 * 338) < nu/20 < 1/2. So beta <= nu/20 (the entry of the strip, |r(lam,x*)| <= 11/10)
    and |tau^| <= 1/2 (x+ stays in the band) are not extra conditions."""
    Ac, AQ, th, be, nu = (unknown(n) for n in ("Ac", "AQ", "th", "be", "nu"))
    Astar = 16 * Ac * AQ + 2 * Ac
    with given(Ac >= 169, AQ >= 1, th >= 0, be >= 0, nu > 0, nu <= 1, Astar * (th + be) <= exact("29/80") * nu, example=[Ac == 169, AQ == 1, th == 0, be == 0, nu == 1]):
        return (
            show(Astar >= 338)
            and show(th + be <= exact("29/80") * nu / 338)
            and show(be <= nu / 20)
            and show(th <= exact("1/2"))
            and show(exact("29/80") / 338 < exact("1/20"))
        )


# ---------------------------------------------------------------- D. Fixed d (item a)


@theorem
def fixed_d_p0_closes_with_n_equal_four():
    """R1 to R3 at N = 4: theta + beta <= C4 p^4 (C4 = C4(d), scaled). With p <= p0 = 29 e / (80 A C4), e = d^(3/2): A C4 p^4 <= (29/80) p^3 e = (29/80) nu."""
    A, C4, p, p3, e = (unknown(n) for n in ("A", "C4", "p", "p3", "e"))
    with given(A > 0, C4 > 0, p > 0, p3 > 0, e > 0), given(p * (A * C4) <= exact("29/80") * e):
        return show(A * C4 * (p * p3) <= exact("29/80") * (p3 * e))


@theorem
def fixed_d_p0_is_not_a_function_of_d_only_through_nu():
    """With the scaled errors <= C_N p^N and N >= 4 the condition is p^(N-3) <= 29 e/(80 A C_N): d enters only through e = d^(3/2) and C_N(d)."""
    A, C, X, p3, e = (unknown(n) for n in ("A", "C", "X", "p3", "e"))
    # X = p^(N-3), N >= 4, p <= 1 so X <= p
    with given(A > 0, C > 0, X > 0, p3 > 0, e > 0), given(X * (A * C) <= exact("29/80") * e):
        return show(A * C * (X * p3) <= exact("29/80") * (p3 * e))


# ---------------------------------------------------------------- E. Shrinking band, power law supply


@theorem
def power_law_exponent_of_p_in_the_budget():
    """Supply theta + beta <= C_N d^-(b0 + b1 N) p^N. At d = p^s the budget A(theta+beta) <= (29/80) p^3 d^(3/2) needs the exponent
    E = N - s(b0 + b1 N) - 3 - 3s/2 = N (1 - s b1) - s b0 - 3 - 3s/2 to be positive."""
    N, s, b0, b1 = (unknown(n) for n in ("N", "s", "b0", "b1"))
    E = N - s * (b0 + b1 * N) - 3 - exact("3/2") * s
    return show(E == N * (1 - s * b1) - s * b0 - 3 - exact("3/2") * s)


@theorem
def the_budget_can_be_met_iff_s_times_b1_is_below_one():
    """u = s b1. If u < 1, E > 0 for every N > (3 + s b0 + 3s/2)/(1 - u). If u >= 1, E <= -(3 + s b0 + 3s/2) < 0 for every N >= 0."""
    N, s, b0, b1, u = (unknown(n) for n in ("N", "s", "b0", "b1", "u"))
    R = 3 + s * b0 + exact("3/2") * s
    with given(s > 0, b0 >= 0, b1 >= 0, N >= 0, u == s * b1, u < 1, N * (1 - u) > R):
        pos = show(N * (1 - u) - R > 0)
    with given(s > 0, b0 >= 0, b1 >= 0, N >= 0, u == s * b1, u >= 1):
        neg = show(N * (1 - u) - R <= -R) and show(-R < 0)
    return pos and neg


@theorem
def power_law_p0_when_the_exponent_is_at_least_one():
    """E >= 1 and p <= 1 give p^E <= p. Then with Cs = C_N and p <= p0 = min(1, 29/(80 A Cs)): A Cs p^E <= A Cs p <= 29/80."""
    A, Cs, p, X = (unknown(n) for n in ("A", "Cs", "p", "X"))
    with given(A > 0, Cs > 0, p > 0, p <= 1), given(p * (A * Cs) <= exact("29/80"), X > 0, X <= p):
        return show(A * Cs * X <= A * Cs * p) and show(A * Cs * p <= exact("29/80")) and show(A * Cs * X <= exact("29/80"))


@theorem
def the_chi_clock_example_is_not_covered_at_s_equal_one():
    """joint-regime leaf, chi clock, b1 = 1: u = s b1 = s, covered iff s < 1. At s = 1: E = -b0 - 3 - 3/2 < 0 for all N."""
    N, b0 = unknown("N"), unknown("b0")
    with given(b0 >= 0, N >= 0):
        return show(N * (1 - 1) - 1 * b0 - 3 - exact("3/2") == -(b0 + exact("9/2"))) and show(-(b0 + exact("9/2")) < 0)


@theorem
def the_lambda_clock_example_is_covered_for_every_s():
    """joint-regime leaf, lambda clock: b1 = 0, b0 = 21/2 (C^8, d^(-5/2-k) with k = 8). E = N - s*21/2 - 3 - 3s/2 > 0 once N > 3 + 12 s."""
    N, s = unknown("N"), unknown("s")
    with given(s > 0, N > 3 + 12 * s):
        return show(N - s * exact("21/2") - 3 - exact("3/2") * s > 0)


# ---------------------------------------------------------------- F. The twist hypothesis (I2)


@theorem
def a_twist_error_p4_over_d_covers_only_s_below_four():
    """If the relative twist error is C_a p^4/d then at d = p^s it is C_a p^(4-s): small iff s < 4. The exponent arithmetic."""
    s = unknown("s")
    with given(s < 4):
        a = show(4 - s > 0)
    with given(s >= 4):
        b = show(4 - s <= 0)
    return a and b


@theorem
def a_twist_error_p4_over_d_fails_on_the_exponential_range():
    """On d = exp(-a y), y = p^-3: p^4/d = p^4 e^(a y) >= p^4 (a y)^2 / 2 = a^2 / (2 p^2) (since y p^3 = 1), which tends to infinity.
    (e^u >= u^2/2 for u >= 0 is the EXP fact with k = 1.)"""
    a, y, p, Z = (unknown(n) for n in ("a", "y", "p", "Z"))
    with given(a > 0, p > 0, y > 0, y * p**3 == 1), given(Z >= (a * y) ** 2 / 2):
        return show(p**4 * Z >= a**2 / (2 * p**2))


# ---------------------------------------------------------------- G. Shrinking band, exponential supply


@theorem
def the_exponential_budget_exponent():
    """Supply (6): theta + beta <= C_R (p d)^-B exp(-b0 y), y = p^-3. With d >= exp(-a y): (p d)^-B nu^-1 <= p^-(B+3) exp(a (B + 3/2) y).
    The net exponent of exp(y) is -c, c = b0 - a (B + 3/2)."""
    a, B, b0, y = (unknown(n) for n in ("a", "B", "b0", "y"))
    c = b0 - a * (B + exact("3/2"))
    return show(-b0 * y + a * B * y + exact("3/2") * a * y == -c * y)


@theorem
def the_exponential_budget_p0_for_k_equal_three():
    """Q y^gamma <= e^(c y) with gamma <= k = 3, y >= 1. EXP gives e^(c y) >= (c y)^4/24. If y >= 24 Q / c^4 then Q y^3 <= c^4 y^4 / 24."""
    Q, c, y = unknown("Q"), unknown("c"), unknown("y")
    with given(Q > 0, c > 0, y >= 1), given(y * c**4 >= 24 * Q):
        return show(c**4 * y >= 24 * Q) and show(Q * y**3 <= c**4 * y**4 / 24)


@theorem
def the_condition_of_h64_implies_the_condition_here():
    """H64 (note 185 sec 5, r2-g6c): a (B + J + 10) < b0. If B_bar <= B + J + 17/2 then a (B_bar + 3/2) <= a (B + J + 10) < b0, so c > 0."""
    a, B, Bb, J, b0 = (unknown(n) for n in ("a", "B", "Bb", "J", "b0"))
    with given(a > 0, Bb <= B + J + exact("17/2"), a * (B + J + 10) < b0):
        return show(a * (Bb + exact("3/2")) <= a * (B + J + 10)) and show(b0 - a * (Bb + exact("3/2")) > 0)


# ---------------------------------------------------------------- H. What is necessary (shape of the budget)


@theorem
def a_constant_drift_makes_phi_of_order_theta_over_nu():
    """b^ = 0, tau^ = theta0 constant: phi = nu^-1 (a^(x + theta0) - a^(x)). With |a^'| >= mu on the band (mean value), |phi| >= mu theta0 / nu.
    So ||phi||_{C^0} <= 29/80 forces theta0 <= 29 nu / (80 mu). True, but not an obstruction: (3.54) has no sup, and this model
    is not exact (a_constant_drift_is_not_exact), so the real map is never of this form."""
    mu, th, nu, jump, phi = (unknown(n) for n in ("mu", "th", "nu", "jump", "phi"))
    with given(mu > 0, th > 0, nu > 0, jump >= mu * th), given(phi == jump / nu, phi <= exact("29/80")):
        return show(mu * th / nu <= exact("29/80")) and show(th <= exact("29/80") * nu / mu)


# ---------------------------------------------------------------- J. Round 3b: the split budget (section 6 of the markdown)


@theorem
def the_r_derivative_of_the_drift_part_has_no_nu():
    """g = nu^-1 [a^(T + tau o) - a^(T)]. d_r g = nu^-1 [a1 (T_r + tau_x T_r) - a0 T_r] with a1 = a^'(T + tau), a0 = a^'(T).
    The inverse chart gives T_r W^_x = nu. Then d_r g = (a1 (1 + tau_x) - a0)/W^_x: no nu^-1 is left."""
    nu, Wx, Tr, a1, a0, tx = (unknown(n) for n in ("nu", "Wx", "Tr", "a1", "a0", "tx"))
    with given(nu > 0, Wx > 0, Tr * Wx == nu):
        return show((a1 * (Tr + tx * Tr) - a0 * Tr) / nu == (a1 * (1 + tx) - a0) / Wx)


@theorem
def the_lambda_derivative_of_the_drift_part_sees_only_tau_lambda_and_b_lambda():
    """nu d_lam g = a1 (T_lam + tau_lam + tau_x T_lam) - a0 T_lam, and T_lam W^_x = -b^_lam (inverse chart).
    So nu d_lam g = a1 tau_lam - (b^_lam / W^_x)(a1 (1 + tau_x) - a0): only tau_lam and b^_lam appear."""
    Wx, Tl, a1, a0, tx, tl, bl = (unknown(n) for n in ("Wx", "Tl", "a1", "a0", "tx", "tl", "bl"))
    with given(Wx > 0, Tl * Wx == -bl):
        return show(a1 * (Tl + tl + tx * Tl) - a0 * Tl == a1 * tl - (bl / Wx) * (a1 * (1 + tx) - a0))


@theorem
def the_split_budget_gives_the_herman_threshold():
    """SPLIT: max over orders 1..4 of |D phi| <= A1 t4 + A2 (tl + be)/nu (t4 = ||tau^||_C4, tl = ||d_lam tau^||_C3, be = ||b^||_C5).
    If A1 t4 <= 29/160 and A2 (tl + be) <= (29/160) nu, the maximum is <= 29/80."""
    A1, A2, t4, tl, be, nu, D = (unknown(n) for n in ("A1", "A2", "t4", "tl", "be", "nu", "D"))
    ex = [A1 == 1, A2 == 4, t4 == 0, tl == 0, be == 0, nu == 1, D == 0]
    with given(A1 > 0, A2 >= 4, t4 >= 0, tl >= 0, be >= 0, nu > 0, nu <= 1, D >= 0, example=ex), given(
        D * nu <= A1 * t4 * nu + A2 * (tl + be),
        A1 * t4 <= exact("29/160"),
        A2 * (tl + be) <= exact("29/160") * nu,
        example=ex,
    ):
        return show(D * nu <= exact("29/80") * nu) and show(D <= exact("29/80")) and show(be <= nu / 20)


# ---------------------------------------------------------------- K. Flux zero below one quantum, in the t chart


@theorem
def the_flux_is_below_one_quantum_in_the_t_chart():
    """C = {t = c}, F(C) within |t - c| <= d D0. Symmetric difference of the lower regions has dt dlam area <= 2 d D0.
    Density 2 pi p^2 (1+e) with 1 + e <= 2: |flux| <= 8 pi p^2 d D0. Quantum 2 pi s / p. If 4 p^3 < s, d <= 1, D0 <= 1,
    then |flux| < quantum, so |w| < 1 and w = 0. No twist and no bound on phi is used. P stands for pi."""
    P, p, d, D0, s, fl = (unknown(n) for n in ("P", "p", "d", "D0", "s", "fl"))
    with given(P > 3, p > 0, p <= 1, d > 0, d <= 1, D0 >= 0, D0 <= 1, s > 0, 4 * p**3 < s, fl >= 0, fl <= 8 * P * p**2 * d * D0,
               example=[P == 4, p == exact("1/2"), d == 1, D0 == 1, s == 1, fl == 0]):
        return show(fl * p <= 8 * P * p**3 * d * D0) and show(8 * P * p**3 * d * D0 < 2 * P * s) and show(fl * p < 2 * P * s)


@theorem
def a_one_signed_increment_has_nonzero_flux():
    """If tau(., c) > 0 on the whole circle then F(C) lies in {t > c}; the region between has area A > 0 and density >= rho0 > 0,
    so the flux is >= rho0 A > 0. With flux zero this is impossible: tau(., c) has a zero. Same in the r chart for phi(., c)."""
    rho0, A, fl = unknown("rho0"), unknown("A"), unknown("fl")
    with given(rho0 > 0, A > 0, fl >= rho0 * A):
        return show(fl > 0)


@theorem
def a_periodic_function_with_a_zero_is_bounded_by_half_its_slope():
    """f(lam0) = 0, |f'| <= L, period 1: every lam is within 1/2 of lam0 + Z, so |f(lam)| <= L/2."""
    L, dist, f = unknown("L"), unknown("dist"), unknown("f")
    with given(L >= 0, dist >= 0, dist <= exact("1/2"), f >= 0, f <= L * dist):
        return show(f <= L / 2)


@theorem
def a_constant_drift_is_not_exact():
    """The model of section H (b^ = 0, tau^ = theta0 constant) has flux 2 pi p^2 d theta0 (area d theta0 per unit lam), not zero
    when theta0 > 0, and not a multiple of the quantum when 4 p^3 < s and theta0 <= 1. So the real map never has this form."""
    P, p, d, th, s = (unknown(n) for n in ("P", "p", "d", "th", "s"))
    with given(P > 3, p > 0, p <= 1, d > 0, d <= 1, th > 0, th <= 1, s > 0, 4 * p**3 < s):
        return show(2 * P * p**2 * d * th > 0) and show(2 * P * p**3 * d * th < 2 * P * s)


# ---------------------------------------------------------------- L. Interpolation: the x-derivatives of the drift


@theorem
def taylor_step_bounds_the_first_derivative():
    """TAY (shown by hand): f(x +- h) = f(x) +- h f'(x) + h^2 f''(xi)/2 gives h |f'(x)| <= 2 F0 + h^2 F2 / 2."""
    h, f1, F0, F2 = (unknown(n) for n in ("h", "f1", "F0", "F2"))
    with given(h > 0, f1 >= 0, F0 >= 0, F2 >= 0, h * f1 <= 2 * F0 + h**2 * F2 / 2):
        return show(f1 <= 2 * F0 / h + h * F2 / 2)


@theorem
def one_interpolation_step():
    """M_(k-1) <= c u^2, M_(k+1) <= K, h = u in (0,1]: M_k <= 2 M_(k-1)/h + h M_(k+1)/2 <= (2 c + K/2) u.
    With u = eps^(2^-k) this is M_k <= c_k eps^(2^-k), c_k = 2 c_(k-1) + K/2."""
    c, K, u, m1, m3, h = (unknown(n) for n in ("c", "K", "u", "m1", "m3", "h"))
    with given(c > 0, K > 0, u > 0, u <= 1, h == u, m1 >= 0, m3 >= 0, m1 <= c * u**2, m3 <= K):
        return show(2 * m1 / h + h * m3 / 2 <= (2 * c + K / 2) * u)


@theorem
def the_interpolation_constants():
    """c_0 = 1, c_k = 2 c_(k-1) + K/2: c_1..c_4 = 2 + K/2, 4 + 3K/2, 8 + 7K/2, 16 + 15K/2; their sum is 30 + 13 K."""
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
    """||tau^||_C4 <= sup + sum_k M_k + 26 tl <= 27 tl + (30 + 13 K) tl^(1/16) (sequences with a lam: 1+3+7+15 = 26).
    With v = tl^(1/16) <= 1: <= (57 + 13 K) v."""
    v, w, K = unknown("v"), unknown("w"), unknown("K")
    with given(v > 0, v <= 1, w >= 0, w <= v, K >= 0):
        return show(1 + 3 + 7 + 15 == 26) and show(v**16 <= v) and show(27 * v**16 + (30 + 13 * K) * w <= (57 + 13 * K) * v)


# ---------------------------------------------------------------- M. The nu budget on the lam-dependent part is necessary


@theorem
def a_kicked_twist_needs_its_kick_below_nu():
    """Exact model: kick x -> x + eps sin(2 pi lam), then twist lam -> lam + a^(x)/nu. In the chart
    phi = nu^-1 [a^(Y(r) + eps sin 2 pi(lam + gamma0 + r)) - a^(Y(r))], so at lam + gamma0 + r in Z,
    |d_lam phi| = 2 pi eps a^'(Y)/nu >= 2 pi eps mu/nu. (3.54) at 29/80 forces eps <= 29 nu/(160 pi mu). P stands for pi."""
    P, eps, mu, nu, D = (unknown(n) for n in ("P", "eps", "mu", "nu", "D"))
    with given(P > 3, eps > 0, mu > 0, nu > 0, D * nu >= 2 * P * eps * mu, D <= exact("29/80")):
        return show(2 * P * eps * mu <= exact("29/80") * nu) and show(eps <= exact("29/160") * nu / (P * mu))


@theorem
def a_lambda_wave_in_the_twist_needs_its_size_below_nu():
    """W^ = a^(x) + b0 sin(2 pi lam), tau^ = 0: phi = nu^-1 b0 [sin 2 pi(lam + gamma0 + r) - sin 2 pi lam]. At r = 1/2 - gamma0
    (in A_1 since 3/5 < gamma0 < 7/10) and lam = 0: |d_lam phi| = 2 pi b0 |cos(pi) - cos(0)|/nu = 4 pi b0/nu. So b0 <= 29 nu/(320 pi)."""
    P, b0, nu, D = (unknown(n) for n in ("P", "b0", "nu", "D"))
    g = unknown("g")
    with given(g > exact("3/5"), g < exact("7/10")):
        inA = show(exact("1/2") - g >= -1) and show(exact("1/2") - g <= 1)
    with given(P > 3, b0 > 0, nu > 0, D * nu == 2 * P * b0 * 2, D <= exact("29/80"),
               example=[P == 4, b0 == exact("1/1000"), nu == 1, D == exact("16/1000")]):
        nec = show(4 * P * b0 <= exact("29/80") * nu) and show(b0 <= exact("29/320") * nu / P)
    return inA and nec


# ---------------------------------------------------------------- N. The split supply and p0


@theorem
def the_single_budget_constant_covers_both_halves():
    """Y = 29/(160 A1 (57 + 13K)) <= 1 (A1 >= 1), Z = Y^16 <= Y, eps* = min(29/(160 A2), Z). If tl + be <= eps* nu and nu <= 1 then
    A2 (tl + be) <= (29/160) nu, and the interpolation run with u_k = Y^(16/2^k) gives ||tau^||_C4 = t4 <= 27 tl + (30 + 13K) Y
    <= (57 + 13 K) Y, so A1 t4 <= 29/160. No root of tl is taken."""
    A1, A2, K, tl, be, nu, es, Y, Z, t4 = (unknown(n) for n in ("A1", "A2", "K", "tl", "be", "nu", "es", "Y", "Z", "t4"))
    with given(Y > 0, Y <= 1):
        z = show(Y**16 <= Y)
    y0 = exact(29) / (160 * 57)
    ex = [A1 == 1, A2 == 4, K == 0, tl == 0, be == 0, nu == 1, es == y0**16, Y == y0, Z == y0**16, t4 == 0]
    with given(A1 >= 1, A2 >= 4, K >= 0, tl >= 0, be >= 0, nu > 0, nu <= 1, es > 0, Y > 0, Y <= 1, Z > 0, Z <= Y, t4 >= 0, example=ex), given(
        Y * (160 * A1 * (57 + 13 * K)) == 29,
        es * 160 * A2 <= 29,
        es <= Z,
        tl + be <= es * nu,
        t4 <= 27 * tl + (30 + 13 * K) * Y,
        example=ex,
    ):
        return (
            z
            and show(A2 * (tl + be) <= exact("29/160") * nu)
            and show(tl <= Z)
            and show(tl <= Y)
            and show(t4 <= (57 + 13 * K) * Y)
            and show(A1 * t4 <= exact("29/160"))
        )


# ---------------------------------------------------------------- I. Named sorries


@theorem
def scaled_chain_is_the_d_equals_one_chain():
    """(SC) h43 sections 3-4 and the c4 leaf, read in the variables x = t/d, W^ = d^(3/2) W, tau^ = tau/d, with nu = p^3 d^(3/2) in place of p^3."""
    return sorry(
        "SC: the proofs of h43 sec 3-4 and r3-k6-c4 use p only through p^3 (inverse chart) and one prefactor p^-3 (phi); "
        "scaled form is that proof with p^3 -> nu, [2d,5d] -> [2,5]. Read, not rewritten line by line"
    )


@theorem
def herman_theorem_a2_pair():
    """(H) Herman, c1 = 5.8, C2 = 0.081: absolute constants; theorem not proved here."""
    return sorry("Herman Asterisque 144 VII 11.3, 11.11 A.2: proof not read (as in r3-k6-herman-constants-rewrite)")


@theorem
def exponential_beats_powers():
    """(EXP) e^u >= u^(k+1)/(k+1)! for u >= 0 (every term of the series is nonnegative)."""
    return sorry("EXP: e^u >= u^(k+1)/(k+1)!, textbook, series with nonnegative terms")


@theorem
def flux_zero_by_quantisation_joins():
    """(FZQ) c(F;C) = -2 pi |l| w(C), w integer, |l| = s/p; F preserves 2 pi p^2 (1+e) dt^dlam with 0 < 1+e <= 2 on the band;
    flux independent of the essential loop; the region between C and F(C) lies in U. Quoted from r3-k6-herman-flux-zero-slice
    and r2-g4-exactness-period-join; plus Jordan and Stokes on the annulus (textbook)."""
    return sorry("FZQ: defect identity, quantum 2 pi s/p, density 2 pi p^2 (1+e) with 0 < 1+e <= 2 uniformly in d, U contains the band; quoted")


@theorem
def split_composition_bounds():
    """(SPLIT) ||d_r g||_C3 <= A1' ||tau^||_C4, nu ||d_lam g||_C3 <= A2' (tl + ||tau^||_C4 be), ||h2||_C4 <= A2' be/nu, with A1', A2'
    explicit polynomials in (M^, 1/mu^) of the shape of r3-k6-herman-c4-estimates-explicit (composition 169 (1+M)^4, Leibniz)."""
    return sorry("SPLIT: composition and Leibniz bounds applied to H1, H2 (identities checked above) and to h2; hand, as in the c4 leaf")


@theorem
def the_scaled_drift_is_bounded_in_c5():
    """(RD5) sup |d_x^k tau^| <= K for k = 1..5, and sup |tau^| <= 1, uniformly in d on the range. Bounded, not small."""
    return sorry("RD5: scaled drift bounded in C^5 uniformly in d (relative drift in derivative form); not extracted from notes 184-185")


@theorem
def the_normal_form_supplies_the_scaled_budget():
    """(SUP_lam) Only the lam-dependent part: tl = ||d_lam tau^||_C3 and be = ||b^||_C5 (b^ the lam-mean-free part of W^, graph
    error included) obey tl + be <= C_R (p d)^-B exp(-b0/p^3) on the stated d-range. The lam-mean of the drift is not in it
    (section 6 of the markdown). This is what notes 184-185 must supply; not shown."""
    return sorry(
        "SUP_lam: lam-dependent part of the scaled return map (d_lam tau^ in C^3, mean-free b^ in C^5, graph error included) "
        "<= C_R (p d)^-B exp(-b0/p^3); open (S4 of ROUND2 G6c). b0, B, C_R are not extracted from the notes"
    )


@theorem
def the_lemma_r3_k6_herman_d_uniformity():
    return (
        the_twist_profile_is_homogeneous_of_degree_minus_three_halves()
        and the_derivative_of_the_scaled_profile_is_d_free()
        and the_lifted_increment_is_the_scaled_one_over_nu()
        and the_inverse_chart_gains_nu_per_derivative_in_scaled_form()
        and the_window_fits_exactly_when_nu_is_below_mu_over_eight()
        and the_window_in_t_is_p_cubed_d_to_the_five_halves_over_mu_hat()
        and p_cubed_much_larger_than_d_does_not_break_the_window()
        and the_twist_constants_in_the_scaled_band()
        and the_phi_bound_has_one_power_of_nu_inverse()
        and the_smallness_of_the_phi_bound_forces_the_side_conditions()
        and fixed_d_p0_closes_with_n_equal_four()
        and fixed_d_p0_is_not_a_function_of_d_only_through_nu()
        and power_law_exponent_of_p_in_the_budget()
        and the_budget_can_be_met_iff_s_times_b1_is_below_one()
        and power_law_p0_when_the_exponent_is_at_least_one()
        and the_chi_clock_example_is_not_covered_at_s_equal_one()
        and the_lambda_clock_example_is_covered_for_every_s()
        and a_twist_error_p4_over_d_covers_only_s_below_four()
        and a_twist_error_p4_over_d_fails_on_the_exponential_range()
        and the_exponential_budget_exponent()
        and the_exponential_budget_p0_for_k_equal_three()
        and the_condition_of_h64_implies_the_condition_here()
        and a_constant_drift_makes_phi_of_order_theta_over_nu()
        and scaled_chain_is_the_d_equals_one_chain()
        and herman_theorem_a2_pair()
        and exponential_beats_powers()
        and the_normal_form_supplies_the_scaled_budget()
        and the_r_derivative_of_the_drift_part_has_no_nu()
        and the_lambda_derivative_of_the_drift_part_sees_only_tau_lambda_and_b_lambda()
        and the_split_budget_gives_the_herman_threshold()
        and the_flux_is_below_one_quantum_in_the_t_chart()
        and a_one_signed_increment_has_nonzero_flux()
        and a_periodic_function_with_a_zero_is_bounded_by_half_its_slope()
        and a_constant_drift_is_not_exact()
        and taylor_step_bounds_the_first_derivative()
        and one_interpolation_step()
        and the_interpolation_constants()
        and the_c4_norm_of_the_drift_is_slaved_to_theta_lambda()
        and a_kicked_twist_needs_its_kick_below_nu()
        and a_lambda_wave_in_the_twist_needs_its_size_below_nu()
        and the_single_budget_constant_covers_both_halves()
        and flux_zero_by_quantisation_joins()
        and split_composition_bounds()
        and the_scaled_drift_is_bounded_in_c5()
    )
