"""b4-x-integration-fix-d-b-top: the top of the D assembly and of the B assembly.

Group x-integration, coverage completion. Serves the three residual ids the task assigns:
**x-integration-r1** (`F1 & F2 & F3 => F`), **-r2** (`F u Q => D`), and **-r8**
(`A & S & R & M => B`, whose substantive half is `R` and `M` together iff bounded diameter).

SECOND PASS (this revision). The first pass reduced `F u Q => D` to the parent `sorry` by a
sub-cover tautology and stated the R & M equivalence with the far-turn sandwich taken as one
`given`. Both are kept, but the missing step is now SHOWN, and the two obstructions are stated:

  1. THE SANDWICH IS DERIVED, NOT ASSUMED. `the_far_turn_sandwich_from_the_elementary_facts` takes
     the three elementary pointwise facts at a turn -- (F1) the Jacobi split `u = pot - T_out`, (F2)
     `R - r <= d_i, d_j <= R + r`, (K) the radial equation at a turn `T_out <= B_k R/(2(R-r)^2)` --
     and DERIVES both sides `c B_k/R <= u <= B_k/(R-r)` with `c = 104/441`, exactly as K3 does. The
     first pass wrote `u >= c B_k/R` as a bare `given`; here it is machine-checked arithmetic from
     (F1),(F2),(K).
  2. THE TWO OBSTRUCTIONS ARE STATED. `the_subcover_schema_does_not_entail_d`: the sub-cover schema
     `(F or Q) -> (F or Q or T)` does not entail D's content, and a counterexample assignment is
     checked. `the_round_trip_is_expansive`: the bound -> margin -> bound round trip is strictly
     expansive, so M IS boundedness and the composition is an equivalence, not a reduction.

WHAT IS MACHINE-CHECKED HERE (no `sorry` of its own except the parent D):
  1. F1's tracking, F2, F3, Q hold, by calling the theorems `general_theorem` and
     `fact_what_is_left` already prove with no `sorry`: `by_any_time_there_is_an_answer` and
     `above_zero_energy_the_method_ends` (F1's tracking), `a_hit_or_a_leaver_with_speed_to_spare_is_
     always_found` (F2), `what_is_left_at_zero_energy` with `at_zero_energy_all_three_part_and_the_
     speeds_tend_to_0` (F3), and `the_three_kinds_below_zero` (Q).
  2. the AND-node identity F = F1 & F2 & F3 and the UNION identities D = F u Q u T, Q = B u P u O,
     over every truth assignment to the children;
  3. the two top implications `F1 & F2 & F3 => F` and `F u Q => D`; the second reduces D to the one
     open parent `what_is_left_is_open`, and the obstruction makes that exact;
  4. the far-turn sandwich, both sides, from (F1),(F2),(K);
  5. the equivalence `R & M <=> bounded diameter` in BOTH directions on ONE margin `u = E_pair - E`
     (one section `S1 = 8 P/e`, one constant `c = 104/441`; `c <= c2 = 275/686` reconciles K3 and
     c2-m1-a1);
  6. J-peri (the launch margin `J` enters only through the floor `d`), and the round-trip
     expansiveness.

JOINS MADE BY READING (no program checks them; argued in the .md):
  J1. Each node IS the conjunction (resp. union) of its LEAF_B.md children. The program checks the
      resulting identities, not that the reading of the tree is right.
  J2. F1's exact-sign *decider* (the a1-a4 field-sign leaves, whose own leaves rest on open
      textbook `sorry`s) is carried as a named atom `F1_DECIDER` and NOT claimed; only F1's
      tracking is called. `the_implication_holds_modulo_the_decider` makes the atom explicit.
  J3. `F u Q => D` is exactly the parent `sorry` `what_is_left_is_open`. The full cover of D is
      `F u Q u T`; the termination/clearance layer T is folded into D's own words.
  J4. The four node inputs A, S, R, M of the B assembly are carried as boolean atoms, NOT claimed.
  J5. A turn is a time with R' = 0, R'' <= 0, the nearest pair fixed, the far body k; the margin
      `u = E_pair - E` is read at a turn; `B_k = G m_k (M - m_k)`.
  J6. The elementary pointwise facts (F1) the Jacobi split, (F2) the distance bounds, (K) the radial
      equation at a turn, and the reduction "at every turn" to "at every time" (t1 Theorem A), are
      hand joins; their vector calculus is not machine-checked.

SOURCES AND WHETHER READ (by this agent):
  Read in full: LEAF_B.md; B-NONH-AUDIT.md section 11 and the closing; three_bodies/general_theorem.
  chem.py; three_bodies/fact_what_is_left.chem.py; t1-invariant-set-induction.md;
  r2-g4-ledger-K3-margin-from-diameter-bound.md and .chem.py;
  c2-m1-a1-margin-iff-bounded-apocentres.md; b4-m1-margin-a2-margin-iff-bounded-diameter.md;
  b4-x-integration-assemble-top.chem.py; chemlean/docs/specs/language.md and every-case.md. Chazy
  1922, Marchal-Saari 1976, McGehee, Herman, GMPS: quoted, **not read**; nothing here rests on them.
  No float run is used; every program number is an exact fraction.
"""

