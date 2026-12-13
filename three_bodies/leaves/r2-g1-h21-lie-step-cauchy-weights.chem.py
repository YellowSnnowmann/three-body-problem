"""r2-g1-h21-lie-step-cauchy-weights: the exact parts of the Lie-step Cauchy lemma for H21.

What this program checks, in exact arithmetic:
  * W2 identity: with the outer factor c = p/rho (so rho*c = p) and rho B = rho p^2 J, the outer
    bracket of F with rho B is p^3 times the plain bracket of F with J. This is the only reason
    for weight a+3. Checked for one outer degree of freedom with F, J given by their partials.
  * The weight table of the Lie series: for every step s from 6 to 80 and every J from 2 to 30, the
    explicit terms j = 2..J-1 and the Taylor remainder j = J of the five pieces
    H0, rho B, Psibar, M_s, Z_s have weight at least s+6 (so the leaf's invariant closes), and the
    remainder has weight at least J*s >= 6J.
  * The budget: with a loss of 3 delta per step, delta = sigma/(6n) keeps the total loss of the
    n-6 steps at most sigma/2 for every n from 13 to 400, and delta = sigma/(2n), the value in the
    lemma statement, fails for every n from 13 to 400 (total above sigma/2, and above sigma exactly for n>=19).
  * Term counts of the bracket: 6 products for an inner (or outer) bracket in three degrees of freedom,
    12 terms in its derivative.
  * The factorial bound J^j / j! <= J^J / J! for j <= J, which is what lets all constants be
    exponential in J only (finite check for J up to 60; the general step is one line, hand join J-fact).

Joins by reading, NOT checked here (all listed in the markdown): the Cauchy inequality on sup-norm
tubes, the Picard continuation argument, the Taylor formula with integral remainder, the series bound
J^J/J! <= e^J, the bounds C, C_J as hypotheses, and everything about W3 and the circle action.
"""

from fractions import Fraction as Rat
from math import factorial

from chemlean import *


@theorem
def the_outer_bracket_with_rho_b_is_p_cubed_times_the_plain_bracket():
    """(p/rho) {F, rho p^2 J} = p^3 {F, J} for the outer bracket {F, G} = F_y G_v - F_v G_y."""
    p, rho, c = unknown("p"), unknown("rho"), unknown("c")
    fy, fv, jy, jv = unknown("fy"), unknown("fv"), unknown("jy"), unknown("jv")
    with given(rho * c == p):
        lhs = c * (fy * (rho * p**2 * jv) - fv * (rho * p**2 * jy))
        rhs = p**3 * (fy * jv - fv * jy)
        return show(lhs == rhs)


def weights(s, J, j):
    """Weight of ad_G^j of each piece, G of weight s, for j >= 1 (H0 only from j >= 1)."""
    return {
        "H0": j * s,
        "rhoB": j * s + 3,
        "Psibar": 6 + j * s,
        "M": 12 + j * s,
        "Z": s + j * s,
    }


@theorem
def explicit_terms_from_two_on_and_the_remainder_have_weight_at_least_s_plus_6():
    """For s in 6..80, J in 2..30, j in 2..J: every piece has weight >= s+6, and j=J has weight >= J*s."""
    for s in range(6, 81):
        for J in range(2, 31):
            for j in range(2, J + 1):
                w = weights(s, J, j)
                if min(w.values()) < s + 6:
                    return False
            if min(weights(s, J, J).values()) < J * s:
                return False
            if J * s < 6 * J:
                return False
    return True


@theorem
def the_first_term_of_rho_b_is_exactly_s_plus_3_and_is_the_only_one_below_s_plus_6():
    """j = 1: H0 gives -Z_s (weight s), rho B gives s+3, the rest give >= s+6; so only {rho B, G} and Z_s stay low."""
    for s in range(6, 81):
        w = weights(s, 2, 1)
        low = sorted(k for k, v in w.items() if v < s + 6)
        if low != ["H0", "rhoB"]:
            return False
        if w["H0"] != s or w["rhoB"] != s + 3:
            return False
    return True


@theorem
def a_loss_of_three_delta_per_step_needs_delta_sigma_over_six_n():
    """3 (n-6) delta <= sigma/2 for delta = sigma/(6n), n in 13..400; and it is false for delta = sigma/(2n)."""
    for n in range(13, 401):
        good = 3 * (n - 6) * Rat(1, 6 * n)
        bad = 3 * (n - 6) * Rat(1, 2 * n)
        if not good <= Rat(1, 2):
            return False
        if not bad > Rat(1, 2):
            return False
        if (bad > 1) != (n >= 19) or (bad == 1) != (n == 18):
            return False
    return True


@theorem
def term_counts_of_a_bracket():
    """Three degrees of freedom: 3 pairs, 2 products each = 6 products; derivative of each product has 2 terms = 12."""
    products = 3 * 2
    return products == 6 and 2 * products == 12


@theorem
def the_factorial_ratio_is_largest_at_j_equal_J():
    """J^j / j! <= J^J / J! for 0 <= j <= J <= 60."""
    for J in range(1, 61):
        top = Rat(J**J, factorial(J))
        for j in range(0, J + 1):
            if Rat(J**j, factorial(j)) > top:
                return False
    return True


@theorem
def the_lie_step_weight_count():
    """The exact parts hold; the analytic parts are named below."""
    return (
        the_outer_bracket_with_rho_b_is_p_cubed_times_the_plain_bracket()
        and explicit_terms_from_two_on_and_the_remainder_have_weight_at_least_s_plus_6()
        and the_first_term_of_rho_b_is_exactly_s_plus_3_and_is_the_only_one_below_s_plus_6()
        and a_loss_of_three_delta_per_step_needs_delta_sigma_over_six_n()
        and term_counts_of_a_bracket()
        and the_factorial_ratio_is_largest_at_j_equal_J()
        and sorry(
            "Cauchy inequality on sup-norm tubes: for z in T_{sigma-d}, a disc of radius d in one coordinate "
            "stays in T_sigma, so |d_k f| <= sup|f|/d on T_{sigma-d}; and the iteration of W1 over J brackets "
            "each losing delta/J gives |ad_G^j F| <= A (24 C J / delta)^j p^(a+jb) on T_{sigma-j delta/J}"
        )
        and sorry(
            "flow existence: a holomorphic field bounded by delta/2 on T_{sigma-delta} has a solution from any "
            "z0 in T_{sigma-2delta} on [0,1] that stays in T_{sigma-delta} (bounded velocity, continuation)"
        )
        and sorry(
            "Taylor with integral remainder along the flow, d/dt F o Phi^t = {F,G} o Phi^t, and the bound "
            "|r_J| <= sup|ad^J F| / J!  with  J^J / J! <= e^J"
        )
    )
