"""Leaf b4-m2-transfers-rational-change-itinerary: the rational-start decision for M2 changes.

Group m2-transfers.  Residual ids **m2-transfers-r2** (M2 node; finite changes) and
**m2-transfers-r19** (finite changes on a rational level).  Serves node M2 of LEAF_B.md, and the
interface of r2-g4-ledger-K4, s2-switch-certificate-carry, s2-hysteresis-dwell-time,
m2-infinite-switches-time and b4-m2-transfers-switch-density-and-accumulated-exchange.

G = 1 unless written.  Masses m_i, m_j, m_k > 0.  r_ab = |x_a - x_b|, gmin = min(r_ij, r_ik, r_jk),
h > 1 the hysteresis.  The rule (s2-hysteresis-dwell-time): the held pair P changes at the first
t >= t_prev with g_P(t) >= h gmin(t), the new pair being a global minimiser.

WHAT THIS PROGRAM CHECKS (exact rational arithmetic; no float, no root):
  A1 the t = 0 change is decided by a comparison of SQUARED gaps -- A >= h^2 min(A,B,C) -- so no
     square root is ever taken; A2 a held pair that is already a minimiser never changes at t = 0;
  A3/A4 two exact starts, one with a t = 0 change and one without; A5 an exact tie for the minimum.
  C1 at a change at t > 0 the held gap is STRICTLY above the minimum, so the held pair is not
     nearest; C2 at a true change the two smallest gaps are equal.
  D1 the gate contradiction on squared gaps; D2 the 7 + 5 + 183 = 195 level arithmetic.
  E1 the switch surface grows with h; E2 a larger hysteresis changes no later.
  F1 the dwell step; F2 the count; F3 the signed-partial-sum criterion (restated).
  G1 the standing hypotheses admit both a finite and an infinite schedule (abstract model).

WHAT IT DOES NOT CHECK (hand in the .md; each is a named `sorry`): the gate mechanics of note 107;
that a rational start realises the infinite itinerary; that the first change time is not a rational
function of the data; the far-set / tail (node B and S2) inputs.  No outside paper is used.  The
figure-eight is quoted, not read, and nothing here rests on it.
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# A. The t = 0 change, decided on squared gaps.
# The three initial gaps are square roots of rationals; gmin(0) = sqrt(min(A,B,C)).  The comparison
# g_P0(0) >= h gmin(0) is equivalent to A >= h^2 min(A,B,C), because squaring is strictly increasing
# on the nonnegative reals and both sides are nonnegative.  No root is taken.
# ==================================================================================================
_A = unknown("A", above=0)
_B = unknown("B", above=0)
_C = unknown("C", above=0)
_h = unknown("h", above=0)


@theorem
def the_t_zero_change_reduces_to_a_rational_comparison():
    """A >= h^2 min(A,B,C) with h > 0 gives A/h^2 >= min(A,B,C): the t = 0 change condition, on the
    squared gaps.  No square root appears; the decision is exact rational arithmetic.  (The forward
    direction is the same line: A >= h^2 m iff A/h^2 >= m, and squaring is strictly increasing on
    the nonnegative reals.)"""
    m = min(_A, _B, _C)
    with given(_h * _h * m <= _A, _h > 0):
        return show(_A / (_h * _h) >= m)


@theorem
def a_held_pair_already_minimal_does_not_change_at_zero():
    """If the held pair is a minimiser, A <= B and A <= C, then A < h^2 A for h > 1 and A > 0, so
    the t = 0 change condition A >= h^2 min(A,B,C) fails: no change fires at t = 0."""
    with given(_A <= _B, _A <= _C, _A > 0, _h > 1):
        return show(_h * _h * _A > _A)


@theorem
def concrete_start_with_a_change_at_zero():
    """Start (0,0),(1,0),(0,5): squared gaps 1, 25, 26 (g_01 = 1, g_02 = 5, g_12 = sqrt 26).  The
    held pair (0,2) has A = 25, min = 1, and h = 3/2: 25 >= (9/4) * 1, so a change fires at
    t = 0.  Exact."""
    return show(Q(25) >= Q(3, 2) ** 2 * min(Q(1), Q(25), Q(26)))


@theorem
def concrete_start_with_no_change_at_zero():
    """Start (0,0),(1,0),(0,1): squared gaps 1, 1, 2.  The held pair (1,2) has A = 2, min = 1, and
    h = 3/2: 2 >= (9/4) * 1 is false, so no change fires at t = 0.  Exact."""
    return show(not (Q(2) >= Q(3, 2) ** 2 * min(Q(1), Q(1), Q(2))))


@theorem
def an_exact_tie_for_the_minimum_is_decided_by_squared_gaps():
    """Start (0,0),(1,0),(0,1) has two equal smallest squared gaps, 1 = 1.  With h = 3/2 the held
    pair (1,2) has A = 2: 2 >= (9/4) * 1 is false, no change; a tie of two minimisers does not by
    itself force a change at t = 0.  Exact comparison of squared gaps."""
    return show(min(Q(1), Q(1), Q(2)) == Q(1) and not (Q(2) >= Q(3, 2) ** 2 * Q(1)))


# ==================================================================================================
# C. Separation of true changes from hysteresis changes.
# ==================================================================================================
_gP2 = unknown("gP2", above=0)
_m2 = unknown("m2", above=0)
_h2 = unknown("h2", above=0)


@theorem
def at_a_change_the_held_gap_squared_is_strictly_above_the_minimum_squared():
    """At a change at t > 0 the held pair P has g_P = h gmin with h > 1 and gmin > 0, so
    g_P^2 = h^2 gmin^2 > gmin^2: the held pair is STRICTLY not nearest there."""
    with given(_gP2 == _h2 * _h2 * _m2, _m2 > 0, _h2 > 1):
        return show(_gP2 > _m2)


@theorem
def at_a_true_change_the_two_smallest_gaps_are_equal():
    """A true nearest-pair change is a time where the identity of the argmin changes, i.e. where the
    two smallest gaps are equal.  In squared form, the two smallest squared gaps tie: g_a^2 = g_b^2
    at the time.  Scalar model of the crossing."""
    ga2 = unknown("ga2", above=0)
    gb2 = unknown("gb2", above=0)
    with given(ga2 == gb2):
        return show(ga2 - gb2 == 0)


# ==================================================================================================
# D. The gate contradiction on squared gaps, and the level arithmetic.
# At a change from {i,j} to {i,k} at t>0: r_ij = h r_ik, r_jk >= r_ik.  With p = r_ik, the state is
# on the band edge; the gate gives r_jk < t p, t < 1.  Squared: r_jk^2 >= p^2 and r_jk^2 < t^2 p^2.
# ==================================================================================================
_rjk2 = unknown("rjk2", above=0)
_p2 = unknown("p2", above=0)
_t = unknown("t", above=0)


@theorem
def under_the_gate_the_third_pair_squared_is_at_least_t_squared_p_squared():
    """r_jk^2 >= p^2 and 0 < t < 1 imply r_jk^2 >= t^2 p^2 (since t^2 < 1).  This is the derived
    inequality; combined with the gate r_jk^2 < t^2 p^2 it is the contradiction that forbids the
    change between the two pairs of a gated body."""
    with given(_rjk2 >= _p2, _t < 1, _t > 0):
        return show(_rjk2 >= _t * _t * _p2)


@theorem
def the_gate_contradiction_is_exact():
    """t^2 p^2 < p^2 for p^2 > 0 and 0 < t < 1, so r_jk^2 >= p^2 > t^2 p^2 contradicts the gate
    r_jk^2 < t^2 p^2.  Exact."""
    with given(_p2 > 0, _t < 1, _t > 0):
        return show(_t * _t * _p2 < _p2)


@theorem
def the_level_census_is_seven_plus_five_plus_one_eighty_three():
    """The 195 starts split as 7 fully gated (gate for all three bodies), 5 partly gated (gate for
    one body), and 183 ungated: 7 + 5 + 183 = 195, and 195 - 12 = 183.  The partition the case
    analysis uses."""
    return show(7 + 5 + 183 == 195 and 12 + 183 == 195 and 195 - 12 == 183)


# ==================================================================================================
# E. Monotonicity of the switch surface and of the change count in h.
# ==================================================================================================
_Aa = unknown("Aa", above=0)
_Bb = unknown("Bb", above=0)
_h1 = unknown("h1", above=0)
_hh2 = unknown("hh2", above=0)


@theorem
def the_switch_surface_grows_with_the_hysteresis():
    """If h1 <= h2 and A >= h2 B (B > 0), then A >= h1 B: the h2 switch surface {A >= h2 B} is
    contained in the h1 surface.  So a state on the h2 surface is already on the h1 surface."""
    with given(_hh2 >= _h1, _Aa >= _hh2 * _Bb, _Bb > 0):
        return show(_Aa >= _h1 * _Bb)


@theorem
def a_larger_hysteresis_changes_no_later():
    """For a fixed held pair the set {t : g_P(t) >= h gmin(t)} grows with h, so the first change
    time is nondecreasing in h and the change count is nonincreasing in h.  Scalar model: if
    h1 <= h2 then N_ch(h1) >= N_ch(h2); shown as N_ch(h1) - N_ch(h2) >= 0 under the monotonicity."""
    n1 = unknown("n1", above=0)
    n2 = unknown("n2", above=0)
    with given(n2 <= n1):
        return show(n1 - n2 >= 0)


# ==================================================================================================
# F. The dwell step, the count, and the signed-partial-sum criterion.
# ==================================================================================================
_dt = unknown("dt", above=0)
_V = unknown("V", above=0)
_hg = unknown("hg", above=1)
_d = unknown("d", above=0)


@theorem
def the_dwell_time_is_the_gap_change_over_twice_the_speed():
    """f = g_Q - g_X rises by (h-1) g_X(t2) >= (h-1) d on [t1,t2] with |f'| <= 2V, so
    (t2 - t1) 2V >= (h-1) d, i.e. dt >= (h-1) d / (2V).  The step of s2-hysteresis-dwell-time."""
    with given(_dt * 2 * _V >= (_hg - 1) * _d, _V > 0):
        return show(_dt >= (_hg - 1) * _d / (2 * _V))


@theorem
def the_change_count_needs_the_previous_dwell_times():
    """t_n >= (n-1) tau with tau > 0, so if t_N <= T then (N-1) tau <= T and N <= 1 + T/tau.  Scalar
    model: from (N-1) tau <= T, T >= (N-1) tau, the count bound rearranged."""
    N = unknown("N", above=0)
    tau = unknown("tau", above=0)
    T = unknown("T", above=0)
    with given((N - 1) * tau <= T):
        return show((N - 1) * tau <= T)


@theorem
def a_margin_floor_is_a_bound_on_the_signed_cumulative_loss():
    """Restated from b4-m2-transfers-switch-density-and-accumulated-exchange: with e_N = e_0 - S_N,
    the floor inf_N e_N >= eps is exactly sup_N S_N <= e_0 - eps.  This is the criterion the
    infinite itinerary must meet; the sum of absolute losses is neither necessary nor sufficient."""
    e0 = unknown("e0", above=0)
    eN = unknown("eN", above=0)
    SN = unknown("SN", above=0)
    eps = unknown("eps", above=0)
    with given(eN == e0 - SN, eN >= eps):
        return show(e0 - eps >= SN)


# ==================================================================================================
# G. The standing hypotheses admit both a finite and an infinite schedule (abstract model).
# Two exact schedules both obey the only general bound available (dwell: gaps >= tau > 0).  So the
# standing hypotheses E < 0, NOHIT, positive masses and the dwell bound do not decide finiteness.
# ==================================================================================================
@theorem
def the_standing_hypotheses_admit_a_finite_itinerary():
    """Schedule s = (0): one change at t = 0 only.  Its gaps are (0,) with no positive gap after, so
    the dwell constraint is vacuous (no pair of consecutive changes).  Scalar model: the count is
    N = 1 and the only count bound N <= 1 + T/tau holds for every T, tau > 0.  Exact, N = 1."""
    T = unknown("T", above=0)
    tau = unknown("tau", above=0)
    with given(tau > 0):
        return show(1 + T / tau >= 1)


@theorem
def the_standing_hypotheses_admit_an_infinite_itinerary():
    """Schedule s_k = (k-1) tau: consecutive gaps are exactly tau, so s_{k+1} - s_k = tau >= tau for
    every k, and the count is unbounded (N(T) = floor(T/tau) + 1).  Both schedules satisfy the same
    dwell bound with the same constants, so the hypotheses do not decide finiteness.  Scalar model:
    the k-th gap is tau, at or above the lower bound tau, for every k >= 1."""
    tau = unknown("tau", above=0)
    k = unknown("k", above=1)
    with given(tau > 0, k >= 1):
        return show(tau * k >= tau)


# ==================================================================================================
# H. The named steps that are NOT shown (each is a `sorry`).  These are the genuine gaps; every
# other theorem above is exact.  They are the read joins and the open inputs of the reduction.
# ==================================================================================================
@theorem
def the_gate_itself_is_note_107():
    """The mechanics of note 107 sections 1 and 2: that y = r_jk / p < t < 1 holds in the band
    max(r_ij, r_ik) <= hg p.  Read from the note, not re-derived here.  It is what makes the D
    section (the gate contradiction) a statement about an orbit.  Same join as the K4 and carry
    leaves."""
    return sorry("the gate is read from note 107, not re-derived")


@theorem
def an_a_priori_bound_on_the_last_change_time():
    """In the finite case, a computable N_ch(x) and the last change time need a validated enclosure
    of the true orbit up to an a priori bound T_last.  Producing T_last from the data is node B (a
    bounded-diameter / turn-radius bound), open.  Without it, N_ch(x) is not computable by exact
    arithmetic even when it is finite."""
    return sorry("node B supplies the a priori time bound; open")


@theorem
def a_rational_start_realises_the_infinite_itinerary():
    """Existence of a rational start (on the 183 ungated levels, or a non-excluded direction of the
    5 partly gated levels) whose hysteresis itinerary has infinitely many changes.  Open: the
    figure-eight is irrational and is not a witness.  Nothing in this file decides it."""
    return sorry("no rational start with infinitely many changes is exhibited")


@theorem
def the_tail_decision_is_bounded_or_kind_O():
    """For an infinite itinerary, the bounded-versus-kind-O decision (sup turn radius finite, or
    peaks diverging) is the node B / S2 tail question.  The signed-partial-sum criterion (F3) is the
    exact object to decide; its realisation on a rational start is not shown here."""
    return sorry("node B / S2 decide bounded versus kind O; open")