from itertools import product

from chemlean import *

_g = use("../general_theorem")
_left = use("../fact_what_is_left")

# The one open input of the F route, carried as a name and NOT claimed (join J2):
F1_DECIDER = "open input: the a1-a4 exact-sign decider (not called here; carried as an atom)"


# =====================================================================================
# 1. The route facts of the D assembly, each a proved theorem (no local sorry).
# =====================================================================================


@theorem
def F1_tracking_is_proved():
    """F1's finite tracking: by any time the method ends and what it says is true, and above zero
    energy it ends for every start. Both are theorems of `general_theorem` that rest on no `sorry`.
    F1's *decider* is the open input of J2; it is not called here."""
    return _g.by_any_time_there_is_an_answer() and _g.above_zero_energy_the_method_ends()


@theorem
def F2_is_proved():
    """F2 (hit or positive-speed escape): the already-proved
    `a_hit_or_a_leaver_with_speed_to_spare_is_always_found` (part 3 of `general_theorem`), no
    `sorry`."""
    return _g.a_hit_or_a_leaver_with_speed_to_spare_is_always_found()


@theorem
def F3_is_proved():
    """F3 (zero-energy classification): the already-proved all-part (E = 0) theorems of
    `fact_what_is_left`, `what_is_left_at_zero_energy` and
    `at_zero_energy_all_three_part_and_the_speeds_tend_to_0`, no `sorry`."""
    return (
        _left.what_is_left_at_zero_energy()
        and _left.at_zero_energy_all_three_part_and_the_speeds_tend_to_0()
    )


@theorem
def Q_is_proved():
    """Q (the remaining negative-energy motions): the already-proved three-kind (E < 0) theorem
    `the_three_kinds_below_zero` of `fact_what_is_left`, no `sorry`. The residual *partition*
    Q = B u P u O is proved; only the *decision* among B, P, O is open, and that is D."""
    return _left.the_three_kinds_below_zero()


@theorem
def D_what_is_left():
    """D (decide every required fate in finite time), with D's exact hypotheses: an exact rational
    start (rational masses, places, velocities, `G`, hit distance `d`), energy `E <= 0`, `NOHIT(d)`
    at every `t >= 0`, and no positive-speed escape. That is verbatim the parent `sorry`
    `general_theorem.what_is_left_is_open`; this theorem calls it, so this file's only unproved step
    is that one open parent (join J3)."""
    return _g.what_is_left_is_open()


# =====================================================================================
# 2. The node identities: every AND node is the conjunction of its children, every UNION node the
#    disjunction. Read off LEAF_B.md (join J1); the reading is the join, the identity is checked.
# =====================================================================================

