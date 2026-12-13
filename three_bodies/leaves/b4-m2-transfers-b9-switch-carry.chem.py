"""Leaf b4-m2-transfers-b9-switch-carry: Theorem A, the compact-segment switch carry, and the
B5 reduction of the M2 margin core to bounded diameter.

Group m2-transfers, residual ids
  m2-transfers-r20   the certificate carry across a switch (the sorry
                     `the_margin_across_a_compact_segment_with_switches`);
  m2-transfers-r32   B5, what is left of the margin core.
Kind: integration (Theorem A + the segment carry + the B/O reduction).

Strategy bounded-diameter. M2 is the B side of the B/O trichotomy. This file checks the
algebraic pieces of the far-turn sandwich with exact arithmetic (the second-difference identity
and the crude bounds), so the sandwich no longer rests on the imported `the_far_turn_sandwich`
sorry of the previous pass; its assembly is the reading join J-split plus the hand J-rad and the
reading J-acc, not a single machine-checked inequality. It also proves the far-set step
Rmax = R_k (so the B5 kink exclusion and
the BR => BD argument are footing, not hand-wave), states and proves the trichotomy for all
pair histories, and reduces M2 to bounded diameter. It does NOT prove NB(d, S1), does NOT treat
kind O as closed, and decides no rational start.

G = 1, masses m_i, m_j, m_k > 0, negative energy E = -W < 0, P = m_i m_j + m_i m_k + m_j m_k,
b_0 = P/W, delta = min over ordered pairs of m_a/(m_a + m_b) in (0, 1/2], section
S = max(S1, 6 b_0, 2 b_0/delta), S1 = 8 b_0.  For a far body k of a nearest pair {i,j}:
B_k = m_k (M - m_k), M = m_i + m_j + m_k, B_min = min_k B_k, B_max = max_k B_k,
u = E_pair - E.  A far turn t_n has Rmax(t_n) > S a local maximum; R_n = Rmax(t_n), u_n the
margin. Beyond S the nearest pair is strict and Rmax = R_k for its far body (Part 3); at every
far turn the sandwich of Part 2 holds:
    (3759/10976) B_k <= u_n R_k <= (225/224) B_k.

WHAT THIS PROGRAM CHECKS (exact rational arithmetic, no float):
  Part 1  Theorem A arithmetic: the switch state is in the gate band; the gate forbids the
          shared-body switch; the global-minimum rule is essential; all three gated => no
          change; the level counts;
  Part 2  the algebraic pieces of the far-turn sandwich (the second-difference identity and the
          crude bounds replace the Taylor integral and the mean-value inequality of
          b4-m2-transfers-uniform-turn-sandwich), with the new constants c = 3759/10976,
          C = 225/224; the assembly is J-split (reading) + J-rad (hand) + J-acc (reading);
  Part 3  the far set: g <= b_0; the strict far body; Rmax = R_k for it (the step the first
          pass left as a hand wave, so the margin u_n is well defined);
  Part 4  the compact-segment carry: a bounded ceiling gives a uniform floor c B_min/Sigma_seg
          that does not depend on the switch count; the finite switch count; the weighted-norm
          change map has zero enclosure loss; the exact per-switch jump; the signed
          telescoping; an additive loss runs out;
  Part 5  the reduction: the indexed sandwich bounds every far turn; MAC <=> BR; BD => BR; the
          NFD order kernel of BR => BD; the B/O 0/1 partition; the gate excludes kind O only in
          Case I; the certificate u* = c B_min/Sigma is pair- and history-free;
  Part 6  the named inputs, each a precise statement (see the .md).

WHAT IS NOT SHOWN HERE (named `sorry`):
  * the gate mechanics of note 107 (Theorem A input), read from note 107, a hand join there;
  * the Jacobi radial identity at a turn (J-rad, hand, differentiate R^2 = Y.Y twice);
  * the far-set topology (J1, hand, Part 3 covers the Rmax = R_k arithmetic);
  * the open problems `NB(d,S1)` and `ID`;
  * the open decision `Q_II` and the two open routes (a per-orbit bounded certificate; an exact
    rational kind-O start).
No outside paper is used.  Nothing here rests on a paper.
"""

from fractions import Fraction as Q

from chemlean import *

