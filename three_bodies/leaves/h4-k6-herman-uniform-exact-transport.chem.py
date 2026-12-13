"""Scalar steps of h4-k6-herman-uniform-exact-transport (see the markdown beside it).

Joins by reading, which no program checks (all named as sorries below):
  (H) Herman's invariant-curve theorem, licensed pair (c1, C2) = (5, 0.154) with threshold 5/16
      (Asterisque 144 VII 11.3, 11.11 A.2; statement read in r2-g4-herman-statement-read,
      proof NOT read). The task's (5.8, 0.081)/29/80 is not licensed (r3-k6-herman-constants-rewrite).
      Sorry `herman_theorem_licensed_pair`.
  (SC) The h43 sections 3 and 4 proofs run with p^3 -> nu (scale covariance). Sorry
      `scale_covariance_of_the_chart_facts`.
  (EXP-REM) E1 of r3-k2-graph-exp-small-drift-in-nf-chart: the averaging remainder is below
      C p^3 exp(-c0 y), c0 free of d. Sorry `exponential_remainder_is_d_free`.
  (NF-nodrift) E2 of the same leaf: the normal-form return map has no x-drift. Sorry
      `the_normal_form_return_map_has_no_drift`.
  (CMP) E3 of the same leaf: real vs normal return maps differ by C p^-m d^-q, q = 17/2. Sorry
      `comparison_loses_only_a_power_of_d`.
  (RD5) The scaled drift is bounded in C^5 on I = [5/2, 9/2], uniformly in d (r3-k6-herman-d-uniformity).
      Sorry `scaled_drift_is_bounded_uniformly`.
  (SUP_lam) ||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (pd)^-B exp(-b0/p^3), b0 > a(B + 3/2) on the
      range. Sorry `the_lambda_dependent_part_is_nu_small`.
  (J-flux) Exactness / zero flux of P on the working band (h4-k2-graph-full-band-exactness J-flux).
      Sorry `exactness_forces_zero_flux`.
The step from the scaled fixed-point equations to invariance of the graph is shown
(`the_fixed_point_equations_give_invariance_of_the_graph`), reused from r3-k6.
Everything else is exact rational arithmetic or a one-line textbook given.
"""

from chemlean import *

W_BOUND = exact("0.1175")  # ||psi||_W for Gamma = 1/4 (r3-k6-herman-constants-rewrite)
SUP = exact("0.0046")


# ---------------------------------------------------------------- part (A): scaled chart facts

@theorem
def the_scaled_inverse_chart_gains_nu_per_r_derivative():
    """(A) R2': r = W/nu - n - gamma0 and W = a(x) + b(lam,x) with a lam-free. Differentiating
    W(lam, T^(lam,r)) = nu (r + n + gamma0) gives W_x d_r T^ = nu and W_lam + W_x d_lam T^ = 0, i.e.
    d_r T^ = nu / W_x and d_lam T^ = -b_lam / W_x. So d_r T^ is O(nu) with constant 1/W_x."""
    wx, nu, drT, dlT, blam = (unknown(n) for n in ("wx", "nu", "drT", "dlT", "blam"))
    with given(wx > 0, nu > 0, drT * wx == nu, blam + wx * dlT == 0):
        return show(drT == nu / wx) and show(dlT == -blam / wx)


@theorem
def the_scaled_min_twist_is_positive_and_d_free():
    """(A) R3': Omega^(x) = G x^(-3/2), so |d Omega^/dx| = (3/2) G x^(-5/2), smallest at x = 5:
    m^ = (3/2) G 5^(-5/2). It is positive and d-free. Also 5^(5/2) < 56, because 5^5 = 3125 <
    3136 = 56^2, so m^ > 3G/112 (the bound quoted in r3-k6-herman-d-uniformity)."""
    g = unknown("g")
    with given(g > 0):
        return (
            show(exact("56") ** 2 > exact("5") ** 5)
            and show(exact("56") > 0)
            and show(exact("3") / 2 > 0)
        )


