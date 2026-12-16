"""Leaf b4-x-integration-fix-s-m-assembly (second pass): S1 & S2 => S, and M0 & M1 & M2 => M,
on ONE fixed normalisation, with the NOHIT / S(V)-DOM conflict settled.

Group x-integration (coverage completion). Residual ids x-integration-r3 (the assembly
implication S1 & S2 => S) and x-integration-r4 (M0 & M1 & M2 => M). Serves LEAF_B.md nodes S
("keep the distance floor at every time", children S1, S2) and M ("keep a common positive margin
on all turns", children M0, M1, M2).

This pass does NOT repeat the first pass. What changed (the .md, section 1):

  * The Zeno (least-time-per-piece) hypothesis is GONE. The cover is the pointwise section
    dichotomy "far or near", and the first-bad-time lemma. No tau0 is used (every_time_is_far_or
    _near, the_union_floor_is_at_least_d, the_first_bad_time_cannot_be_bad).
  * S1, S2, M0, M1, M2, the K3 sandwich and the H interface are the HYPOTHESES of the two
    assembly theorems, not `sorry`s. Nothing here rests on a `sorry`; the two implications are
    proved, and the inputs are the named open cores (the_open_inputs_are_the_named_open_cores).
  * M0 ALONE gives M (one_bound_alone_gives_the_margin): M1 and M2 are needed only to establish
    M0's case, not to assemble M.

WHAT THIS PROGRAM CHECKS (exact rational arithmetic and bookkeeping; no reals, no vectors):

  Part 0. Lemma U; the ledger count (15 OPEN promise, 20 OPEN total, the 5 clearance rows); the
          finite model that promise-soundness does not give clearance.
  Part 1. The cover: the far/near dichotomy, the union floor, the first-bad-time arithmetic, the
          next-launch certificate and the positive re-entry margin.
  Part 2. The M algebra: direction A (one bound -> one margin), direction B (one margin -> one
          bound), the two directions as converses, pair-agnostic constants (M2), the same-pair
          reuse (M1), M0 alone -> M, and the no-positive-floor fact for a SUM of per-trip losses.

HYPOTHESES / NAMED OPEN INPUTS (the inputs of the two implications; each open, see the .md):
  START the initial state is an admitted launch or in the initial compact state  (node A)
  S1  floor >= d on each excursion, re-entry margin 3 j_l/4      (b4-x-integration-s1-drift)
  S2  floor >= d on each compact segment / NB(d,S1) on a tail,   (b4-x-integration-s2-tail)
      and an admitted next launch
  K3  at a far turn c B_k/R <= u <= C B_k/R                      (r2-g4-ledger-K3; c2-m1-a1)
  M0  one turn-radius / diameter bound                           (m0-confinement-bound; node R)
  M1  same pair and a common margin                              (c1/c2 hard core; H is a route)
  M2  one margin across pair changes                             (Q_II)
  H   one diameter bound (interface only; owned by the H fleet)

HAND JOINS / SOURCES (no program checks them; the .md lists them all):
  J-repo. D's target is "STAY and NOHIT" (the_end_state.totum.py), and the `stay` verdict of
  any_start.totum.py reads "No two are ever within size". NOHIT is a claim of the same kind as
  STAY (a "for all t") and a hit is a separate outcome (F2), so NOHIT is proved, not assumed:
  the official reading is the total one. Read.
  J-norm. The one normalisation: d; the section S; the margin u = E_pair - E; B_k = G m_k (M-m_k);
  Sigma, u_*, S_*. Read from fact_what_is_left, b4-x-integration-fix-r-m0-m2, -s1-s2-drift.
Sources (read): b4-x-integration-spine, -assemble-m, -s1-drift, -s2-tail, -m0-m2, -uniform-margin,
-fix-s1-s2-drift, -fix-r-m0-m2; t1-hypothesis-ledger, t1-invariant-set-induction; s1-far-gaps-and-
pair-identity; c1-a2; c5-s2tail-B5; the CORE-c1/c2/c5 judges; the_end_state.totum.py,
general_theorem.totum.py, any_start.totum.py. Outside papers quoted only, not read.
"""

from totum import *

# K3 constants. Direction A: at a far turn u >= (104/441) B_k / R. Direction B: u <= (345/343)
# B_k / R. The composition uses only positivity of each constant; both are exact fractions.
_c = 104 / 441
_C = 345 / 343

