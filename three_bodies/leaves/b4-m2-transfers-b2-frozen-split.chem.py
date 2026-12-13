"""Leaf B, node M2, lemma b2: the frozen-gate split, and the exact extent of the note-107 method.

Joins made by reading, which no program checks (all hand proofs written in the sources named, and
read in full for this leaf):

- note 107 sections 1 and 2: with d > G0 the order of r_ij and r_ik is frozen on every safe prefix,
  and d W > A. The sorry `the_gate_freezes_the_order`.
- note 107 section 4: in Case I (2 W d > m_i m_j) the concavity estimate bounds the diameter. The
  sorry `the_case_one_concavity_diameter_bound`.
- m2-frozen-reduces-to-M1.md section 5: the explicit Case II start escapes. The bootstrap (Jacobi
  equations, the tide bound, the radial identity, the continuity argument) is a hand proof written
  there and re-checked step by step here; its numbers are re-checked exactly below. The sorry
  `the_bootstrap_for_the_escaping_start`.
- b4-m2-transfers-all-pair-trichotomy.md (read): a common turn margin holds iff
  sup_n R_n < infinity.
  The sorry `the_rmax_margin_iff_bounded` (Theorem T there, not re-proved here).

New here, and machine-checked for all data:

- `the_concavity_constant_is_nonpositive_in_case_two`: the comparison constant of the note-107 /
  note-92 concavity estimate, H(R0) = 2W - a/d - 2P/(R0-b) - 2 n1 c b^2/(R0-b)^3, is at most
  2(W - a/(2d)) = 2 delta, so in Case II (2 W d <= a) it is <= 0 for every R0 > b. The method's
  constant is never positive in Case II: that method cannot give a diameter bound there.
- `a_large_turn_radius_makes_the_concavity_constant_positive`: conversely, if 2 W d > a then
  delta > 0, and any R0 = b + T with delta T^3 > P T^2 + n1 c b^2 makes H > 0. So the concavity
  method's constant can be made positive exactly in Case I: the split 2 W d > m_i m_j is exactly
  the boundary of that method.

Sources: note 107 (read in full); m2-frozen-reduces-to-M1.md (read in full); r2-g3-s2-caseII-
restated-trichotomy.md sections 8.3, 8.4 (read); b4-m2-transfers-all-pair-trichotomy.md (read);
LEAF_B.md, CONTINUE.md, leaves/README.md (read). No outside paper. No float run.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# Part A. The gate freezes the order and gives the width b.
# ==================================================================================================


@theorem
def the_reciprocal_falls_with_distance():
    """rik >= r > 0 and mi, mk > 0 give mi*mk/rik <= mi*mk/r."""
    mi, mk, r, rik = (unknown(name, above=0) for name in ("mi", "mk", "r", "rik"))
    with given(r > 0, rik >= r):
        return show(mi * mk / rik <= mi * mk / r)


@theorem
def the_interaction_is_at_most_A_over_d_plus_B_over_r():
    """U = mi*mj/r + mi*mk/rik + mj*mk/rjk. With r <= rik and d <= rjk, U <= mj*mk/d +
    (mi*mj + mi*mk)/r."""
    mi, mj, mk, r, rik, rjk, d = (
        unknown(name, above=0) for name in ("mi", "mj", "mk", "r", "rik", "rjk", "d")
    )
    with given(r > 0, d > 0, rik >= r, rjk >= d):
        return show(
            mi * mj / r + mi * mk / rik + mj * mk / rjk <= mj * mk / d + (mi * mj + mi * mk) / r
        )


@theorem
def a_positive_excess_gives_the_width_b():
    """W <= A/d + B/r, W > A/d, r > 0, B > 0 give r <= B/(W - A/d)."""
    A, B, W, d, r = (unknown(name, above=0) for name in ("A", "B", "W", "d", "r"))
    with given(r > 0, d > 0, A / d < W, A / d + B / r >= W):
        return show(r <= B / (W - A / d))


@theorem
def the_frozen_order_bounds_the_pair_by_b():
    """With d > G0 and the order of r_ij, r_ik frozen, the pair width is r_ij <= b = B/(W - A/d),
    A = m_j m_k, B = m_i(m_j + m_k). Energy gives W <= U; the frozen order gives r_ik >= r_ij, and
    no hit gives r_jk >= d; so W <= A/d + B/r_ij, and W > A/d from the gate."""
    return (
        the_reciprocal_falls_with_distance()
        and the_interaction_is_at_most_A_over_d_plus_B_over_r()
        and a_positive_excess_gives_the_width_b()
    )


# ==================================================================================================
# Part B. The Case I / Case II split is the sign of delta = W - m_i m_j/(2d).
# ==================================================================================================


@theorem
def case_one_is_delta_positive():
    """2 W d > a and d > 0 give delta = W - a/(2d) > 0."""
    W, d, a = (unknown(name, above=0) for name in ("W", "d", "a"))
    with given(d > 0, 2 * W * d > a):
        return show(W - a / (2 * d) > 0)


@theorem
def case_two_is_delta_nonpositive():
    """2 W d <= a and d > 0 give delta = W - a/(2d) <= 0."""
    W, d, a = (unknown(name, above=0) for name in ("W", "d", "a"))
    with given(d > 0, 2 * W * d <= a):
        return show(W - a / (2 * d) <= 0)


@theorem
def case_two_puts_the_limit_axis_at_or_above_d():
    """2 W d <= a, W > 0, d > 0 give d <= a/(2W) = a_W."""
    W, d, a = (unknown(name, above=0) for name in ("W", "d", "a"))
    with given(W > 0, d > 0, 2 * W * d <= a):
        return show(d <= a / (2 * W))


@theorem
def the_limit_axis_is_below_b():
    """a = mi*mj, A = mj*mk, B = mi*(mj+mk), W > A/d > 0: a_W = a/(2W) < b = B/(W - A/d)."""
    mi, mj, mk, W, d = (unknown(name, above=0) for name in ("mi", "mj", "mk", "W", "d"))
    with given(mi > 0, mj > 0, mk > 0, W > 0, d > 0, mj * mk / d < W):
        return show(mi * mj / (2 * W) < mi * (mj + mk) / (W - mj * mk / d))


@theorem
def case_two_needs_a_heavy_middle_body():
    """L1 (m2-frozen-reduces-to-M1 section 2). If d > G0 (so d W > A = m_j m_k) and
    2 W d <= m_i m_j, then m_i > 2 m_k: in Case II the middle body is more than twice the far body.
    So whenever m_i <= 2 m_k the frozen input is in Case I and has a diameter bound."""
    mi, mj, mk, W, d = (unknown(name, above=0) for name in ("mi", "mj", "mk", "W", "d"))
    with given(d > 0, W > 0, mj > 0, mj * mk < W * d, 2 * W * d <= mi * mj):
        return show(mi > 2 * mk)


# ==================================================================================================
# Part C. The note-107 / note-92 concavity constant: positive exactly in Case I.
# ==================================================================================================


@theorem
def the_concavity_constant_is_nonpositive_in_case_two():
    """The comparison constant of the note-107 section 4 (note-92 concavity) estimate is
    H = 2W - a/d - 2P/(R0-b) - 2 n1 c b^2/(R0-b)^3, with a = m_i m_j, P = (m_i+m_j) m_k,
    n1 = a/(m_i+m_j), c = m_k. For R0 > b and P, n1, c > 0 the last two terms are positive, so
    H < 2W - a/d = 2 delta. In Case II (2 W d <= a) this is <= 0: H(R0) <= 0 for every R0 > b. The
    concavity method's constant is never positive in Case II, so that method yields no diameter
    bound there."""
    W, a, d, P, n1, c, b, R0 = (
        unknown(name, above=0) for name in ("W", "a", "d", "P", "n1", "c", "b", "R0")
    )
    with given(d > 0, b > 0, b < R0, P > 0, n1 > 0, c > 0, 2 * W * d <= a):
        return show(2 * W - a / d - 2 * P / (R0 - b) - 2 * n1 * c * b**2 / (R0 - b) ** 3 <= 0)


@theorem
def a_large_turn_radius_makes_the_concavity_constant_positive():
    """In Case I (2 W d > a, so delta = W - a/(2d) > 0): if R0 = b + T with T > 0 and
    delta T^3 > P T^2 + n1 c b^2, then H(b+T) = 2 delta - 2P/T - 2 n1 c b^2/T^3 > 0. So the
    concavity method's constant can be made positive exactly in Case I. Such T exists for every
    datum (the left side is cubic and the right quadratic in T): that existence is the archimedean
    step, a named join, not checked here."""
    W, a, d, P, n1, c, b, T = (
        unknown(name, above=0) for name in ("W", "a", "d", "P", "n1", "c", "b", "T")
    )
    with given(
        d > 0,
        b > 0,
        T > 0,
        P > 0,
        n1 > 0,
        c > 0,
        2 * W * d > a,
        (W - a / (2 * d)) * T**3 > P * T**2 + n1 * c * b**2,
    ):
        return show(2 * W - a / d - 2 * P / T - 2 * n1 * c * b**2 / T**3 > 0)


# ==================================================================================================
# Part D. Beyond the section the pair {i,j} is the nearest: M2 is vacuous there.
# ==================================================================================================


@theorem
def beyond_two_b_the_pair_is_the_nearest():
    """r <= b and R > 2b give R - b > b >= r, so r_ik, r_jk >= R - b > b >= r_ij."""
    r, b, R = (unknown(name, above=0) for name in ("r", "b", "R"))
    with given(b > 0, r <= b, 2 * b < R):
        return show(R - b > b) and show(R - b >= r)


@theorem
def above_the_section_the_pair_is_the_nearest():
    """rik <= R + r, rik > 3b, r <= b give R > 2b, hence R - b > b >= r. So at size above 3b the
    nearest pair is {i,j}."""
    r, b, R, rik = (unknown(name, above=0) for name in ("r", "b", "R", "rik"))
    with given(b > 0, r > 0, rik <= R + r, rik > 3 * b, r <= b):
        return show(2 * b < R) and show(R - b >= r)


@theorem
def a_compact_pair_change_keeps_the_far_body_near():
    """If r_jk is the nearest gap and r_ij <= b, then R <= r_jk + r_ij <= 2b: a change of the
    nearest pair to {j,k} can only happen with the far body within 2b, i.e. in a compact moment."""
    r_ij, r_jk, b, R = (unknown(name, above=0) for name in ("r_ij", "r_jk", "b", "R"))
    with given(b > 0, r_jk <= r_ij, r_ij <= b, r_jk + r_ij >= R):
        return show(2 * b >= R)


# ==================================================================================================
# Part E. An exact Case II start that stays frozen and escapes: no diameter bound in Case II.
# ==================================================================================================

MI, MJ, MK = Q(1), Q(1), Q(1, 100)
FLOOR = Q(1, 1000)
MU = MI + MJ
MTOT = MU + MK
N1 = MI * MJ / MU
F1 = MU * MK / MTOT
# Jacobi data: q = x_j - x_i, Q = x_k - (ij centre). All in the plane z = 0.
R_PAIR, U_PAIR = Q(3, 1000), Q(26)  # q0 = (3/1000, 0, 0), q0' = (0, 26, 0)
R_OUT, V_RAD, V_TAN = Q(1), Q(3), Q(1)  # Q0 = (1, 0, 0), Q0' = (3, 1, 0)

KIN = N1 * U_PAIR**2 / 2 + F1 * (V_RAD**2 + V_TAN**2) / 2
R_IK = R_OUT + R_PAIR * MJ / MU  # collinear start, so every gap is rational
R_JK = R_OUT - R_PAIR * MI / MU
POT = MI * MJ / R_PAIR + MI * MK / R_IK + MJ * MK / R_JK
W = POT - KIN
L = N1 * R_PAIR * U_PAIR + F1 * R_OUT * V_TAN
A, B, PAIR_A = MJ * MK, MI * (MJ + MK), MI * MJ
K = 2 * W * MTOT * L**2
T_GATE = Q(1, 2)
D = B + A * T_GATE**2
G0 = A / (W * (1 - B**2 * D / K))


def gate_poly(y):
    return (A / y + B) ** 2 * (A * y**2 + B)


@theorem
def the_start_is_in_the_frozen_case_two():
    """Middle body i, near neighbour j, far body k, h = 1, t = 1/2. Energy -W < 0; gate (1) at y = t
    and y = 2; d > G0; 2 W d <= m_i m_j (Case II); the order r_ij < r_ik, r_ij < r_jk; m_i > 2 m_k.
    Exact rational arithmetic."""
    return (
        W > 0
        and gate_poly(T_GATE) < K
        and gate_poly(Q(2)) < K
        and B**2 * D < K
        and FLOOR > G0
        and 2 * W * FLOOR <= PAIR_A
        and R_PAIR < R_IK
        and R_PAIR < R_JK
        and MI > 2 * MK
    )


RHO, D_STAR, V_PAIR = Q(1, 250), Q(1, 500), Q(37)
W_OUT = V_RAD / 2
X_OUT = R_OUT - RHO
TAU = MK * RHO / (W_OUT * X_OUT**2)  # bound on the integral of |tide on q| over all time
E0 = U_PAIR**2 / 2 - MU / R_PAIR  # Kepler energy of q per unit reduced mass
C0 = R_PAIR * U_PAIR  # its angular momentum per unit reduced mass
DE, DC = 2 * V_PAIR * TAU, 2 * RHO * TAU  # the bootstrap allowances


def kepler_f(e, c, r):
    return 2 * e * r**2 + 2 * MU * r - c**2


@theorem
def the_bootstrap_numbers_close():
    """The inequalities of section 5 of m2-frozen-reduces-to-M1.md, exactly:
    (a) v^2 (R0 - rho) > 4 M, so the far body keeps R >= R0 + (v/2) t;
    (b) R0 - rho > d, so the gaps to k stay above d;
    (c) 2 (e0 + DE + mu/d*) <= V^2, so |q'| <= V while |q| >= d*;
    (d) e0 + DE < 0 and c0 - DC > 0;
    (e) f < 0 at d* and at rho, f > 0 at the middle m, for every e, c in the allowances;
        and d < d* < r0 < rho."""
    m = MU / (-2 * E0)
    return (
        V_RAD**2 * X_OUT > 4 * MTOT
        and X_OUT > FLOOR
        and 2 * (E0 + DE + MU / D_STAR) <= V_PAIR**2
        and E0 + DE < 0
        and C0 - DC > 0
        and kepler_f(E0 + DE, C0 - DC, D_STAR) < 0
        and kepler_f(E0 + DE, C0 - DC, RHO) < 0
        and kepler_f(E0 - DE, C0 + DC, m) > 0
        and D_STAR < m < RHO
        and FLOOR < D_STAR < R_PAIR < RHO
        and kepler_f(E0, C0, R_PAIR) >= 0
    )


@theorem
def the_bootstrap_for_the_escaping_start():
    """Hand proof, section 5 of m2-frozen-reduces-to-M1.md (read in full and re-checked here): for
    this start, for all t >= 0 the motion exists, d* < |q| < rho, R >= 1 + 3t/2, so every gap stays
    above d and the diameter is unbounded. Every constant it uses is fixed by the exact rational
    data (rho, d*, V, w, X, tau, DE, DC, e0, c0), and each step is one of the four estimates of that
    section plus ODE continuation."""
    return sorry(
        "hand: Jacobi equations, tide bound, rates of e and c, and the continuity argument of "
        "m2-frozen-reduces-to-M1.md section 5"
    )


@theorem
def case_two_has_no_diameter_bound():
    """There is an exact start with d > G0 and 2Wd <= m_i m_j that is safe for all time, stays
    frozen (r_ij < r_ik), and whose diameter is unbounded. So no bound on the frozen data alone
    bounds the diameter in Case II."""
    return (
        the_start_is_in_the_frozen_case_two()
        and the_bootstrap_numbers_close()
        and the_bootstrap_for_the_escaping_start()
    )


# ==================================================================================================
# Part F. The named hand joins (note 107, and the Rmax trichotomy of the all-pair leaf).
# ==================================================================================================


@theorem
def the_gate_freezes_the_order():
    """note 107 sections 1, 2: with d > G0 the order of r_ij and r_ik is frozen on every safe
    prefix, and d W > A. Hand proof there, read in full, not re-derived."""
    return sorry("note 107 sections 1, 2: the gate freezes the order and gives d W > A")


@theorem
def the_case_one_concavity_diameter_bound():
    """note 107 section 4: with d > G0, the frozen order, and 2 W d > m_i m_j, the concavity
    estimate bounds the diameter on the entire safe prefix. Hand proof there, read in full. This
    leaf proves (Part C) that the estimate's constant can be made positive exactly in Case I, so
    the hypothesis 2 W d > m_i m_j is not removable from this route."""
    return sorry("note 107 section 4: the Case I concavity diameter bound")


@theorem
def the_rmax_margin_iff_bounded():
    """b4-m2-transfers-all-pair-trichotomy.md (read): under NOHIT and NFD, a common turn margin
    u_n >= u* > 0 holds iff sup_n R_n < infinity (Theorem T / Lemma B4). Not re-proved here."""
    return sorry(
        "Theorem T of b4-m2-transfers-all-pair-trichotomy.md: margin iff bounded turn radii"
    )


# ==================================================================================================
# Part G. The split, assembled.
# ==================================================================================================


@theorem
def the_frozen_gate_split():
    """The frozen-gate split.
    (A) d > G0 and frozen order give r_ij <= b = B/(W - A/d).
    (B) Case I (2 W d > m_i m_j): the concavity estimate bounds the diameter; the pair {i,j}
        is the nearest at every far turn, so M2 has no change to carry and reduces to M1 for the
        fixed pair.
    (C) Case II (2 W d <= m_i m_j): no diameter bound follows from the frozen data alone (the exact
        escaping start); the concavity method's constant is nonpositive for every R0 (Part C), so
        that method is unavailable too.
    (D) Beyond the section max(S1, 3b) the pair {i,j} is the nearest, so M2 is vacuous there."""
    return (
        the_frozen_order_bounds_the_pair_by_b()
        and case_one_is_delta_positive()
        and case_two_is_delta_nonpositive()
        and case_two_puts_the_limit_axis_at_or_above_d()
        and the_limit_axis_is_below_b()
        and case_two_needs_a_heavy_middle_body()
        and the_concavity_constant_is_nonpositive_in_case_two()
        and a_large_turn_radius_makes_the_concavity_constant_positive()
        and beyond_two_b_the_pair_is_the_nearest()
        and above_the_section_the_pair_is_the_nearest()
        and a_compact_pair_change_keeps_the_far_body_near()
        and the_start_is_in_the_frozen_case_two()
        and the_bootstrap_numbers_close()
        and the_gate_freezes_the_order()
        and the_case_one_concavity_diameter_bound()
        and the_rmax_margin_iff_bounded()
    )


# Prints:
#
#     W = 164.30358, L = 0.04895, K = 1.58264, G0 = 0.00017520, 2Wd = 0.32861
#     tau = 2.6881e-05, b = 0.0065455, delta = -335.69642
#
@main
def show_the_start():
    b = B / (W - A / FLOOR)
    delta = W - PAIR_A / (2 * FLOOR)
    print(
        f"W = {float(W):.5f}, L = {float(L):.5f}, K = {float(K):.5f}, "
        f"G0 = {float(G0):.8f}, 2Wd = {float(2 * W * FLOOR):.5f}"
    )
    print(f"tau = {float(TAU):.4e}, b = {float(b):.7f}, delta = {float(delta):.5f}")
