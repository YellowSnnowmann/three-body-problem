"""Leaf b4-s2-tail-b4-finite-turn-margin-no-carry: the turn margin is a state function, so every
consumer can drop the carried switch margin.

Setting (G = 1). E = -W < 0, masses > 0, no hit at d, no final departure (NFD, liminf Rmax <
infinity). Rmax(t) = max over the three pairs of the Jacobi distance R_k = |x_k - cm of the other
two|. A turn is a time with Rmax > S that is a local maximum of Rmax. At a turn the far body k is
the third body of the strict nearest pair {i,j}, R_n = Rmax(t_n), and u_n = E_pair(i,j) - E, with
c_k = m_k (m_i + m_j), c_min = min_k c_k, c_max = max_k c_k, Sigma = m1 m2 + m1 m3 + m2 m3,
b0 = Sigma/W.

What is checked here (exact algebra, no float):
- the nearest gap obeys g <= b0 (U >= W);
- the turn sandwich (L) and (U) with b = b0, hence the two-sided pinch (2/21) c_min/R_n <= u_n <=
  c_max/(R_n - b0);
- the sharp far-turn lower edge 8/9 - 32/49 = 104/441 > 0;
- kind B (sup R_n < infinity) gives the common margin u* = (2/21) c_min / sup R_n;
- a common margin gives the radius ceiling R_n <= b0 + c_max/u*;
- kind O forces inf u_n = 0 (u_n > 0 at every turn);
- the switch count N <= 1 + 2 V tau /((h-1)d) is a counting theorem with hypotheses, and the margin
  bound does not mention N: the two facts are independent, so no per-switch loss, summable loss or
  Lyapunov carry is on the margin path;
- a turn margin and a strict gap floor give a fresh launch margin J >= kappa (delta/2)^2 / a_hi.

Joins that no program checks (each a `sorry` below), all taken from the named leaves and NOT
re-derived here:
- J1 the Jacobi equations and the energy split (B4 section 1, kind-o-arithmetic J1);
- J3 a local maximum of Rmax is a turn of one R_k (B4 J3);
- J-kink beyond S1 the nearest pair is strict and locally constant, so R_n and u_n are functions of
  the turn state (B5 section 3, K3 Lemma 5.1);
- J4 no final departure means liminf Rmax < infinity (B4 J4, reading);
- J-open the open core: sup R_n < infinity for every rational start of the fibre (Q_II = statement P
  = Herman);
- J-S1 the S1 drift leaves are fed by the turn margin u* in place of a carried launch margin
  (B5 section 7, the unchecked proviso; = fresh-common-margin equivalence).

Sources (read/quoted status in the .md): c5-s2tail-B4-trichotomy-with-pair-changes.md,
c5-s2tail-B5-what-is-left-of-the-margin-core.md, b4-s1-excursions-k3-turn-margin.md,
b4-s2-tail-b4-analytic-kind-o-arithmetic.md, b4-s1-excursions-fresh-common-margin.md,
m2-band-transfer.md, r2-g3-s2-finite-segment-switch-budget.md, s2-switch-certificate-carry.md,
r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md, CORE-c5-s2tail.md.
No outside paper is used. No float is used.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_nearest_gap_is_bounded_by_the_energy():
    """K >= 0 and E = K - U = -W give U >= W. Each pair term m_a m_b / r_ab <= m_a m_b / g, where g is
    the smallest gap, so U <= Sigma / g. Hence W g <= Sigma, that is g <= b0 = Sigma / W."""
    W, g, S, K, U = (unknown(n) for n in ("W", "g", "Sigma", "K", "U"))
    with given(W > 0, g > 0, K >= 0, U == W + K, U * g <= S):
        return show(W * g <= S) and show(g <= S / W)


@theorem
def the_turn_margin_lower_bound_from_six_b0():
    """(L): c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0 for R >= 6 b, b > 0, c > 0."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        lower = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(lower >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_sharp_far_turn_lower_edge_is_104_over_441():
    """At a far turn the potential edge is 8 B/(9 R) and the kinetic edge is 32 B/(49 R), so the
    margin edge is (8/9 - 32/49) B/R. The exact value is 104/441 > 0."""
    return show(Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441)) and show(Fraction(104, 441) > 0)