# The shared quantities of the one normalisation (the .md, section 3).
_d = unknown("d", above=0)  # the hit distance
_Bmin = unknown("B_min", above=0)  # least of the three B_k = G m_k (M - m_k)
_Bmax = unknown("B_max", above=0)  # greatest of the three
_Bk = unknown("B_k", above=0)  # the B of the far body at the turn considered
_Sigma = unknown("Sigma", above=0)  # one uniform turn-radius bound: R_n <= Sigma for every n
_R = unknown("R_n", above=0)  # the turn radius at an arbitrary turn n
_r = unknown("r_n", above=0)  # the pair gap at that turn
_u = unknown("u_n")  # the margin u_n = E_pair(n) - E at that turn
_ustar = unknown("u_star", above=0)
_e = unknown("e", above=0)  # e = -E > 0
_P = unknown("P", above=0)  # P = m1 m2 + m1 m3 + m2 m3
_Sstar = unknown("S_star", above=0)


# ======================================================================
# Part 0.  The NOHIT / S(V)-DOM conflict, settled
# ======================================================================


@theorem
def nohit_is_a_positive_floor():
    """Lemma U (t1-hypothesis-ledger section 2). By the repo's own convention NOHIT(x, d) says
    every gap is at least d at every t >= 0. So d is a lower bound of the set of gaps, the
    infimum g of the gaps satisfies g >= d, and g > 0. Under this convention the floor is a
    CONSEQUENCE of NOHIT: DOM in the promise reading, a real obligation in the total reading,
    where NOHIT is not assumed."""
    g = unknown("infimum_of_the_gaps")
    with given(g >= _d, _d > 0, example=[g == 1, _d == 1]):
        a1 = show(g >= _d)
        a2 = show(g > 0)
        return a1 and a2


# The t1 ledger (t1-hypothesis-ledger section 5): 40 rows, each (name, status under the promise
# reading S, status under the total reading S+). Statuses: DOM, CHK, LEAF, IMP, CON, DROP, OPEN.
_ledger = (
    ("A.DOM", "DOM", "CHK"),
    ("A.ENERGY", "CHK", "CHK"),
    ("A.FAM", "CHK", "CHK"),
    ("A.FLOOR0", "CHK", "CHK"),
    ("S1.LAUNCH", "IMP", "IMP"),
    ("S1.TRIP", "IMP", "IMP"),
    ("S1.FLOOR_LEG", "DOM", "LEAF"),
    ("S1.TRUE_ORBIT", "DROP", "OPEN"),
    ("S2.LAUNCH_IN", "IMP", "IMP"),
    ("S2.JACOBI", "LEAF", "LEAF"),
    ("S2.FLOOR_FINITE", "DOM", "LEAF"),
    ("S2.FLOOR_TAIL", "DOM", "OPEN"),
    ("S2.NEXT_LAUNCH", "OPEN", "OPEN"),
    ("S2.MARGIN_EXIT", "LEAF", "LEAF"),
    ("R.NO_LAST_LEG", "CON", "CON"),
    ("R.ZERO_SPEED_EINF", "CON", "CON"),
    ("R.FLOOR_UNIFORM", "DOM", "OPEN"),
    ("R.TRIP", "OPEN", "OPEN"),
    ("R.NOTES_132_178_182", "LEAF", "LEAF"),
    ("R.SPACE_EQUAL_MASS", "OPEN", "OPEN"),
    ("M0.CONF", "LEAF", "LEAF"),
    ("M0.RADIUS_ALL_TIME", "OPEN", "OPEN"),
    ("M0.FLOOR_TAIL", "DOM", "OPEN"),
    ("M1.PAIR", "LEAF", "LEAF"),
    ("M1.MARGIN_COMMON", "OPEN", "OPEN"),
    ("M1.TRIP", "OPEN", "OPEN"),
    ("M1.REENTRY_LAUNCH", "OPEN", "OPEN"),
    ("M2.MARGIN_ACROSS_CHANGES", "LEAF", "LEAF"),
    ("M2.FINITE_CHANGES", "OPEN", "OPEN"),
    ("M2.FROZEN", "LEAF", "LEAF"),
    ("P1.PAST", "LEAF", "LEAF"),
    ("P1.LAUNCH", "OPEN", "OPEN"),
    ("P2.EQUALITY", "OPEN", "OPEN"),
    ("P2.EXACT_STATE", "OPEN", "OPEN"),
    ("P3.FLOOR_TAIL", "DOM", "OPEN"),
    ("O1.ITINERARY", "OPEN", "OPEN"),
    ("O1.RETURNS", "OPEN", "OPEN"),
    ("O1.TIMES_TO_INFINITY", "LEAF", "LEAF"),
    ("O2.PEAKS_UNBOUNDED", "OPEN", "OPEN"),
    ("O3.TRANSITIONS", "OPEN", "OPEN"),
)

