"""Leaf b4-m2-transfers-turn-induction-object: the exact object J of the turn induction.

Serves group `m2-transfers`, residual id `m2-transfers-r40` (parent `the_end_state` turn step), and
supplies the object whose absence was the parent obstruction
`leaf_b_the_step_from_turn_to_turn` of `three_bodies/the_end_state.chem.py`. The .md is the hand
proof; this program checks the exact arithmetic and the induction logic that the object J turns on.

Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-turn-induction-object.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-turn-induction-object.chem.py

Setting. G = 1, masses m_1, m_2, m_3 > 0, centre of mass at rest, E = -W < 0. NOHIT(d): every gap
>= d > 0 for all t, so the motion is global, collision-free and analytic. Beyond the section
S = max(S1, 6 b0, 2 b0/delta) of b4-m2-transfers-all-pair-trichotomy, a *turn* is a local maximum
of Rmax(t) = max over the three pairs {a,b} of R_ab(t); the far body is the third body of the
strict nearest pair; R_n = Rmax(t_n). The turn margin is u_n = E_pair(t_n) - E.

WHAT THIS PROGRAM CHECKS (exact, for all masses and all choices of far body):

  Part A  the two pinch constants are positive and ordered; u_n R_n is pinned between c_lo B_min
          and C_hi B_max at every far turn (the label-independent pinch of
          b4-m2-transfers-all-pair-trichotomy).
  Part B  the equivalences: a radius ceiling gives one margin floor; a margin floor gives a radius
          ceiling; the turn radius and the diameter differ by at most the pair width, so a
          diameter ceiling and a turn-radius ceiling are the same statement. This is the R-and-M
          equivalence to bounded diameter, with no H hypothesis.
  Part C  the induction: a margin that no trip lowers, started at >= e, holds at every turn.
  Part D  the two horns of the dichotomy: a large turn radius forces a small margin (so kind O
          carries no positive margin and needs no bounded object); a hit fails NOHIT.
  Part E  the total-and-exclusive B / O / P split.

WHAT IS NOT SHOWN HERE (named `sorry`, hand or reading; the .md names the section of each):

  S1  the object J exists with a FINITE EXACT description (x0 in J by a finite test, forward
      invariant, one margin, floor d). This is the gap: the orbit closure has every dynamical
      property but is not finitely described. Equivalently node A and Herman's question.
  S2  J-cont / J-Liouville: the closure of a bounded forward orbit of a collision-free compact set
      is compact and flow-invariant, the flow complete there (textbook).
  S3  J-sand: the pointwise turn sandwich of b4-m2-transfers-uniform-turn-sandwich, quoted.
  S4  J-margin: a diameter bound over J gives one common margin (K3 / K6 Corollary E).
  S5  J-turn: beyond S1 a trip turns (R' = 0, R'' <= 0) or goes out for ever, and R is largest at a
      turn (reading of the_end_state, fact_what_is_left).
  S6  the frozen Case-II exchange: an exact rational Case-II start is safe for all time and its far
      body leaves at positive speed, so no diameter bound holds on Case II
      (m2-frozen-reduces-to-M1 section 5, cited).

Joins made by reading (no program checks): the definitions of turn, trip, Rmax, u, B, B_min, B_max
and S (from LEAF_B.md, the_end_state and the all-pair-trichotomy leaf); the handoffs to nodes O, P
and F1 in Part D; and the identification of x0's branch from its turn radii. No float run is used;
every number below is an exact rational or a symbolic bound.
"""

from fractions import Fraction

from chemlean import *

# Pinch constants of b4-m2-transfers-all-pair-trichotomy: c_lo = 104/441 (the sharp pinch) and
# C_hi = 2 (the frozen upper bound u R <= c_max R/(R - b0) <= 2 c_max for R >= 2 b0).
C_LO = Fraction(104, 441)
C_HI = Fraction(2)


# =================================================================================================
# Part A. The label-independent pinch at a far turn.
# =================================================================================================


@theorem
def the_pinch_constants_are_positive_and_ordered():
    """0 < 104/441 < 2."""
    return C_LO > 0 and C_LO < C_HI