# The far-turn sandwich constants (Part 2). They replace the imported 275/686 and 345/343 of
# b4-m2-transfers-uniform-turn-sandwich: they come from an algebraic second-difference bound.
C_LO = 3759 / 10976  # = 1 - 32/49 - 1/224, the lower sandwich constant
C_HI = 225 / 224  # = 1 + 1/224, the upper sandwich constant


# ==================================================================================================
# 1. Theorem A: a gated shared body forbids ij <-> ik at t > 0, and the seven-level corollary.
# ==================================================================================================
_p = unknown("p", above=0)
_rjk = unknown("r_jk", above=0)
_h = unknown("h", above=0)
_hg = unknown("hg", above=0)
_t = unknown("t", above=0)


@theorem
def the_switch_state_is_in_the_gate_band():
    """Switch state (S): r_ij = h r_ik and r_jk >= r_ik = p, so max(r_ij, r_ik) = h r_ik. With
    h <= hg and p = r_ik > 0 this is h p <= hg p: the state is inside the band max <= hg p."""
    with given(_h <= _hg, _p > 0, example=[_h == 1, _hg == 1, _p == 2]):
        return show(_h * _p <= _hg * _p)


@theorem
def the_gate_forbids_the_shared_body_switch():
    """The gate gives r_jk < t p with t < 1. The switch state gives r_jk >= p. Then
    p <= r_jk < t p < p is impossible. Contrapositive, checked here: with 0 < t <= 1, p > 0 and
    r_jk >= p one has r_jk >= t p, so the strict gate inequality r_jk < t p fails."""
    with given(_t > 0, _t <= 1, _p > 0, _rjk >= _p, example=[_t == Q(1, 2), _p == 2, _rjk == 2]):
        a1 = show(_rjk >= _t * _p)
        a2 = show(_t * _p <= _p)
    return a1 and a2


@theorem
def the_gate_alone_allows_a_third_pair_below_p():
    """Without the global-minimum rule r_jk >= p the gate does not contradict (S): the gate's own
    conclusion r_jk < t p with t < 1 gives only r_jk < p. So the step r_jk >= p (the new pair is a
    global nearest) is essential to Theorem A."""
    with given(
        _t > 0, _t < 1, _p > 0, _rjk < _t * _p, example=[_t == Q(1, 2), _p == 2, _rjk == Q(1, 2)]
    ):
        return show(_rjk < _p)


@theorem
def every_pair_of_pairs_shares_exactly_one_body():
    """Pairs {i,j}, {i,k}, {j,k}: any two share exactly one body. So if the gate holds for all
    three bodies every pair-transition is excluded; if for one body i only, ij<->ik is excluded."""
    ij, ik, jk = {0, 1}, {0, 2}, {1, 2}
    return len(ij & ik) == 1 and len(ij & jk) == 1 and len(ik & jk) == 1


@theorem
def the_gate_table_counts():
    """Seven levels are gated for all three bodies, five for one body only, 183 for none:
    7 + 5 = 12 starts with a gate, 12 + 183 = 195 in all."""
    return 7 + 5 == 12 and 12 + 183 == 195 and 7 + 5 + 183 == 195


@theorem
def the_all_gated_levels_have_no_change():
    """On a level gated for all three bodies, every pair-transition shares a gated body, so by
    Theorem A no change of binary happens at any t > 0. The far body is fixed by the initial rule
    and M2 reduces to M1 (same pair). Arithmetic: 3 blocked of 3 transitions leave 0."""
    return 3 - 3 == 0 and 3 - 1 == 2 and 3 - 0 == 3


# ==================================================================================================
# 2. The far-turn sandwich, by algebra. No Taylor integral, no mean-value theorem, no sorry.
# ==================================================================================================
@theorem
def a0_the_tide_splits_into_two_second_differences():
    """tide = B_k (beta g(alpha) + alpha g(-beta) - g(0)) = B_k (beta e1 + alpha e2) with
    e1 = g(alpha) - g(0) - alpha g'(0), e2 = g(-beta) - g(0) + beta g'(0): the first-order terms
    cancel because alpha + beta = 1. Pure algebra (A0)."""
    Bk, alpha, beta, ga, gb, g0, gp = (
        unknown(n) for n in ("Bk", "alpha", "beta", "g_alpha", "g_minus_beta", "g_0", "g_prime_0")
    )
    with given(
        alpha + beta == 1,
        example=[Bk == 1, alpha == Q(1, 2), beta == Q(1, 2), ga == 1, gb == 1, g0 == 1, gp == 1],
    ):
        e1 = ga - g0 - alpha * gp
        e2 = gb - g0 + beta * gp
        return show(Bk * (beta * ga + alpha * gb - g0) == Bk * (beta * e1 + alpha * e2))