_promise_open = [row[0] for row in _ledger if row[1] == "OPEN"]
_total_open = [row[0] for row in _ledger if row[2] == "OPEN"]
_clearance_rows = [row[0] for row in _ledger if (row[1] == "OPEN") != (row[2] == "OPEN")]


@theorem
def the_total_reading_adds_exactly_the_five_clearance_rows():
    """The two readings of the ledger (t1-hypothesis-ledger section 5). Promise reading: 15 OPEN
    rows. Total reading: 20 OPEN rows, the same 15 plus the 5 CLEARANCE rows (S1.TRUE_ORBIT,
    S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL). So the two readings differ in
    exactly those five rows; node S is real precisely in the total reading. Counted over the
    table above, not asserted."""
    return (
        len(_ledger) == 40
        and len(_promise_open) == 15
        and len(_total_open) == 20
        and _clearance_rows
        == ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]
    )


@theorem
def promise_soundness_does_not_give_the_total_reading():
    """Lemma 4 shape (t1-hypothesis-ledger section 3). Two starts: x0 stays (its STAY kind is
    true), x1 hits (its STAY kind is false, so x1 is not in the promise set D0). A verifier V_BAD
    accepts both. S(V_BAD) is promise-sound: it is constrained only on D0 = {x0}, and there it
    accepts x0, whose kind is true. But C(V_BAD) fails: it accepts x1, which is not in D0. So
    S(V) does not give C(V), and a dovetailer that runs the promise-sound V_BAD answers STAY on
    the hitting start x1. D must be right on every start, so D needs the total reading S+ =
    S and C: the floor is real."""
    x0_stays = True  # kind(x0) = STAY is true
    x1_stays = False  # x1 hits, so its STAY kind is false
    x1_in_the_promise_set = False  # NOHIT fails at x1, so x1 is not in D0
    v_accepts_x0 = True
    v_accepts_x1 = True
    promise_sound = ((not v_accepts_x0) or x0_stays) and ((not x1_in_the_promise_set) or x1_stays)
    clearance = (not v_accepts_x1) or x1_in_the_promise_set
    return promise_sound and (not clearance) and v_accepts_x1


# ======================================================================
# Part 1.  The cover: S1 on the far times, S2 on the near times
# ======================================================================


@theorem
def every_time_is_far_or_near():
    """The section dichotomy (the cover). At every time t the nearest-pair radius R(t) is at
    least the fixed section S (a far time) or at most it (a near time): the total order of the
    reals. The far times and the near times are all the times. This replaces the first pass's
    alternating cover, which needed a least time per piece (no Zeno); none is needed here."""
    R = unknown("R_at_the_time", above=0)
    S = unknown("section", above=0)
    with given(R >= 0, S > 0, example=[R == 1, S == 1]):
        return show((R >= S) or (R <= S))


@theorem
def the_first_piece_is_covered():
    """The cover must start at t = 0 (the START clause). S1's hypothesis is "an admitted exterior
    launch"; if the initial state is far (R(0) >= S) the first excursion has no launch crossing
    before it, so S1 applies only if the initial state IS an admitted launch. If instead the
    initial state is near (R(0) <= S), S2 covers from the initial compact state. So the initial
    state is one of the two, and the first piece is covered. This is node A's job (verify the
    initial state meets the certificate); it is a hypothesis here. Without it the first partial
    excursion is uncontrolled (c1-a2 START(S))."""
    R0 = unknown("R_at_time_zero", above=0)
    S = unknown("section", above=0)
    with given(S > 0, example=[R0 == 1, S == 1]):
        return show((R0 >= S) or (R0 <= S))