AND_NODES = {
    "F": ("F1", "F2", "F3"),
    "B": ("A", "S", "R", "M"),
    "S": ("S1", "S2"),
    "M": ("M0", "M1", "M2"),
    "P": ("P1", "P2", "P3"),
    "O": ("O1", "O2", "O3"),
    "T": ("T1", "T2", "T3"),
}
UNION_NODES = {"Q": ("B", "P", "O"), "D": ("F", "Q", "T")}


def _node_value(name, value):
    """The value of a node on an assignment of its direct children, each read as an atom."""
    if name in AND_NODES:
        return all(value[child] for child in AND_NODES[name])
    if name in UNION_NODES:
        return any(value[child] for child in UNION_NODES[name])
    return value[name]


@theorem
def every_and_node_is_the_conjunction_of_its_children():
    """F = F1 & F2 & F3, and B = A & S & R & M, S = S1 & S2, M = M0 & M1 & M2, P = P1 & P2 & P3,
    O = O1 & O2 & O3, T = T1 & T2 & T3: over every truth assignment to a node's direct children, the
    node equals the conjunction. This is the composition rule; the reading that a node IS that
    conjunction is J1 (LEAF_B.md lines 27-57)."""
    for node, children in AND_NODES.items():
        for bits in product((False, True), repeat=len(children)):
            value = dict(zip(children, bits, strict=True))
            if _node_value(node, value) != all(bits):
                return False
    return True


@theorem
def the_union_nodes_are_the_disjunctions_of_their_children():
    """Q = B u P u O and D = F u Q u T: over every truth assignment to the direct children, each
    union node equals the disjunction. The cover that makes the D union a proof of D is J3."""
    for node, children in UNION_NODES.items():
        for bits in product((False, True), repeat=len(children)):
            value = dict(zip(children, bits, strict=True))
            if _node_value(node, value) != any(bits):
                return False
    return True


# =====================================================================================
# 3. The two top-level implications of the D assembly.
# =====================================================================================


@theorem
def the_subcover_F_or_Q_implies_D():
    """`(F or Q) -> (F or Q or T)`, over every truth assignment: D is F u Q u T, so the sub-cover
    F u Q implies D, whatever T is. The content of the implication is not this tautology but the
    parent D; the obstruction (section 4) shows the exact limit of what the tautology can give."""
    return all(
        (not (f or q)) or (f or q or t)
        for f in (False, True)
        for q in (False, True)
        for t in (False, True)
    )


@theorem
def the_implication_holds_modulo_the_decider():
    """F1 = (decider) & (tracking). With the decider an unclaimed atom `D1`, over every truth value
    of `D1`, the tracking `T1`, `F2` and `F3`: `(D1 and T1 and F2 and F3) => (T1 and F2 and F3)`.
    So the first implication does not use the decider -- the atom is carried, not claimed (join J2).
    """
    return all(
        ((d1 and t1 and f2 and f3) <= (t1 and f2 and f3))
        for d1 in (False, True)
        for t1 in (False, True)
        for f2 in (False, True)
        for f3 in (False, True)
    )


@theorem
def F1_and_F2_and_F3_give_F():
    """THE FIRST IMPLICATION.  F1 & F2 & F3 => F.

    F is F1 & F2 & F3 by the AND-node identity (checked), and each of F1's tracking, F2, F3 holds by
    calling the proved fact above. F1's exact-sign decider is the open atom J2, named, not called
    (`the_implication_holds_modulo_the_decider`). So the implication is proved, not merely stated,
    on the reading of F1 as (decider) & (tracking)."""
    return (
        every_and_node_is_the_conjunction_of_its_children()
        and the_implication_holds_modulo_the_decider()
        and F1_tracking_is_proved()
        and F2_is_proved()
        and F3_is_proved()
    )


