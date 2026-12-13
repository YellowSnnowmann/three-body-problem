"""Scalar steps of r3-k6-herman-constants-rewrite (see the markdown beside it).

Joins by reading, which no program here checks:
  (H) Herman's theorem with the pair c1 = 5.8, C2 = 0.081 (Asterisque 144, VII 11.3 and 11.11 A.2), for general phi
      with the essential circle intersection property, delta/gamma >= 0.123. Statement and formula pages read as
      page images in r2-g4-herman-second-source; the constants were recomputed there from the printed formulas.
      Herman's proof that the formulas bound C2 was not read: sorry `herman_theorem_a2_pair`.
  (L) A.2 also needs the lambda = 1 constant (9.4 (15)) for every psi_1 in K_x, not only at the fixed point.
      r3-k6-herman-theorem-hypothesis-lambda-mu found no step in 11.3 to 11.11 that gives it, and showed by hand
      that lambda(psi_1) < 1 off the rotation even for phi = 0. Sorry `a2_needs_lambda_one_on_all_of_k_x`.
  (F) The pair c = 5, C2 = 0.154 (formula (14), lambda free, no intersection property for the constants):
      the replacement for Herman's printed 5.04 / 0.153, checked from the printed formulas in r2-g4. Its
      validity rests on Herman's proof (not read): sorry `herman_theorem_replacement_pair_5_0_154`.
  (S) The shape of the statement (LMS arXiv:1507.02050 sec 3.6; Herman 11.3): ||psi||_W <= C2 gamma^-1 M,
      M = max over orders 1..4 of the C^0 norm of the derivatives of phi, and sup |psi| <= ||psi||_W / (6 sqrt 210).
      gamma there is the Markoff constant inf q |q alpha - p| of alpha, the number in Herman's ratio
      delta/gamma >= 0.123 and in delta >= gamma.
  (Z) sup |psi| <= ||D^3 psi||_L2 / (6 sqrt 210): Fourier series, Cauchy-Schwarz, zeta(6) = pi^6/945, and psi has a
      zero (f = Id + psi + alpha has rotation number alpha). Textbook; only the arithmetic is checked here.
  (D) Gamma = 1/4 and delta = 1 are h43's data (golden_constant_of_type_is_at_least_one_quarter there).
  (P) ||phi||_{C^4, orders 1..4} <= C p^e with e = K - 3 >= 1 (r3-k6-herman-c4-estimates-explicit), a given;
      "p^e <= p for 0 < p <= 1, e >= 1" is a one-line hand step, a given.
  (W) The chart (lambda, T) -> (lambda, r) is a bijection on the band (h43 N2); the image of a subset is a subset.
Everything else is exact rational arithmetic, or polynomial arithmetic in s with s^2 = 5 pinned by rationals.
"""

from chemlean import *

C1 = exact("5.8")
C2 = exact("0.081")
GAM = exact("1/4")
DELTA = exact(1)


# ---------------------------------------------------------------- (a) threshold


@theorem
def threshold_is_29_over_80():
    """(a) c1 Gamma^2 = 5.8/16 = 29/80."""
    return show(C1 * GAM**2 == exact("29/80"))


@theorem
def threshold_values_compared():
    """29/80 = 0.3625 against the old 7/8: the new threshold is 29/70 of the old one; 29/80 < 1/2."""
    return (
        show(exact("29/80") == exact("0.3625"))
        and show(exact("29/80") / exact("7/8") == exact("29/70"))
        and show(exact("29/80") < exact("1/2"))
    )


@theorem
def margin_in_p_power_form():
    """(a), p-power: if M <= C p^e, e = K-3 >= 1, X = p^e <= p <= 1 and p <= p0 = min(1, 29/(80 C)), i.e. C p <= 29/80,
    then M <= 29/80. The same with 5/16 in place of 29/80 (p0 = min(1, 5/(16 C)))."""
    M, Cc, p, X = unknown("M"), unknown("C"), unknown("p"), unknown("X")
    with given(Cc > 0, p > 0, p <= 1, Cc * p <= exact("29/80"), X > 0, X <= p, M >= 0, M <= Cc * X):
        a2 = show(M <= exact("29/80"))
    with given(Cc > 0, p > 0, p <= 1, Cc * p <= exact("5/16"), X > 0, X <= p, M >= 0, M <= Cc * X):
        fb = show(M <= exact("5/16"))
    return a2 and fb


# ---------------------------------------------------------------- (b) graph


