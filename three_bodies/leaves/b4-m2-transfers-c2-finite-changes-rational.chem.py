"""Leaf b4-m2-transfers-c2-finite-changes-rational: finite changes from a rational start.

Group m2-transfers.  Residual ids m2-transfers-r2 (M2 node; finite changes) and
m2-transfers-r19 (finite changes on a rational level).  Serves node M2 of LEAF_B.md.
Companion to the .md of the same name.

Setting.  G = 1, masses m_a > 0, centre of mass at rest, energy E = -W < 0, every gap >= d > 0
(NOHIT), diameter <= S1 (the largest gap), h > 1 the hysteresis of s2-hysteresis-dwell-time.  The
held pair P changes at the first t >= t_prev with g_P(t) = h gmin(t) (equality; at t = 0 only the
inequality g_P(0) >= h gmin(0) is known), the new pair being a global minimiser.  A level is a
start with its invariants (masses, E, L^2); ungated means the note-107 gate fails for all three
middle bodies (the census of b4-m2-transfers-independent-gate-census).

WHAT THIS PROGRAM CHECKS (exact rational arithmetic; no float, no root):

  A. The SWITCH SET Sigma.  At a change with t > 0 the rule's equality g_P = h gmin holds (a graze
     counts as a change), so at the change the held gap equals h times the minimum and the minimum
     is another pair: the change state lies in Sigma = { r_A = h r_B, r_B <= r_C }.  Sigma is
     defined by polynomial equations and inequalities in the squared gaps, so membership is exact
     arithmetic.
  B. A NO-CHANGE regime: if h d > S1 then no gap ratio reaches h, so the rule never fires, N_ch =
     0.  Exact.
  C. F does not need an eventual STRICT nearest pair: a held pair within a factor f < h of the
     minimum never fires, although it need not be the nearest.
  D. The t = 0 change is one rational comparison of squared gaps.
  E. The trap count N_ch <= 2 + T/tau.
  F. The homographic corner and the explicit ungated start (kept from the sibling): N_ch = 0.

WHAT IT DOES NOT CHECK (hand in the .md; each is a named sorry): the a priori trap time T (node
B); the existence of a rational start with infinitely many changes; a regular planar ungated level
with rational invariants and a nonempty open set of starts, each satisfying F's remaining
hypotheses, on infinite-change orbits (the quoted figure-eight stability gives the mechanism only
on its own level, whose invariants are not established rational).  No float, no outside paper.
The figure-eight is quoted, not read; nothing here rests on it.  The note-107 gate mechanics is a
read join (J-gate, note 107 read in full), and C3*, the open hypothesis of the C4 class-K barrier,
is not imported: that barrier does not bear on F (section 2 of the .md).
"""

from fractions import Fraction as Q

from chemlean import *

# ==================================================================================================
# A. The switch set Sigma.  At a change with t > 0 the held gap equals h times the running
# minimum and that minimum is another pair, so the state is in Sigma = { r_A = h r_B, r_B <= r_C }.
# ==================================================================================================
_gP = unknown("gP", above=0)  # the held gap
_gQ = unknown("gQ", above=0)  # the pair at exactly h times the minimum
_gR = unknown("gR", above=0)  # the third gap
_h = unknown("h", above=0)
_f = unknown("f", above=1)


@theorem
def a_change_state_lies_in_the_switch_set():
    """A change at t > 0 has the held gap equal to h times the minimum, the minimum realised by
    another pair: gP = h gQ and gQ <= gR give gP >= h gQ, gQ < gP and gQ <= gR.  So the change
    state is in Sigma and the held gap is at least h times the minimum gap."""
    with given(_gP == _h * _gQ, _gQ <= _gR, _h > 1, _gQ > 0):
        return show(_gP >= _h * _gQ) and show(_gQ < _gP) and show(_gQ <= _gR)


@theorem
def the_switch_condition_is_arithmetic_on_squared_gaps():
    """On nonnegative gaps gP = h gQ is equivalent to gP^2 = h^2 gQ^2, so the switch set is given by
    polynomial equations and inequalities in the squared gaps: membership is exact arithmetic."""
    with given(_h > 0, _gQ >= 0):
        return show(_h * _gQ >= 0) and show((_h * _gQ) ** 2 == _h**2 * _gQ**2)


# ==================================================================================================
# B. A no-change regime.  If every gap is at most S1 and the least gap is at least d, every ratio
# is at most S1/d.  So if h d > S1 no ratio reaches h and the rule never fires: N_ch = 0.
# ==================================================================================================
_S1 = unknown("S1", above=0)
_d = unknown("d", above=0)