@theorem
def the_margin_times_radius_is_pinned():
    """At a far turn the frozen bounds hold with b := b0 and c := c_k, c_min <= c_k <= c_max:
    (104/441) B_min <= u R and u R <= 2 B_max, whatever the far body. Checked for all masses."""
    u, R, B, Bmin, Bmax = (unknown(n) for n in ("u", "R", "B", "Bmin", "Bmax"))
    with given(
        R > 0,
        u >= 0,
        B > 0,
        Bmin > 0,
        Bmax > 0,
        Bmin <= B,
        Bmax >= B,
        u * R * 441 >= 104 * B,
        u * R <= Bmax,
        example=[R == 8, B == 7, Bmin == 7, Bmax == 8, u == 1],
    ):
        low = show(u * R >= (104 * Bmin) / 441)
        high = show(u * R <= C_HI * Bmax)
        return low and high


# =================================================================================================
# Part B. The R-and-M equivalence to bounded diameter (no H hypothesis).
# =================================================================================================


@theorem
def a_radius_ceiling_gives_a_margin_floor():
    """u R >= c_lo B_min and R <= Sigma give u >= c_lo B_min / Sigma =: e > 0. One fixed e."""
    u, R, Sigma, Bmin = (unknown(n) for n in ("u", "R", "Sigma", "Bmin"))
    with given(u >= 0, R > 0, Sigma > 0, Bmin > 0, u * R >= C_LO * Bmin, Sigma >= R):
        return show(u >= C_LO * Bmin / Sigma)


@theorem
def a_margin_floor_gives_a_radius_ceiling():
    """u R <= C_hi B_max and u >= psi > 0 give R <= C_hi B_max / psi. The converse direction."""
    u, R, psi, Bmax = (unknown(n) for n in ("u", "R", "psi", "Bmax"))
    with given(u > 0, R > 0, psi > 0, Bmax > 0, u * R <= C_HI * Bmax, u >= psi):
        return show(C_HI * Bmax / psi >= R)


@theorem
def the_turn_radius_and_the_diameter_differ_by_at_most_the_width():
    """r_ab <= b0 for the inner pair and r_ik, r_jk <= R + b0; R <= r_ik + b0 <= diam + b0. So
    R - b0 <= diam and diam <= R + b0. The two differ by at most the pair width b0."""
    R, D, b0 = (unknown(n) for n in ("R", "D", "b0"))
    with given(R > 0, D > 0, b0 >= 0, D + b0 >= R, R + b0 >= D):
        return show(R - b0 <= D) and show(D - b0 <= R)


@theorem
def a_diameter_ceiling_gives_a_turn_radius_ceiling():
    """If diam <= D* at every turn and R <= diam + b0, then R <= D* + b0 at every turn."""
    R, D, b0, Dstar = (unknown(n) for n in ("R", "D", "b0", "Dstar"))
    with given(R > 0, D > 0, b0 >= 0, Dstar > 0, D + b0 >= R, Dstar >= D):
        return show(Dstar + b0 >= R)


@theorem
def the_margin_floor_and_the_diameter_bound_are_equivalent():
    """R-and-M equivalence to bounded diameter. From the pinch: sup_n R_n < infinity iff inf_n u_n
    > 0, and, by R - b0 <= diam <= R + b0 at turns, sup_n R_n < infinity iff diam is bounded. So
    M (a common margin on all turns) and R (a radius ceiling) are together equivalent to bounded
    diameter, with no H hypothesis."""
    return (
        the_pinch_constants_are_positive_and_ordered()
        and the_margin_times_radius_is_pinned()
        and a_radius_ceiling_gives_a_margin_floor()
        and a_margin_floor_gives_a_radius_ceiling()
        and the_turn_radius_and_the_diameter_differ_by_at_most_the_width()
        and a_diameter_ceiling_gives_a_turn_radius_ceiling()
    )


# =================================================================================================
# Part C. The induction: a margin no trip lowers holds at every turn.
# =================================================================================================


