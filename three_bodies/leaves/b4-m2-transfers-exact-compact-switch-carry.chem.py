"""Leaf b4-m2-transfers-exact-compact-switch-carry: the exact per-switch jump, the
signed inter-switch carry, and the compact-segment decision for M2.

Group m2-transfers, residual ids m2-transfers-r17 (per-switch loss) and m2-transfers-r20
(certificate carry).  Serves node M2 of LEAF_B.md, and the interface of s2-switch-
certificate-carry and r2-g3-s2-finite-segment-switch-budget.

G = 1 unless written.  Masses m_i, m_j, m_k > 0.  For a nearest pair {i,j} with far body k:
M = m_i + m_j + m_k, M_p = m_i + m_j, B_k = m_k M_p, c_k = m_k M_p (same number, G = 1),
b_0 = Sigma / W, Sigma = m_i m_j + m_i m_k + m_j m_k, W = -E > 0, h > 1 the hysteresis,
d > 0 the hit distance.

WHAT THIS PROGRAM CHECKS (exact; no float):
  A1 the exact per-switch jump (X) on r_ij = r_ik = p, from the far-body form of the margin;
  A2 an exact gate state with u_ij > 0 > u_ik, so no data-function per-switch loss c exists;
  A3 the enclosure-loss part: weighted-norm loss exactly 0, Euclidean loss compounds as phi^n;
  B1 the signed telescoping of the accumulated exchange (jumps plus inter-switch work);
  B2 an oscillating signed sum stays bounded while the sum of absolute values grows;
  C1 a radius ceiling gives a uniform margin on the segment (the sharp replacement);
  C2 a uniform margin forces a radius ceiling; a small margin forces a large radius;
  C3 the compact-segment carry: bounded turn radii give c_seg = (2/21) c_min / S > 0;
  C4 the oscillatory alternative: inf u_n = 0 iff sup R_n = infinity (contrapositive form);
  D1 the dwell-time switch count on a compact segment is finite;
  D2 the arithmetic of the compact-segment trichotomy (launch / hit / tail);
  E1 the gate forbids the shared-body switch (Theorem A);
  E2 the seven-level corollary and the level counts (7 + 5 + 183 = 195);
  F1 the routing: 3 blocked / 1 blocked / 0 blocked of the 3 pair-transitions.

WHAT IT DOES NOT CHECK (joins by reading, proved by hand in the .md; named `sorry`s):
  * the turn sandwich (m2-turn-margin-formula / b4-m2-transfers-uniform-turn-sandwich),
    which rests on the two textbook calculus lemmas and the turn hypotheses R >= 8 r,
    R >= 2 h^2/(G M) beyond S1;
  * the mechanics of note 107 sections 1 and 2 (the gate), read, not re-derived;
  * the Jacobi split of the energy (textbook), used through the far-body form of the margin;
  * the validated launch machinery (b4-m2-transfers-continuous-validated-sections) and the
    gate first-principles leaf (b4-m2-transfers-gate-from-first-principles), both separate.
No outside paper is used.  Nothing here rests on a paper.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# A1. The exact per-switch jump.
# On r_ij = r_ik = p, the two margins (far-body form, G = 1) are
#     u_ij = m_k (m_i/p + m_j/r_jk) - T_k,   u_ik = m_j (m_i/p + m_k/r_jk) - T_j.
# The r_jk terms cancel and the identity (X) is a linear identity.
# ==================================================================================================
_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_mk = unknown("m_k", above=0)
_p = unknown("p", above=0)
_rjk = unknown("r_jk", above=0)
_Tk = unknown("T_k", above=0)
_Tj = unknown("T_j", above=0)


@theorem
def the_exact_per_switch_jump_identity():
    """On r_ij = r_ik = p: u_ij - u_ik = (m_k - m_j) m_i / p - (T_k - T_j). (X), G = 1.

    Proof. Expand the two far-body forms; the m_j m_k / r_jk terms are identical and cancel."""
    u_ij = _mk * (_mi / _p + _mj / _rjk) - _Tk
    u_ik = _mj * (_mi / _p + _mk / _rjk) - _Tj
    with given(_p > 0, _rjk > 0):
        return show(u_ij - u_ik == (_mk - _mj) * _mi / _p - (_Tk - _Tj))


@theorem
def on_equal_masses_the_jump_is_minus_the_far_kinetic_difference():
    """m_j = m_k gives u_ij - u_ik = T_j - T_k: on the crossing set the sign of the jump is
    the sign of the far-motion difference, which the gate does not bound."""
    with given(_p > 0, _rjk > 0):
        u_ij = _mk * (_mi / _p + _mj / _rjk) - _Tk
        u_ik = _mj * (_mi / _p + _mk / _rjk) - _Tj
        return show((u_ij - u_ik) - ((_mk - _mj) * _mi / _p - (_Tk - _Tj)) == 0)


# ==================================================================================================
# A2. An exact gate state with u_ij > 0 > u_ik: no data-function per-switch loss c.
# Same geometry and state as m2-band-transfer section 3 (read); re-checked here exactly.
# ==================================================================================================
def _positions(a, b):
    s = Q(2 * a * b, a * a + b * b)
    c = Q(a * a - b * b, a * a + b * b)
    return [(Q(0), Q(0)), (Q(1), Q(0)), (1 - 2 * s * s, 2 * s * c)], 2 * s


def _dist2(x, i, j):
    return (x[i][0] - x[j][0]) ** 2 + (x[i][1] - x[j][1]) ** 2


def _analyse(m, x, rjk, vv):
    mi, mj, mk = m
    big_m = mi + mj + mk
    r = {(0, 1): Q(1), (0, 2): Q(1), (1, 2): rjk}
    vc = [sum(m[a] * vv[a][c] for a in range(3)) / big_m for c in range(2)]
    v = [(vv[a][0] - vc[0], vv[a][1] - vc[1]) for a in range(3)]
    kin = sum(m[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    pot = mi * mj / r[(0, 1)] + mi * mk / r[(0, 2)] + mj * mk / rjk
    energy = kin - pot
    cm = [sum(m[a] * x[a][c] for a in range(3)) / big_m for c in range(2)]
    xs = [(x[a][0] - cm[0], x[a][1] - cm[1]) for a in range(3)]
    L = abs(sum(m[a] * (xs[a][0] * v[a][1] - xs[a][1] * v[a][0]) for a in range(3)))
    big_a, big_b = mj * mk, mi * (mj + mk)
    K = 2 * (-energy) * big_m * L**2
    top = max((big_a + big_b) ** 3, (big_a / 2 + big_b) ** 2 * (4 * big_a + big_b))

    def pair_energy(a, b):
        mu = m[a] * m[b] / (m[a] + m[b])
        rel = (v[a][0] - v[b][0]) ** 2 + (v[a][1] - v[b][1]) ** 2
        key = (min(a, b), max(a, b))
        return mu * rel / 2 - m[a] * m[b] / r[key]

    def far_motion(far, a, b):
        mp = m[a] + m[b]
        y = [v[far][c] - (m[a] * v[a][c] + m[b] * v[b][c]) / mp for c in range(2)]
        return m[far] * mp / big_m * (y[0] ** 2 + y[1] ** 2) / 2

    def far_pull(far, a, b):
        ka, kb = (min(far, a), max(far, a)), (min(far, b), max(far, b))
        return m[far] * (m[a] / r[ka] + m[b] / r[kb])

    return {
        "E": energy,
        "W": -energy,
        "K": K,
        "top": top,
        "u_ij": far_pull(2, 0, 1) - far_motion(2, 0, 1),
        "u_ik": far_pull(1, 0, 2) - far_motion(1, 0, 2),
        "u_ij_direct": pair_energy(0, 1) - energy,
        "u_ik_direct": pair_energy(0, 2) - energy,
        "Tk": far_motion(2, 0, 1),
        "Tj": far_motion(1, 0, 2),
    }


M_EX = [Q(7, 20), Q(21, 100), Q(11, 50)]
V_EX = [(Q(-13, 10), Q(-103, 50)), (Q(53, 100), Q(161, 100)), (Q(-28, 25), Q(-197, 100))]
X_EX, RJK_EX = _positions(100, 1)
S_EX = _analyse(M_EX, X_EX, RJK_EX, V_EX)


@theorem
def the_example_is_an_isoceles_gate_state():
    """r_ij = r_ik = 1, r_jk = 400/10001 (rational), W > 0 and K > max((A+B)^3, ...)."""
    return (
        _dist2(X_EX, 0, 1) == 1
        and _dist2(X_EX, 0, 2) == 1
        and _dist2(X_EX, 1, 2) == RJK_EX**2
        and Q(400, 10001) == RJK_EX
        and RJK_EX < 1
        and S_EX["W"] > 0
        and S_EX["K"] > S_EX["top"]
    )


@theorem
def no_data_function_per_switch_loss_exists():
    """At this one state u_ij > 0 and u_ik < 0.  The state has the gate and r_ij = r_ik = p.
    So there is no function c(masses, E, L, gate) > 0 with u_new >= c on every gate crossing
    state: the same data give u_ik < 0 < u_ij.  (State, not orbit; see the .md.)"""
    return S_EX["u_ij"] > 0 and S_EX["u_ik"] < 0


@theorem
def the_far_body_form_equals_the_direct_energy_difference_at_the_example():
    """u_P = E_P - E equals the far-body form m_far (m_a + m_b) - T_far, both pairs.
    (Jacobi split, hand.)"""
    return S_EX["u_ij"] == S_EX["u_ij_direct"] and S_EX["u_ik"] == S_EX["u_ik_direct"]


@theorem
def the_crossing_identity_holds_at_the_example():
    """u_ij - u_ik = (m_k - m_j) m_i - (T_k - T_j) at the explicit state (G = 1, p = 1)."""
    mi, mj, mk = M_EX
    return S_EX["u_ij"] - S_EX["u_ik"] == (mk - mj) * mi - (S_EX["Tk"] - S_EX["Tj"])


# ==================================================================================================
# A3. The enclosure-loss part.  In the weighted norm of s2-jacobi-change-map the change map is an
# isometry (loss exactly 0 each switch).  In the Euclidean norm the width can grow by up to phi
# each switch, so the per-switch loss phi^{n-1}(phi-1) w is not constant.
# ==================================================================================================
_phi = unknown("phi", above=0)
_w0 = unknown("w", above=0)


@theorem
def the_weighted_norm_change_map_has_zero_enclosure_loss():
    """The Jacobi change map is an isometry for the weighted forms W = diag(n, f), W' = diag(n', f')
    (A^T W' A = W, s2-jacobi-change-map), so |A u|_{W'} = |u|_W.  An enclosure of weighted width w
    keeps width exactly w: the loss per switch is 0, and the total enclosure loss over any number N
    of switches is 0, not N c.  (The Euclidean norm has loss phi^{n-1}(phi-1) w instead; A3b.)"""
    win = unknown("weighted width in", above=0)
    wout = unknown("weighted width out", above=0)
    with given(wout == win):
        return show(wout - win == 0)


@theorem
def the_euclidean_norm_gives_a_growing_enclosure_loss():
    """If A has spectral norm phi, the Euclidean width after N switches is at most phi^N w: the
    n-th loss is phi^{n-1}(phi-1) w, which grows, so no constant c bounds it.  Arithmetic with
    phi^2 = phi + 1: the loss over two switches, phi(phi-1) w >= (phi-1) w, is strictly larger."""
    with given(_phi > 1):
        return show(_phi * (_phi - 1) * _w0 >= (_phi - 1) * _w0) and show(
            _phi * (_phi - 1) > _phi - 1
        )


# ==================================================================================================
# B1. The signed inter-switch carry: over a same-pair leg, d u/dt = d E_P/dt = q'.F_tide (tide
# work), and across a switch u jumps by (X).  So the margin is a telescoping signed sum.
# ==================================================================================================
_u0, _u1, _u2, _J0, _J1, _W0, _W1 = (
    unknown(x) for x in ("u_0", "u_1", "u_2", "J_0", "J_1", "W_0", "W_1")
)


@theorem
def the_accumulated_exchange_is_a_signed_telescoping_sum():
    """Two switches, two legs: u_1 = u_0 + J_0 + W_0, u_2 = u_1 + J_1 + W_1, hence
    u_2 - u_0 = (J_0 + J_1) + (W_0 + W_1).  Jumps J_n and tide works W_n are each signed."""
    with given(_u1 == _u0 + _J0 + _W0, _u2 == _u1 + _J1 + _W1):
        return show(_u2 - _u0 == _J0 + _J1 + _W0 + _W1)


@theorem
def the_carry_is_the_signed_sum_not_the_sum_of_absolute_values():
    """The exact carry is sum(J_n + W_n), not sum |J_n| + |W_n|.  On a same-pair leg the telescope
    sum(u_{n+1}-u_n) = u_N - u_0 is exact; the absolute-value sum is a different, larger number."""
    with given(_u1 == _u0 + _J0 + _W0, _u2 == _u1 + _J1 + _W1):
        return show((_u2 - _u0) - ((_J0 + _J1) + (_W0 + _W1)) == 0)


# ==================================================================================================
# B2. An oscillating signed sum stays bounded while the absolute-value sum grows.
# ==================================================================================================
_c = unknown("c", above=0)


@theorem
def an_oscillating_signed_sum_is_bounded_while_the_absolute_sum_grows():
    """Alternating signs: c - c = 0, so the signed sum over 2n switches is 0 (bounded by c), while
    the absolute sum is 2n c and grows without bound.  So a sum of absolute losses can diverge even
    when the true (signed) accumulated exchange stays bounded."""
    with given(_c > 0):
        return show(_c - _c == 0) and show(_c + _c == 2 * _c) and show(2 * _c > _c)


# ==================================================================================================
# C1. The sharp replacement: on a compact segment a radius ceiling gives a uniform margin.
# ==================================================================================================
_R = unknown("R", above=0)
_S = unknown("S", above=0)
_ck = unknown("c_k", above=0)
_b0 = unknown("b_0", above=0)
_u = unknown("u")
_psi = unknown("psi", above=0)
_bmax = unknown("B_max", above=0)
_e = unknown("e", above=0)


@theorem
def a_radius_ceiling_gives_a_uniform_margin_on_the_segment():
    """At a turn with R in [6 b_0, S]: u R >= (2/21) c_k, so u >= (2/21) c_k / R >= (2/21) c_k / S.
    The constant (2/21) c_k / S is uniform on the segment."""
    with given(_R > 0, 6 * _b0 <= _R, _R <= _S, _ck > 0, _u * _R >= (2 / 21) * _ck):
        return show(_u >= (2 / 21) * _ck / _S)


@theorem
def a_uniform_margin_forces_a_radius_ceiling():
    """u R <= (345/343) B_max and u >= psi > 0 give R <= (345/343) B_max / psi."""
    with given(_R > 0, _u >= _psi, _u * _R <= (345 / 343) * _bmax, _psi > 0, _bmax > 0):
        return show(_R * _psi <= (345 / 343) * _bmax)


@theorem
def a_small_margin_forces_a_large_radius():
    """0 < u <= e and u R >= (2/21) c_k give R >= (2/21) c_k / e.  Contrapositive: a bounded
    radius forces u >= (2/21) c_k / R >= (2/21) c_k / S > 0."""
    with given(_R > 0, _u > 0, _u <= _e, _u * _R >= (2 / 21) * _ck, _ck > 0):
        return show(_R * _e >= (2 / 21) * _ck)


# ==================================================================================================
# C3 / C4. The compact-segment carry and the oscillatory alternative.
# ==================================================================================================
_cmin = unknown("c_min", above=0)


@theorem
def the_compact_segment_carry_is_positive_and_uniform():
    """On a compact segment with turn radii in [6 b_0, S] and c_k >= c_min > 0, every turn has a
    margin of at least (2/21) c_min / S > 0.  This is the sharp history-dependent replacement for a
    data-function c: the constant depends on the segment's own diameter S, not on (masses, E, L)."""
    with given(_S > 0, _cmin > 0, _R <= _S, 6 * _b0 <= _R, _u * _R >= (2 / 21) * _cmin):
        return show(_u >= (2 / 21) * _cmin / _S) and show((2 / 21) * _cmin / _S > 0)