@theorem
def the_two_sided_pinch_at_a_turn():
    """c_min <= c_k <= c_max. From u R >= (2/21) c_k get u R >= (2/21) c_min. From u (R - b) <= c_k
    get u (R - b) <= c_max. Both are read off the state at the turn; neither mentions a previous time."""
    u, R, b, ck, cmin, cmax = (unknown(n) for n in ("u", "R", "b", "ck", "cmin", "cmax"))
    with given(
        R > b, b > 0, R > 0, cmin > 0, cmin <= ck, ck <= cmax, u * R >= (2 / 21) * ck, u * (R - b) <= ck,
        example=[R == 10, b == 1, ck == 2, cmin == 1, cmax == 3, u == Fraction(1, 5)],
    ):
        return show(u * R >= (2 / 21) * cmin) and show(u * (R - b) <= cmax)


@theorem
def kind_b_gives_the_common_margin():
    """Kind B: sup_n R_n <= Sigma < infinity. With u_n R_n >= (2/21) c_min and R_n <= Sigma,
    u_n >= (2/21) c_min / Sigma > 0 at every turn. The margin is a number read off Sigma, with no
    sum over switches."""
    u, R, S, cmin = (unknown(n) for n in ("u", "R", "Sigma", "cmin"))
    with given(R > 0, R <= S, cmin > 0, u * R >= (2 / 21) * cmin):
        return show(u >= (2 / 21) * cmin / S) and show((2 / 21) * cmin / S > 0)


@theorem
def a_common_margin_gives_a_radius_ceiling():
    """A common margin u_n >= u* > 0 with u_n (R_n - b0) <= c_max gives R_n <= b0 + c_max/u*.
    No gate and no pair history is used."""
    u, R, b, cmax, ustar = (unknown(n) for n in ("u", "R", "b0", "cmax", "ustar"))
    with given(b >= 0, cmax > 0, ustar > 0, R > b, u >= ustar, u * (R - b) <= cmax):
        return show(R - b <= cmax / ustar) and show(R <= b + cmax / ustar)


@theorem
def kind_o_forces_a_vanishing_margin():
    """Kind O: the R_n are unbounded. With u_n R_n >= (2/21) c_min and u_n <= e, R_n >=
    (2/21) c_min / e along the unbounded subsequence. Since u_n > 0 at every turn, inf u_n = 0."""
    u, R, e, cmin = (unknown(n) for n in ("u", "R", "e", "cmin"))
    with given(e > 0, cmin > 0, u > 0, u * R >= (2 / 21) * cmin, u <= e):
        return show(R * e >= (2 / 21) * cmin) and show(R >= (2 / 21) * cmin / e)


@theorem
def the_margin_iff_bounded_turn_radii():
    """The two conversions together: a common margin e > 0 holds iff sup_n R_n <= b0 + c_max/e <
    infinity. (Forward: the radius ceiling. Backward: the common margin from Sigma.) The equivalence
    is the same for frozen pairs and for pair changes, because a turn is a state of Rmax."""
    u, R, b, cmax, e = (unknown(n) for n in ("u", "R", "b0", "cmax", "e"))
    with given(
        b >= 0, cmax > 0, e > 0, R > b, u >= e, u * (R - b) <= cmax,
        example=[R == 2, b == 1, cmax == 2, e == 1, u == 1],
    ):
        return show(R <= b + cmax / e)


@theorem
def the_switch_count_is_a_counting_theorem_with_hypotheses():
    """Counting only. Consecutive hysteresis changes are at least tau apart on [0, tau], so
    (N-1) k <= 2 V tau with k = (h-1) d > 0 (dwell-time lemma, a hypothesis). Then
    N <= 1 + 2 V tau /((h-1)d). No margin and no loss appears."""
    N, V, tau, h, d, k = (unknown(n) for n in ("N", "V", "tau", "h", "d", "k"))
    with given(V > 0, tau > 0, h > 1, d > 0, k == (h - 1) * d, (N - 1) * k <= 2 * V * tau,
        example=[V == 1, tau == 1, h == 2, d == 1, k == 1, N == 3],
    ):
        return show(N * k <= k + 2 * V * tau) and show(N <= 1 + 2 * V * tau / k)


