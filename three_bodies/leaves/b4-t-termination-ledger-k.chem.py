"""Leaf b4-t-termination-ledger-k: class K of the t1 soundness ledger, one margin for every trip.

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class K owns the three
ledger rows `M1.MARGIN_COMMON`, `M1.TRIP`, `M2.FINITE_CHANGES`: one `u > 0` and one set of
constants bounding every turn, for every trip index, across pair changes. Inventory residual
**t-termination-r4** (the `r1-r9` line of B-NONH-AUDIT.md section 10, `r4` = class K).

This pass replaces the earlier leaf's weak, one-sided "the margin is the margin face of a bounded
diameter" with the **sharp two-sided pin** of `c2-m1-a1-margin-iff-bounded-apocentres` (read): at
a far turn of the nearest pair the margin and the Kepler term are equal up to the factor
`theta = u R / B` in `[275/686, 345/343]`. The two-sided form is what makes the margin rows an
*equivalence* with a bounded turn radius, and it absorbs a change of the nearest pair for free
(`B` takes at most three values). The hand proof, the sources, the joins and the honest status are
in `b4-t-termination-ledger-k.md`, written beside this file.

What the program checks, exactly: the ledger data and the class-K attribution (section 1); the
arithmetic of the pin (section 2); the two pointwise directions of the equivalence and their
assembly at one constant with no index (section 3); that a pair change cannot drop the margin
(section 4); the two abstract obstructions -- a pinned sequence with unbounded radius has no
margin floor, and a finite prefix cannot decide the margin row (section 5); that bounded turns do
not bound the number of pair changes, and the two readings of `M2.FINITE_CHANGES` (section 6); and
the divergent sum of a constant per-trip bound (section 7).

Joins no program checks (each is listed with a source in the `.md`):

* J-ROW. The row (id, status in both readings, class) is a reading of `t1-hypothesis-ledger.md`
  section 5 and `B-NONH-AUDIT.md` section 10, checked as data in section 1.
* J-NOHIT. `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11, read). Used only in the words of the rows and the far-turn hypothesis.
* J-PIN. The pin is the arithmetic of formula (F) of `c2-m1-a1` (section 3 there): at a far turn
  `u = w - motion + tide`, `w = B/R`, `motion = (f/2)|Y'|^2 >= 0`, `|tide| <= (2/343) w` for
  `R >= 8 r`, and `motion <= w/2 + (32/343) w` at an apocentre. Those bounds are that leaf's hand
  steps (its J-link and three textbook scrolls); the program re-derives only the two fractions.
* J-SEQ. The step from the pointwise pin to `exists u>0 for every far turn` iff `sup_n R_n < inf`
  is by hand (`c2-m1-a1` J-seq); the program checks the pointwise directions.
* J-DIAM. `sup_t (diameter) < inf` iff `sup_n R_n < inf` on a `NOHIT` orbit with `E < 0` and
  infinitely many far turns: `diameter <= R + r` and `r <= P/e` (K3 F3), and `R` is largest at a
  turn (`c2-m1-a1` J-time). Used to read the margin floor as the kind-B statement.
* J-CERT. The other route to class K -- an exact invariant certificate -- is the K5 reduction
  `one finite certificate keeps the margin at every trip index`; cited, not re-derived here.
* J-FATE. That a total margin procedure is a decision of `B_strict`, and that the soft properties
  (scaling, semicomputability) do not give it, is `c1-c4-margin-procedure-decides-B-on-M1`
  (read): Theorems 1 to 4 and the three models of its section 9. Cited, not re-derived.

No float is used. Every number is an exact `Fraction` or an integer.
"""

from fractions import Fraction as Q

from chemlean import *