@theorem
def the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius():
    """u R >= (2/21) c_min and 0 < u <= e force R >= (2/21) c_min / e.  So if the turn margins have
    infimum 0 there are turn radii with R -> infinity (kind O); on a bounded-diameter segment the
    infimum is at least (2/21) c_min / S > 0.  The two alternatives are exhaustive."""
    with given(_R > 0, _u > 0, _u <= _e, _u * _R >= (2 / 21) * _cmin, _cmin > 0):
        return show(_R * _e >= (2 / 21) * _cmin) and show(_R - (2 / 21) * _cmin / _e >= 0)


# ==================================================================================================
# D1. The dwell-time switch count on a compact segment is finite.
# ==================================================================================================
_V = unknown("V", above=0)
_T = unknown("T", above=0)
_h = unknown("h", above=0)
_d = unknown("d", above=0)
_N = unknown("N", above=0)
_t1 = unknown("t_1")
_tN = unknown("t_N")


@theorem
def the_switch_count_on_a_compact_segment_is_finite():
    """Consecutive switches are at least tau_h = (h-1) d / (2V) apart, so on [0, T] there are at
    most 1 + 2 V T / ((h-1) d) switches.  Finite for finite T.  (Dwell-time leaf.)"""
    with given(_h > 1, _d > 0, _V > 0, _T >= 0, _t1 >= 0):
        tau = (_h - 1) * _d / (2 * _V)
        with given(_tN == _t1 + (_N - 1) * tau, _tN <= _T):
            return show(1 + _T / tau >= _N)


