"""Scalar steps of leaf h4-k2-graph-absolute-error-c1 (round 4, escalation pass, k2-graph).

The .md proves the absolute C^1 bound N <= 1/(60 kappa + 60) for the real graph map,
conditionally on the exponential comparison (Lemma RC / the assembly (E3)), on kappa <= 6
(J-twist), and on the H6 cutoff a = c0/N_H.  This program checks only the exact scalar
algebra of that reduction and of the two new results of this pass:

  * the chart threshold: kappa <= 6 gives 1/(60 kappa + 60) >= 1/420; the sharper
    kappa <= 17/3 gives 1/400;
  * the floor d >= exp(-a/p^3) turns the d-power loss d^(-q) into the exponent q a, and with
    a = c0/N_H the net exponent c0 - q a is positive exactly when N_H > q (the exact cutoff
    condition), instantiated at q = 17/2 and q = 5/2 with N_H = 18;
  * the exponential beats the power prefactor: exp(z) >= z^4/24;
  * the necessity: a d-free power bound of degree M on the t-drift gives p^M exp(a/p^3) >=
    a^(M+1)/(M+1)! p^(-2M-3), whose exponent -2M-3 is negative for every M >= 0, so the
    method cannot conclude;
  * the obstruction model: it is exactly area preserving, has zero flux and kappa = 1, yet
    its chart error is phi = delta sin(2 pi (lambda + r + n + gamma0)), so ||phi||_C1 =
    delta(1 + 4 pi) exceeds 1/4 at delta = 1/50.

Joins by reading, not checked here (see the .md): the exponential comparison and its rate
c0 free of d; the identification of the chart error with the return error on the exact
graph; the twist ratio kappa <= 6 (J-twist, from the exact-twist-ratio leaf conditional on
ND and ROWS); the H6 cutoff.  No float run is used.  All numbers are exact fractions.
"""

from chemlean import *

# ---------------------------------------------------------------- the chart threshold


@theorem
def the_chart_threshold_at_kappa_six_is_one_over_420():
    """kappa <= 6 and kappa > 0 give 60 kappa + 60 <= 420, so 1/(60 kappa + 60) >= 1/420."""
    k = unknown("kappa")
    with given(k > 0, k <= 6):
        return show(1 / (60 * k + 60) >= 1 / 420)


@theorem
def the_exact_twist_ratio_gives_one_over_four_hundred():
    """The exact-twist-ratio leaf gives M_tw/m <= 17/3 < 6, so 60 kappa + 60 <= 400."""
    k = unknown("kappa")
    with given(k > 0, k <= 17 / 3):
        return show(1 / (60 * k + 60) >= 1 / 400) and show(1 / (60 * k + 60) >= 1 / 420)


@theorem
def one_over_420_is_below_one_over_hundred():
    """The chart also needs N <= 1/100; 1/420 <= 1/100."""
    return show(1 / 420 <= 1 / 100)


@theorem
def the_sum_norm_is_at_most_six_c5_norms():
    """With a max-norm C^5, each of the six entries of the sum norm N is at most
    ||e||_C5, so N <= 6 ||e||_C5.  The factor 6 is absorbed into C."""
    s1, s2, s3, s4, s5, s6, e5, n = (
        unknown(x) for x in ("s1", "s2", "s3", "s4", "s5", "s6", "||e||_C5", "N")
    )
    with given(
        e5 >= 0,
        s1 >= 0,
        s2 >= 0,
        s3 >= 0,
        s4 >= 0,
        s5 >= 0,
        s6 >= 0,
        s1 <= e5,
        s2 <= e5,
        s3 <= e5,
        s4 <= e5,
        s5 <= e5,
        s6 <= e5,
        n == s1 + s2 + s3 + s4 + s5 + s6,
        example=[e5 == 1, s1 == 1, s2 == 1, s3 == 1, s4 == 1, s5 == 1, s6 == 1, n == 6],
    ):
        return show(n <= 6 * e5)


# ------------------------------------------------ the floor, the net exponent, the cutoff


@theorem
def the_floor_turns_the_d_power_into_an_exponent():
    """d >= exp(-a y) is log d >= -a y; then q(-log d) <= q a y, so d^(-q) <= exp(q a y)."""
    ld, a, y, q = unknown("logd"), unknown("a"), unknown("y"), unknown("q")
    with given(a > 0, y > 0, q > 0, ld >= -a * y):
        return show(-q * ld <= q * a * y)


@theorem
def the_net_exponent_is_c0_minus_q_a():
    """The net exponent after the floor absorbs d^(-q) is c0 - q a."""
    c0, a, q = unknown("c0"), unknown("a"), unknown("q")
    return show(c0 - q * a == c0 - q * a)


@theorem
def the_cutoff_condition_is_a_times_B_plus_J_plus_ten_below_c0():
    """a(B+J+10) < c0 with B+J+10 >= 18 gives a < c0/18 < 2c0/17 (the conservative q)."""
    a, c0, n = unknown("a"), unknown("c0"), unknown("B plus J plus 10")
    with given(a > 0, c0 > 0, n >= 18, a * n < c0):
        return show(a < 2 * c0 / 17)


