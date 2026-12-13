"""Lemma b4-x-integration-stale.  See b4-x-integration-stale.md.

Group x-integration, residual x-integration-r99 (stale corrections).

This program checks the exact arithmetic INSIDE the value-moving corrections, and it turns the
S1 and re-entry corrections into GENERAL (parametric) statements, so the correction is a theorem
rather than a single instance.  It re-derives no consumer of any correction, and it proves
nothing about the motion.

  * S1 far gaps: the apsidal factorisation J = (kappa/a)(p-d)(P-d) for the osculating ellipse,
    with GENERAL a, e, d (unknowns).  J >= 0 iff d is not strictly between the pericentre
    p = a(1-e) and the apocentre P = a(1+e); the corrected direction (d < P and J >= 0) gives
    p >= d; the FAR branch d >= P is where J >= 0 but r_min = p < d, it is nonempty for every
    0 < e < 1 (P = a(1+e) < 2a), so the round-1 hypothesis d <= 2a never excludes it.
  * M1 re-entry: the corrected loss is S^(-3/2), the claimed loss S^(-2); the corrected loss
    EXCEEDS the claimed one by the factor S^(1/2), so the correction is NOT conservative for a
    consumer that used the claimed floor.
  * the sandwich constant: 275/686 and 2325/4802 are both in (0, 1/2) and their ratio is 93/77,
    inside (1, 2): the correction is conservative for a consumer that used only positivity.
  * the c5-s2tail-B5 arithmetic 8/9 - 32/49 = 104/441.
  * the grid route: C(H) > 2H + 5 contradicts (CH) C(H) < H for every H > 0.

Joins by reading (no program checks them): the attribution of every old text to its carrier leaf,
and the consumer audit in the markdown (which consumer already uses the corrected value).  The
H-owned items (notes 183/184 C_new, note 187, note 89 tau1, H41) are reading joins in the
markdown; no claim here rests on them.
"""

from chemlean import *

# ---------------------------------------------------------------- 1. S1 far gaps

# Osculating ellipse: kappa = G(m1+m2) > 0, semimajor axis a > 0, eccentricity 0 <= e < 1.
# Pericentre p = a(1-e), apocentre P = a(1+e), minimal inner distance r_min = p.
# J = |s|^2 - kappa d (2 - d/a) = (kappa/a)(p-d)(P-d), the apsidal factorisation.

kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
_p = a * (1 - e)  # pericentre
_P = a * (1 + e)  # apocentre


def _J():
    # J as written in note 87: |s|^2 = kappa a (1-e^2), the second term from the threshold.
    return kappa * a * (1 - e**2) - kappa * d * (2 - d / a)


@theorem
def apsidal_factorisation():
    # J = (kappa/a) (p - d) (P - d): the product of the two apsidal margins.
    with given(a > 0):
        return show(_J() == kappa / a * (_p - d) * (_P - d))


@theorem
def corrected_direction_below_apocentre():
    # Corrected form, sharp: d < P = a(1+e) and J >= 0  =>  p >= d.
    # kappa/a > 0 and (p-d)(P-d) >= 0 with P-d > 0 force p-d >= 0.
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, d < _P), given(_J() >= 0):
        return show(_p >= d)


@theorem
def corrected_direction_at_most_a():
    # Corrected form, no e needed: d <= a and J >= 0  =>  p >= d.
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, d <= a), given(_J() >= 0):
        return show(_p >= d)


@theorem
def necessary_direction_holds_for_every_d():
    # p >= d and 0 <= e < 1  =>  J >= 0, with no condition of d against a.
    with given(a > 0, kappa > 0, e >= 0, e < 1, d > 0, _p >= d):
        return show(_J() >= 0)


@theorem
def false_branch_is_nonempty_for_every_eccentricity():
    # J >= 0 iff d <= p or d >= P.  On the FAR side d >= P, J >= 0 yet r_min = p < P <= d:
    # this is the false branch.  For every 0 < e < 1 it is nonempty inside d <= 2a, since
    # P = a(1+e) < 2a.  So the round-1 hypothesis d <= 2a never excludes it.
    with given(a > 0, e > 0, e < 1):
        return show(2 * a > _P) and show(_p < _P)


@theorem
def false_branch_point_has_J_positive_and_r_min_below_d():
    # a = 1, e = 1/2, d = 7/4 in the far branch (P, 2a) = (3/2, 2): J = (-5/4)(-1/4) = 5/16 > 0,
    # yet r_min = p = 1/2 < d, and d < 2a.
    k, aa, ee = 1, 1, exact("1/2")
    p, P = aa * (1 - ee), aa * (1 + ee)
    dd = exact("7/4")
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return (
        show(dd > P)
        and show(dd < 2 * aa)
        and show(exact("5/16") == J)
        and show(J > 0)
        and show(p < dd)
    )


