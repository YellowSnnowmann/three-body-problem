"""Scalar checks for lemma r2-g2-corrected-interface-contract (see the .md beside this file).  Second attack.

Joins by reading or by hand, not checked here:
  J1  Facts of h41-section-chart-uniform section 3 (H1, R >= 1/(8p^2), H >= sqrt(K)/(2p), |V| <= 4 sqrt(K) p, the force
      and tide bounds, |Omega| <= C p^3, rho|B - B0| <= C_B p^6, chi_1 <= 4 pi) and of r2-g2-arc-field-bounds-chi-clock
      (A' = -T x h + V x h'/K, 1/R = K(1 + A.N)/H^2, 1 - e^2 = -2 B H^2/K^2, its claims (ii), (iii) given its CH).
  J2  The shapes of the downstream hypotheses (h41 graph transform, h42, h43), as their leaves state them.
  J3  Readings of note 183 (Delta = 2 pi a0 p^3, equation (5)) and note 184 section 3 (slow eigenvalues
      1 +- Delta p^2 (sqrt(Lambda) e(t) + o(1)), eigenbasis smooth in e up to e = 1, y = displacement/p^12).
  J4  The hand proofs of the md: (C0) in section 3, lemma CL_W in section 4, sections 5.1 to 5.3.
Named sorries (listed by --sorries): S4a, NF_slow, NF_freq, KAPPA_o1, REM_C8.
This file checks scalar algebra only.  It proves no dynamics.  No float run.
"""

from chemlean import *


@theorem
def omega_zero_times_d_to_the_three_halves_is_a_function_of_s_alone():
    """Omega0^2 * 8 t^3 = K^2 rho^3 (J1).  Put t = d s and W = Omega0 * d^(3/2), D = d^(3/2), D^2 = d^3.
    Then W^2 * 8 s^3 = K^2 rho^3: no d is left.  So Omega0(t) = d^(-3/2) w(s) exactly, with w mass-only."""
    O, W, D, d, s, t, K, rho = (unknown(n) for n in ("O", "W", "D", "d", "s", "t", "K", "rho"))
    with given(
        d > 0, s > 0, t == d * s, D > 0, D * D == d**3, W == O * D, O > 0, K > 0, rho > 0, O * O * 8 * t**3 == K * K * rho**3,
        example=[d == 1, s == 1, t == 1, D == 1, W == 1, O == 1, K == 1, rho == 2],
    ):
        return show(W * W * 8 * s**3 == K * K * rho**3)


@theorem
def the_energy_offset_moves_the_working_band_to_the_wider_band():
    """t' is the action coordinate, e = (E+1/2)/p^2 with |e| <= d, and t_B = t' - e (J3).
    On the working band 2d <= t' <= 5d this gives d <= t_B <= 6d, the band of the section."""
    tp, e, tB, d = (unknown(n) for n in ("tp", "e", "tB", "d"))
    with given(d > 0, 2 * d <= tp, tp <= 5 * d, -d <= e, e <= d, tB == tp - e, example=[d == 1, tp == 3, e == 0, tB == 3]):
        return show(tB >= d) and show(tB <= 6 * d)


@theorem
def the_t_derivative_of_omega_zero_is_between_d_to_the_minus_five_halves_bounds():
    """Op = |dOmega0/dt| = 3 Omega0/(2 t), so Op^2 * 32 t^5 = 9 K^2 rho^3.
    On d <= t <= 6 d:   9 K^2 rho^3 <= Op^2 * 32 * 7776 d^5   and   Op^2 * 32 d^5 <= 9 K^2 rho^3."""
    O, Op, t, d, K, rho = (unknown(n) for n in ("O", "Op", "t", "d", "K", "rho"))
    with given(
        d > 0, t >= d, t <= 6 * d, O > 0, Op > 0, K > 0, rho > 0, O * O * 8 * t**3 == K * K * rho**3, 2 * t * Op == 3 * O,
        example=[d == 1, t == 1, O == 1, Op == 3 / 2, K == 1, rho == 2],
    ):
        e1 = Op * Op * 32 * t**5 == 9 * K * K * rho**3
        return show(e1) and show(t**5 <= 7776 * d**5) and show(t**5 >= d**5)