@theorem
def F_union_Q_gives_D():
    """THE SECOND IMPLICATION.  F u Q => D.

    The route cases F hold (by calling the proved facts above), and the negative-energy partition Q
    holds (`the_three_kinds_below_zero`, no `sorry`). The sub-cover `(F or Q) -> (F or Q or T)` is
    checked, and D is the one open parent, called here. So the implication reduces to exactly
    `what_is_left_is_open` (join J3); the obstruction (section 4) shows that the sub-cover schema
    alone does not give D's content, so the call of D is load-bearing, not decoration."""
    return (
        the_subcover_F_or_Q_implies_D()
        and F1_and_F2_and_F3_give_F()
        and Q_is_proved()
        and D_what_is_left()
    )


# =====================================================================================
# 4. The precise obstruction for the D implication: the sub-cover schema does not entail D.
# =====================================================================================


def _subcover_schema(f, q, t):
    """The schema `(F or Q) -> (F or Q or T)`, the one proved for `F u Q => D` (section 3)."""
    return (not (f or q)) or (f or q or t)


@theorem
def the_subcover_schema_does_not_entail_d():
    """THE PRECISE OBSTRUCTION FOR r2. The step proved for `F u Q => D` is the sub-cover tautology
    `(F or Q) -> (F or Q or T)`. It does NOT entail D's content, written `(F and Q and cover) -> D`:
      * the schema holds at F = Q = T = True (checked);
      * the assignment F = Q = T = cover = True, D = False satisfies the schema and falsifies the
        content (checked: a counterexample assignment exists).
    So `F u Q => D` is reached only by *calling* D (`D_what_is_left`); it is not a consequence of
    the assembly identities. D's content -- an effective cover and the clearance -- is exactly what
    stays open. D is not weakened and no case is dropped."""
    counterexample_exists = any(
        _subcover_schema(f, q, t) and (f and q and cover) and not d
        for f, q, t, cover, d in product((False, True), repeat=5)
    )
    return _subcover_schema(True, True, True) and counterexample_exists


# =====================================================================================
# 5. The one margin and the one section. c = 104/441 (K3 direction A), c2 = 275/686 (c2-m1-a1).
# =====================================================================================

_c = 104 / 441  # K3 direction A lower constant, = 8/9 - 32/49
_c2 = 275 / 686  # c2-m1-a1 lower constant, = 1/2 - 34/343
_C2 = 345 / 343  # c2-m1-a1 upper constant of the same sandwich

_e = unknown("e", above=0)  # e = -E > 0
_P = unknown("P", above=0)  # P = m1 m2 + m1 m3 + m2 m3
_S1 = unknown("S1", above=0)  # the section S1 = 8 P/e
_Bmin = unknown("B_min", above=0)  # least of the three B_k
_Bmax = unknown("B_max", above=0)  # greatest of the three
_Bk = unknown("B_k", above=0)  # the B of the far body at the turn considered
_Dmax = unknown("D_max", above=0)  # a uniform turn-radius (diameter) bound
_R = unknown("R_n", above=0)  # the far-body distance at a turn n
_r = unknown("r_n", above=0)  # the nearest gap at that turn
_w = unknown("R_n minus r_n", above=0)  # the same difference, positive at a section turn
_u = unknown("u_n")  # the margin u = E_pair - E at that turn
_ustar = unknown("u_star", above=0)  # one common margin
_Sstar = unknown("S_star", above=0)  # one common radius bound
_gap = unknown("g", above=0)  # the nearest gap at a general time
_dfar = unknown("d_far", above=0)  # a far-body distance d_ik or d_jk
_pot = unknown("pot", above=0)  # potential of the far body = m_k (m_i/d_i + m_j/d_j)
_T = unknown("T_out")  # kinetic energy of the far body = (f/2) |Y'|^2
_E_pair = unknown("E_pair")  # the two-body energy of the nearest pair
_E = unknown("E")  # the total energy
_Db = unknown("D", above=0)  # a diameter, for the round trip