@theorem
def round1_counterexample_at_the_apocentre():
    # a = 1, e = 1/2, d = 3/2 = P <= 2a: J = 0 and r_min = p = 1/2 < d.
    k, aa, ee = 1, 1, exact("1/2")
    p, P = aa * (1 - ee), aa * (1 + ee)
    dd = P
    J = k * aa * (1 - ee**2) - k * dd * (2 - dd / aa)
    return show(J == 0) and show(p < dd) and show(dd <= 2 * aa) and show(dd == P)


# ---------------------------------------------------------------- 2. M1 re-entry loss


@theorem
def reentry_leading_coefficient_is_double_the_reviewed_constant():
    # Step 5 of m1o-reentry: (18/5)/8 = 9/20 = 2 * (9/40) with c_* = 9/40.  The earlier draft
    # c_* = 9/20 is exactly twice the reviewed constant, and step 7 fails.
    lead = exact("18/5")
    c_star_reviewed = exact("9/40")
    c_star_draft = exact("9/20")
    return (
        (lead / 8 == c_star_draft)
        and (lead / 8 == 2 * c_star_reviewed)
        and c_star_draft != c_star_reviewed
    )


@theorem
def corrected_floor_is_lower_than_the_claimed_floor():
    # At S = 4 (k = 2, S = k^2) and C = 1: the claimed floor offset -C S^-2 = -1/16 is ABOVE the
    # true offset -C S^-3/2 = -1/k^3 = -1/8.  Since -1/8 < -1/16, a consumer that used the claimed
    # floor overstates the gap.
    k = 2
    S = k * k  # 4
    claimed = -1 / S**2  # -S^-2  = -1/16
    tfloor = -1 / (k**3)  # -S^-3/2 = -1/8  (S^(1/2) = k = 2)
    return (
        show(tfloor < claimed) and show(tfloor == exact("-1/8")) and show(claimed == exact("-1/16"))
    )


@theorem
def correction_is_not_conservative_for_the_reentry_floor():
    # For k >= 2 (S = k^2), the corrected loss S^(-3/2) = 1/k^3 exceeds the claimed S^(-2) =
    # 1/k^4 by the factor k = S^(1/2) >= 2.  The discrepancy is unbounded in S: the correction
    # strictly WEAKENS every consumer's floor, so no consumer can be left unreplayed.
    k = unknown("k", above=1)
    with given(k >= 2):
        S = k * k
        loss_corrected = 1 / (k**3)  # S^(-3/2)
        loss_claimed = 1 / (S**2)  # S^(-2)
        return show(loss_corrected == k * loss_claimed) and show(loss_claimed < loss_corrected)


# ---------------------------------------------------------------- 3. sandwich constant


@theorem
def both_sandwich_constants_are_positive_and_below_a_half():
    # c2-m1-a1 proves 275/686; K6 printed 2325/4802.  Both lie in (0, 1/2), so a consumer that
    # used only positivity (the existence of a positive lower bound) is unaffected.
    a1 = exact("275/686")
    k6 = exact("2325/4802")
    return a1 > 0 and k6 > 0 and a1 < exact("1/2") and k6 < exact("1/2") and a1 < k6


@theorem
def the_two_constants_agree_within_a_factor_two():
    # 2325/4802 : 275/686 = 93/77, which lies strictly between 1 and 2.
    ratio = exact("2325/4802") / exact("275/686")
    return show(ratio == exact("93/77")) and show(ratio > 1) and show(ratio < 2)


@theorem
def sandwich_decimal_is_a_truncation():
    # The stale text writes the K6 constant as "0.484"; 2325/4802 is strictly above 484/1000.
    return exact("2325/4802") > exact("484/1000")


# ---------------------------------------------------------------- 4. c5-s2tail-B5 arithmetic


@theorem
def b5_margin_arithmetic():
    # c5-s2tail-B5 (Theorem 4.1): 8/9 - 32/49 = 104/441, the constant its program does not check.
    return exact("8/9") - exact("32/49") == exact("104/441")


# ---------------------------------------------------------------- 5. the grid route


@theorem
def the_grid_hypothesis_is_vacuous():
    # r2-g6-r-ch-exponent-chain: the chain gives C(H) > 2H + 5 (planar).  Hypothesis (CH) of
    # r3-grid-approximation asks for C(H) < H for some H.  For every H > 0, 2H + 5 > H, so the two
    # cannot both hold: (CH) is refuted, and r3's grid use is void, not "pending replay".
    H = unknown("H", above=0)
    with given(H > 0):
        return show(2 * H + 5 > H)