@theorem
def the_old_upper_constant_with_two_d_fails_when_t_equals_d():
    """h43 takes M_d^2 * 32 (2d)^5 = 9 K^2 rho^3.  If t_B = d is allowed (offset e = d), the true Op there has
    Op^2 * 32 d^5 = 9 K^2 rho^3, so Op^2 = 32 M_d^2 > M_d^2: M_d is too small by the factor 2^(5/2).
    Written with Q = M_d^2 and P = Op^2."""
    P, Q, K, rho, d = (unknown(n) for n in ("P", "Q", "K", "rho", "d"))
    with given(
        d > 0, K > 0, rho > 0, Q > 0, P > 0, Q * 32 * (2 * d) ** 5 == 9 * K * K * rho**3, P * 32 * d**5 == 9 * K * K * rho**3,
        example=[d == 1, K == 1, rho == 2, Q == exact("9/128"), P == exact("9/4")],
    ):
        return show(P == 32 * Q) and show(P > Q)


@theorem
def the_shear_of_the_lambda_shift_in_T_is_of_order_p_nine_times_d_to_the_minus_five_halves():
    """T = t/p^12, lambda shift = p^-3 Omega0(t).  d(shift)/dT = p^12 p^-3 Omega0'(t) = p^9 Op, and
    Op^2 * 32 d^5 <= 9 K^2 rho^3 for t >= d.  So Sh^2 * 32 d^5 <= 9 K^2 rho^3 p^18: the 'C' of A2 is
    of size d^(-5/2) (K, rho mass-only).  Cs here is the best constant."""
    Op, Sh, p, d, K, rho = (unknown(n) for n in ("Op", "Sh", "p", "d", "K", "rho"))
    with given(p > 0, d > 0, K > 0, rho > 0, Op > 0, Sh == p**9 * Op, Op * Op * 32 * d**5 <= 9 * K * K * rho**3):
        return show(Sh * Sh * 32 * d**5 <= 9 * K * K * rho**3 * p**18)


@theorem
def the_graph_transform_smallness_asks_for_p_to_the_eighth_below_d_to_the_fifth():
    """A6 asks C p^9 <= kappa p^5 / 2, that is C p^4 <= kappa/2.  With C = Cs, 32 d^5 Cs^2 = 9 K^2 rho^3:
    4 Cs^2 p^8 <= kappa^2 gives 9 K^2 rho^3 p^8 <= 8 kappa^2 d^5.  So p0 of the graph transform is of order
    d^(5/8) kappa^(1/4), more demanding than the d^(1/4) of (B) for small d."""
    Cs, p, kap, d, K, rho = (unknown(n) for n in ("Cs", "p", "kap", "d", "K", "rho"))
    with given(Cs > 0, p > 0, kap > 0, d > 0, K > 0, rho > 0, 32 * d**5 * Cs * Cs == 9 * K * K * rho**3, 4 * Cs * Cs * p**8 <= kap * kap, example=[d == 1, K == 1, rho == 2, Cs == exact("3/2"), p == 1, kap == 3]):
        s1 = 9 * K * K * rho**3 * p**8 == 32 * d**5 * Cs * Cs * p**8
        return show(s1) and show(32 * d**5 * Cs * Cs * p**8 <= 8 * kap * kap * d**5) and show(9 * K * K * rho**3 * p**8 <= 8 * kap * kap * d**5)


@theorem
def the_closing_step_of_A6_from_the_squared_condition():
    """(Cs p^4)^2 <= kappa^2/4 and both sides positive give Cs p^4 <= kappa/2, then Cs p^9 <= kappa p^5/2."""
    Cs, p, kap = (unknown(n) for n in ("Cs", "p", "kap"))
    with given(Cs > 0, p > 0, kap > 0, 4 * Cs * Cs * p**8 <= kap * kap, example=[Cs == 1, p == 1, kap == 3]):
        return show(2 * Cs * p**4 <= kap) and show(2 * Cs * p**9 <= kap * p**5)


@theorem
def the_p_range_of_the_return_makes_the_T_scaling_free_of_d():
    """(B): p^4 <= c^4 d with c <= 1, d <= 1.  Then p^12 = (p^4)^3 <= d^3 <= d, and p^24 <= d^2.
    So a function with d^-1 per t-derivative (natural scale) has T-derivatives p^(12k) d^(-k) <= 1."""
    p, c, d = (unknown(n) for n in ("p", "c", "d"))
    with given(p > 0, c > 0, c <= 1, d > 0, d <= 1, p**4 <= c**4 * d):
        return show(p**12 <= d**3) and show(d**3 <= d)