@theorem
def the_margin_at_a_turn_does_not_mention_the_switch_count():
    """The margin path and the counting path are independent. The margin bound (2/21) c_min / Sigma
    is read off the turn state and Sigma alone; the count bound N <= 1 + 2 V tau /((h-1)d) is read off
    the data (V, tau, h, d) alone. Neither bound contains the other's variable, so no per-switch loss,
    summable loss or Lyapunov carry is needed to state the margin."""
    u, R, S, cmin, N, V, tau, h, d, k = (
        unknown(n) for n in ("u", "R", "Sigma", "cmin", "N", "V", "tau", "h", "d", "k")
    )
    with given(
        R > 0, R <= S, cmin > 0, u * R >= (2 / 21) * cmin,
        V > 0, tau > 0, h > 1, d > 0, k == (h - 1) * d, (N - 1) * k <= 2 * V * tau,
        example=[R == 10, S == 100, cmin == 1, u == 1, V == 1, tau == 1, h == 2, d == 1, k == 1, N == 3],
    ):
        return show(u >= (2 / 21) * cmin / S) and show(N <= 1 + 2 * V * tau / k)


@theorem
def a_turn_margin_and_a_strict_floor_give_a_fresh_launch_margin():
    """S1 feed (arithmetic only). The osculating periapsis margin is J = kappa (q - d)(2a - q - d)/a.
    With d + delta/2 <= q <= a <= a_hi, delta > 0, kappa > 0: J >= kappa (delta/2)^2 / a_hi. The
    launch value is recomputed from the current state, never carried, so no constant survives a
    switch."""
    q, a, d, dl, kappa, ahi = (unknown(n) for n in ("q", "a", "d", "delta", "kappa", "a_hi"))
    with given(
        kappa > 0, dl > 0, d > 0, a > 0, ahi > 0, a <= ahi, q >= d + dl / 2, q <= a,
        example=[q == Fraction(3, 2), a == 2, d == 1, dl == Fraction(1, 2), kappa == 1, ahi == 2],
    ):
        J = kappa * (q - d) * (2 * a - q - d) / a
        return show(2 * a - q - d >= q - d) and show(J >= kappa * (dl / 2) ** 2 / ahi)


@theorem
def the_jacobi_equations_and_the_energy_split():
    """J1. Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], R R'' = |Q'|^2 - R'^2 + Q.Q'', and
    with the centre of mass at rest E = E_pair + nu |Q'|^2/2 - Phi. Valid at every time and for every
    choice of far body; neither uses the gate. Hand calculus, B4 section 1 and kind-o-arithmetic J1."""
    return sorry("hand calculus: Jacobi equations and the energy split at a turn")


@theorem
def a_local_maximum_of_Rmax_is_a_turn_of_one_R_k():
    """J3. Rmax = max_k R_k. A local maximum of Rmax is a local maximum of one smooth R_k, so R' = 0
    and R'' <= 0 there; a continuous Rmax on a closed interval with an interior value above both ends
    has an interior maximum, a turn. B4 J3."""
    return sorry("elementary real analysis: local maximum of a max, second-derivative test")


@theorem
def the_far_set_has_a_strict_pair_beyond_the_section():
    """J-kink. Beyond S1 = 8 P/e the nearest gap r <= P/e <= R/8 < R, so the nearest pair is strict
    and locally constant, and Rmax = R of one fixed pair there. So R_n and u_n are functions of the
    turn state alone: there is no residue of the history. B5 section 3, K3 Lemma 5.1."""
    return sorry("hand: strict nearest pair beyond S1, so u_n is a state function of the turn")


@theorem
def no_final_departure_is_liminf_Rmax_finite():
    """J4. No final departure of any body means liminf Rmax < infinity (reading of the_end_state and
    fact_what_is_left; B4 J4)."""
    return sorry("by reading: the_end_state, fact_what_is_left")


@theorem
def is_kind_O_empty_for_every_rational_start():
    """J-open. The open core: sup_n R_n < infinity for every exact rational start of the fibre with
    E < 0, NOHIT(d), NFD (Q_II = statement P = Herman). To RETURN the explicit Sigma one must decide
    this. It is not proved, and nothing here decides it."""
    return sorry("open: Q_II = statement P = Herman, kind O empty for every rational start?")


@theorem
def the_S1_drift_is_fed_by_the_turn_margin():
    """J-S1. The S1 drift leaves DR and uniform-S* use a launch margin. The equivalence (fresh-common-
    margin) shows the launch margin is obtained FRESH from the exit state, j_* = kappa (delta/2)^2 /
    a_hi, given bounded diameter D and strict floor delta; and u* at turns is (2/21) c_min/sup R_n.
    So no carried constant is needed. Whether the DR and J-peri analytic inputs can themselves be fed
    by u* at turns is the unchecked proviso of B5 section 7 and is NOT proved here."""
    return sorry("open join: B5 section 7 proviso, the S1 drift fed by the turn margin u*")