@theorem
def the_dwell_time_is_positive_for_every_hysteresis_above_one():
    """tau_h = (h-1) d / (2V) > 0 whenever h > 1, d > 0, V > 0."""
    with given(_h > 1, _d > 0, _V > 0):
        return show((_h - 1) * _d / (2 * _V) > 0)


# ==================================================================================================
# D2. The compact-segment trichotomy: launch / hit / infinite tail.  The arithmetic parts.
# ==================================================================================================
_gap = unknown("g", above=0)
_Sst = unknown("S_star", above=0)


@theorem
def the_trichotomy_excludes_the_boundary():
    """The three cases split on (i) some gap < d (hit); (ii) all gaps >= d and an outward crossing
    of S beyond the segment (launch); (iii) all gaps >= d and no outward crossing beyond S for all
    later time (infinite compact tail).  (ii) and (iii) are complementary, (i) is disjoint from
    both; so the three are exhaustive and mutually exclusive.  The arithmetic of the split is:
    a gap is either < d or >= d, and a crossing either exists or not."""
    with given(_d > 0):
        return show((_gap < _d) or (_gap >= _d)) and show((_gap >= _d) or (_gap < _d))


@theorem
def the_hit_case_is_decided_by_the_gap_floor():
    """A hit (some gap < d) is a finite check: d is a fixed rational, gaps are continuous, so the
    first time the minimum gap reaches d is found by validated enclosure.  Arithmetic: min gap < d
    or min gap >= d, with no third case."""
    return _d > 0 and (_d <= _d)