@theorem
def the_crude_drift_of_the_binding_gives_relative_error_p_to_the_fourth_over_d():
    """rho |B - B0| <= Cb p^6 (h41-section-chart-uniform section 3) and -rho B0 >= d p^2.
    Then the relative change of the binding is at most Cb p^4 / d.  Omega0 ~ (-B)^(-3/2), so the Kepler
    return time inherits a relative error of this size from the drift alone (the C0 sorry below)."""
    Cb, p, d, dB, B0 = (unknown(n) for n in ("Cb", "p", "d", "dB", "B0"))
    with given(Cb > 0, p > 0, d > 0, dB >= 0, dB <= Cb * p**6, B0 >= d * p * p):
        return show(dB * d <= Cb * p**4 * (d * p * p)) and show(dB * d <= Cb * p**4 * B0)


@theorem
def the_s_chart_gains_d_per_s_derivative_and_loses_d_once_forward():
    """t = d s.  d^k/ds^k f(d s) = d^k f^(k).  For 0 < d <= 1 and k >= 1: d^2 <= d.  The forward map s = t/d has
    k-th derivative d^-1 (1 only for k = 1 and 0 for k >= 2, in the s component), never d^-k."""
    d = unknown("d")
    with given(d > 0, d <= 1):
        return show(d * d <= d) and show(d**3 <= d * d)


@theorem
def kepler_period_times_p_cubed_is_two_pi_omega_zero_exactly():
    """Kepler period T0 = (H^3/K^2) P (1-e^2)^(-3/2), P = 2 pi, with 1-e^2 = -2 B H^2/K^2 and -B = p^2 t/rho, so
    (1-e^2) rho K^2 = 2 p^2 t H^2.  Cleared of roots: T0^2 (1-e^2)^3 K^4 = H^6 P^2.  With Omega0^2 8 t^3 = K^2 rho^3 this
    gives (p^3 T0)^2 = P^2 Omega0^2: the Kepler period is 2 pi p^-3 Omega0(t_B) exactly, and H drops out."""
    T0, K, H, P, p, t, rho, O = (unknown(n) for n in ("T0", "K", "H", "P", "p", "t", "rho", "O"))
    with given(
        K > 0, H > 0, P > 0, p > 0, t > 0, rho > 0, O > 0, T0 > 0,
        T0 * T0 * (2 * p * p * t * H * H) ** 3 * K**4 == H**6 * P * P * (rho * K * K) ** 3,
        O * O * 8 * t**3 == K * K * rho**3,
        example=[K == 1, H == 1, P == 1, p == 1, t == 1, rho == 2, O == 1, T0 == 1],
    ):
        s1 = T0 * T0 * 8 * p**6 * t**3 == K * K * P * P * rho**3
        s2 = p**6 * T0 * T0 * 8 * t**3 == P * P * O * O * 8 * t**3
        return show(s1) and show(s2) and show(p**6 * T0 * T0 == P * P * O * O)


@theorem
def the_eccentricity_stays_above_a_half_on_the_arc():
    """1-e^2 = -2 B H^2/K^2 with -rho B <= 7 d p^2, H^2 p^2 <= 8K/7, 24 d <= rho K: 1 - e^2 <= 16 d/(rho K) <= 2/3."""
    Q, B, H, K, rho, d, p = (unknown(n) for n in ("Q", "B", "H", "K", "rho", "d", "p"))
    with given(
        K > 0, rho > 0, d > 0, p > 0, H > 0, B < 0, Q * K * K == -2 * B * H * H, -B * rho <= 7 * d * p * p,
        7 * H * H * p * p <= 8 * K, 24 * d <= rho * K,
        example=[K == 1, rho == 24, d == 1, p == 1, H == 1, B == exact("-1/24"), Q == exact("1/12")],
    ):
        m = rho * K
        s3 = (2 - 3 * Q) * m >= 0
        return show(Q * m <= 16 * d) and show(s3) and show(2 - 3 * Q >= 0, using=[s3])


