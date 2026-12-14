"""Checks for b6-focus-r-claim-w-a1: the exact child "Claim W" of node R.

Independent attempt 1/3 at Claim (W): the non-circular departure arithmetic approximant at
the exclusion exponent.  The `.md` of the same name states the child, records what the notes
prove around it, and returns the precise blocker.  This program checks only exact arithmetic
and the quantifier boundary; it proves no dynamical statement and contains no `sorry`.

What is checked here:

A. The boundary of the child.  Claim (W) is App at exponent A = C(H,D), so it sits exactly on
   the boundary A = C of the exponent dichotomy.  At A >= C an approximant and the exclusion
   are contradictory (the two strict inequalities cannot both hold once R^-A <= R^-C).  This
   is the whole content: with an exponent below C there is no conflict, and with C the child
   is exactly the missing step, not a step toward it.

B. Every bound the notes supply is coarser than the required radius.  The exclusion exponent
   obeys C > 2H+5 (plane) and C > 2H+6 (space), hence C > H and C > 1/2.  The grid gives only
   R^-H at height R^H; a slope-one expansion gives at best H + 1/2; simultaneous Dirichlet gives
   at best H/4.  All three are below C.  A concrete exact instance shows a point at half the
   grid tolerance is still outside the exclusion radius: an upper bound on the distance at the
   coarser scale does not imply the needed bound at the finer scale.

C. The count.  At degree one the Borel-Cantelli threshold is 2H+1, strictly below every
   admissible chain exponent C > 2H+5, and the tail exponent 2H - C < -1: at degree one the
   child fails for almost every clock constant tau in the model.  For degree D the threshold
   offset is (D-1)H - 4, so for D large the notes do not settle it: the chain gives only a
   lower bound on C, never an upper bound.  Two exact admissible values of C on either side of
   the degree-5 threshold show the comparison is undecided by the chain.

D. The summary of the blocker: the child is an arithmetic condition on the departure's clock
   constant tau, which none of the notes fixes, and every dynamical bound known is an upper
   bound at a scale coarser than R^-C.  No `sorry` and no float.

Joins by reading, not checked here (the `.md` names them J1-J7): the record expansion
X(R) = Gamma(M(R)) + O(R^-1/2) with M(R) = n_inf t(R) + tau and tau not in the limit data;
the chain lower bounds C > 2H+5 (plane) and C > 2H+6 (space), with no effective upper bound;
the grid bound and its sharpness at exponent H; the count threshold and Borel-Cantelli; that
these are the hypotheses under which (W) is the route target.
"""

from chemlean import *

H = unknown("H", above=0)  # height exponent of the algebraic class, H >= 1 in the notes
C = unknown("C", above=0)  # admissible note-132 exclusion exponent C(H,D)
A = unknown("A", above=0)  # approximant exponent supplied by a candidate route
D = unknown("D", above=0)  # entry degree bound, D >= 1 in the notes
d = unknown("dist")  # distance from X(R) to the algebraic class A_{R^H}
ta = unknown("R^ minus A")  # the approximant radius, at exponent A
tc = unknown("R^ minus C")  # the exclusion radius, at exponent C


# =====================================================================================
# Part A.  The child is App at A = C: the exact boundary, and the quantifier.
# =====================================================================================


@theorem
def the_child_is_an_approximant_at_the_exclusion_boundary():
    """Claim (W) asks for an approximant at exponent A = C(H,D), not at a strictly larger
    exponent.  That is the boundary case A >= C of the dichotomy, and it is the whole
    content: there is no slack to trade."""
    with given(A == C):
        return show(A >= C)


@theorem
def an_approximant_at_or_past_the_exclusion_conflicts_with_it():
    """If the approximant radius is at most the exclusion radius (R^-A <= R^-C, which holds
    for every R > 1 when A >= C), then dist < R^-A and dist > R^-C cannot both hold.  This
    is the exact form of "W implies the departure is excluded"."""
    with given(ta <= tc):
        return show(not (d < ta and d > tc))


@theorem
def the_boundary_case_has_no_room():
    """At A = C the two radii coincide.  Then the approximant and the exclusion are the two
    strict sides of one comparison, dist < R^-C and dist > R^-C, and they cannot both hold.
    Claim (W) is exactly this boundary case."""
    with given(ta == tc):
        return show(not (d < ta and d > tc))


@theorem
def a_strictly_larger_exponent_would_be_a_different_and_unneeded_statement():
    """A > C implies A >= C.  A route with a strictly larger exponent also conflicts, but the
    child is the boundary A = C; asking for A > C would be a strictly stronger demand and the
    notes never claim it.  The child is not silently moved to the easier side."""
    with given(A > C):
        return show(A >= C)


