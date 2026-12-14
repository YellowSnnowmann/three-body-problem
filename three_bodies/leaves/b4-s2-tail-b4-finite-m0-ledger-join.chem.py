"""Leaf b4-s2-tail-b4-finite-m0-ledger-join: the trip facts, the total M0 engine, and the
rewritten S2 ledger rows.

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Covers residual ids
**s2-tail-r58** (trip facts J1-J7, the opening-leg exception, the analyticity exclusion of finite
accumulation), **s2-tail-r59** (the total finite M0 engine and its one all-time input) and
**s2-tail-r62** (the rewritten M1-with-S2 interface and the S2 half of the t1 ledger). The id
letters are inferred from the task text; nothing else in the repo names them.

The hand proofs are in the .md of the same stem. This program checks only exact arithmetic and the
shape of the rewritten ledger. Every number is an exact fraction; no float enters, and no float run
is used.
"""

from fractions import Fraction

from chemlean import *

# ================================================================================================
# Part 1. The margin constants of turn-state margins (B2, B5; read from the named leaves).
# ================================================================================================


@theorem
def the_two_margin_lower_edges_are_strictly_positive():
    """The B2 turn-sandwich lower edge 2/21 and the B5 sharp far-turn edge 8/9 - 32/49 are > 0.

    A strictly positive lower edge is what makes the turn margin a genuine floor (B2, B5).
    """
    near_edge = Fraction(2, 21)
    far_edge = Fraction(8, 9) - Fraction(32, 49)
    return near_edge > 0 and far_edge > 0


@theorem
def the_sharp_far_edge_is_one_hundred_four_over_four_forty_one():
    """8/9 - 32/49 = 104/441, the constant of B5 Corollary 5.1 and the kind-O pinch."""
    return Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441)


@theorem
def the_two_lower_edges_are_ordered():
    """The far-turn lower edge exceeds the general turn edge: 2/21 < 104/441."""
    return Fraction(2, 21) < Fraction(104, 441)


# ================================================================================================
# Part 2. Trip fact F3: a concave stretch bounded above loses speed at a fixed rate.
# ================================================================================================


@theorem
def a_bounded_concave_stretch_loses_speed_at_a_fixed_rate():
    """If R'' <= -k with k > 0 on a stretch, then R' >= 0 cannot persist past time R'(0)/k.

    Linear form: R' falls at least k per unit time; with T k >= R'(0) >= 0, R'(T) <= 0.
    This is the arithmetic of F3's boundedness contradiction (R' would have to become negative).
    """
    v0, k, T = unknown("R' 0"), unknown("k"), unknown("T")
    with given(k > 0, T * k >= v0, v0 >= 0):
        return show(v0 - k * T <= 0)


# ================================================================================================
# Part 3. The turn-state margin is two-sided (B5 Theorem 4.1, read).
# ================================================================================================


@theorem
def a_turn_radius_bound_gives_a_positive_product():
    """Sigma < infinity gives the common margin: u* Sigma >= (104/441) B_min > 0, B_min > 0.

    So u* := (104/441) B_min / Sigma > 0 is a floor read from the turn state alone (B5 Thm 4.1(a),
    B2, B3: no switch history enters). Only the product is checked here; positivity of u* follows
    from Sigma > 0.
    """
    Bmin, Sigma = unknown("B_min"), unknown("Sigma")
    u = unknown("u times")
    with given(Bmin > 0, u * Sigma >= Fraction(104, 441) * Bmin):
        return show(u * Sigma > 0)


@theorem
def a_common_margin_gives_a_radius_ceiling():
    """A common margin u > 0 bounds every turn radius: (R_n - b_0) u <= c_max (B5 Thm 4.1(b)).

    So the margin and the radius ceiling are the same statement; the totality of MARGIN_EXIT is the
    bounded half of the dichotomy (BR), not a smaller problem (B5 section 7).
    """
    b0, cmax, u, Rn = unknown("b_0"), unknown("c_max"), unknown("u"), unknown("R_n")
    with given(u > 0, Rn * u <= cmax + b0 * u):
        return show((Rn - b0) * u - cmax <= 0)


# ================================================================================================
# Part 4. The trip facts, the opening leg, and the analyticity exclusion (hand; md sections 3, 4).
# ================================================================================================


@theorem
def the_radius_is_analytic_on_the_collision_free_orbit():
    """NOHIT(d > 0) keeps the orbit off collisions, so R (of the far body) is real-analytic in t.

    Textbook ODE regularity: the three-body field is analytic off collisions and a solution of an
    analytic ODE is analytic in t. The md states this as the one join of the analyticity lemma.
    """
    return sorry("real analyticity of the three-body flow off collisions (md section 4, join J-AN)")


@theorem
def at_most_one_turn_on_a_trip():
    """F1: on a trip R'' < 0, so R' is strictly decreasing and has at most one zero (one turn)."""
    return sorry("R'' < 0 makes R' strictly decreasing (md Lemma F1)")


@theorem
def a_bounded_trip_ends_at_the_section():
    """F2: a trip with a finite right end b has R(b) = S1; with a left end a > 0 also R(a) = S1,
    so by Rolle it has a turn."""
    return sorry("R continuous across R = S1, maximal interval, Rolle (md Lemma F2)")


@theorem
def an_unbounded_trip_has_no_turn_and_goes_out():
    """F3: an unbounded-above trip has R' > 0 on it and no turn, and R tends to infinity."""
    return sorry("md Lemma F3")