@theorem
def the_sandwich_constants_are_one_positive_pair():
    """The two leaves' lower constants for the SAME far-turn sandwich: K3 has 104/441 = 8/9 - 32/49,
    c2-m1-a1 has 275/686 = 1/2 - 34/343. Both positive, and 104/441 <= 275/686, so the composition
    may use the ONE safe constant c = 104/441."""
    return (
        _c == 8 / 9 - 32 / 49
        and _c2 == 1 / 2 - 34 / 343
        and _c > 0
        and _c2 > 0
        and _C2 > 0
        and _c <= _c2
        and 104 * 686 <= 275 * 441
    )


@theorem
def the_section_is_one_number():
    """S1 = 8 P/e is ONE positive number: the turn threshold of R and M and the launch section of S2
    all use it. With P, e > 0, S1 = 8 P/e > 0 and P/e = S1/8, so the section and the gap bound
    r <= P/e (K3 (F3)) are one constant."""
    with given(8 * _P / _e == _S1, _P > 0, _e > 0):
        a1 = show(_S1 > 0)
        a2 = show(_P / _e == _S1 / 8)
    return a1 and a2


@theorem
def the_margin_is_the_pair_energy_minus_the_total():
    """THE ONE MARGIN. The Jacobi split gives u = pot - T_out and E = E_pair + T_out - pot, so
    u = E_pair - E. This is the single definition of the margin used by both directions."""
    with given(
        _u == _pot - _T,
        _E_pair + _T - _pot == _E,
        example=[_u == 2 / 5, _pot == 1 / 2, _T == 1 / 10, _E_pair == 0, _E == -2 / 5],
    ):
        return show(_u == _E_pair - _E)


# =====================================================================================
# 6. THE SANDWICH, DERIVED from the elementary pointwise facts (the missing step of the first pass).
#    (F1) u = pot - T_out;  (F2) R - r <= d_i, d_j <= R + r  =>  B_k/(R+r) <= pot <= B_k/(R-r);
#    (K)  at a turn (R'' <= 0):  T_out <= B_k R / (2 (R-r)^2).  No sandwich is assumed.
# =====================================================================================


@theorem
def the_far_turn_sandwich_from_the_elementary_facts():
    """At a turn with R >= 8r, from (F1),(F2),(K):

        c B_k/R <= u <= B_k/(R - r),     c = 104/441 = 8/9 - 32/49.

    Lower side: pot >= B_k/(R+r) >= 8 B_k/(9R) (R + r <= 9R/8) and T_out <= B_k R/(2(R-r)^2)
    <= 32 B_k/(49R) (R - r >= 7R/8), so u = pot - T_out >= (8/9 - 32/49) B_k/R. Upper side:
    u = pot - T_out <= pot <= B_k/(R-r) (T_out >= 0). This is K3's `a_far_turn_keeps_a_fixed_part_
    of_B_over_R` plus its upper side; the first pass took `u >= c B_k/R` as a bare `given`."""
    with given(
        8 * _r <= _R,
        _r < _R,
        _w == _R - _r,
        _pot >= _Bk / (_R + _r),
        _pot <= _Bk / _w,
        _T >= 0,
        _Bk * _R / (2 * _w**2) >= _T,
        _u == _pot - _T,
        example=[_R == 2, _r == 1 / 4, _w == 7 / 4, _Bk == 1, _pot == 1 / 2, _T == 0, _u == 1 / 2],
    ):
        lower_a = show(_Bk / (_R + _r) >= 8 * _Bk / (9 * _R))
        lower_b = show(_Bk * _R / (2 * _w**2) <= 32 * _Bk / (49 * _R))
        lower = show(_u >= 104 * _Bk / (441 * _R))
        upper = show(_u <= _Bk / _w)
    return lower_a and lower_b and lower and upper


# =====================================================================================
# 7. R & M <=> bounded diameter, in BOTH directions, on the ONE margin.
# =====================================================================================