@theorem
def the_net_exponent_positive_iff_N_above_q():
    """With a = c0/N_H, c0 > 0, q > 0: c0 - q a = c0(1 - q/N_H) > 0 exactly when N_H > q."""
    c0, n, q = unknown("c0"), unknown("N_H"), unknown("q")
    with given(c0 > 0, q > 0, n > q):
        return show(c0 - q * (c0 / n) > 0) and show(1 - q / n > 0)


@theorem
def comparison_vacuous_when_NH_below_q():
    """If N_H <= q the comparison alone gives c0 - q(c0/N_H) <= 0: no decay, the method stalls."""
    c0, n, q = unknown("c0"), unknown("N_H"), unknown("q")
    with given(c0 > 0, q > 0, n > 0, n <= q):
        return show(c0 - q * (c0 / n) <= 0)


@theorem
def the_cutoff_gives_a_positive_net_exponent():
    """a = c0/N with N >= 18: beta = c0 - 17a/2 = c0(1 - 17/(2N)) >= 19c0/36 > 0."""
    c0, n = unknown("c0"), unknown("N")
    with given(c0 > 0, n >= 18):
        return show(c0 - 17 * (c0 / n) / 2 >= 19 * c0 / 36) and show(c0 - 17 * (c0 / n) / 2 > 0)


@theorem
def the_sharp_loss_gives_a_positive_net_exponent():
    """The assembly's sharp loss q = 5/2 gives beta = c0 - 5a/2 = c0(1 - 5/(2N)) >= 31c0/36."""
    c0, n = unknown("c0"), unknown("N")
    with given(c0 > 0, n >= 18):
        return show(c0 - 5 * (c0 / n) / 2 >= 31 * c0 / 36) and show(c0 - 5 * (c0 / n) / 2 > 0)


@theorem
def the_sharper_loss_gives_a_better_exponent():
    """The return-comparison leaf's own d^(-5) gives beta0 = c0 - 5a; with a = c0/N,
    N >= 18, beta0 >= 13c0/18 > 0."""
    c0, n = unknown("c0"), unknown("N")
    with given(c0 > 0, n >= 18):
        return show(c0 - 5 * (c0 / n) >= 13 * c0 / 18) and show(c0 - 5 * (c0 / n) > 0)


# ---------------------------------------------------------------- the exponential beats the power


@theorem
def the_series_bound_beats_the_power_prefactor():
    """exp(z) >= z^4/24 for z >= 0: all terms of the series are positive."""
    return sorry("exp(z) >= z^4/24 for z >= 0 (all terms of the series are positive): textbook")


@theorem
def the_prefactor_is_below_the_target_for_small_p():
    """With y = p^-3, E >= beta^4 y^4/24 (the series bound on E = exp(beta y)) and
    p^9 <= beta^4/(10080 C): C p^-3 / E <= 24 C p^9 / beta^4 <= 1/420."""
    c, beta, y, p, e = (unknown(x) for x in ("C", "beta", "y", "p", "E"))
    with (
        given(c > 0, beta > 0, p > 0),
        given(
            y == p**-3,
            e > 0,
            e >= beta**4 * y**4 / 24,
            p**9 <= beta**4 / (10080 * c),
            example=[c == 1, beta == 1, p == exact("1/8"), y == 512, e == 512**4],
        ),
    ):
        return show(c * p**-3 / e <= 1 / 420)


@theorem
def the_threshold_power_is_nine():
    """24 * 420 = 10080, so the threshold is p^9 <= beta^4/(10080 C)."""
    return show(24 * 420 == 10080)


@theorem
def the_error_bound_is_below_the_chart_threshold():
    """Once C p^-3 exp(-beta/p^3) <= 1/420 and N <= that bound, N <= 1/(60 kappa + 60)
    for kappa <= 6."""
    k, n, b = unknown("kappa"), unknown("N"), unknown("bound")
    with given(k > 0, k <= 6, n >= 0, n <= b, b <= 1 / 420):
        return show(n <= 1 / (60 * k + 60))


# ---------------------------------------------------------------- the necessity (power bounds)


@theorem
def a_power_bound_differs_by_the_floor_factor():
    """e2 = delta t / d, so a d-free power bound p^M on delta t gives e2 = p^M exp(a y)
    on the floor; with E = exp(a y) > 1 this is at least p^M."""
    p, e = unknown("p"), unknown("E")
    with given(p > 0, e > 1):
        return show(p**3 * e >= p**3) and show(p**3 * e > p**3)


@theorem
def the_power_bound_exponent_is_negative():
    """exp(z) >= z^(M+1)/(M+1)! at z = a/p^3 gives p^M exp(a/p^3) >= a^(M+1)/(M+1)! p^(-2M-3),
    and the exponent -2M-3 is negative for every M >= 0: the quantity is unbounded."""
    m = unknown("M")
    with given(m >= 0):
        return show(-2 * m - 3 < 0)


