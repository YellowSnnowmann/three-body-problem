"""Scalar steps of the d-dependent graph transform (leaf r2-g2-graph-transform-d-dependent-constants).

Joins by reading (also listed in the .md file): the Faa di Bruno and inverse-function
bookkeeping of Lemmas A and B (hand proofs in h41-graph-transform-gap.md, sections 3 and 4,
re-read there with d-dependent e), the hypotheses A2' to A6', and the d-cost of the
change of basis P (section 6 of the .md file).  This file checks only scalar arithmetic.

Notation.  K = kappa d^a3 (the rate scale, d-dependent), kp = K p^5 (the contraction margin),
E = bound on the Faa di Bruno deviation of f_h^{-1} and f_h (E = C d^-b2 p^9 up to a constant),
L3 = bound on the Leibniz terms from D (C d^-b3 p^12), L4 = bound on the R term (C d^-b4 p^12),
S = additive size C d^-b5 p^N.  A d-power such as d^(a+b) is carried as one positive unknown;
the rule d^-b * d^(a+b) = d^a is the one product law used and is stated as a hypothesis.
"""

from chemlean import *


@theorem
def p_threshold_turns_into_a_margin_bound():
    """If p^4 <= c4 * DD where DD stands for d^(a+b), and W * DD = K0 (W = d^-b, K0 = d^a),
    then W p^4 <= c4 K0: a threshold p <= c d^((a+b)/4) is exactly the bound E-over-margin small."""
    p, c4, DD, W, K0 = (unknown(n) for n in ("p", "c4", "DD", "W", "K0"))
    with given(p > 0, c4 > 0, DD > 0, W > 0, K0 > 0, p**4 <= c4 * DD, W * DD == K0):
        return show(W * p**4 <= c4 * K0)


@theorem
def one_step_factor_is_below_one_minus_half_margin():
    """With 300 E <= kp/8, L3 <= kp/8, L4 <= kp/8 and 0 < kp <= 1:
    (1 + 300 E)(1 - kp + L3 + L4) <= 1 - kp/2.  This is the Lemma A + Leibniz + R step with all
    constants d-dependent: the margin kp = kappa d^a3 p^5 is the only thing the errors meet."""
    E, kp, L3, L4 = (unknown(n) for n in ("E", "kp", "L3", "L4"))
    with given(
        kp > 0, kp <= 1, E >= 0, L3 >= 0, L4 >= 0,
        300 * E <= kp / 8, L3 <= kp / 8, L4 <= kp / 8,
    ):
        return show((1 + 300 * E) * (1 - kp + L3 + L4) <= 1 - kp / 2)


@theorem
def additive_term_survives_the_same_factor():
    """(1 + 300 E) <= 2 when 300 E <= kp/8 <= 1/8, so the additive size is at most 2 S."""
    E, kp = unknown("E"), unknown("kp")
    with given(kp > 0, kp <= 1, E >= 0, 300 * E <= kp / 8):
        return show(1 + 300 * E <= 2)


@theorem
def small_ball_radius_is_invariant():
    """a <= 1 - kp/2 and the additive size at most 2 S give: rho = 4 S / kp satisfies a rho + 2 S <= rho.
    So the fixed point size is 4 C d^-b5 p^N / (kappa d^a3 p^5) = (4 C / kappa) d^-(a3+b5) p^(N-5)."""
    a, kp, S, rho = (unknown(n) for n in ("a", "kp", "S", "rho"))
    with given(kp > 0, S >= 0, a <= 1 - kp / 2, rho * kp == 4 * S, rho >= 0):
        return show(a * rho + 2 * S <= rho)


@theorem
def ball_p_to_the_M_is_invariant():
    """a <= 1 - kp/2 and 2 S <= (kp/2) q give a q + 2 S <= q.  With S = C d^-b5 p^N, q = p^M this is
    the condition 2 C d^-b5 p^(N-M) <= (kappa d^a3 p^5)/2, i.e. 4 C d^-b5 p^(N-M-5) <= kappa d^a3."""
    a, kp, S, q = (unknown(n) for n in ("a", "kp", "S", "q"))
    with given(kp > 0, q > 0, S >= 0, a <= 1 - kp / 2, 2 * S <= kp / 2 * q):
        return show(a * q + 2 * S <= q)


@theorem
def difference_contracts_with_d_constants():
    """|dh_new| <= (1 - kp + B) |dh| with B <= 3 kp/8 gives the factor 1 - kp/2 (here B collects
    the three C^0 cross terms, each at most kp/8 under the thresholds)."""
    kp, B, d, dn = (unknown(n) for n in ("kp", "B", "d", "dn"))
    with given(kp > 0, d >= 0, B >= 0, B <= 3 * kp / 8, dn <= (1 - kp + B) * d):
        return show(dn <= (1 - kp / 2) * d)


@theorem
def p12_below_d_makes_t_derivatives_cost_one_power():
    """If s = p^12 / d <= 1 then s^k <= s for k >= 1 (k = 1..6 here): a sixth t-derivative of a
    function of the drift e(t) >= d costs no more than the first, so D, F, r keep their p^12 / p^9
    prefactor and pick up only d^-1 times the constants of the undifferentiated function."""
    s = unknown("s")
    with given(s >= 0, s <= 1):
        return show(s**6 <= s and s**2 <= s)


@theorem
def exponent_after_rescaling_with_d():
    """Five t-derivatives of h(lambda, t/p^12) cost p^-60; five of P(t) cost d^-5 (times d^-c0 for P itself).
    Identity of powers: p^(N-5) * p^-60 = p^(N-65) for p > 0, and d^-(a3+b5) d^-(c0+5) = d^-(a3+b5+c0+5)."""
    p, u, x, y = (unknown(n) for n in ("p", "u", "x", "y"))
    with given(p > 0, u > 0, x > 0, y > 0):
        return show(p ** 5 * (u * p ** (-60)) == u * p ** (-55) and (x * y) * (1 / x) == y)


@theorem
def open_joins():
    """Steps resting on reading, named so --sorries lists them."""
    return (
        sorry("JD1: Lemma A (Faa di Bruno, factor 1 + 300 e) holds with e = sup of the deviations of D phi - I and D^m phi; the constants 300 and 203 are combinatorial and carry no d; hand proof h41 section 3, re-read here")
        and sorry("JD2: Lemma B (inverse of id + G, ||D^m G|| <= e <= 1/100 gives ||D^m phi|| <= B_m e) with e = C' d^-b2 p^9; B_m depend on m only; hand proof h41 section 4, re-read here")
        and sorry("JD3: hypotheses A2' to A5' with exponents b2..b5, a3 are inputs; their derivation from the original coordinates (each T-derivative costs p^12 d^-1, each y-derivative costs d^-c0) is a recipe, not shown")
        and sorry("JD4: P(t) weighted eigenbasis has |P|, |P^-1| <= C d^-c0 and d_t^j P <= C d^(-c0-j) on the band; taken as a hypothesis (it is the content of note 184 with e(t) >= d), not shown")
        and sorry("JD5: C^6-bounded sequence converging in C^0 has a C^5 limit with the same bound (Arzela-Ascoli); standard, not run")
        and sorry("JD6: the slow rate is at least kappa d^a3 p^5 on the whole extended cylinder, including the collar where e(t) is extended; not rechecked")
    )