# ================================================================================================
# 1. The ledger rows, as data. 40 rows; class K is the three margin rows M1.MARGIN_COMMON,
#    M1.TRIP, M2.FINITE_CHANGES. Copied from t1-hypothesis-ledger.md so the attribution is
#    re-checked here. Columns: (id, status under PROMISE S(V), status under TOTAL S+(V)).
# ================================================================================================
ROWS = [
    ("A.DOM", "DOM", "CHK"),
    ("A.ENERGY", "CHK", "CHK"),
    ("A.FAM", "CHK", "CHK"),
    ("A.FLOOR0", "CHK", "CHK"),
    ("S1.LAUNCH", "IMP:A.FAM", "IMP:A.FAM"),
    ("S1.TRIP", "IMP:S1.LAUNCH", "IMP:S1.LAUNCH"),
    ("S1.FLOOR_LEG", "DOM", "LEAF"),
    ("S1.TRUE_ORBIT", "DROP", "OPEN"),
    ("S2.LAUNCH_IN", "IMP:S1.LAUNCH", "IMP:S1.FLOOR_LEG"),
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
]

OPEN_PROMISE = [
    "S2.NEXT_LAUNCH",
    "R.TRIP",
    "R.SPACE_EQUAL_MASS",
    "M0.RADIUS_ALL_TIME",
    "M1.MARGIN_COMMON",
    "M1.TRIP",
    "M1.REENTRY_LAUNCH",
    "M2.FINITE_CHANGES",
    "P1.LAUNCH",
    "P2.EQUALITY",
    "P2.EXACT_STATE",
    "O1.ITINERARY",
    "O1.RETURNS",
    "O2.PEAKS_UNBOUNDED",
    "O3.TRANSITIONS",
]

CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}


@theorem
def class_k_is_the_three_margin_rows_open_in_both_readings():
    """Class K is exactly `M1.MARGIN_COMMON`, `M1.TRIP`, `M2.FINITE_CHANGES`; all three are among
    the 15 promise-open rows and stay OPEN in the total reading. They are the margin rows of the
    STAY verifier `V_B`, whose soundness `S+(V_B)` is `L_B and K and Rt and Z and C_B`: class K is
    one conjunct."""
    ids = [r[0] for r in ROWS]
    k = CLASSES["K"]
    open_total = sorted(r[0] for r in ROWS if r[2] == "OPEN")
    open_promise = sorted(r[0] for r in ROWS if r[1] == "OPEN")
    return (
        k == ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"]
        and len(ROWS) == 40
        and set(k) <= set(ids)
        and open_promise == sorted(OPEN_PROMISE)
        and all(name in open_total for name in k)
        and sorted(row for key in CLASSES for row in CLASSES[key]) == sorted(OPEN_PROMISE)
    )


# ================================================================================================
# 2. The pin (c2-m1-a1, J-PIN). At a far turn, u = w - motion + tide with w = B/R, motion >= 0,
#    |tide| <= (2/343) w and motion <= w/2 + (32/343) w. Hence the two-sided pin
#    (275/686) w <= u <= (345/343) w. These are the exact fractions 1/2 - 32/343 - 2/343 and
#    1 + 2/343; the constants are exactly the leaf's.
# ================================================================================================
_w = unknown("w", "kg^2 m^-1", above=0)  # w = B/R, so w/R is an energy in kg^2 m^-1
_motion = unknown("motion", "kg^2 m^-1", above=0)
_tide = unknown("tide", "kg^2 m^-1")
_u = unknown("u", "kg^2 m^-1")

_c = Q(275, 686)  # the lower side of the pin, c2-m1-a1 section 3
_CC = Q(345, 343)  # the upper side, K6 / c2-m1-a1


@theorem
def the_pin_constants_are_exactly_275_over_686_and_345_over_343():
    """`1/2 - 32/343 - 2/343 == 275/686` and `1 + 2/343 == 345/343`, both positive; the lower one
    is below 1 and the upper one above 1. The pin is not a one-sided K3 bound: it brackets `u`
    between two positive multiples of `w = B/R`, with `345/343 < 1.006`."""
    return (
        Q(1, 2) - Q(32, 343) - Q(2, 343) == Q(275, 686)
        and Q(1) + Q(2, 343) == Q(345, 343)
        and Q(275, 686) > 0
        and Q(345, 343) > 1
    )