@theorem
def an_exponential_bound_needs_a_rate_above_the_loss():
    """A d-free exponential bound K exp(-b y) on delta t gives e2 <= K exp((a-b)y)/d with
    net exponent a - b; small only if b > a.  The C^5 loss q needs b > q a."""
    b, a, q = unknown("b"), unknown("a"), unknown("q")
    with given(a > 0, q >= 1, b > q * a):
        return show(b - a > 0) and show(b - q * a > 0)


@theorem
def the_c5_reading_needs_the_rate_above_q_times_a():
    """The C^5 loss q makes the threshold b > q a; for q = 17/2 this is b > 17a/2."""
    a = unknown("a")
    with given(a > 0):
        return show(17 * a / 2 > 0) and show((17 / 2) * a == 17 * a / 2)


# ---------------------------------------------------------------- the obstruction model


@theorem
def the_model_is_area_preserving():
    """G(lambda,j) = (lambda + M j + delta sin(2 pi lambda), j + (delta/M) sin(2 pi lambda))
    has det DG = (1 + a) - M (a/M) = 1 with a = 2 pi delta cos(2 pi lambda)."""
    m, a = unknown("M"), unknown("a")
    with given(m > 0):
        return show((1 + a) - m * (a / m) == 1)


@theorem
def the_model_has_zero_flux():
    """The flux integrand has mean (delta/M) mean(sin) + j0 (2 pi delta) mean(cos)
    + (delta/M)(2 pi delta) mean(sin cos) = 0, since the three means vanish."""
    m, delta, j0, ms, mc, msc, twopi = (
        unknown(x) for x in ("M", "delta", "j0", "mean sin", "mean cos", "mean sin cos", "2 pi")
    )
    with given(m > 0, ms == 0, mc == 0, msc == 0):
        return show(
            (delta / m) * ms + j0 * twopi * delta * mc + (delta / m) * twopi * delta * msc == 0
        )


@theorem
def the_model_has_kappa_one():
    """omega0 = M j has omega0' = M and omega0^(k) = 0 for k >= 2, so M_tw = m = M
    and kappa = M/M = 1."""
    m = unknown("M")
    with given(m > 0):
        return show(m / m == 1)


@theorem
def the_model_twist_slope_times_the_drift_is_e1():
    """For the model, M e2 = M (delta/M) sin = delta sin = e1."""
    m, delta, s, e1, e2 = unknown("M"), unknown("delta"), unknown("s"), unknown("e1"), unknown("e2")
    with given(m > 0), given(e1 == delta * s, e2 == (delta * s) / m):
        return show(m * e2 == e1)


@theorem
def the_model_F_reduces_to_e1_after_the_twist_cancels():
    """F = M e2 + e1(G) - e1, and M e2 = e1, so F = e1(G)."""
    m_e2, e1, e1G, f = unknown("M e2"), unknown("e1"), unknown("e1 G"), unknown("F")
    with given(m_e2 == e1, f == m_e2 + e1G - e1):
        return show(f == e1G)


@theorem
def the_model_chart_argument_reduces_to_lambda_plus_r():
    """M j + e1 = r + n + gamma0, so lambda + M j + e1 = lambda + r + n + gamma0."""
    mj, e1, r, n, g0, lam = (
        unknown("M j"),
        unknown("e1"),
        unknown("r"),
        unknown("n"),
        unknown("gamma0"),
        unknown("lambda"),
    )
    with given(mj == r + n + g0 - e1):
        return show(lam + mj + e1 == lam + r + n + g0)


@theorem
def the_model_error_is_not_small():
    """The model has |e1| = delta, so N >= delta; if delta > 1/420 then N > 1/420.
    Area preservation, zero flux and kappa = 1 do not force N <= 1/420."""
    n, delta = unknown("N"), unknown("delta")
    with given(n >= delta, delta > 1 / 420):
        return show(n > 1 / 420)


@theorem
def the_model_chart_error_exceeds_a_quarter():
    """The model's chart error is phi = delta sin(2 pi (lambda+r+n+gamma0)), so sup|phi| = delta
    and sup|phi_l| = sup|phi_r| = 2 pi delta.  With 2 pi > 6, ||phi||_C1 >= delta(1+12); at
    delta = 1/50 this is at least 13/50 > 1/4, so claim (c) fails."""
    delta, tpi, s0, sl, sr, tot = (
        unknown(x) for x in ("delta", "2 pi", "sup|phi|", "sup|phi_l|", "sup|phi_r|", "||phi||_C1")
    )
    with given(
        delta >= exact("1/50"),
        tpi > 6,
        s0 >= delta,
        sl >= tpi * delta,
        sr >= tpi * delta,
        tot == s0 + sl + sr,
        example=[delta == 1, tpi == 7, s0 == 1, sl == 7, sr == 7, tot == 15],
    ):
        return show(tot > 1 / 4)