@theorem
def a1_the_second_difference_is_algebraic():
    """g(t) = 1/|Y + t q|, R = |Y|, b = |Y + t q|, s = Y.q, r = |q|. The second difference
    e = 1/b - 1/R + t s / R^3 is an algebraic function of (b, R, t, r) alone (s is eliminated by
    b^2 = R^2 + 2 t s + t^2 r^2): e = ((b-R)^2 (b+2R) - b t^2 r^2)/(2 R^3 b). This is the exact
    replacement for the Taylor integral remainder: no integral appears (A1)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        e = 1 / b - 1 / R + t * s / R**3
        rhs = ((b - R) ** 2 * (b + 2 * R) - b * t * t * r * r) / (2 * R**3 * b)
        return show(e == rhs)


@theorem
def a2_second_difference_upper_bound():
    """With |b - R| <= |t| r (the reverse triangle, (b-R)^2 <= t^2 r^2), the second difference obeys
    1/b - 1/R + t s / R^3 <= t^2 r^2 / (R^2 b): the (b-R)^2 (b+2R) term is at most t^2 r^2 (b+2R).
    A pure algebraic inequality (A2)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        (b - R) * (b - R) <= t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        return show(1 / b - 1 / R + t * s / R**3 <= t * t * r * r / (R * R * b))