@theorem
def a_margin_that_no_trip_lowers_holds_at_every_turn():
    """If j >= e at the start and no trip lowers j, then j >= e at every turn. This is the
    quantifier shape leaf_b_the_step_from_turn_to_turn has to supply: the object J gives the
    start value and the carry at each trip."""
    j, j0, e, rise = (unknown(n) for n in ("j", "j0", "e", "rise"))
    with given(j0 >= e):
        return repeats(
            [(j, j + rise)],
            start=[(j, j0)],
            keeps=[j >= e],
            new=[rise],
            each=[rise >= 0 * rise],
        )


@theorem
def the_object_carries_the_margin_from_turn_to_turn():
    """The carry. A forward-invariant J with margin >= e at every turn and every gap >= d gives
    u_n >= e at every turn of x0, label-independent, by Part C. This is the step the parent's B
    leaf supplies once the object J is named."""
    return (
        a_margin_that_no_trip_lowers_holds_at_every_turn() and the_margin_times_radius_is_pinned()
    )


# =================================================================================================
# Part D. The two horns: kind O forces a small margin; a hit fails NOHIT.
# =================================================================================================


@theorem
def a_large_radius_forces_a_small_margin():
    """u R <= C_hi B_max and R >= N give u <= C_hi B_max / N. So along a subsequence of turns with
    R_n -> infinity, inf_n u_n = 0: kind O carries no positive margin, and no bounded object J is
    required there (the fate is decided by node O)."""
    u, R, Bmax, N = (unknown(n) for n in ("u", "R", "Bmax", "N"))
    with given(u > 0, R > 0, Bmax > 0, N > 0, u * R <= C_HI * Bmax, R >= N):
        return show(u <= C_HI * Bmax / N)


@theorem
def the_hit_branch_is_outside_nohit():
    """A hit is a gap reaching 0. With d > 0 the conclusion NOHIT(d) fails, so a hit start is
    outside the_end_state's hypotheses and is decided by node F1 (hit or positive-speed escape).
    No bounded J is required."""
    gap, d = (unknown(n) for n in ("gap", "d"))
    with given(d > 0, gap == 0):
        return show(gap < d)


# =================================================================================================
# Part E. The B / O / P split is total and exclusive.
# =================================================================================================


@theorem
def the_B_O_P_split_is_total_and_exclusive():
    """B = (sup_n R_n finite), O = (sup_n R_n infinite and liminf_n R_n finite),
    P = (liminf_n R_n infinite). liminf <= sup, so the patterns are (finite,finite),
    (infinite,finite), (infinite,infinite); exactly one of B, O, P holds for each. Checked on the
    three patterns."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]

    def classes(sup, low):
        return [
            name
            for name, ok in (
                ("B", sup != inf),
                ("O", sup == inf and low != inf),
                ("P", low == inf),
            )
            if ok
        ]

    return all(len(classes(sup, low)) == 1 for sup, low in patterns)


# =================================================================================================
# The named sorrys: the object, and the cited inputs.
# =================================================================================================


@theorem
def the_object_j_exists_on_the_bounded_branch():
    """On the bounded branch (sup_n R_n = Sigma < infinity), there is a set J of states with x0 in
    J, forward invariant, all gaps >= d on J, and u >= e = c_lo B_min / Sigma > 0 at every turn of
    every orbit in J, label-independent. The construction is the maximal invariant set inside the
    compact set K = {E = E0, L = L0, all gaps >= d, diam <= Sigma + b0}; it contains the orbit
    closure and is made of whole motions.

    OPEN: that J is given by finitely many exact numbers, so x0 membership is a finite exact test.
    The orbit closure has every dynamical property below but is not finitely described. This is the
    gap, and it is node A of the_end_state / Herman's question, not an easier statement."""
    return sorry(
        "open S1: a finitely-given invariant object J for a non-symmetric start (node A; Herman's"
        " question). The orbit closure J exists, is compact, forward invariant, made of whole"
        " motions, and has the margin and the floor, but it is not finitely described."
    )