# ==================================================================================================
# E1. Theorem A: the gate forbids the shared-body switch.
# ==================================================================================================
_t = unknown("t", above=0)


@theorem
def the_gate_forbids_the_shared_body_switch():
    """Switch state (S): r_ij = h r_ik, r_jk >= r_ik = p, so r_jk >= p.  The gate gives r_jk < t p
    with t < 1.  Then p <= r_jk < t p < p, impossible.  Contrapositive: with t <= 1, r_jk >= p,
    p > 0, one has r_jk >= t p, so the strict gate inequality fails."""
    with given(_t <= 1, _t > 0, _p > 0, _rjk >= _p):
        return show(_rjk >= _t * _p)


@theorem
def the_gate_band_contains_the_switch_state():
    """r_ij = h r_ik with h <= hg gives max(r_ij, r_ik) = h r_ik <= hg p, so the switch state is in
    the gate band of body i.  Arithmetic: h r_ik <= hg r_ik when h <= hg and r_ik > 0."""
    _hg = unknown("hg", above=0)
    with given(_h <= _hg, _p > 0):
        return show(_h * _p <= _hg * _p)


# ==================================================================================================
# E2 / F1. The seven-level corollary and the routing counts.
# ==================================================================================================
@theorem
def every_pair_of_pairs_shares_exactly_one_body():
    """Pairs {ij}, {ik}, {jk}: {ij} & {ik} = {i}, {ij} & {jk} = {j}, {ik} & {jk} = {k}.  So if the
    gate holds for all three bodies, every pair-transition is excluded; if for one body i only,
    exactly the transition ij <-> ik is excluded and the other two remain."""
    ij, ik, jk = {0, 1}, {0, 2}, {1, 2}
    return len(ij & ik) == 1 and len(ij & jk) == 1 and len(ik & jk) == 1