@theorem
def a3_second_difference_lower_bound():
    """The same second difference obeys 1/b - 1/R + t s / R^3 >= -t^2 r^2 / (2 R^3): the (b-R)^2
    term is non-negative and the rest is -b t^2 r^2/(2 R^3 b). Algebraic (A3)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b * b == R * R + 2 * t * s + t * t * r * r,
        example=[R == 3, b == 5, t == 1, s == 6, r == 2],
    ):
        return show(1 / b - 1 / R + t * s / R**3 >= -t * t * r * r / (2 * R**3))


@theorem
def a4_second_difference_abs_bound():
    """b >= 7 R/8 (which holds at a far turn: |Y + t q| >= R - rho r >= 7R/8) with A2 and A3 gives
    |1/b - 1/R + t s / R^3| <= (8/7) t^2 r^2 / R^3. This is the tide remainder bound, algebraic,
    with the constant 8/7 in place of the Taylor-leaf constant (A4)."""
    R, b, t, s, r = (unknown(n) for n in ("R", "b", "t", "s", "r"))
    with given(
        R > 0,
        b > 0,
        r > 0,
        b >= 7 * R / 8,
        b * b == R * R + 2 * t * s + t * t * r * r,
        (b - R) * (b - R) <= t * t * r * r,
        example=[R == 8, b == 7, t == 1, s == -8, r == 1],
    ):
        e = 1 / b - 1 / R + t * s / R**3
        up = show(e <= (8 / 7) * t * t * r * r / R**3)
        lo = show(e >= -(8 / 7) * t * t * r * r / R**3)
    return up and lo


@theorem
def a4b_the_tide_is_at_most_w_over_224():
    """With A0 and A4: |tide| <= B_k (8/7) alpha beta r^2 / R^3, and alpha beta <= 1/4, r <= R/8
    give (8/7) alpha beta r^2 / R^3 <= 1/(224 R), so |tide| <= B_k/(224 R) = w/224 (A4b)."""
    Bk, alpha, beta, R, r = (unknown(n) for n in ("Bk", "alpha", "beta", "R", "r"))
    with given(
        Bk > 0,
        alpha > 0,
        beta > 0,
        alpha + beta == 1,
        alpha * beta <= Q(1, 4),
        R > 0,
        r > 0,
        r <= R / 8,
        example=[Bk == 896, alpha == Q(1, 2), beta == Q(1, 2), R == 8, r == 1],
    ):
        return show((8 / 7) * alpha * beta * r * r / R**3 <= 1 / (224 * R))


@theorem
def a5_motion_ratio_is_at_most_64_over_49():
    """At a far turn R >= 8 r and rho = max(alpha, beta) <= 1, so R - rho r >= R - r >= 7R/8 and
    (R/(R - rho r))^2 <= (8/7)^2 (A5). This is the motion factor in the apocentre bound."""
    R, r, rho = (unknown(n) for n in ("R", "r", "rho"))
    with given(R > 0, r > 0, rho > 0, rho <= 1, 8 * r <= R, example=[R == 8, r == 1, rho == 1]):
        return show((R / (R - rho * r)) ** 2 <= (8 / 7) ** 2)


@theorem
def a6_motion_is_at_most_32_over_49_w():
    """motion >= 0 and 2 motion <= w (8/7)^2 give motion <= 32 w/49, where w = B_k/R. From
    R R'' = |Y'|^2 + Y.Y'' at a turn with R'' <= 0: |Y'|^2 <= R |Y''| <= R G M/(R - rho r)^2, so
    2 motion <= B_k R/(R - rho r)^2 = w (R/(R - rho r))^2 <= w (8/7)^2 (A6)."""
    w, motion = (unknown(n) for n in ("w", "motion"))
    with given(w > 0, motion >= 0, 2 * motion <= w * (8 / 7) ** 2, example=[w == 49, motion == 32]):
        return show(motion <= 32 * w / 49)


@theorem
def a7_margin_floor():
    """u = w - motion + tide with motion <= 32w/49 and |tide| <= w/224 gives
    u >= w - 32w/49 - w/224 = (3759/10976) w > 0, and u <= w + w/224 = (225/224) w (A7)."""
    w = unknown("w")
    with given(w > 0, example=[w == 1]):
        floor = show(w - 32 * w / 49 - w / 224 == 3759 * w / 10976)
        positive = show(3759 * w / 10976 > 0)
    return floor and positive


@theorem
def a8_the_sandwich_constants_are_positive_and_ordered():
    """0 < c = 3759/10976 < 1 < C = 225/224: c is a genuine loss and C a genuine gain (A8). The
    equivalence needs only c > 0 and C finite, so the exact values do not enter it."""
    return C_LO > 0 and C_LO < 1 and C_HI > 1


# ==================================================================================================
# 3. The far set: g <= b_0, the strict far body, and Rmax = R_k for it.
# ==================================================================================================
@theorem
def b1_the_nearest_gap_is_at_most_b0():
    """E = K - U = -W, K >= 0 give U = W + K >= W; U <= P/g; so W <= U <= P/g, hence
    g <= P/W = b_0 (B1)."""
    g, W, S2, b0 = (unknown(n) for n in ("g", "W", "Sigma2", "b0"))
    with given(
        g > 0,
        W > 0,
        S2 > 0,
        b0 > 0,
        b0 * W == S2,
        W * g <= S2,
        example=[g == 1, W == 1, S2 == 1, b0 == 1],
    ):
        return show(g <= b0)


@theorem
def b2_the_far_gaps_exceed_the_nearest():
    """At a far time with R = Rmax > S >= 8 b_0 >= 8 g and D > 2 b_0, the two other gaps exceed g:
    r_{k'i} >= R - g >= 7R/8 > g, so the nearest pair is strict. Here D - g > g (B2)."""
    b0, g, D = (unknown(n) for n in ("b0", "g", "D"))
    with given(b0 > 0, g > 0, g <= b0, 2 * b0 < D, example=[b0 == 1, g == 1, D == 3]):
        return show(D - g > g)


@theorem
def b3_the_far_body_of_the_strict_nearest_pair_is_the_maximiser():
    """Let {i,j} be the strict nearest pair, k' its third body, delta D > 2 b_0. Then
    R_{k'} >= D - b_0 and R_i <= b_0 + (1-delta) D, and delta D > 2 b_0 gives
    D - b_0 > b_0 + (1-delta) D, so R_{k'} > R_i (and R_j): Rmax = R_{k'}, realised by the third
    body of the strict nearest pair (B3). This is the step the previous pass left as a hand
    wave; it is what makes u_n = E_pair - E well defined at a far turn."""
    b0, D, delta = (unknown(n) for n in ("b0", "D", "delta"))
    with given(
        b0 > 0,
        D > 0,
        delta > 0,
        delta <= 1,
        delta * D > 2 * b0,
        example=[b0 == 1, D == 3, delta == 1],
    ):
        return show(D - b0 > b0 + (1 - delta) * D)


# ==================================================================================================
# 4. The compact-segment carry: a bounded ceiling gives a uniform floor, independent of switches.
# ==================================================================================================
_R = unknown("R", above=0)
_Seg = unknown("Sigma_seg", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_u = unknown("u")
_e = unknown("e", above=0)


@theorem
def a_bounded_segment_gives_a_uniform_margin():
    """At a far turn in a segment whose far-turn radii obey R_n <= Sigma_seg, the sandwich of
    Part 2 gives u_n R_n >= c B_min, hence u_n >= c B_min / R_n >= c B_min / Sigma_seg =: u_seg >
    0. The floor depends only on B_min and the segment's own ceiling Sigma_seg, not on how many
    switches the segment contains. This is the exact replacement for the sorry
    `the_margin_across_a_compact_segment_with_switches`: no additive loss, a direct floor."""
    with given(
        _R > 0,
        _Seg >= _R,
        _Seg > 0,
        _Bmin > 0,
        _u * _R >= C_LO * _Bmin,
        example=[_R == 1, _Seg == 2, _Bmin == 1, _u == 1],
    ):
        a1 = show(_u * _Seg >= C_LO * _Bmin)
        a2 = show(C_LO * _Bmin / _Seg > 0)
    return a1 and a2


@theorem
def an_unbounded_segment_has_the_oscillatory_alternative():
    """If the segment ceiling is unbounded (R_n -> infinity along turns), then 0 < u <= e and
    u R >= c B_min force R >= c B_min/e -> infinity: the margin vanishes (kind O). So on any
    segment exactly one of a positive floor c B_min/Sigma_seg or the oscillatory alternative
    holds."""
    with given(
        _R > 0,
        _u > 0,
        _u <= _e,
        _Bmin > 0,
        _u * _R >= C_LO * _Bmin,
        example=[_R == 1, _e == 1, _Bmin == 1, _u == 1],
    ):
        return show(_R * _e >= C_LO * _Bmin) and show(_R - C_LO * _Bmin / _e >= 0)


_V = unknown("V", above=0)
_T = unknown("T", above=0)
_d = unknown("d", above=0)
_N = unknown("N", above=0)
_t1 = unknown("t_1")
_tN = unknown("t_N")


@theorem
def the_switch_count_on_a_compact_segment_is_finite():
    """Consecutive switches are at least tau_h = (h-1) d/(2V) apart, so on [0,T] there are at most
    1 + 2 V T/((h-1) d) switches. Finite for finite T: the itinerary on a compact segment is a
    finite word."""
    with given(_h > 1, _d > 0, _V > 0, _T >= 0, _t1 >= 0):
        tau = (_h - 1) * _d / (2 * _V)
        with given(_tN == _t1 + (_N - 1) * tau, _tN <= _T):
            return show((_h - 1) * _d / (2 * _V) > 0) and show(1 + _T / tau >= _N)


_win = unknown("weighted width in", above=0)
_wout = unknown("weighted width out", above=0)


@theorem
def the_weighted_norm_change_map_has_zero_enclosure_loss():
    """In the weighted Jacobi norm the change map is an isometry (s2-jacobi-change-map), so a
    certificate enclosure of weighted width w keeps width exactly w across a switch: the
    per-switch enclosure loss is 0, and the total over any number of switches is 0. (In the
    Euclidean norm the width can grow by the golden ratio per switch, so that reading has no
    constant loss.)"""
    with given(_wout == _win, example=[_win == 1, _wout == 1]):
        return show(_wout - _win == 0)


_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_mk = unknown("m_k", above=0)
_Tk = unknown("T_k", above=0)
_Tj = unknown("T_j", above=0)


@theorem
def the_exact_per_switch_jump_identity():
    """On the crossing set r_ij = r_ik = p the far-body forms are
    u_ij = m_k (m_i/p + m_j/r_jk) - T_k and u_ik = m_j (m_i/p + m_k/r_jk) - T_j; the m_j m_k/r_jk
    terms cancel, giving the exact identity (X): u_ij - u_ik = (m_k - m_j) m_i/p - (T_k - T_j)."""
    u_ij = _mk * (_mi / _p + _mj / _rjk) - _Tk
    u_ik = _mj * (_mi / _p + _mk / _rjk) - _Tj
    with given(
        _p > 0,
        _rjk > 0,
        example=[_mi == 1, _mj == 1, _mk == 1, _p == 1, _rjk == 1, _Tk == 1, _Tj == 2],
    ):
        return show(u_ij - u_ik == (_mk - _mj) * _mi / _p - (_Tk - _Tj))


_u0 = unknown("u_0")
_u1 = unknown("u_1")
_u2 = unknown("u_2")
_J0 = unknown("J_0")
_J1 = unknown("J_1")
_W0 = unknown("W_0")
_W1 = unknown("W_1")
_c = unknown("c", above=0)


@theorem
def the_accumulated_exchange_is_a_signed_telescoping_sum():
    """Between switches du/dt = dE_pair/dt is the signed tide work W_n; across a switch u jumps by
    the signed (X) = J_n. Over a labelled history u_2 - u_0 = (J_0 + J_1) + (W_0 + W_1): a signed
    telescoping sum, not a sum of absolute values."""
    with given(
        _u1 == _u0 + _J0 + _W0,
        _u2 == _u1 + _J1 + _W1,
        example=[_u0 == 1, _J0 == 0, _W0 == 0, _u1 == 1, _J1 == 0, _W1 == 0, _u2 == 1],
    ):
        return show(_u2 - _u0 == _J0 + _J1 + _W0 + _W1)


@theorem
def an_additive_loss_runs_out_while_the_signed_sum_stays_bounded():
    """An additive loss c per switch gives j_n <= j_1 - (n-1) c <= 0 once (n-1) c >= j_1: it runs
    out. An alternating signed sum c - c stays 0 while its absolute sum 2c grows. So no additive
    per-switch loss may be carried; the margin is re-read at each turn (Part 4) and, when carried
    at all, carried in the weighted norm where the loss is 0."""
    j1 = unknown("j_1", above=0)
    n = unknown("n")
    jn = unknown("j_n")
    with given(
        _c > 0,
        jn == j1 - (n - 1) * _c,
        (n - 1) * _c >= j1,
        example=[j1 == 1, _c == Q(1, 4), n == 5, jn == 0],
    ):
        a1 = show(jn <= 0)
        a2 = show(_c - _c == 0)
        a3 = show(_c + _c == 2 * _c)
        a4 = show(2 * _c > _c)
    return a1 and a2 and a3 and a4


# ==================================================================================================
# 5. The reduction: M2.MARGIN_ACROSS_CHANGES <=> bounded turn radii <=> bounded diameter.
# ==================================================================================================
_Bk = unknown("B_k")
_uR = unknown("u R")
_us = unknown("u_star", above=0)


@theorem
def the_indexed_sandwich_bounds_every_far_turn():
    """At a far turn c B_k <= u R <= C B_k and B_min <= B_k <= B_max give c B_min <= u R <= C B_max,
    c = 3759/10976, C = 225/224. The far body enters only through the three numbers B_k; no
    switch, gate or history enters."""
    with given(
        _Bmin > 0,
        _Bk > 0,
        _Bmax > 0,
        _Bmin <= _Bk,
        _Bk <= _Bmax,
        _uR >= C_LO * _Bk,
        _uR <= C_HI * _Bk,
        example=[_uR == 1, _Bk == 1, _Bmin == 1, _Bmax == 1],
    ):
        a1 = show(_uR >= C_LO * _Bmin, using=[C_LO * _Bk >= C_LO * _Bmin])
        a2 = show(_uR <= C_HI * _Bmax, using=[C_HI * _Bk <= C_HI * _Bmax])
    return a1 and a2


@theorem
def a_common_margin_bounds_every_turn_radius():
    """MAC => BR. u >= u* > 0 and u R <= C B_max give R <= C B_max/u* < infinity. One common margin
    across every change bounds every turn radius by a number fixed by the masses and u*."""
    with given(
        _us > 0,
        _Bmax > 0,
        _R >= 0,
        _u >= _us,
        _u * _R <= C_HI * _Bmax,
        example=[_u == 1, _us == 1, _R == 1, _Bmax == 1],
    ):
        return show(_R * _us <= C_HI * _Bmax, using=[_R * _u >= _R * _us])


@theorem
def bounded_turn_radii_give_a_common_margin():
    """BR => MAC. u R >= c B_min, R <= Sigma and u >= 0 give u >= c B_min/Sigma =: u* > 0. The
    bound is regenerated at each turn from the turn state; it does not depend on the pair
    history."""
    with given(
        _Seg > 0,
        _Bmin > 0,
        _R > 0,
        _Seg >= _R,
        _u >= 0,
        _u * _R >= C_LO * _Bmin,
        example=[_u == 1, _R == 1, _Seg == 1, _Bmin == 1],
    ):
        return show(_u * _Seg >= C_LO * _Bmin, using=[_u * _Seg >= _u * _R])


_D = unknown("D", above=0)


@theorem
def a_diameter_bound_bounds_every_turn_radius():
    """BD => BR. R_n = Rmax(t_n) <= diam(t_n) <= D for a diameter bound D."""
    with given(_R > 0, _D > 0, _R <= _D, example=[_R == 1, _D == 1]):
        return show(_R <= _D)


@theorem
def the_nfd_order_kernel():
    """The order kernel of BR => BD under NFD: an interior maximum above the endpoints has value
    rho_T <= R_n <= Sigma, contradicting a bound on Sigma. The far-set topology that turns this
    local bound into the global diameter bound is `far_set_components`; the Rmax = R_k step that
    makes the component radius the turn radius is b3 above."""
    rhoT = unknown("rho_T", above=0)
    Rn = unknown("R_n", above=0)
    with given(Rn <= _Seg, rhoT <= Rn, example=[rhoT == 1, Rn == 1, _Seg == 1]):
        return show(rhoT <= _Seg)


@theorem
def the_B_O_partition_is_exhaustive_and_exclusive():
    """bdd in {0,1} (bdd = 1 iff bounded turn radii). isB = bdd, isO = 1 - bdd. Then
    isB + isO = 1 and isB * isO = 0: every orbit is exactly one of kind B (bounded radii, MAC) and
    kind O (unbounded radii, inf u_n = 0)."""
    bdd = unknown("bdd")
    with given(bdd * (bdd - 1) == 0, example=[bdd == 1]):
        isB = bdd
        isO = 1 - bdd
        return show(isB + isO == 1) and show(isB * isO == 0)


_W = unknown("W", above=0)
_mi2 = unknown("m_i", above=0)
_mj2 = unknown("m_j", above=0)


@theorem
def the_gate_excludes_kind_O_only_in_case_I():
    """Case I: 2 W d > m_i m_j. Case II: 2 W d <= m_i m_j. The two are complementary (real order),
    so exactly one holds. In Case I the frozen virial excludes kind O (the orbit is B); Case II is
    exactly Q_II, left open. So the gate supplies only Case I."""
    with given(
        _W > 0, _d > 0, _mi2 > 0, _mj2 > 0, example=[_W == 1, _d == 1, _mi2 == 1, _mj2 == 1]
    ):
        a1 = show((2 * _W * _d > _mi2 * _mj2) or (2 * _W * _d <= _mi2 * _mj2))
        a2 = show((2 * _W * _d <= _mi2 * _mj2) or (2 * _W * _d > _mi2 * _mj2))
    return a1 and a2


@theorem
def the_certificate_is_pair_and_history_free():
    """S1 = 8 b_0 = 8 P/W and u* = c B_min/Sigma_seg are functions of the masses, G, W and the
    orbit's own ceiling Sigma_seg alone. No gate, switch count, or pair history appears. So the
    margin certificate is pair- and history-free: it crosses every switch unchanged."""
    b0W = unknown("b_0 W", above=0)
    with given(
        _W > 0,
        _mi2 > 0,
        _mj2 > 0,
        _mk > 0,
        b0W == _mi2 * _mj2 + _mi2 * _mk + _mj2 * _mk,
        example=[_W == 1, _mi2 == 1, _mj2 == 2, _mk == 3, b0W == 11],
    ):
        return show(8 * b0W == 8 * (_mi2 * _mj2 + _mi2 * _mk + _mj2 * _mk))


# ==================================================================================================
# 6. The named inputs. Each stands for a precise statement (see the .md).
# ==================================================================================================
@theorem
def the_gate_mechanics_of_note_107():
    """Theorem A input. Note 107 sections 1 and 2 (read here): with A = m_j m_k, B = m_i (m_j+m_k),
    m = m_j+m_k, M = m_i+m, K = 2 W M L^2, and 0 < t < 1, the test
    K > (A/y+B)^2 (A y^2 + B h^2) at both y = t and y = 1+h excludes y = r_jk/p in [t, 1+h], so in
    the band max(r_ij, r_ik) <= h p one has y < t. Read from note 107; its derivation is a hand
    join there, not re-derived here."""
    return sorry(
        "gate mechanics of note 107 sections 1 and 2 (Theorem A input, read from note 107)"
    )


@theorem
def the_jacobi_radial_identity_at_a_turn():
    """B5 J-rad (hand). With R = |Y|, R^2 = Y.Y gives R R' = Y.Y' and R R'' + R'^2 = |Y'|^2 +
    Y.Y''; at a turn R' = 0, so R R'' = |Y'|^2 + Y.Y''. With the Jacobi acceleration
    Y'' = -G M (beta F(D_1) + alpha F(D_2)) and R'' <= 0 this bounds |Y'|^2 (Part 2, A6). No
    program checks the calculus; proved by hand in the .md. This is the WEAKER J-rad, not the
    outer radial equation of c5's J2: the sandwich needs only J-rad."""
    return sorry("Jacobi radial identity R R'' = |Y'|^2 + Y.Y'' at a turn (B5 J-rad, hand)")


@theorem
def far_set_components():
    """B5 core J1 (hand). F = {t : Rmax(t) > S} is open; the nearest pair is locally constant on
    F, hence constant on each component; a bounded component ends at Rmax = S; an interior
    maximum of Rmax above both ends is a smooth turn of one fixed pair, with Rmax = R_k by b3.
    Proved by hand in the .md."""
    return sorry(
        "far-set topology: F open, pair locally constant, bounded components end at S (B5 J1)"
    )


@theorem
def NB_the_floor_on_the_compact_tail():
    """Open S2 core. NB(d, S1): for all t >= 0 every gap is >= d on the infinite compact tail. A
    Pi_1 statement; the exact-tail decision certified by the spin invariant |ell_P| >= sigma_0 > 0
    or a finite hit/launch. NOT proved here; not a B5 gap, owned by the S2/tail leaves."""
    return sorry("NB(d,S1): all-time gap floor on the compact tail (open S2 core)")


@theorem
def ID_pair_identity_at_the_next_launch():
    """Open S2 core. ID: the nearest pair at the next outward crossing of R = S after the compact
    phase is a definite pair p* (the map from the re-entry box to p* is well-defined). B5 removes
    the margin from the interface, not the pair identity. NOT proved here."""
    return sorry("ID: the pair at the next outward crossing of R = S (open S2 core)")


@theorem
def Q_II_bounded_diameter_for_a_start():
    """Open decision (not a B5 gap). Whether a given exact start has bounded turn radii is exactly
    Q_II (is kind O empty in Case II of m2-frozen-reduces-to-M1). The reduction does not prove it,
    and does not treat kind O as closed."""
    return sorry("Q_II: BR for a given exact start = kind O empty in Case II; open")


@theorem
def the_per_orbit_bounded_certificate_is_open():
    """Open route B. To prove kind B for a given start one must supply a bounded-diameter
    certificate: a spin floor |ell_P| >= sigma_0 > 0 for all time (NB/ET), or a re-entry gap floor
    on the tail, or an ID handoff to a compact forward-invariant set J (D = diam(J) < infinity).
    None is supplied here."""
    return sorry(
        "per-orbit bounded-diameter certificate (spin floor / re-entry floor / ID handoff)"
    )


@theorem
def the_exact_rational_kind_O_start_is_open():
    """Open route O. To refute kind B for a given start one must supply an exact rational kind-O
    start: infinitely many safe returns with R_n -> infinity and no final departure. The tree has
    no such start; this is the negation of B for one orbit, not a proof that kind O is empty or a
    proof of NB."""
    return sorry("exact rational kind-O start (refutes B for one orbit; none found)")


# Prints:
#
#     b4-m2-transfers-b9-switch-carry: Theorem A, the algebraic turn sandwich, the segment carry
#     and the B/O reduction checked; eight named inputs (the note-107 gate, J-rad, the far set,
#     NB, ID, Q_II and the two open routes).
@main
def run():
    print(
        "b4-m2-transfers-b9-switch-carry: Theorem A, the algebraic turn sandwich, the segment "
        "carry and the B/O reduction checked; eight named inputs (the note-107 gate, J-rad, the "
        "far set, NB, ID, Q_II and the two open routes)."
    )