@theorem
def w_norm_of_psi_below_0_1175():
    """(b) ||psi||_W <= C2 Gamma^-1 * (c1 Gamma^2) = C2 c1 Gamma = 0.4698/4 = 0.11745 < 0.1175."""
    W, M = unknown("W"), unknown("M")
    with given(M >= 0, M <= C1 * GAM**2, W >= 0, W <= C2 / GAM * M):
        return (
            show(C2 * C1 == exact("0.4698"))
            and show(C2 * C1 * GAM == exact("0.11745"))
            and show(W <= exact("0.11745"))
            and show(W < exact("0.1175"))
        )


@theorem
def sup_norm_of_psi_below_0_0046():
    """(b) |psi|_C0 <= ||psi||_W / (6 sqrt 210) (= 2/(12 sqrt 210)). sqrt 210 > 14 (196 < 210), so the factor is
    below 1/84. With W < 0.1175: |psi|_C0 < 0.1175/84 < 0.0014 < 0.0046 < delta = 1."""
    W, P, s = unknown("W"), unknown("P"), unknown("s")
    with given(s > 0, s**2 >= 210):
        root = show(s > 14)
    with given(s > 0, s > 14), given(W >= 0, W < exact("0.1175"), P >= 0, P <= W / (6 * s)):
        return (
            root
            and show(exact("2") / 12 == exact("1") / 6)
            and show(P < exact("0.1175") / 84)
            and show(exact("0.1175") / 84 < exact("0.0014"))
            and show(exact("0.0014") < exact("0.0046"))
            and show(P < exact("0.0046"))
            and show(exact("0.0046") < DELTA)
        )


@theorem
def the_factor_6_sqrt_210_is_twice_the_zeta_6_constant():
    """(Z), arithmetic only: sum over k != 0 of (2 pi k)^-6 = 2 zeta(6)/(2 pi)^6 = 2/(945 * 64) = 1/30240, and
    2/sqrt(30240) = 1/sqrt(7560) = 1/(6 sqrt 210). So (3.56) is exactly the Cauchy-Schwarz bound, doubled because psi
    has a zero. The analytic steps are the join (Z)."""
    return (
        show(exact(945) * 64 / 2 == 30240)
        and show(exact(30240) / 4 == 7560)
        and show(exact(36) * 210 == 7560)
    )


# ---------------------------------------------------------------- (c) regime, done with Herman's own gamma


@theorem
def the_pair_is_in_the_regime_delta_over_gamma():
    """(c) as the task words it: delta/Gamma = 4 >= 0.123."""
    return show(DELTA / GAM == 4) and show(DELTA / GAM >= exact("0.123"))


@theorem
def the_square_root_of_five_is_pinned():
    """s = sqrt 5 lies in (2.23606, 2.23607): 2.23606^2 < 5 < 2.23607^2, and squaring is increasing on positives."""
    return show(exact("2.23606") ** 2 < 5) and show(5 < exact("2.23607") ** 2)


@theorem
def the_markoff_constant_of_the_golden_number_is_exactly_g0():
    """gamma = inf over q >= 1, p of q |q alpha - p| for alpha = (s - 1)/2, s = sqrt 5, equals g0 = (3 - s)/2.

    With u = |alpha - p/q|, v = |alpha' - p/q|, alpha' = -(1 + s)/2: v <= u + s and u v q^2 = |p^2 + p q - q^2| >= 1
    (a nonzero integer; hand step, as in h43). Put w = g0 + s. Then g0 w = (9 - s^2)/4 (identity, shown), which is 1
    at s^2 = 5 (hand substitution: the prover takes no irrational case). Case u >= g0: q^2 u >= u >= g0. Case u < g0:
    v <= u + s < w, so q^2 u w > q^2 u v >= 1 = g0 w, so q^2 u > g0. Attained at q = 1, p = 1: 1 - alpha = g0.
    """
    s, q, u, v, g, w = unknown("s"), unknown("q"), unknown("u"), unknown("v"), unknown("g"), unknown("w")
    ident = show((3 - s) / 2 * ((3 - s) / 2 + s) == (9 - s**2) / 4) and show(1 - (s - 1) / 2 == (3 - s) / 2)
    with given(s > exact("2.23606"), s < exact("2.23607")):
        pos = show((3 - s) / 2 > 0) and show((3 - s) / 2 > exact("0.3819")) and show((3 - s) / 2 < exact("0.382"))
    with given(g > 0, q >= 1, u > 0, u >= g):
        big = show(q**2 * u >= g)
    with given(g > 0, w > g, g * w <= 1, q >= 1, u > 0, u < g, v > 0, v <= u + (w - g), u * v * q**2 >= 1,
        example=[g == exact("1/2"), w == 2, q == 4, u == exact("1/4"), v == 1],
    ):
        small = show(v < w) and show(q**2 * u * w > 1) and show(q**2 * u > g)
    return ident and pos and big and small