@theorem
def mean_anomaly_slope_in_true_anomaly_is_at_most_two_to_three_halves_over_root_delta():
    """dM/dnu = (1-e^2)^(3/2)/u^2 with u >= delta = 1-e and 1-e^2 = delta (1+e) <= 2 delta.
    Squared and cleared: (1-e^2)^3 delta <= 8 u^4, that is dM/dnu <= 2^(3/2) delta^(-1/2)."""
    e, dl, u, Q = (unknown(n) for n in ("e", "dl", "u", "Q"))
    with given(
        e > 0, e < 1, dl == 1 - e, u >= dl, Q == 1 - e * e,
        example=[e == exact("1/2"), dl == exact("1/2"), u == 1, Q == exact("3/4")],
    ):
        s0 = Q == dl * (1 + e)
        s1 = 2 * dl - Q >= 0
        s2 = 4 * dl * dl - Q * Q >= 0
        s3 = 8 * dl**3 - Q**3 >= 0
        s4 = u * u - dl * dl >= 0
        s5 = u**4 - dl**4 >= 0
        s6 = 8 * dl**4 - Q**3 * dl >= 0
        return (
            show(s0)
            and show(s1, using=[s0])
            and show(s2, using=[s1, (2 * dl - Q) * (2 * dl + Q)])
            and show(s3, using=[s1, s2])
            and show(s4, using=[(u - dl) * (u + dl)])
            and show(s5, using=[s4, (u * u - dl * dl) * (u * u + dl * dl)])
            and show(s6, using=[s3])
            and show(Q**3 * dl <= 8 * u**4, using=[s5, s6])
        )


@theorem
def eccentricity_slope_of_mean_anomaly_is_at_most_ten_pi_over_delta():
    """|dM/de| <= 6 pi e/(1-e^2) + 4 pi/delta (hand integral, md section 3), with 1-e^2 >= delta and e <= 1.
    Written with P = pi and cleared of denominators: 6 P e delta + 4 P Q <= 10 P Q."""
    e, dl, Q, P = (unknown(n) for n in ("e", "dl", "Q", "P"))
    with given(
        e > 0, e < 1, dl == 1 - e, Q == 1 - e * e, P > 0,
        example=[e == exact("1/2"), dl == exact("1/2"), Q == exact("3/4"), P == 3],
    ):
        return show(Q >= dl) and show(6 * P * e * dl + 4 * P * Q <= 10 * P * Q)


@theorem
def a_relative_error_with_a_small_slope_closes():
    """|x - P| <= a + b x with 0 <= b <= 1/2, x > 0 (x = n0 T, P = 2 pi) gives x <= 2 (P + a) and
    |x - P| <= a + 2 b (P + a)."""
    x, P, a, b = (unknown(n) for n in ("x", "P", "a", "b"))
    with given(
        x > 0, P > 0, a >= 0, b >= 0, 2 * b <= 1, x - P <= a + b * x, P - x <= a + b * x,
        example=[x == 1, P == 1, a == 0, b == 0],
    ):
        return show(x <= 2 * (P + a)) and show(x - P <= a + 2 * b * (P + a)) and show(P - x <= a + 2 * b * (P + a))