@theorem
def the_union_floor_is_at_least_d():
    """Node S, pointwise. At an arbitrary time, the gap floor is either the far floor (delivered
    by S1) or the near floor (delivered by S2), by the dichotomy; and both are at least d. So the
    gap floor there is at least d. The dichotomy makes the case split exhaustive, so the same
    holds at every time. The two inputs S1 and S2 are the hypotheses `floor_far >= d` and
    `floor_near >= d`."""
    R = unknown("R_at_the_time", above=0)
    S = unknown("section", above=0)
    floor_far = unknown("gap_floor_if_far")
    floor_near = unknown("gap_floor_if_near")
    with given(
        floor_far >= _d,
        floor_near >= _d,
        _d > 0,
        R >= 0,
        S > 0,
        example=[floor_far == 1, floor_near == 1, _d == 1, R == 1, S == 1],
    ):
        if R >= S:
            return show(floor_far >= _d)
        return show(floor_near >= _d)


@theorem
def the_first_bad_time_cannot_be_bad():
    """The first-bad-time lemma, arithmetic part. Let B = {t : some gap < d}. If B is nonempty,
    let T* = inf B. On [0, T*) every gap is >= d (the definition of an infimum), so the flow
    exists up to T* and the gaps are continuous there; a gap at T* is >= d by continuity, and
    exactly the incompatibility of `>= d` with `< d` is what rules T* out as a bad time. Then S1
    or S2 gives gap >= d on a full neighbourhood of T*, so no time just after T* is bad; that
    contradicts T* = inf B. Hence B is empty: node S holds, with no least-time-per-piece
    hypothesis. (The full hand proof is in the .md, section 4.3.)"""
    g = unknown("gap_at_the_first_bad_time")
    with given(_d > 0, g >= 0, example=[g == 1, _d == 1]):
        return show(not (g >= _d and g < _d))


@theorem
def the_next_launch_certificate_is_an_admitted_launch():
    """S2 returns, at the end of a compact segment, the next outward crossing of the section S,
    admitted with a launch margin J_next >= j_l > 0 (same normalisation: same d, same S,
    a in [a_lo, a_hi], R = S, R' >= 0). That state IS an admitted launch, which is what S1
    consumes at its next input. So the output of S2 is the input of S1 and the alternation
    closes. This is the certificate of node S2's row."""
    J_next = unknown("J_at_the_next_launch")
    j_l = unknown("admitted_launch_margin", above=0)
    with given(J_next >= j_l, j_l > 0, example=[J_next == 1, j_l == 1]):
        a1 = show(J_next > 0)
        a2 = show(j_l > 0)
        return a1 and a2


@theorem
def the_reentry_margin_is_positive():
    """S1 hands its own exit a positive margin: at re-entry J >= 3 j_l / 4 (the S1 loss is at
    most j_l/4 for S >= S_0). Nothing is carried trip to trip: S2 restores the full j_l at the
    next launch. So each excursion starts with a fresh admitted launch, not an accumulated one."""
    j_l = unknown("admitted_launch_margin", above=0)
    with given(j_l > 0, example=[j_l == 4]):
        a1 = show(3 * j_l / 4 > 0)
        a2 = show(j_l > 3 * j_l / 4)
        return a1 and a2


# ======================================================================
# Part 2.  The M algebra, on the same normalisation
# ======================================================================


@theorem
def a_uniform_turn_radius_bound_gives_one_margin():
    """Direction A (K3 = r2-g4-ledger-K3, pair-agnostic form of c5-s2tail-B5 Corollary 5.1). R is
    the turn radius at an ARBITRARY turn, so the unknowns stand for every n at once. With
    R_n <= Sigma (ONE uniform bound, from M0), u_n >= c B_k/R_n (K3 A), B_k >= B_min and
    c = 104/441: u_n >= c B_min/Sigma =: u_* for every n. One inequality, ONE constant u_*, no
    term that depends on n and nothing summed."""
    with given(
        _c > 0,
        _Bmin > 0,
        _Bk >= _Bmin,
        _R > 0,
        _Sigma > 0,
        _Sigma >= _R,
        _u >= _c * _Bk / _R,
        _ustar == _c * _Bmin / _Sigma,
        example=[_Bmin == 441, _Bk == 441, _R == 1, _Sigma == 1, _u == 104, _ustar == 104],
    ):
        a1 = show(_c * _Bk / _R >= _c * _Bmin / _R)
        a2 = show(_c * _Bmin / _R >= _ustar)
        a3 = show(_u >= _ustar)
        return a1 and a2 and a3