@theorem
def hermans_ratio_is_delta_over_the_markoff_constant():
    """Herman's side conditions are on delta/gamma with gamma = g0 = (3 - s)/2, not on delta/Gamma. Since
    Gamma <= gamma, delta/gamma <= delta/Gamma, so checking delta/Gamma >= 0.123 does not by itself give delta/gamma >=
    0.123. Here delta/gamma = 1/g0 > 2.6 >= 0.123 (exactly (3 + s)/2, about 2.618), and delta = 1 >= gamma (the
    'delta >= gamma' of 11.3), and gamma > Gamma = 1/4."""
    s = unknown("s")
    with given(s > exact("2.23606"), s < exact("2.23607")):
        g0 = (3 - s) / 2
        return (
            show(g0 > 0)
            and show(DELTA / g0 > exact("2.6"))
            and show(DELTA / g0 >= exact("0.123"))
            and show(DELTA >= g0)
            and show(g0 > GAM)
        )


@theorem
def the_lms_form_with_gamma_one_quarter_is_licensed_by_hermans_form():
    """Herman's form: if M <= c gamma^2 then W <= C2 gamma^-1 M. With 0 < Gamma <= gamma: M <= c Gamma^2 gives
    M <= c gamma^2 (so the hypothesis is met) and the conclusion gives W <= C2 Gamma^-1 M <= C2 c Gamma."""
    M, W, g, G, c, k = unknown("M"), unknown("W"), unknown("g"), unknown("G"), unknown("c"), unknown("k")
    with given(G > 0, G <= g, c > 0, k > 0, M >= 0, M <= c * G**2):
        hyp = show(M <= c * g**2)
    with given(G > 0, G <= g, c > 0, k > 0, M >= 0, M <= c * G**2, W >= 0, W * g <= k * M):
        concl = show(W * G <= k * M) and show(W <= k * c * G)
    return hyp and concl


@theorem
def thresholds_with_the_exact_markoff_constant():
    """Sharper, and only for the record: with gamma = g0 (about 0.381966), c gamma^2 > 0.846 for A.2 and > 0.729 for
    the pair (5, 0.154). Both exceed the Gamma = 1/4 thresholds, which are sufficient conditions, not the best ones."""
    s = unknown("s")
    with given(s > exact("2.23606"), s < exact("2.23607")):
        g0 = (3 - s) / 2
        return (
            show(C1 * g0**2 > exact("0.846"))
            and show(5 * g0**2 > exact("0.729"))
            and show(C1 * g0**2 > exact("29/80"))
            and show(5 * g0**2 > exact("5/16"))
        )


# ---------------------------------------------------------------- (d) the pair that the printed proof licenses


@theorem
def threshold_fallback_is_5_over_16():
    """(d) c = 5, Gamma = 1/4: 5/16 < 29/80. So M <= 5/16 meets the hypothesis of either pair."""
    M = unknown("M")
    with given(M >= 0, M <= exact("5/16")):
        both = show(M <= exact("29/80"))
    return show(5 * GAM**2 == exact("5/16")) and show(exact("5/16") < exact("29/80")) and both


@theorem
def fallback_pair_sup_norm_below_0_0023():
    """(d) c = 5, C2 = 0.154: W <= 0.154*5/4 = 0.1925; |psi|_C0 < 0.1925/84 < 0.0023 < 0.0046 < delta."""
    W, P, s = unknown("W"), unknown("P"), unknown("s")
    with given(s > 0, s > 14), given(W >= 0, W <= exact("0.154") * 5 * GAM, P >= 0, P <= W / (6 * s)):
        return (
            show(exact("0.154") * 5 * GAM == exact("0.1925"))
            and show(P < exact("0.1925") / 84)
            and show(exact("0.1925") / 84 < exact("0.0023"))
            and show(P < exact("0.0046"))
        )


@theorem
def the_window_0_0046_holds_for_either_pair():
    """Whichever pair is used (A.2 or the replacement), with Gamma = 1/4 and M at most that pair's threshold,
    sup |psi| < 0.0046. The larger product C2 c is 0.77 (replacement) against 0.4698 (A.2)."""
    return show(exact("0.154") * 5 == exact("0.77")) and show(exact("0.77") * GAM / 84 < exact("0.0046")) and show(
        exact("0.4698") < exact("0.77")
    )