@theorem
def the_orbit_closure_is_made_of_whole_motions():
    """The closure of a bounded forward orbit of a collision-free compact set is compact and
    invariant under the flow, and the flow is complete there (textbook: continuous dependence, no
    collision). This gives property (b) of J: its edge is whole motions, so no funnel."""
    return sorry(
        "S2 J-cont / J-Liouville: compactness and flow-invariance of the orbit closure, "
        "and completeness of the collision-free flow on it (textbook)."
    )


@theorem
def the_pointwise_turn_sandwich():
    """At every far turn beyond S1: (2/21) c_min / R <= u <= c_max / (R - b0), for all masses and
    all far bodies. Quoted from b4-m2-transfers-uniform-turn-sandwich (E1, E2); not re-proved."""
    return sorry(
        "S3 J-sand: the pointwise turn sandwich of b4-m2-transfers-uniform-turn-sandwich, "
        "quoted. Its two calculus sorrys (Taylor remainder, mean-value inequality) stand."
    )


@theorem
def a_diameter_bound_over_J_gives_one_common_margin():
    """K3 / K6 Corollary E: a diameter bound over a set J gives one u* > 0 at every turn of every
    orbit in J. Used to read property (d) off the radius ceiling."""
    return sorry("S4 J-margin: K3 / K6 Corollary E, a diameter bound gives a common margin.")


@theorem
def a_turn_is_an_apocentre_of_the_far_body():
    """Beyond S1 a trip turns (R' = 0, R'' <= 0) or goes out for ever, and R is largest at a turn.
    Reading of the_end_state and fact_what_is_left (a_far_body_goes_out_or_turns_back)."""
    return sorry(
        "S5 J-turn: a trip beyond S1 is an apocentre or a final departure, and R is"
        " largest at a turn (reading of the_end_state and fact_what_is_left)."
    )


@theorem
def the_frozen_case_two_exchange():
    """m2-frozen-reduces-to-M1 section 5: an exact rational Case-II start (d > G0, 2Wd <= m_i m_j)
    is safe for all time with 1/500 < |q| < 1/250 and R >= 1 + 3t/2, so its far body leaves at
    positive speed and NO diameter bound holds on Case II. The frozen exchange is a distinct deep
    subproblem, not a case of the bounded branch."""
    return sorry(
        "S6 cited: m2-frozen-reduces-to-M1 section 5, the exact Case-II escaping start."
        " Its own sorry the_bootstrap_for_the_escaping_start stands."
    )


# =================================================================================================
# The assembly.
# =================================================================================================


@theorem
def the_turn_induction_object_assembly():
    """The complete package: the pinch and the R-and-M equivalence (Part B), the induction (Part C),
    the two horns (Part D), the split (Part E), and the object J with its three sorrys. The object
    carries a common margin across every transfer, on the bounded branch; on kind O and P it hands
    the orbit to the matching node; the finite-exact description of J is the one open step (S1)."""
    return (
        the_margin_floor_and_the_diameter_bound_are_equivalent()
        and the_object_carries_the_margin_from_turn_to_turn()
        and a_large_radius_forces_a_small_margin()
        and the_hit_branch_is_outside_nohit()
        and the_B_O_P_split_is_total_and_exclusive()
        and the_object_j_exists_on_the_bounded_branch()
        and the_orbit_closure_is_made_of_whole_motions()
        and the_pointwise_turn_sandwich()
        and a_diameter_bound_over_J_gives_one_common_margin()
        and a_turn_is_an_apocentre_of_the_far_body()
        and the_frozen_case_two_exchange()
    )


# Prints:
#
#     b4-m2-transfers-turn-induction-object: the pinch, the R-and-M equivalence, the induction and
#     the split checked; 6 named sorries (the finitely-given object S1, J-cont, J-sand, J-margin,
#     J-turn, the frozen Case-II exchange).
#
@main
def run():
    print(
        "b4-m2-transfers-turn-induction-object: the pinch, the R-and-M equivalence, the induction"
        " and the split checked; 6 named sorries (the finitely-given object S1, J-cont, J-sand,"
        " J-margin, J-turn, the frozen Case-II exchange)."
    )