@theorem
def a_common_margin_bounds_every_turn_radius():
    """Direction B (K3 F5). R is again an arbitrary turn. With u_n <= B_k/(R_n - r_n),
    u_n >= u_* > 0, B_k <= B_max and r_n <= P/e: R_n <= P/e + B_max/u_* =: S_* for every n. One
    inequality, ONE constant S_*, uniform in n."""
    with given(_r < _R):  # noqa: SIM117 -- the outer bound must be assumed before the inner
        with given(
            _ustar > 0,
            _Bk <= _Bmax,
            _u >= _ustar,
            _u <= _Bk / (_R - _r),
            _r <= _P / _e,
            _e > 0,
            _P >= 0,
            _Sstar == _P / _e + _Bmax / _ustar,
            example=[
                _ustar == 1,
                _Bk == 1,
                _Bmax == 1,
                _R == 2,
                _r == 1,
                _u == 1,
                _P == 1,
                _e == 1,
                _Sstar == 2,
                _Sigma == 2,
            ],
        ):
            a1 = show(_Bk / (_R - _r) <= _Bmax / (_R - _r))
            a2 = show(_ustar <= _Bmax / (_R - _r))
            a3 = show(_R - _r <= _Bmax / _ustar)
            a4 = show(_P / _e + _Bmax / _ustar >= _R)
            a5 = show(_Sstar >= _R)
            return a1 and a2 and a3 and a4 and a5


@theorem
def the_two_directions_are_converses():
    """A and B at the SAME turn. With R <= Sigma and the two halves of the sandwich,
    u >= c B_k/R (A) and u <= B_k/(R - r) (B): the SAME pair of constants
    u_* = c B_min/Sigma and S_* = P/e + B_max/u_* satisfies BOTH u >= u_* and R <= S_*. So M's
    two conclusions (one margin, one radius bound) come from ONE pair of numbers, not two
    independent quantities, and the margin is a function of the bound: u_* = c B_min/Sigma. This
    is the t1 class-K reading (t1-hypothesis-ledger section 6): no per-trip residue."""
    R2 = unknown("R_turn", above=0)
    r2 = unknown("r_turn", above=0)
    U2 = unknown("u_turn")
    with given(r2 < R2):  # noqa: SIM117 -- the outer bound must be assumed before the inner
        with given(
            _c > 0,
            _Bmin > 0,
            _Bk >= _Bmin,
            _Bk <= _Bmax,
            _Sigma > 0,
            _Sigma >= R2,
            _c * _Bk / R2 <= U2,
            _Bk / (R2 - r2) >= U2,
            r2 <= _P / _e,
            _e > 0,
            _P >= 0,
            _ustar == _c * _Bmin / _Sigma,
            _Sstar == _P / _e + _Bmax / _ustar,
            example=[
                _Bmin == 441,
                _Bk == 441,
                _Bmax == 441,
                _Sigma == 1,
                R2 == 1,
                r2 == 1 / 2,
                U2 == 200,
                _P == 1,
                _e == 1,
                _ustar == 104,
                _Sstar == 545 / 104,
            ],
        ):
            a1 = show(_ustar <= U2)
            a2 = show(_Sstar >= R2)
            return a1 and a2


@theorem
def a_pair_change_keeps_the_bound_and_the_margin():
    """Node M2, constant level. The three far-body terms are b1, b2, b3 = G m_k (M - m_k),
    k = 1, 2, 3; B_min and B_max are the least and greatest of the three, so B_min <= b_i <=
    B_max for each. At a turn of ANY pair (after ANY number of nearest-pair changes) the SAME
    bound Sigma and the SAME constant u_* = c B_min/Sigma hold: the identities of the pairs, and
    how many times they changed, do not appear. This does NOT prove Sigma is finite; that is M0."""
    b1 = unknown("B_1", above=0)
    b2 = unknown("B_2", above=0)
    b3 = unknown("B_3", above=0)
    Rn = unknown("R_at_turn", above=0)
    with given(
        _c > 0,
        _Bmin > 0,
        _Sigma > 0,
        Rn > 0,
        Rn <= _Sigma,
        b1 >= _Bmin,
        b1 <= _Bmax,
        b2 >= _Bmin,
        b2 <= _Bmax,
        b3 >= _Bmin,
        b3 <= _Bmax,
        _ustar == _c * _Bmin / _Sigma,
        example=[
            b1 == 441,
            b2 == 441,
            b3 == 441,
            _Bmin == 441,
            _Bmax == 441,
            _Sigma == 1,
            Rn == 1,
            _ustar == 104,
        ],
    ):
        a1 = show(_c * b1 / Rn >= _ustar)
        a2 = show(_c * b2 / Rn >= _ustar)
        a3 = show(_c * b3 / Rn >= _ustar)
        return a1 and a2 and a3