@theorem
def the_frame_term_is_below_p_when_p_to_the_fourth_is_below_d():
    """(p^3 d^(-1/2))^2 = p^6/d <= p^2 iff p^4 <= d."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, d > 0, p**4 <= d, example=[p == exact("1/2"), d == 1]):
        return show(p**6 <= p * p * d)


@theorem
def one_scale_w_dominates_every_derivative_of_the_frequency():
    """Om_j <= c X Y^(2+j) with X = p^-3 >= 1, Y = 1/d >= 1.  Put W = c X Y^3, c >= 1.  Then Om_1 <= W, and the step
    Om_j <= W^j  ==>  Om_(j+1) = Om_j Y <= W^(j+1) holds because W >= Y.  Here Wj stands for W^j."""
    c, X, Y, W, Om, Wj = (unknown(n) for n in ("c", "X", "Y", "W", "Om", "Wj"))
    with given(
        c >= 1, X >= 1, Y >= 1, W == c * X * Y**3, Om >= 0, Om <= Wj,
        example=[c == 1, X == 1, Y == 1, W == 1, Om == 1, Wj == 1],
    ):
        return show(W >= Y) and show(Om * Y <= Wj * W)


@theorem
def the_rescaled_perturbation_is_w_times_eps():
    """In b~ = W b the b~-row of Z is W Z_b, and a j-th b~-derivative of it is W^(1-j) times a j-th b-derivative.
    For W >= 1 and j >= 0 this is at most W eps.  The step: Wm = W^-j <= 1 gives W Wm eps <= W eps."""
    W, Wm, eps = (unknown(n) for n in ("W", "Wm", "eps"))
    with given(W >= 1, Wm > 0, Wm <= 1, eps >= 0):
        return show(W * Wm * eps <= W * eps)


@theorem
def the_comparison_bookkeeping_gives_slope_beta1_and_offset_plus_27():
    """||difference||_C8 <= C W^9 eps with W = C p^-3 d^-3 and eps = C_n d^-(beta0 + beta1 n) p^n.
    Exponent of p: n - 27.  Exponent of 1/d: 27 + beta0 + beta1 n.  With n = N + 27 they are N and b0 + b1 N,
    b1 = beta1, b0 = beta0 + 27 beta1 + 27."""
    n, N, b0, b1, be0, be1 = (unknown(x) for x in ("n", "N", "b0", "b1", "be0", "be1"))
    with given(n == N + 27, b1 == be1, b0 == be0 + 27 * be1 + 27):
        return show(n - 27 == N) and show(27 + be0 + be1 * n == b0 + b1 * N)


@theorem
def each_further_scaled_derivative_of_the_lambda_shift_is_smaller():
    """In (lambda, T, y), T = t/p^12, y = displacement/p^12, a j-th (T, y)-derivative of the lambda shift is p^(12 j)
    times a j-th (t, z)-derivative, at most p^(12 j) p^-3 c d^-(2+j).  From j to j+1 the bound is multiplied by
    q/d with q = p^12, at most 1 when p^12 <= d.  So the order-1 term p^9 c d^-3 dominates."""
    term, q, d = (unknown(n) for n in ("term", "q", "d"))
    with given(term >= 0, q > 0, d > 0, q <= d):
        return show(term * q <= term * d)


@theorem
def the_band_keeps_the_outer_eccentricity_above_a_fixed_number():
    """e(t)^2 = 1 - 2t/(rho K) on t <= 7d with 24 d <= rho K gives e^2 >= 5/12 (so e >= 0.64): the slow eigenvalue
    rate 2 pi a0 sqrt(Lambda) e p^5 of notes 183 (5) and 184 has a d-free lower bound.  Written e2 rho K = rho K - 2t."""
    e2, t, d, rho, K = (unknown(n) for n in ("e2", "t", "d", "rho", "K"))
    with given(
        rho > 0, K > 0, d > 0, t >= 0, t <= 7 * d, 24 * d <= rho * K, e2 * rho * K == rho * K - 2 * t,
        example=[rho == 24, K == 1, d == 1, t == 0, e2 == 1],
    ):
        return show(12 * e2 * rho * K >= 5 * rho * K) and show(12 * e2 >= 5)


@theorem
def joins_of_the_remaining_steps():
    """The steps that are not shown, named so --sorries lists them."""
    return sorry(
        "S4a: the normal form of note 183 has, on a neighbourhood of the whole arc, in (lambda, theta, t, z) and the chi clock, a remainder Z with real C^9 norm at most C_n d^-(beta0 + beta1 n) p^n, and a near-identity chart change with the same kind of constants (inherited from h41-section-chart-uniform)"
    ) and sorry(
        "NF_slow: the lambda-free slow part X_b of the normal-form field has |D^j X_b| <= M_j, mass-only, for 1 <= j <= 9 on that neighbourhood, for p <= c d^(b_s); the leading averaged part is claim (ii) of r2-g2-arc-field-bounds-chi-clock, given its CH"
    ) and sorry(
        "NF_freq: the normal-form lambda-rate omega has |D^j omega| <= C_j p^-3 d^-(2+j) for 1 <= j <= 9 on that neighbourhood; the Kepler part is claim (iii) of r2-g2-arc-field-bounds-chi-clock, given its CH"
    ) and sorry(
        "KAPPA_o1: the o(1) terms in the slow eigenvalues 1 +- Delta p^2 (sqrt(Lambda) e(t) + o(1)) and in the eigenbasis of note 184 section 3 are at most C d^-(B_o) p^(a_o), a_o > 0, in C^6(t) on the band"
    ) and sorry(
        "REM_C8: |p^3 T - 2 pi Omega0(t_B)| in C^8(t) on the band is at most C d^-(B_R) p^(a_R), a_R > 0; the C^0 part is (C0), proved by hand in the md"
    )