@theorem
def no_change_when_h_times_the_floor_beats_the_diameter():
    """gP <= S1 and gR >= d > 0 with h d > S1 give gP < h d <= h gR, so gP < h gR: the held gap is
    below h times the minimum gap and the rule never fires."""
    with given(_gP <= _S1, _gR >= _d, _h * _d > _S1, _d > 0, _h > 1):
        return show(_gP < _h * _gR)


@theorem
def a_concrete_no_change_regime():
    """h = 2, d = 1/2, S1 = 3/4: h d = 1 > 3/4 = S1, so every orbit with diameter <= 3/4 and floor
    1/2 has N_ch = 0.  Exact."""
    h, d, S1 = Q(2), Q(1, 2), Q(3, 4)
    return show(h * d == 1) and show(Q(3, 4) == S1) and show(h * d > S1)


# ==================================================================================================
# C. F does not need an eventual strict nearest pair.  If the held gap is a factor f < h of the
# minimum, the rule does not fire, although the held pair need not be the strict nearest.
# ==================================================================================================
@theorem
def a_held_pair_only_h_close_to_the_minimum_never_fires():
    """gP = f gR with 1 <= f < h and gR > 0 give gP < h gR: no change fires even though P need not
    be the strict nearest pair.  So finite changes does not require an eventual strict nearest."""
    with given(_gP == _f * _gR, _f < _h, _gR > 0, _h > 1):
        return show(_gP < _h * _gR)


@theorem
def a_strict_nearest_pair_stops_the_changes():
    """If P is the strict nearest (gP < gQ, gP < gR) then the minimum is gP and the held gap is
    gP < h gP: the switch comparison is negative, so the rule does not fire while P is nearest."""
    with given(_gP < _gQ, _gP < _gR, _gP > 0, _h > 1):
        return show(_gP < _h * _gP)


# ==================================================================================================
# D. The t = 0 change on squared gaps.  The comparison gP0(0) >= h gmin(0) is A >= h^2 min(A,B,C).
# ==================================================================================================
_A = unknown("A", above=0)
_B = unknown("B", above=0)
_C = unknown("C", above=0)


@theorem
def the_t_zero_change_is_a_rational_comparison():
    """A >= h^2 min(A, B, C) with h > 0 gives A / h^2 >= min(A, B, C): the t = 0 change on the
    squared gaps.  No square root appears."""
    with given(_h * _h * min(_A, _B, _C) <= _A, _h > 0):
        return show(_A / (_h * _h) >= min(_A, _B, _C))


@theorem
def a_held_pair_already_minimal_does_not_change_at_zero():
    """If the held pair is a minimiser (A <= B, A <= C) then h^2 A > A for h > 1 and A > 0: the
    t = 0 change condition fails."""
    with given(_A <= _B, _A <= _C, _A > 0, _h > 1):
        return show(_h * _h * _A > _A)


# ==================================================================================================
# E. The trap count.  A strict eventual nearest pair stops the changes, and the count is at most
# 2 + T/tau with tau the dwell time.
# ==================================================================================================
_N = unknown("N", above=0)
_tau = unknown("tau", above=0)
_T = unknown("T", above=0)


@theorem
def the_count_after_a_trap_is_bounded():
    """(N - 2) tau <= T and tau > 0 give N <= 2 + T/tau."""
    with given((_N - 2) * _tau <= _T, _tau > 0):
        return show(2 + _T / _tau >= _N)


@theorem
def a_concrete_trap_count():
    """T = 10, tau = 1/2: N_ch <= 2 + 10/(1/2) = 22.  Exact."""
    return show(2 + Q(10) / Q(1, 2) == 22)


# ==================================================================================================
# F. The homographic corner and the explicit ungated start (unchanged from the sibling).  A
# homographic motion has gaps |z| times fixed separations, so its nearest pair is constant.
# ==================================================================================================
_a = unknown("a")
_b = unknown("b")
_c = unknown("c")
_dd = unknown("dd")
_s = unknown("s", above=0)


@theorem
def the_norm_of_a_product_of_complex_numbers_is_the_product_of_the_norms():
    """(a^2 + b^2)(c^2 + d^2) = (a c - b d)^2 + (a d + b c)^2: for q_a = z c_a the gap is
    |z| |c_a - c_b|."""
    return show(
        (_a * _a + _b * _b) * (_c * _c + _dd * _dd)
        == (_a * _c - _b * _dd) ** 2 + (_a * _dd + _b * _c) ** 2
    )


@theorem
def a_positive_scale_keeps_the_order_of_the_gaps():
    """s > 0 and u < v give s u < s v: a homographic motion keeps its nearest pair."""
    _u = unknown("u", above=0)
    _v = unknown("v", above=0)
    with given(_u < _v, _s > 0):
        return show(_s * _u < _s * _v)


_m0, _m1, _m2 = Q(19), Q(38), Q(230)
_I = Q(10716, 41)
_W = Q(789412, 123)
_L = _I
_M = _m0 + _m1 + _m2
_K = 2 * _W * _M * _L * _L