@theorem
def the_opening_leg_is_the_only_bounded_turnfree_trip():
    """F4: the only trip that is bounded above and has no turn is the opening leg, the trip that
    starts at t = 0 with R(0) > S1 and R'(0) < 0. At most one such trip exists."""
    return sorry("md Lemma F4 (the opening-leg exception)")


@theorem
def the_turn_times_have_no_finite_accumulation():
    """A: turn times are isolated zeros of the analytic R'; so infinitely many turns tend to +inf.

    Immediate from Part 4's analyticity: at a turn R'' < 0 != 0, so the zero of R' is simple, and
    simple zeros of a real-analytic function are isolated. This closes the m0 section 3 hand join.
    """
    return sorry("isolated simple zeros of the analytic R' (md Lemma A)")


# ================================================================================================
# Part 5. The total M0 engine and its one all-time input (md sections 5 to 7).
# ================================================================================================


@theorem
def the_window_floor_gives_admission():
    """B3 Theorem F: a launch that keeps the gap floor >= d on the bounded window
    [t_L, t_L + T*] is admitted at S with clearance (1 - theta) d. Joins J1 to J9 of B3."""
    return sorry("B3 Theorem F, joins J1-J9 (md section 6)")


@theorem
def the_engine_finds_the_next_launch():
    """The finite engine (validated Taylor/interval enclosures, r21) certifies, on a finite horizon,
    the gap floor and the first outward crossing R = S; a launch at time t_L is found once T > t_L."""
    return sorry("finite validated engine and crossing detection (md section 6, r21)")


@theorem
def the_tail_certificate_is_the_only_all_time_input():
    """Case (iii) of the m0 dichotomy needs a validated forward-invariant certificate inside
    Fl(d, S1); its existence for every confined admissible state is S2.FLOOR_TAIL = NB(d, S1),
    the single open input, owned by the analytic strategy (md section 7)."""
    return sorry("S2.FLOOR_TAIL / NB(d, S1) (md section 7; the analytic strategy)")


# ================================================================================================
# Part 6. The rewritten S2 ledger rows: soundness and totality, exactly as proved here.
# ================================================================================================

# (row, soundness, totality). Totality is FINITE when a finite inspection settles it, or the name
# of the open input it needs.
ROWS = [
    ("S2.LAUNCH_IN", "sound-cond:B3_Theorem_F", "FINITE:window_floor"),
    ("S2.FLOOR_FINITE", "sound:r21_box_gap_test", "FINITE:engine_horizon"),
    ("S2.FLOOR_TAIL", "sound:invariant_certificate", "OPEN:NB(d,S1)"),
    ("S2.NEXT_LAUNCH", "sound:S2.LAUNCH_IN", "FINITE:crossing_search"),
    ("S2.MARGIN_EXIT", "sound-cond:B5_turn_state", "OPEN:BR=sup_R_n<inf"),
    ("C.S2_CLEARANCE", "sound:S2.FLOOR_FINITE_and_TAIL", "OPEN:NB(d,S1)"),
]

OPEN_TOTALITY = ["S2.FLOOR_TAIL", "S2.MARGIN_EXIT", "C.S2_CLEARANCE"]


@theorem
def the_rewritten_rows_are_the_declared_six():
    """The six S2 rows of the t1 ledger, one row each."""
    ids = [row[0] for row in ROWS]
    return ids == [
        "S2.LAUNCH_IN",
        "S2.FLOOR_FINITE",
        "S2.FLOOR_TAIL",
        "S2.NEXT_LAUNCH",
        "S2.MARGIN_EXIT",
        "C.S2_CLEARANCE",
    ] and len(set(ids)) == 6


@theorem
def the_open_totality_rows_are_the_declared_three():
    """Exactly three rows have an open totality: the tail floor, the margin (BR), and clearance."""
    open_rows = sorted(r for r, _s, t in ROWS if t.startswith("OPEN"))
    return open_rows == sorted(OPEN_TOTALITY) and len(OPEN_TOTALITY) == 3


@theorem
def clearance_is_the_finite_floor_joined_to_the_tail_floor():
    """C.S2_CLEARANCE = S2.FLOOR_FINITE (proved) joined to S2.FLOOR_TAIL (open): in the total
    reading a verifier certifies NOHIT by the finite segment plus the all-time tail."""
    by_hand = {r: (s, t) for r, s, t in ROWS}
    fin = by_hand["S2.FLOOR_FINITE"]
    tail = by_hand["S2.FLOOR_TAIL"]
    clr = by_hand["C.S2_CLEARANCE"]
    return (
        fin[1].startswith("FINITE")
        and tail[1].startswith("OPEN")
        and "FLOOR_FINITE" in clr[0]
        and "TAIL" in clr[0]
        and clr[1].startswith("OPEN")
    )


@theorem
def the_tail_floor_is_the_one_row_shared_by_every_reading():
    """S2.FLOOR_TAIL is the single all-time row: every other open totality reduces to it or to BR,
    and BR is the bounded half of the same dichotomy (B5)."""
    by_hand = {r: (s, t) for r, s, t in ROWS}
    tail = by_hand["S2.FLOOR_TAIL"][1]
    clearance = by_hand["C.S2_CLEARANCE"][1]
    return tail == "OPEN:NB(d,S1)" and clearance == "OPEN:NB(d,S1)"