@theorem
def a_far_turn_margin_is_at_least_275_over_686_of_the_kepler_term():
    """`u = w - motion + tide`, `motion >= 0`, `motion <= w/2 + (32/343) w`,
    `-(2/343) w <= tide <= (2/343) w` give `u >= (275/686) w`. This is the lower half of the pin:
    the tide and the outer motion together take at most `(1/2 + 34/343) w` from `w`."""
    with given(
        _u == _w - _motion + _tide,
        _motion >= 0,
        _motion <= _w / 2 + _w * Q(32, 343),
        _tide >= -_w * Q(2, 343),
        _tide <= _w * Q(2, 343),
        _w > 0,
    ):
        return show(_u >= _c * _w)


@theorem
def a_far_turn_margin_is_at_most_345_over_343_of_the_kepler_term():
    """The upper half: `u = w - motion + tide <= w + (2/343) w = (345/343) w`, since `motion >= 0`
    and `tide <= (2/343) w`. The upper side needs only `motion >= 0`, so it also holds at every
    time with `R >= 8 r`, not only at a turn."""
    with given(
        _u == _w - _motion + _tide,
        _motion >= 0,
        _motion <= _w / 2 + _w * Q(32, 343),
        _tide >= -_w * Q(2, 343),
        _tide <= _w * Q(2, 343),
        _w > 0,
    ):
        return show(_u <= _CC * _w)


@theorem
def the_far_turn_margin_is_pinned_to_the_kepler_term():
    """The two halves together: at a far turn the margin and `B/R` differ by at most a factor
    `345/343 / (275/686) < 2.51`. This replaces the earlier leaf's one-sided `u >= 104 B/(441 R)`:
    the missing upper side is what makes the next section an equivalence."""
    return (
        a_far_turn_margin_is_at_least_275_over_686_of_the_kepler_term()
        and a_far_turn_margin_is_at_most_345_over_343_of_the_kepler_term()
    )


# ================================================================================================
# 3. The equivalence (J-PIN, J-SEQ). Pointwise in time and in the trip index, from the pin:
#    a margin floor bounds the turn radius, and a turn radius bound gives the margin floor.
# ================================================================================================
_Bp = unknown("B", "kg^2", above=0)  # B = m_k M_p
_Rr = unknown("R", "m", above=0)
_Bmin = unknown("B_min", "kg^2", above=0)
_Bmax = unknown("B_max", "kg^2", above=0)
_Dmax = unknown("D_max", "m", above=0)
_ustar = unknown("u_star", "kg^2 m^-1", above=0)


@theorem
def a_margin_floor_bounds_the_turn_radius_at_one_turn():
    """`u >= u*` and `u <= C B/R` give `u* R <= C B`, i.e. `R <= C B/u*`: a margin at one turn
    bounds that turn's radius. `C = 345/343`."""
    with given(_u >= _ustar, _u <= _CC * _Bp / _Rr, _ustar > 0, _Rr > 0, _Bp > 0):
        return show(_ustar * _Rr <= _CC * _Bp)


@theorem
def a_turn_radius_bound_gives_the_margin_floor_at_one_turn():
    """`u R >= c B`, `R <= D`, `B >= B_min`, `u >= 0` give `u >= c B_min/D`: a radius bound at one
    turn gives a margin there. `c = 275/686`."""
    with given(
        _u * _Rr >= _c * _Bp,
        _Rr <= _Dmax,
        _Bp >= _Bmin,
        _u >= 0,
        _Rr > 0,
        _Bp > 0,
        _Bmin > 0,
        _Dmax > 0,
    ):
        return show(_u >= _c * _Bmin / _Dmax)


@theorem
def the_far_turn_margin_floor_and_the_radius_bound_are_equivalent():
    """The two pointwise directions: at a far turn, a margin is the same fact as a turn radius
    bound (`<=>` at the level of sequences by J-SEQ). The earlier leaf's Theorem K1 was only the
    first direction with a weaker lower constant; the upper direction is what closes it."""
    return (
        a_margin_floor_bounds_the_turn_radius_at_one_turn()
        and a_turn_radius_bound_gives_the_margin_floor_at_one_turn()
    )