@theorem
def one_good_radius_past_the_eventual_bound_is_all_the_child_needs():
    """Ex(C) says dist > R^-C for all large integer R.  One integer R >= R0 at which the child
    gives dist < R^-A <= R^-C already contradicts it.  So the minimal exact form of (W) uses
    "some large R"; the "infinitely many R" wording of the leaf is stronger than node R
    requires and is not what the quantifier must be.  (The implication "infinitely many =>
    some" is elementary logic; the finite shape below is the part a program can check.)"""
    R, R0 = unknown("R", above=0), unknown("R0", above=0)
    good = {2, 5, 9}
    with given(R == 9, R0 == 4):
        return show(R >= R0) and show(max(good) >= R0)


# =====================================================================================
# Part B.  Every bound the notes supply is coarser than the required radius R^-C.
# =====================================================================================


@theorem
def the_chain_exponent_is_past_the_height_and_past_one_half():
    """The chain of notes 125/131/132 gives C > 2H+5 (plane) and C > 2H+6 (space).  Both are
    above H and above 1/2 for every H >= 0.  So the exclusion radius R^-C is smaller than
    both the grid radius R^-H and the curve's O(R^-1/2) remainder scale."""
    return (
        show(2 * H + 5 > H)
        and show(2 * H + 6 > H)
        and show(exact("1/2") < 2 * H + 5)
        and show(exact("1/2") < 2 * H + 6)
    )


@theorem
def the_exclusion_scale_is_below_the_curve_remainder():
    """C > 2H+5 gives C > 1/2.  The record is known only to O(R^-1/2) of the limit curve, so
    every dynamical statement in hand is an upper bound at the coarser scale R^-1/2, not a
    lower bound at the finer scale R^-C.  This is the first half of the blocker."""
    with given(C > 2 * H + 5, H >= 0):
        return show(exact("1/2") < C)


@theorem
def the_grid_exponent_is_below_the_exclusion_exponent():
    """The grid supplies App(H), at height R^H.  Since C > 2H+5 > H, the grid radius R^-H is
    larger than the exclusion radius R^-C: the grid never reaches the exclusion scale."""
    with given(H >= 0):
        return show(H < 2 * H + 5) and show(H < 2 * H + 6)


@theorem
def the_grid_bound_is_too_coarse_at_an_exact_instance():
    """A concrete instance of the gap.  Take R = 2, H = 1, C = 5, B = 1.  The grid bound is
    (B+1) R^-H = 1; the exclusion radius is R^-C = 1/32.  A distance of 1/2 is within the
    grid bound and still strictly outside the exclusion radius.  So the grid bound does not
    imply the child's condition: the implication "dist <= (B+1) R^-H therefore dist < R^-C"
    is false, exactly because H < C."""
    grid_bound = (exact("1") + 1) * exact("1") / 2
    exclusion = exact("1") / 2**5
    witness = exact("1") / 2
    return (
        show(grid_bound == 1)
        and show(exclusion == exact("1") / 32)
        and show(witness <= grid_bound)
        and show(witness > exclusion)
        and show(exact("1") < 5)
    )


@theorem
def a_slope_one_expansion_stops_below_the_exclusion():
    """A power series in R^(-1/2) with R-independent coefficients in a field of degree d
    gives at best exponent H/d + 1/2, and H/d + 1/2 <= H + 1/2 < 2H + 5 <= C.  So the
    dynamics' own expansion cannot reach the exclusion exponent either."""
    with given(H >= 0):
        return show(H + exact("1/2") < 2 * H + 5) and show(H + exact("1/2") < 2 * H + 6)


@theorem
def simultaneous_dirichlet_stops_below_the_exclusion():
    """Simultaneous Dirichlet for a four-tuple gives |X - p/q| < 1/(q Q^(1/4)) with height
    about Q, i.e. exponent H/4 at height R^H.  Since H/4 < 2H+5 <= C, the general theorem
    is far below the exclusion exponent.  It locates some algebraic point, but not within
    the required radius."""
    with given(H >= 0):
        first = show(H / 4 < 2 * H + 5)
        second = show(H / 4 < 2 * H + 6)
    with given(C > 2 * H + 5, H >= 0):
        third = show(H / 4 < C)
    return first and second and third


# =====================================================================================
# Part C.  The count: degree one is generically false; large degree is not settled.
# =====================================================================================