def _f1(mi, mj, mk, h):
    """The h = 1 endpoint value f_h(1) = (A + B)^2 (A + B h^2) of note 107, A = m_j m_k,
    B = m_i (m_j + m_k).  The gate needs K > f_h(1); K < f_h(1) is a failure."""
    A = mj * mk
    B = mi * (mj + mk)
    return (A + B) ** 2 * (A + B * h * h)


@theorem
def the_explicit_start_is_an_euler_central_configuration():
    """104 m0 + 63 m1 - 19 m2 = 104*19 + 63*38 - 19*230 = 0: the collinear places 0, 1, 3 are a
    central configuration for these masses.  Exact."""
    return show(104 * _m0 + 63 * _m1 - 19 * _m2 == 0)


@theorem
def the_explicit_start_has_negative_energy_and_nonzero_spin():
    """U = 19646/3, I = 10716/41, E = I/2 - U = -789412/123 < 0, L = 10716/41 != 0.  Exact."""
    U = _m0 * _m1 / 1 + _m0 * _m2 / 3 + _m1 * _m2 / 2
    E = _I / 2 - U
    return show(E == -_W) and show(E < 0) and show(_L != 0)


@theorem
def the_explicit_start_keeps_the_floor_and_the_size_bound():
    """The Kepler ellipse of the reduced motion has apsis quadratic 442 r^2 - 451 r + 9 = 0 with
    roots 9/442 and 1.  So every gap lies in [9/442, 3]: NOHIT with d = 9/442, diameter 3."""
    return (
        show(442 * 1**2 - 451 * 1 + 9 == 0)
        and show(442 * Q(9, 442) ** 2 - 451 * Q(9, 442) + 9 == 0)
        and show(Q(9, 442) > 0)
        and show(Q(9, 442) < 1)
    )


@theorem
def the_explicit_start_gate_fails_for_every_middle_body():
    """K = 423034624311936/1681, and K < f_h(1) at h = 1 and h = 501/500 for all three middle
    bodies: the note-107 gate fails, so the level is ungated.  Exact."""
    F1 = [_f1(_m0, _m1, _m2, Q(1)), _f1(_m1, _m0, _m2, Q(1)), _f1(_m2, _m0, _m1, Q(1))]
    F2 = [
        _f1(_m0, _m1, _m2, Q(501, 500)),
        _f1(_m1, _m0, _m2, Q(501, 500)),
        _f1(_m2, _m0, _m1, Q(501, 500)),
    ]
    return (
        show(F1[0] > _K)
        and show(F1[1] > _K)
        and show(F1[2] > _K)
        and show(F2[0] > _K)
        and show(F2[1] > _K)
        and show(F2[2] > _K)
    )


@theorem
def the_explicit_start_has_no_pair_change():
    """Separations 1 < 2 < 3, so the nearest pair is fixed and equals the held pair, g_P = gmin <
    h gmin for h > 1: N_ch = 0."""
    with given(_s > 0, _h > 1):
        return show(_s * 1 < _h * (_s * 1))


# ==================================================================================================
# G. The named steps that are NOT shown (each is a sorry).  The note-107 gate mechanics is not a
# sorry: note 107 was read in full and the statement is joined by reading (J-gate in the .md).  C3*
# is not imported either: the C4 class-K barrier is read only to note that it does not bear on F.
# ==================================================================================================
@theorem
def an_a_priori_trap_time_from_the_data():
    """In the finite case a computable N_ch(x) needs a validated enclosure up to an a priori trap
    time T, or a proof of the trap.  Producing T from the rational data is node B, open."""
    return sorry("node B supplies the a priori trap time; open")


@theorem
def a_rational_start_with_infinitely_many_changes():
    """Existence of a rational start whose itinerary has infinitely many changes.  Open: the
    figure-eight is irrational and is not a witness.  Undecided here."""
    return sorry("no rational start with infinitely many changes is exhibited")


@theorem
def a_robust_infinite_change_neighbourhood_exists():
    """That some regular planar ungated level with rational masses and rational invariants
    E < 0, L0 has a nonempty open set of starts, each satisfying F's remaining hypotheses
    (NOHIT floor d, diameter <= S1), lying on orbits with infinitely many changes.  Open.  The
    figure-eight's level has L = 0 and E not established rational, so its quoted stability
    supplies the mechanism only there, not on a rational-invariant level.  If this holds, F is
    false there."""
    return sorry("no rational-invariant level with an open infinite-change set is exhibited")


# Prints:
#
#     the rational-start question is reduced to the switch set; one ungated level is closed
#
@main
def the_verdict():
    print("the rational-start question is reduced to the switch set; one ungated level is closed")