@theorem
def a_bounded_turn_radius_gives_one_margin_at_every_turn_with_no_index():
    """The full assembly: the pin (`c B <= u R <= C B`), one radius bound `R <= D_max`, one
    `B in [B_min, B_max]`, give the single margin `u >= c B_min/D_max` at every far turn. No
    trip index and no summation enters: the constant `c B_min/D_max` is the same at turn 0 and at
    turn n, so `M1.MARGIN_COMMON` and `M1.TRIP` are one statement, not two."""
    with given(
        _u * _Rr >= _c * _Bp,
        _u * _Rr <= _CC * _Bp,
        _Rr <= _Dmax,
        _Bmin <= _Bp,
        _Bp <= _Bmax,
        _u >= 0,
        _Rr > 0,
        _Bmin > 0,
        _Dmax > 0,
    ):
        return show(_u >= _c * _Bmin / _Dmax)


# ================================================================================================
# 4. A change of the nearest pair is free for the margin (J-PIN). B = m_k M_p takes at most three
#    values, one per choice of far body k; all lie in [B_min, B_max]. So the pin at a far turn of
#    the *new* pair bounds the margin there by the same `c B_min/D_max`, with no separate loss to
#    carry and nothing to sum. This removes the pair-change clause from the margin rows.
# ================================================================================================
@theorem
def the_pair_change_factor_is_one_of_three_masses_times_the_inner_mass_sum():
    """`B = m_k M_p = m_k (M - m_k)` takes at most three values over the three far-body choices,
    all in `[B_min, B_max]`. Checked on equal masses 1, where all three equal 2."""
    masses = (Q(1), Q(1), Q(1))
    total = sum(masses)
    values = [masses[k] * (total - masses[k]) for k in range(3)]
    return (
        len(values) == 3
        and values[0] == Q(2)
        and values[1] == Q(2)
        and values[2] == Q(2)
        and min(values) <= max(values)
    )


@theorem
def class_K_carries_the_margin_across_every_pair_change_without_a_sum():
    """The margin rows hold across pair changes with no separate work: the three-value `B` fact,
    the pointwise floor at one turn, and the index-free assembly. At every far turn of whatever
    pair is nearest, `u >= c B_min/D_max`; a change of the pair only moves `B` inside
    `[B_min, B_max]`."""
    return (
        the_pair_change_factor_is_one_of_three_masses_times_the_inner_mass_sum()
        and a_turn_radius_bound_gives_the_margin_floor_at_one_turn()
        and a_bounded_turn_radius_gives_one_margin_at_every_turn_with_no_index()
    )


# ================================================================================================
# 5. The obstruction (J-SEQ, J-DIAM, J-FATE). The pin turns the margin rows into the bounded-turn
#    question: a pinned sequence with unbounded radius has no margin floor, and a finite prefix
#    cannot tell a bounded row from an unbounded one.
# ================================================================================================
@theorem
def a_pinned_sequence_with_unbounded_radius_has_no_margin_floor():
    """A model: margins pinned to `c/R` with `R = 1, 1, 1, 2, 4, 8, 16`. Each margin is positive,
    and they fall below any floor because the last is `c/16 < c`. Compare K2 Theorem Q: the pin
    alone does not keep a margin; the radius bound must come from elsewhere."""
    rad = [Q(1), Q(1), Q(1), Q(2), Q(4), Q(8), Q(16)]
    floors = [_c / r for r in rad]
    return all(f > 0 for f in floors) and floors[-1] < floors[0] and floors[-1] == _c / 16