# ---------------------------------------------------------------- the N4 check of h43 lines 292-294


@theorem
def a_narrower_r_window_lies_in_the_wider_one():
    """|r| <= 0.0046 implies |r| <= 1. With (W) the T-window of |r| <= 0.0046 is a subset of the T-window of |r| <= 1,
    which N4 puts strictly inside (2d, 5d). So T_0 and T_1 of h43 sec 5 lie strictly inside (2d, 5d)."""
    r = unknown("r")
    with given(r >= -exact("0.0046"), r <= exact("0.0046")):
        return show(r >= -1) and show(r <= 1)


@theorem
def old_values_for_the_record():
    """The values of h43 and why they stay out: 14/16 = 7/8, 0.097*14 = 1.358. They need k = (1/4, 1/32, 1/192)
    (phi periodic in r, Herman 11.1 and 3.8); our phi is not periodic in r."""
    return show(14 * GAM**2 == exact("7/8")) and show(exact("0.097") * 14 == exact("1.358"))


# ---------------------------------------------------------------- the steps not shown


@theorem
def herman_theorem_a2_pair():
    """(H) Herman, Asterisque 144, VII 11.3 with 11.11 A.2: c1 = 5.8, C2 = 0.081, given lambda = 1."""
    return sorry(
        "Herman Asterisque 144 VII 11.3, 11.11 A.2 (c1 = 5.8, C2 = 0.081): proof of the bounds of 11.8, 11.9 not read"
    )


@theorem
def a2_needs_lambda_one_on_all_of_k_x():
    """(L) The Schauder map of 11.3 uses the lambda = 1 constant (15) on every psi_1 of K_x. The intersection property
    gives lambda = 1 only at an invariant graph (r3-k6-herman-theorem-hypothesis-lambda-mu, sec 4 and 5)."""
    return sorry(
        "A.2 licence: 11.3 can be run with formula (15) (lambda = 1) for every psi_1 in K_x; not found in 11.3 to 11.11"
    )


@theorem
def herman_theorem_replacement_pair_5_0_154():
    """(F) Herman 11.3 with formula (14), lambda free: c = 5, C2 = 0.154 (r2-g4 replacement for the printed 5.04, 0.153)."""
    return sorry(
        "Herman Asterisque 144 VII 11.3 with 9.4 (14): the chain 11.8, 11.9 bounds C2; gives c = 5, C2 = 0.154; proof not read"
    )


@theorem
def the_numbers_with_the_a2_pair():
    """The task as posed: threshold 29/80, graph in |r| < 0.0046. Rests on two sorries, (H) and (L)."""
    return (
        threshold_is_29_over_80()
        and threshold_values_compared()
        and margin_in_p_power_form()
        and w_norm_of_psi_below_0_1175()
        and sup_norm_of_psi_below_0_0046()
        and the_factor_6_sqrt_210_is_twice_the_zeta_6_constant()
        and the_pair_is_in_the_regime_delta_over_gamma()
        and the_square_root_of_five_is_pinned()
        and the_markoff_constant_of_the_golden_number_is_exactly_g0()
        and hermans_ratio_is_delta_over_the_markoff_constant()
        and the_lms_form_with_gamma_one_quarter_is_licensed_by_hermans_form()
        and a_narrower_r_window_lies_in_the_wider_one()
        and herman_theorem_a2_pair()
        and a2_needs_lambda_one_on_all_of_k_x()
    )


@theorem
def the_numbers_h43_should_cite():
    """The recommended form: threshold 5/16, graph in |r| < 0.0046. Rests on one sorry, (F)."""
    return (
        threshold_fallback_is_5_over_16()
        and margin_in_p_power_form()
        and fallback_pair_sup_norm_below_0_0023()
        and the_window_0_0046_holds_for_either_pair()
        and the_factor_6_sqrt_210_is_twice_the_zeta_6_constant()
        and the_square_root_of_five_is_pinned()
        and the_markoff_constant_of_the_golden_number_is_exactly_g0()
        and hermans_ratio_is_delta_over_the_markoff_constant()
        and the_lms_form_with_gamma_one_quarter_is_licensed_by_hermans_form()
        and a_narrower_r_window_lies_in_the_wider_one()
        and herman_theorem_replacement_pair_5_0_154()
    )