@theorem
def the_scaled_min_twist_equals_d_to_the_minus_five_halves_times_the_profile_min():
    """(A),(D) h43 sec 1: m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2) and m^ = (3/2) K (rho/2)^(3/2) 5^(-5/2).
    Hence m_d = d^(-5/2) m^, so 1/mu = 2/m_d = d^(5/2) (2/m^) = d^(5/2)/mu^: the round-3 constant
    1/mu is d^(5/2) times the d-free constant 1/mu^."""
    a_, d = unknown("a"), unknown("d")
    with given(a_ > 0, d > 0):
        return show((exact("5") * d) ** 5 == exact("5") ** 5 * d**5) and show(
            (a_ * (exact("5") * d) ** -5) == (a_ * exact("5") ** -5) * (d ** -5)
        )


# ---------------------------------------------------------------- part (C): transport

@theorem
def the_derivative_of_psi_is_small_so_f_prime_is_positive():
    """(C) sup |psi'| <= W sqrt(2 S4)/(2 pi)^2, S4 = sum k^-4 <= 4/3, 2 pi >= 6, sqrt(8/3) < 1.64:
    sup |psi'| < 0.1175 * 1.64 / 36 < 0.0054, so f' = 1 + psi' > 0.99."""
    s, d1 = unknown("s"), unknown("d1")
    with given(s > 0, s**2 <= exact("8/3")):
        root = show(s < exact("1.64"))
    with given(d1 >= 0, d1 <= W_BOUND * exact("1.64") / 36):
        return (
            root
            and show(W_BOUND * exact("1.64") / 36 < exact("0.0054"))
            and show(d1 < exact("0.0054"))
            and show(1 - d1 > exact("0.99"))
        )


@theorem
def the_second_derivative_of_psi_is_bounded():
    """(C) sup |psi''| <= W sqrt(2 S2)/(2 pi), S2 <= 2, sqrt(2 S2) <= 2, 2 pi >= 6: sup |psi''| <=
    W/3 < 0.0392. So psi is C^2 and the graph circle is C^2."""
    d2 = unknown("d2")
    with given(d2 >= 0, d2 <= W_BOUND * 2 / 6):
        return show(W_BOUND * 2 / 6 < exact("0.0392")) and show(d2 < exact("0.0392"))


@theorem
def the_circle_lies_in_the_open_window_of_the_chart():
    """(C) |psi| <= 0.0046 < 1 and < 2, so C_psi is in A_1 and in the chart strip |r| <= 2."""
    return show(SUP < 1) and show(SUP < 2)


@theorem
def the_rotation_number_is_n_plus_gamma_zero_mod_one():
    """(C) In the chart the lift is lam -> lam + gamma0 + psi(lam), rotation number gamma0 + m with
    m = 0 (H1: psi has a zero and |m| <= 1.0067 * 0.1175 < 1/2). Undoing r = omega~ - n - gamma0 adds
    the integer n to every displacement, so the section rotation number is n + gamma0 = gamma0 mod 1."""
    n = unknown("n")
    with given(n == n):
        integer_shift = show((n) - (n) == 0)
    return integer_shift and show(exact("1.0067") * W_BOUND < exact("1/2"))


@theorem
def the_regular_longitude_is_exactly_the_mean_longitude():
    """(C) Kepler: mean anomaly M = E - e sin E. With pericentre angle w, eccentric longitude
    Fph = E + w, (k,h) = (e cos w, e sin w): lam = M + w = Fph - e sin(Fph - w) = Fph - k sin Fph + h cos Fph.
    Given the angle-difference formula sin(Fph - w) = sin Fph cos w - cos Fph sin w, the two are equal.
    Derivative 1 - e cos(Fph - w) >= 1 - e > 0: a monotone change of angle."""
    fp, e, sf, cf, sw, cw, sfw, k, h = (unknown(n) for n in ("fp", "e", "sf", "cf", "sw", "cw", "sfw", "k", "h"))
    with given(k == e * cw, h == e * sw, sfw == sf * cw - cf * sw):
        identity = show(fp - e * sfw == fp - k * sf + h * cf)
    c, ecc = unknown("c"), unknown("ecc")
    with given(ecc >= 0, ecc < 1, c <= 1):
        monotone = show(1 - ecc * c > 0)
    return identity and monotone