@theorem
def a_finite_prefix_cannot_decide_the_margin_row():
    """Two radius rows agree on the first `N = 5` turns (`R = 1`) and differ after: one stays at
    `1`, the other jumps to `2, 4, 8, 16`. The bounded one has margin floor `c`; the other drops
    below `c`. So no finite prefix decides the margin row: it is an all-time property, exactly as
    `M0.RADIUS_ALL_TIME` is (`a_finite_prefix_certificate_cannot_decide_row_Z`)."""
    n_prefix = 5
    bounded = [Q(1)] * 9
    unbounded = [Q(1)] * n_prefix + [Q(2) ** k for k in range(1, 5)]
    same_on_prefix = all(bounded[k] == unbounded[k] for k in range(n_prefix))
    bounded_floor = min(_c / r for r in bounded)
    unbounded_floor = min(_c / r for r in unbounded)
    return same_on_prefix and bounded_floor == _c and unbounded_floor < _c


@theorem
def the_margin_row_is_the_bounded_turn_question_not_an_independent_conjunct():
    """The two obstruction faces together: the margin floor `<=>` a bounded turn radius
    (section 3), a pinned row with unbounded radius has no floor, and a finite prefix cannot
    decide it. So the K margin rows are not a conjunct to be discharged beside the others: they
    are the fate-B statement itself (J-DIAM), and by J-FATE a total margin procedure is a decision
    of `B_strict`. This is what the earlier leaf left implicit."""
    return (
        the_far_turn_margin_floor_and_the_radius_bound_are_equivalent()
        and a_pinned_sequence_with_unbounded_radius_has_no_margin_floor()
        and a_finite_prefix_cannot_decide_the_margin_row()
    )


# ================================================================================================
# 6. M2.FINITE_CHANGES: the one genuinely separate unit. Under the reading "the margin is carried
#    across each change" it is free (section 4). Under the reading "the count of changes is
#    finite/computable" it is not implied by bounded turns, and is open (K4 F).
# ================================================================================================
@theorem
def bounded_turns_do_not_bound_the_number_of_pair_changes():
    """A model: all far-turn radii `= 1` (bounded, `B` in a fixed three-value set), and the nearest
    pair cycles `12, 13, 23, 12, ...`: 12 changes in 12 turns, and infinitely many in all. So a
    bounded turn radius does not bound the change count. The figure-eight is the true-orbit model
    of the same shape (quoted from K4, float run not read)."""
    pairs_cycle = ["12", "13", "23"] * 4
    changes = 1 + sum(1 for i in range(1, len(pairs_cycle)) if pairs_cycle[i] != pairs_cycle[i - 1])
    radii = [Q(1)] * len(pairs_cycle)
    return changes == len(pairs_cycle) and max(radii) == Q(1) and len(pairs_cycle) == 12


@theorem
def the_two_readings_of_M2_finite_changes_and_which_is_free():
    """Reading (a) "carry the margin across every change" is free (section 4). Reading (b) "the
    changes are finite, with a computable bound" is not, and is open on the 183 ungated levels
    (K4 F); the gate closes 7 levels. The row is named for (b), and only (b) is the separate unit
    of class K."""
    return (
        class_K_carries_the_margin_across_every_pair_change_without_a_sum()
        and bounded_turns_do_not_bound_the_number_of_pair_changes()
    )


# ================================================================================================
# 7. The sum route dies (K1, J-CERT). A constant per-trip bound cannot supply the margin: its sum
#    diverges. This is why the margin rows need the pin (a radius bound) or an exact invariant.
# ================================================================================================
@theorem
def a_constant_per_trip_bound_has_a_divergent_sum():
    """The available per-trip upper bound is `C S^-3`, constant in the turn radius (K1-up), so
    `sum_{n=1}^N C S^-3 = N C S^-3` passes any `u_0`. For `u_0 = 1, S = 30, C = 1` the first `N`
    with `N C S^-3 > u_0` is `27001`. So no summation of per-trip losses closes class K."""
    C, S, u0 = Q(1), Q(30), Q(1)
    n = 1
    while u0 >= n * C / S**3:
        n += 1
    return n == 27001