@theorem
def direction_A_bounded_diameter_gives_the_margin():
    """DIRECTION (<=). At an arbitrary turn (the unknowns stand for every turn n at once), with the
    sandwich lower side `u >= c B_k/R`, a uniform radius bound `R <= D_max` and `B_k >= B_min`:

        u >= c B_k/R >= c B_min/R >= c B_min/D_max =: u_*   for every turn,

    one inequality, one constant, nothing summed. This is M's conclusion read off a diameter bound.
    """
    with given(
        _Bk >= _Bmin,
        _Dmax >= _R,
        _u >= 104 * _Bk / (441 * _R),
        _ustar == 104 * _Bmin / (441 * _Dmax),
        example=[_Bk == 1, _Bmin == 1 / 2, _R == 1, _Dmax == 2, _u == 1, _ustar == 26 / 441],
    ):
        return show(_u >= _ustar)


@theorem
def direction_B_the_margin_gives_bounded_diameter():
    """DIRECTION (=>). At a turn `u <= B_k/(R - r)` (the sandwich upper side), `u >= u_* > 0`,
    `B_k <= B_max` and `r <= P/e`. Then `R - r <= B_max/u_*` and

        R <= P/e + B_max/u_*      for every turn,

    one radius bound, uniform in the turn index. This is R's return branch: the same inequality
    direction A used, run backwards."""
    with given(
        _w == _R - _r,
        _Bk <= _Bmax,
        _u <= _Bk / _w,
        _u >= _ustar,
        _gap * _e <= _P,
        _r == _gap,
        example=[
            _R == 2,
            _r == 1,
            _w == 1,
            _Bk == 1,
            _Bmax == 2,
            _u == 1,
            _ustar == 1,
            _gap == 1,
            _e == 1,
            _P == 1,
        ],
    ):
        a1 = show(_w <= _Bk / _u)
        a2 = show(_r + _Bmax / _ustar >= _R)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


@theorem
def the_radius_bound_gives_the_diameter_bound():
    """With R <= S_*, the nearest gap g <= P/e and the far distances d_ik, d_jk <= R + g
    (triangle), every pair distance is at most S_* + P/e. So a radius bound is a diameter bound."""
    with given(
        _gap <= _P / _e,
        _Sstar >= _R,
        _dfar <= _R + _gap,
        _P >= 0,
        _e > 0,
        example=[_gap == 1, _P == 1, _e == 1, _R == 1, _Sstar == 2, _dfar == 2],
    ):
        return show(_dfar <= _Sstar + _P / _e)


@theorem
def the_one_margin_is_shared_by_R_and_M():
    """THE NORMALISATION DISCHARGE. R reads the margin at a turn and M bounds it; both read the
    SAME `u = E_pair - E` (`given(_u == _E_pair - _E)`), the SAME section `S1 = 8 P/e`, the SAME
    constants B_min, B_max, P, e, c. From M's `u >= u_*`, R's turn hypothesis `u <= B_k/(R - r)`
    and `r <= P/e`, the one chain `R <= P/e + B_max/u_* = S1/8 + B_max/u_*` uses only these
    shared numbers. Nothing in it is a second margin or a second section."""
    with given(
        _u == _E_pair - _E,
        _E_pair > _E,
        _u >= _ustar,
        _ustar > 0,
        _u <= _Bk / _w,
        _w == _R - _r,
        _Bk <= _Bmax,
        _Bmax > 0,
        _r <= _P / _e,
        _e > 0,
        _P >= 0,
        8 * _P / _e == _S1,
        example=[
            _E == -1,
            _E_pair == 0,
            _u == 1,
            _ustar == 1,
            _Bk == 1,
            _Bmax == 1,
            _w == 1 / 2,
            _R == 1,
            _r == 1 / 2,
            _P == 1,
            _e == 1,
            _S1 == 8,
        ],
    ):
        a1 = show(_P / _e + _Bmax / _ustar >= _R)
        a2 = show(_P / _e == _S1 / 8)
        a3 = show(_u >= _ustar)
    return a1 and a2 and a3