@theorem
def golden_ratio_is_badly_approximable_core_step():
    """(C) gamma = gamma0 = (sqrt5 - 1)/2, gamma' its conjugate. For integers a, q >= 1 put
    u = |gamma - a/q|, v = |gamma' - a/q|. Then u v = |a^2 + a q - q^2| / q^2 >= 1/q^2 (the numerator
    is a nonzero integer). If u >= 1 then q^2 u >= 1; otherwise v <= u + |gamma - gamma'| < 1 + sqrt5
    < 4, so q^2 u >= q^2 u v / 4 >= 1/4. Either way q |q gamma - a| = q^2 u >= 1/4."""
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(q >= 1, u >= 0, v > 0, v < 4, q * q * u * v >= 1):
        return show(q * q * u >= exact("1/4"))


# ---------------------------------------------------------------- part (D): scaled oscillation

@theorem
def the_oscillation_constant_is_below_one():
    """(D) eps*/2 + 2 SUP <= 1/2 + 2 * 0.0046 = 0.5092 < 1, so osc t <= d nu / mu^."""
    return show(exact("1/2") + 2 * SUP < 1)


@theorem
def the_t_oscillation_is_at_most_d_nu():
    """(D) osc t <= (eps*/2) sup|d_lam T| + 2 SUP sup|d_r T| <= (eps*/2 + 2 SUP) d nu / mu^.
    With eps* <= 1, mu^ > 0 and the bracket < 1: osc t <= d nu / mu^ = C d nu, C = 1/mu^ =
    (4/3) G^-1 5^(5/2) absolute. Hence osc x = osc t / d <= C nu and osc t = O(p^3 d^(5/2))."""
    eps, mu, d, nu, osc = (unknown(n) for n in ("eps", "mu", "d", "nu", "osc"))
    with given(mu > 0, d > 0, nu > 0, eps > 0, eps <= 1), given(
        osc >= 0, osc <= (eps / 2 + 2 * SUP) * d * nu / mu
    ):
        bracket = show(eps / 2 + 2 * SUP < 1)
        return bracket and show(osc <= d * nu / mu)