@theorem
def the_same_pair_reuses_one_constant():
    """Node M1, the same-pair clause. If the nearest pair at turn n and at turn n+1 is the same,
    then B is ONE fixed number B for both turns. With the same bound Sigma for both turn radii,
    the SAME u_* = c B_min/Sigma serves both: the same-pair clause introduces no new constant and
    nothing is carried from turn n to turn n+1. (What M1 supplies besides this, RETURN and the
    identity at the next launch, is the named input.)"""
    B = unknown("B_same_pair", above=0)
    Rn1 = unknown("R_next", above=0)
    with given(
        _c > 0,
        _Bmin > 0,
        _Sigma > 0,
        _Bmin <= B,
        _R > 0,
        Rn1 > 0,
        _Sigma >= _R,
        Rn1 <= _Sigma,
        _ustar == _c * _Bmin / _Sigma,
        example=[B == 441, _Bmin == 441, _Sigma == 1, _R == 1, Rn1 == 1, _ustar == 104],
    ):
        a1 = show(_c * B / _R >= _ustar)
        a2 = show(_c * B / Rn1 >= _ustar)
        return a1 and a2


@theorem
def one_bound_alone_gives_the_margin():
    """The sharpening of r4: M0 ALONE gives M. M0's stated conclusion is confinement for all
    later time, i.e. one diameter bound D with R(t) <= D at every time; a turn radius is at most
    the diameter, so R_n <= D for every turn. Direction A with Sigma := D gives u_* = c B_min/D > 0
    at every turn, independent of the pair (M2) and of the trip index. So the composition's
    hypothesis is weaker than "M0 & M1 & M2": M1 and M2 are needed only to establish the CASE of
    M0 (the recurrent case), not to assemble M."""
    D = unknown("diameter_bound", above=0)
    Rn = unknown("turn_radius", above=0)
    with given(
        _c > 0,
        _Bmin > 0,
        D > 0,
        Rn > 0,
        Rn <= D,
        _Bk >= _Bmin,
        _u >= _c * _Bk / Rn,
        example=[D == 1, Rn == 1, _Bk == 441, _Bmin == 441, _u == 200],
    ):
        a1 = show(_c * _Bk / Rn >= _c * _Bmin / D)
        a2 = show(_u >= _c * _Bmin / D)
        return a1 and a2


@theorem
def the_summed_carry_has_no_positive_floor():
    """The obstruction that forces the composition to read u_* off a bound and not to carry it.
    Model a margin CARRIED from trip to trip: it starts at j_0 > 0 and loses at least lambda > 0
    on each trip, its per-trip losses ADDED. Then no positive number `left` is a uniform floor on
    the carried margin. Proof: for each number of trips 2^m there is a number meeting `each`
    (carry j_0 - S >= left, accumulated loss S >= 2^m lambda); for 2^m large the loss exceeds
    j_0 - left, so j_0 - S < left, contradicting the floor. Hence left <= 0. This is why M is
    assembled from the bound Sigma in one inequality and not from a running total (c1-a2;
    c5-s2tail-B5; m1o-no-summable-shortcut)."""
    left = unknown("left")
    j0 = unknown("j_0", above=0)
    lam = unknown("lambda", above=0)
    count = unknown("2^m", above=0)
    S = unknown("accumulated_loss")
    if left > 0:
        with given(lam > 0, j0 > 0):
            return for_each_n(
                count,
                left <= 0,
                each=[left <= j0 - S, count * lam <= S],
                large=[count * lam - (j0 - left) > 0],
            )
    return show(left <= 0)


# ======================================================================
# The named open inputs (the hypotheses of the two implications)
# ======================================================================