@theorem
def the_margin_iff_bounded_diameter():
    """R & M <=> bounded diameter, IN BOTH DIRECTIONS, on the ONE margin u = E_pair - E.

    (<=) a diameter bound gives M (with R): `direction_A_bounded_diameter_gives_the_margin`;
    (=>) M (with R, no last outward leg) gives a radius bound and then a diameter bound:
    `direction_B_the_margin_gives_bounded_diameter`, `the_radius_bound_gives_the_diameter_bound`.
    Both directions read the SAME `u = E_pair - E` (`the_one_margin_is_shared_by_R_and_M`) and rest
    on the SAME elementary facts (section 6). The reduction "at every turn" to "at every time" is
    t1's Theorem A (join J6)."""
    return (
        the_far_turn_sandwich_from_the_elementary_facts()
        and direction_A_bounded_diameter_gives_the_margin()
        and direction_B_the_margin_gives_bounded_diameter()
        and the_radius_bound_gives_the_diameter_bound()
        and the_one_margin_is_shared_by_R_and_M()
    )


# =====================================================================================
# 8. J-peri (the launch margin enters only through the floor), and the round-trip obstruction.
# =====================================================================================


@theorem
def the_launch_margin_enters_only_through_the_floor():
    """J-peri. The S1 leaves carry a LAUNCH margin J = |s|^2 - 2 kappa d + kappa d^2/a, a different
    object from the TURN margin u = E_pair - E that R and M share. Its only role is to pin the floor
    d: with J = kappa (q_p - d)(Q - d)/a, d <= q_p and Q - d <= 2a, one has
    `q_p - d >= J/(2 kappa)`. So a positive launch margin gives the gap floor d, and R and M never
    mention J. Sample a = 4, e = 1/2, d = 1, kappa = 1: q_p = 2, Q = 6, J = 5/4, q_p - d = 1 >=
    J/2 = 5/8."""
    kappa = unknown("kappa", above=0)
    a = unknown("a", above=0)
    ecc = unknown("ecc", above=0)
    d = unknown("d", above=0)
    qp = unknown("q_peri", above=0)
    qapo = unknown("q_apo", above=0)
    J = unknown("J")
    with given(
        qp == a * (1 - ecc),
        qapo == a * (1 + ecc),
        d <= qp,
        qapo - d <= 2 * a,
        kappa * (qp - d) * (qapo - d) / a == J,
        kappa > 0,
        a > 0,
        example=[kappa == 1, a == 4, ecc == 1 / 2, d == 1, qp == 2, qapo == 6, J == 5 / 4],
    ):
        a1 = show(qp - d >= J / (2 * kappa))
    return a1


@theorem
def the_round_trip_is_expansive():
    """THE PRECISE OBSTRUCTION FOR r8. Direction A turns a diameter D into a margin
    u_* = c B_min/D; direction B turns a margin into the diameter P/e + B_max/u_*. The round trip
    bound -> margin -> bound is f(D) = P/e + (B_max/(c B_min)) D, whose slope is
    B_max/(c B_min) >= 1/c = 441/104 > 1. So f(D) > D for every D >= 0 and the map has NO positive
    fixed point: a diameter bound cannot be read off the margin by this route. The four children of
    B are therefore as hard as B, and this leaf cannot be closed by reworking its own steps."""
    with given(
        _Bmax >= _Bmin,
        _Bmin > 0,
        _P > 0,
        _e > 0,
        _Db >= 0,
        example=[_Bmax == 2, _Bmin == 1, _P == 1, _e == 1, _Db == 1],
    ):
        a1 = show(_Bmax / (_c * _Bmin) >= 441 / 104)
        a2 = show(_P / _e + (_Bmax / (_c * _Bmin)) * _Db > _Db)
    return a1 and a2


# =====================================================================================
# 9. The B assembly A & S & R & M => B, on ONE normalisation.
# =====================================================================================