# ================================================================================================
# 8. The honest status: three named sorries. The equivalence is closed; the *existence* half (a
#    bounded turn radius for a start) and the change count are open.
# ================================================================================================
@theorem
def a_bounded_far_turn_radius_holds_for_every_stay_start():
    """The existence half of class K, the interface I-K-H. For every exact start with `E < 0`,
    `NOHIT(d)` and infinitely many far turns whose nearest pair is fixed, `sup_n R_n < infinity`;
    then section 3 gives one `u* = c B_min/D_max > 0`. Not shown for any non-symmetric rational
    start. It is the same input as node `B`, `R.TRIP`, `R.SPACE_EQUAL_MASS` and
    `M0.RADIUS_ALL_TIME`; the H5/H4 route is for the polar band only."""
    return sorry(
        "open: a uniform bound D_max on the far-turn radius (equivalently the diameter on every "
        "safe prefix) for every B-start with infinitely many far turns: interface I-K-H; the H "
        "fleet's H5 is one route, for the polar band. Cut D_max off (an escaping excursion), and "
        "the margin floor of section 3 goes with it"
    )


@theorem
def the_pair_change_count_is_finite_on_every_ungated_level():
    """`M2.FINITE_CHANGES` under reading (b): a computable bound on the nearest-pair changes.
    K4 F: closed on the 7 fully gated levels (note-107 gate), open on the 183 ungated levels, and
    false for all real data -- the figure-eight changes pair six times a period. Not implied by a
    bounded turn radius (section 6)."""
    return sorry(
        "open: finitely many (or a computable bound on) nearest-pair changes on the 183 ungated "
        "levels (K4 F). Bounded turns do not bound the count (section 6 model); the figure-eight "
        "is a bounded NOHIT orbit with six changes a period; the gate closes 7 levels"
    )


@theorem
def class_K_is_open_and_this_leaf_is_an_equivalence_not_a_closure():
    """The honest status. Class K is now an *equivalence*, not the earlier leaf's weak reduction:
    `M1.MARGIN_COMMON and M1.TRIP` iff the far-turn radius is bounded by one `D_max` (section 3),
    which is the fate-B statement (J-DIAM); a pair change is free (section 4); and
    `M2.FINITE_CHANGES` is the change count (section 6, K4 F). Neither the existence of `D_max`
    (I-K-H) nor the change count is proved for any rational start. status=reduced,
    strict_closed=false."""
    return sorry(
        "open: class K is the two-sided equivalence 'M1.MARGIN_COMMON and M1.TRIP iff the far-turn "
        "radius is bounded by one D_max', plus M2.FINITE_CHANGES = change-count. The first is the "
        "fate-B question (the conclusion, not an independent conjunct); the second is K4.F. "
        "status=reduced, strict_closed=false"
    )


# Prints:
#
#     class K: rows M1.MARGIN_COMMON, M1.TRIP, M2.FINITE_CHANGES; 15 open rows
#       the far-turn margin is pinned to B/R two-sided: 275/686 <= u R/B <= 345/343
#       so the margin rows are exactly the bounded-far-turn question; a pair change is free
#       M2.FINITE_CHANGES is the change-count question (K4.F), separate and open
#     sorries: a_bounded_far_turn_radius_holds_for_every_stay_start,
#              the_pair_change_count_is_finite_on_every_ungated_level,
#              class_K_is_open_and_this_leaf_is_an_equivalence_not_a_closure
@main
def report():
    print(
        "class K: rows M1.MARGIN_COMMON, M1.TRIP, M2.FINITE_CHANGES;",
        len(OPEN_PROMISE),
        "open rows",
    )
    print("  the far-turn margin is pinned to B/R two-sided: 275/686 <= u R/B <= 345/343")
    print("  so the margin rows are exactly the bounded-far-turn question; a pair change is free")
    print("  M2.FINITE_CHANGES is the change-count question (K4.F), separate and open")
    print("sorries: a_bounded_far_turn_radius_holds_for_every_stay_start,")
    print("         the_pair_change_count_is_finite_on_every_ungated_level,")
    print("         class_K_is_open_and_this_leaf_is_an_equivalence_not_a_closure")