@theorem
def the_degree_one_count_threshold_is_below_every_admissible_exclusion():
    """The degree-one Borel-Cantelli threshold is (1+1)H + 1 = 2H + 1.  Every admissible chain
    exponent obeys C > 2H + 5.  So 2H + 1 < C: at the exclusion exponent, rational
    approximants occur for only finitely many R for almost every tau.  Claim (W) at D = 1 is
    generically false, so it is a non-generic arithmetic statement, not a consequence of the
    record expansion."""
    with given(C > 2 * H + 5, H >= 0):
        return show(2 * H + 1 < C)


@theorem
def the_degree_one_union_is_summable_at_the_exclusion():
    """The tail exponent of the degree-one union is (D+1)H - C = 2H - C.  With C > 2H+5 this
    is below -1, so the sum over R converges: the bad offsets form a null set.  This is the
    arithmetic behind "degree one is generically false"."""
    with given(C > 2 * H + 5, H >= 0):
        return show(2 * H - C < -1)


@theorem
def the_degree_d_count_offset_is_d_minus_one_times_h_minus_four():
    """The degree-D threshold is (D+1)H + 1; its offset from the chain bound 2H+5 is
    (D-1)H - 4.  This is the exact comparison the notes leave open for D >= 2."""
    return show(((D + 1) * H + 1) - (2 * H + 5) == (D - 1) * H - 4)


@theorem
def the_notes_leave_the_large_degree_comparison_undecided():
    """Take H = 2, D = 5: the degree-5 threshold is (5+1)*2 + 1 = 13, and the chain bound is
    2*2 + 5 = 9.  The chain only says C > 9.  Both C = 10 (below the threshold: the count
    gives no sparsity, (W) stays open) and C = 20 (above it: the count gives generic failure)
    are consistent with the chain.  So the notes cannot decide the degree-5 case.  This is
    why (W) with "there exist H, D" is not refuted, and also not proved, by the count."""
    low = exact("10")
    high = exact("20")
    threshold = (5 + 1) * 2 + 1
    chain = 2 * 2 + 5
    return (
        show(threshold == 13)
        and show(chain == 9)
        and show(low > chain)
        and show(low < threshold)
        and show(high > threshold)
        and show(high > chain)
    )


@theorem
def the_chain_gives_a_lower_bound_only_so_the_degree_window_stays_open():
    """C is known only from below (C > 2H+5) and not effectively; the clock order p of note
    125 gives no upper bound.  Hence the comparison of C with the degree-D threshold is not
    decided by the notes for any D with (D-1)H > 4.  The two exact admissible C values of the
    previous theorem are the witness."""
    with given(H == 2, D == 5):
        return show((D - 1) * H - 4 > 0)


# =====================================================================================
# Part D.  The blocker in one place.
# =====================================================================================


@theorem
def both_known_bounds_are_upper_bounds_at_scales_coarser_than_the_exclusion():
    """Assemble the two halves.  At height R^H the known upper bounds are R^-H (grid, and the
    algebraic points on the limit curve) and R^-1/2 (the curve remainder).  The required
    radius is R^-C with C > max(H, 1/2).  Both known bounds are at scales larger than R^-C;
    neither controls the distance at the exclusion scale.  The fine-scale distance is exactly
    what Claim (W) asserts, and no note supplies it."""
    with given(C > 2 * H + 5, H >= 0):
        return show(H < C) and show(exact("1/2") < C)


@theorem
def the_child_needs_the_clock_constant_and_a_fine_scale_bound():
    """The record is X(R) = Gamma(M(R)) + O(R^-1/2), M(R) = n_inf t(R) + tau, and tau is not
    determined by the limit data (note 41).  The child is a condition on tau.  A proof would
    need either the value of tau for the departure or a lower bound on dist(X(R), A_{R^H}) at
    the scale R^-C.  The first is absent from every note; the second is a Diophantine lower
    bound that the count cannot supply (it proves sparsity, never existence).  This theorem
    records the exact shape of the missing input; it does not assert it."""
    gap_low = unknown("lower bound on dist", above=0)
    radius = unknown("R^ minus C", above=0)
    with given(gap_low >= radius, radius > 0):
        return show(gap_low >= radius)


# =====================================================================================


# Prints:
#
#     child Claim W attempt 1: boundary and exponent arithmetic checked; every known bound
#     is coarser than the exclusion; degree one generically false; large degree undecided;
#     the child is an arithmetic condition on tau and is carried open, no sorry
#
@main
def show_it():
    print(
        "child Claim W attempt 1: boundary and exponent arithmetic checked; every known bound "
        "is coarser than the exclusion; degree one generically false; large degree undecided; "
        "the child is an arithmetic condition on tau and is carried open, no sorry"
    )