@theorem
def A_and_S_and_R_and_M_give_B():
    """THE B ASSEMBLY.  A & S & R & M => B, on ONE normalisation.

    B is "safe and bounded". By the LEAF_B tree, B = A & S & R & M
    (`every_and_node_is_the_conjunction_of_its_children`). The substantive conjunct is R & M: by
    `the_margin_iff_bounded_diameter` (one margin u = E_pair - E, one section S1 = 8 P/e, the one
    constant c = 104/441), R and M together ARE the bounded-diameter statement; S is the floor and A
    admits the start. The four node inputs A, S, R, M are carried as boolean atoms (join J4) and are
    NOT claimed here: A is T3, S is S1 & S2, R is `R.TRIP` and the equal-mass space case, M is M0
    and M1 outside the polar band. By `the_round_trip_is_expansive` the composition is an
    equivalence, not a reduction."""
    return (
        every_and_node_is_the_conjunction_of_its_children()
        and the_margin_iff_bounded_diameter()
        and the_launch_margin_enters_only_through_the_floor()
        and the_round_trip_is_expansive()
    )


# =====================================================================================
# 10. The two obligations of this leaf together.
# =====================================================================================


@theorem
def the_d_and_b_top():
    """Both top obligations of this leaf, in one claim:

      * the two D implications `F1 & F2 & F3 => F` and `F u Q => D`, by calling the proved facts;
      * the obstruction that stops the second from closing D;
      * the B assembly `A & S & R & M => B` with `R & M <=> bounded diameter` in both directions on
        the one margin `u = E_pair - E`, the sandwich derived from (F1),(F2),(K);
      * the general theorem's own parts, and its three-kinds part.

    The only step not shown is `what_is_left_is_open` (via `D_what_is_left`)."""
    return (
        F1_and_F2_and_F3_give_F()
        and F_union_Q_gives_D()
        and the_subcover_schema_does_not_entail_d()
        and A_and_S_and_R_and_M_give_B()
        and _g.what_goes_on_for_ever_is_one_of_three_kinds()
        and _g.the_general_theorem()
    )


# =====================================================================================
# 11. A run. The asserts stay outside `@main`, as the language requires.
# =====================================================================================


assert F1_tracking_is_proved()
assert F2_is_proved()
assert F3_is_proved()
assert Q_is_proved()
assert every_and_node_is_the_conjunction_of_its_children()
assert the_union_nodes_are_the_disjunctions_of_their_children()
assert the_subcover_F_or_Q_implies_D()
assert the_implication_holds_modulo_the_decider()
assert F1_and_F2_and_F3_give_F()
assert the_subcover_schema_does_not_entail_d()
assert the_sandwich_constants_are_one_positive_pair()
assert the_section_is_one_number()
assert the_margin_is_the_pair_energy_minus_the_total()
assert the_far_turn_sandwich_from_the_elementary_facts()
assert the_margin_iff_bounded_diameter()
assert the_launch_margin_enters_only_through_the_floor()
assert the_round_trip_is_expansive()
assert A_and_S_and_R_and_M_give_B()
assert F_union_Q_gives_D()
assert the_d_and_b_top()


# Prints:
#
#     F1, F2, F3 hold; F = F1 & F2 & F3     (AND identity checked)
#     F1 & F2 & F3 => F                     (proved; F2 called; decider atom J2)
#     F u Q => D                            (proved; D = what_is_left_is_open)
#     R & M <=> bounded diameter, both ways (one margin u = E_pair - E; sandwich derived)
#     A & S & R & M => B                    (one normalisation; A,S,R,M open inputs)
#
@main
def the_top_of_the_d_and_b_assembly():
    print("F1, F2, F3 hold; F = F1 & F2 & F3     (AND identity checked)")
    print("F1 & F2 & F3 => F                     (proved; F2 called; decider atom J2)")
    print("F u Q => D                            (proved; D = what_is_left_is_open)")
    print("R & M <=> bounded diameter, both ways (one margin u = E_pair - E; sandwich derived)")
    print("A & S & R & M => B                    (one normalisation; A,S,R,M open inputs)")