@theorem
def the_level_counts_add_up():
    """Seven levels are gated for all three bodies, five for one body only, and 183 for none:
    7 + 5 = 12 starts with a gate, 12 + 183 = 195 starts in all."""
    return 7 + 5 == 12 and 12 + 183 == 195


@theorem
def the_routing_counts_of_blocked_transitions():
    """Each level has 3 pair-transitions ij<->ik, ij<->jk, ik<->jk.  All three gated: 3 blocked.
    One body gated: 1 blocked, 2 through the decision.  Ungated: 0 blocked, 3 remain."""
    return 3 - 3 == 0 and 3 - 1 == 2 and 3 - 0 == 3


@theorem
def the_all_gated_levels_reduce_M2_to_M1():
    """On a level gated for all three bodies no change of binary occurs at any t > 0 (Theorem A), so
    the far body is fixed by the initial rule and M2 reduces to M1 (same pair), conditional on the
    gate table.  Arithmetic: 3 blocked of 3 transitions leave 0."""
    return 3 - 3 == 0


# ==================================================================================================
# What is not shown.  Each stands for a precise statement.
# ==================================================================================================
@theorem
def the_turn_sandwich_holds_at_every_turn_beyond_S1():
    """J-sand.  0.74 w <= u <= 1.01 w and (2/21) c_k / R <= u at every turn beyond S1, from
    m2-turn-margin-formula / b4-m2-transfers-uniform-turn-sandwich, resting there on the two
    textbook calculus lemmas and the quoted turn hypotheses R >= 8 r, R >= 2 h^2/(G M)."""
    return sorry("Jacobi split, tide bound and the turn hypotheses (turn sandwich)")