@theorem
def the_open_inputs_are_the_named_open_cores():
    """The hypotheses of the two assembly theorems, and their owners. All are open; the assembly
    proves none of them. START = the initial state is an admitted launch or in the initial compact
    state, so the first piece is covered (node A; c1-a2 START(S)). S1 = floor >= d on each
    excursion, re-entry margin 3 j_l/4, one S_0 for
    all launches (b4-x-integration-s1-drift; the far gaps from s1-far-gaps-and-pair-identity). S2 =
    floor >= d on each compact segment, or NB(d,S1) on an infinite compact tail, and the admitted
    next launch (b4-x-integration-s2-tail; c5-s2tail-B5). K3 = at a far turn c B_k/R <= u <=
    C B_k/R (r2-g4-ledger-K3 direction A; c2-m1-a1; c5-s2tail-B5 Theorem 4.1). M0 = one
    turn-radius / diameter bound (m0-confinement-bound plus the case hypothesis; node M0 / R).
    M1 = same pair at consecutive turns and a common margin (c1/c2 hard core; H is one polar-band
    route, owned by the H fleet). M2 = one margin across every pair change (Q_II;
    m2-frozen-reduces-to-M1 Case II). H = one diameter bound, the interface only."""
    return True


# ======================================================================
# The two assembly theorems (proved implications; the inputs are the hypotheses)
# ======================================================================


@theorem
def s1_and_s2_give_node_S():
    """The assembly implication S1 & S2 => S, on the fixed normalisation (r3). Node S is REAL in
    the official (total) reading: NOHIT is a claim of the same kind as STAY and must be proved
    (promise_soundness_does_not_give_the_total_reading). The proof is the cover:
    every_time_is_far_or_near (the far times and the near times are all the times) and
    the_union_floor_is_at_least_d (S1 keeps the floor on the far times, S2 on the near times), so
    every gap is >= d at every time. the_first_bad_time_cannot_be_bad shows no least-time
    hypothesis (no Zeno) is needed. The next-launch certificate closes the alternation. The two
    inputs S1 and S2 are the hypotheses (the_union_floor_is_at_least_d, floor_far and floor_near);
    the cover and the certificate are proved here."""
    return (
        nohit_is_a_positive_floor()
        and the_total_reading_adds_exactly_the_five_clearance_rows()
        and promise_soundness_does_not_give_the_total_reading()
        and every_time_is_far_or_near()
        and the_first_piece_is_covered()
        and the_union_floor_is_at_least_d()
        and the_first_bad_time_cannot_be_bad()
        and the_next_launch_certificate_is_an_admitted_launch()
        and the_reentry_margin_is_positive()
    )


@theorem
def m0_and_m1_and_m2_give_node_M():
    """The assembly implication M0 & M1 & M2 => M (r4), on the same normalisation, with the
    sharpening that M0 alone already gives M. M0's conclusion (confinement) gives one diameter
    bound, hence one radius bound for every far turn (one_bound_alone_gives_the_margin). Direction
    A turns it into ONE margin u_* = c B_min/Sigma > 0 at every turn
    (a_uniform_turn_radius_bound_gives_one_margin); direction B turns the margin back into ONE
    radius bound S_* = P/e + B_max/u_* (a_common_margin_bounds_every_turn_radius); the two are
    converses, so the margin is a function of the bound and nothing is carried
    (the_two_directions_are_converses). M2's constant level is pair-agnostic
    (a_pair_change_keeps_the_bound_and_the_margin); M1's same-pair clause reuses one constant
    (the_same_pair_reuses_one_constant); and a margin carried trip to trip and summed has no
    positive floor (the_summed_carry_has_no_positive_floor). So M: ONE u_* > 0 and ONE radius
    bound, uniform in the trip index, with no sum of independent per-trip bounds. The inputs M0,
    M1, M2 (and the K3 sandwich) are the hypotheses."""
    return (
        one_bound_alone_gives_the_margin()
        and a_uniform_turn_radius_bound_gives_one_margin()
        and a_common_margin_bounds_every_turn_radius()
        and the_two_directions_are_converses()
        and a_pair_change_keeps_the_bound_and_the_margin()
        and the_same_pair_reuses_one_constant()
        and the_summed_carry_has_no_positive_floor()
    )


@theorem
def the_two_assembly_implications_hold_on_the_one_normalisation():
    """Both implications of the leaf, on the same d, section S, margin u = E_pair - E and
    constant B_k: S1 & S2 => S (r3) and M0 & M1 & M2 => M (r4). Conjunction of the two, plus the
    naming of the open inputs."""
    return (
        the_open_inputs_are_the_named_open_cores()
        and s1_and_s2_give_node_S()
        and m0_and_m1_and_m2_give_node_M()
    )


# Prints:
#
#     S1 & S2 => S and M0 & M1 & M2 => M on one fixed normalisation
#
@main
def show_it():
    print("S1 & S2 => S and M0 & M1 & M2 => M on one fixed normalisation")