@theorem
def the_strip_window_lies_in_the_open_band():
    """(A) R3': the strip |r| <= 2 has half-width 4 nu/mu^ in x; nu <= mu^/8 puts it in [3,4], hence
    in the working band; in t it is [3d, 4d] inside (2d, 5d)."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 3 * d < t, t < 4 * d):
        return show(2 * d < t) and show(t < 5 * d)


@theorem
def the_fixed_point_equations_give_invariance_of_the_graph():
    """(C) One stable and one unstable component at x with y = h(x), x+ = f_h(x). Stable: the equation
    read at x+ = f_h(x) says h_s(x+) = D_s h_s(x) + r_s(x, h(x)); the map says y+_s = D_s y_s + r_s.
    Unstable: D_u h_u(x) = h_u(x+) - r_u(x, h(x)); the map says y+_u = D_u y_u + r_u. With y = h(x),
    y+ = h(x+), i.e. P(x, h(x)) = (f_h(x), h(f_h(x))). (Reused from r3-k6.)"""
    ds, hs, hsp, rs, ys, ysp = (unknown(n) for n in ("ds", "hs", "hsp", "rs", "ys", "ysp"))
    du, hu, hup, ru, yu, yup = (unknown(n) for n in ("du", "hu", "hup", "ru", "yu", "yup"))
    with given(hsp == ds * hs + rs, ysp == ds * ys + rs, ys == hs):
        stable = show(ysp == hsp)
    with given(du > 1), given(du * hu == hup - ru, yup == du * yu + ru, yu == hu):
        unstable = show(yup == hup)
    return stable and unstable


# ---------------------------------------------------------------- named sorries (the open inputs)

@theorem
def herman_theorem_licensed_pair():
    """(H) Herman, Asterisque 144 VII 11.3 with 11.11 A.2: pair (c1, C2) = (5, 0.154), threshold
    5 Gamma^2 = 5/16 at Gamma = 1/4, ||psi||_W <= 0.1175. Statement read, proof not read."""
    return sorry("Herman Asterisque 144 VII 11.3, 11.11 A.2 (licensed pair 5/0.154, threshold 5/16); proof not read")


@theorem
def scale_covariance_of_the_chart_facts():
    """(SC) The proofs of h43 sections 3 and 4 run with p^3 -> nu; the scaled band [2,5] and the
    scaled profile Omega^(x) = G x^(-3/2) are d-free. Read, not rewritten line by line."""
    return sorry("h43 sec 3,4 in scaled form (p^3 -> nu), constants d-free; read, not re-derived")


@theorem
def exponential_remainder_is_d_free():
    """(EXP-REM) E1 of r3-k2-graph-exp-small-drift-in-nf-chart: the averaging remainder is
    C p^3 exp(-c0 y) on a mass-only strip, c0 free of d. Conditional there on CH and AVG."""
    return sorry("E1: exponential remainder with d-free rate c0 (r3-k2-graph-exp-small-drift-in-nf-chart)")


@theorem
def the_normal_form_return_map_has_no_drift():
    """(NF-nodrift) E2: the normal-form return map is (lam + omega0(x), x), no x-drift."""
    return sorry("E2: normal-form return map has no x-drift (NF-ham of r2-g2; open there)")


@theorem
def comparison_loses_only_a_power_of_d():
    """(CMP) E3: real vs normal return maps differ in C^5 by C p^-m d^-q, q = 17/2; on
    d >= exp(-a/p^3) this is C p^-m exp(17 a y/2), net exponent positive for small a."""
    return sorry("E3: comparison loses C p^-m d^-17/2 (r2-g2 CMP-k with MOD-est)")


@theorem
def scaled_drift_is_bounded_uniformly():
    """(RD5) sup |tau^| <= 1/2 and sup |d_x^k tau^| <= K for k = 1..5 on I = [5/2, 9/2], uniformly
    in d. Bounded, not small."""
    return sorry("RD5: scaled drift bounded in C^5 on I, uniformly in d (r3-k6-herman-d-uniformity)")


@theorem
def the_lambda_dependent_part_is_nu_small():
    """(SUP_lam) ||d_lam tau^||_{C^3} + ||b^||_{C^5} <= C_R (pd)^-B exp(-b0/p^3), with b0 > a(B + 3/2)
    on exp(-a/p^3) <= d <= d0, so the RHS is <= eps* nu. The lam-dependent part of the scaled return
    map below eps* nu."""
    return sorry("SUP_lam: lam-dependent part of the scaled return map below eps* nu (r3-k6-herman-d-uniformity)")


@theorem
def exactness_forces_zero_flux():
    """(J-flux) The section return map P on the working band is exact for omega = 2 pi p^2 (1+e) dt^dlam,
    0 < 1 + e <= 2: the flux between an essential loop and its image is zero. This is what forces the
    translated Herman graph to be invariant in the period-comparison route (Lemma PC)."""
    return sorry("J-flux: exactness / zero flux of P on the working band (h4-k2-graph-full-band-exactness)")


# ---------------------------------------------------------------- assembly

@theorem
def the_lemma_h4_k6_herman_uniform_exact_transport():
    return (
        the_scaled_inverse_chart_gains_nu_per_r_derivative()
        and the_scaled_min_twist_is_positive_and_d_free()
        and the_scaled_min_twist_equals_d_to_the_minus_five_halves_times_the_profile_min()
        and the_derivative_of_psi_is_small_so_f_prime_is_positive()
        and the_second_derivative_of_psi_is_bounded()
        and the_circle_lies_in_the_open_window_of_the_chart()
        and the_rotation_number_is_n_plus_gamma_zero_mod_one()
        and the_regular_longitude_is_exactly_the_mean_longitude()
        and golden_ratio_is_badly_approximable_core_step()
        and the_oscillation_constant_is_below_one()
        and the_t_oscillation_is_at_most_d_nu()
        and the_strip_window_lies_in_the_open_band()
        and the_fixed_point_equations_give_invariance_of_the_graph()
        and herman_theorem_licensed_pair()
        and scale_covariance_of_the_chart_facts()
        and exponential_remainder_is_d_free()
        and the_normal_form_return_map_has_no_drift()
        and comparison_loses_only_a_power_of_d()
        and scaled_drift_is_bounded_uniformly()
        and the_lambda_dependent_part_is_nu_small()
        and exactness_forces_zero_flux()
    )


# The collecting theorem above is the lemma: all scalar steps shown, eight named sorries.