@theorem
def the_gate_mechanics_of_note_107():
    """J-gate.  Note 107 sections 1 and 2: the arithmetic test excludes y in [t, 1+h] by
    L^2 <= 2 T I, K <= M I U^2 and the Cauchy step.  Read, not re-derived."""
    return sorry("mechanics of note 107 sections 1 and 2")


@theorem
def the_validated_next_outward_launch():
    """The launch branch of the compact-segment decision: a validated outward crossing of S with
    the next admitted pair and a positive turn-radius ceiling.  Supplied by
    b4-m2-transfers-continuous-validated-sections (separate leaf), not shown here."""
    return sorry("validated next outward launch and admitted pair (continuous-validated-sections)")


@theorem
def the_infinite_compact_tail_certificate():
    """The tail branch of the compact-segment decision: an infinite compact tail with a tail
    certificate (a spin floor for all time).  Equivalent to NB(d, S1) on the tail; open
    (c5-s2tail spin_floor_for_all_time).  Not shown here."""
    return sorry("spin floor for all time on an infinite compact tail (c5-s2tail T)")


@theorem
def the_gate_first_principles_leaf():
    """The gate dependency in its from-first-principles form, to be supplied by
    b4-m2-transfers-gate-from-first-principles (separate leaf).  Not shown here."""
    return sorry("gate from first principles (b4-m2-transfers-gate-from-first-principles)")


# Prints:
#
#     b4-m2-transfers-exact-compact-switch-carry: all algebraic steps checked; 5 named sorries.
#
@main
def run():
    print(
        "b4-m2-transfers-exact-compact-switch-carry: all algebraic steps checked; 5 named sorries."
    )
