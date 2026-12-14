"""Exact arithmetic behind b6-focus-r-claim-w.md.

Node R of LEAF_B.md, exact child Claim W: the non-circular departure arithmetic
approximant at the exclusion exponent.  This canonical leaf judges the three
attempts b6-focus-r-claim-w-a1, -a2, -a3 and keeps the strongest sound content.

Claim W is open: this program proves no approximant and refutes none.  Let C be
an exclusion exponent available for the same (H, D), and put the child's exponent
at A = C(H, D).  At A >= C an approximant and the exclusion are contradictory,
so *given Ex(C)* the child is false on the tail.  That is conditional: note 132
is a proposed hand proof, and C depends on the case.  At A < C an approximant is
a different, weaker statement, compatible with Ex and unable to close the route;
it is not a second horn of the child, whose exponent is fixed at C(H, D).  The
route closes node R only by proving the child at that same exponent: this is
r-node Theorem 3.4, the route circularity, and it is why the child is the
parent's arithmetic form rather than a smaller step.

Unconditionally, W is a Diophantine condition on the departure phase tau,
generically false at degree one and undecided at degree >= 2.  The program checks
only exact scalar and exponent arithmetic, not W, not the orbit, and not note
132.  The hand joins are named at the end of the header and in the markdown.

Joins by reading, not checked here:
  J1. Note 132 sections 3-4: for each H, D there are C = C(H, D) and R0 with
      dist(X(R), A_{R^H}) > R^-C for every integer R >= R0 on the tail, on both
      halves of returning visits and on zero-speed departures.  The conclusion is
      conditional on the proposed first-leg results and on the crossing meeting
      the hypotheses (planar, unequal nearest pair, positive floor, the spin
      condition (2), and M >= R^C; M is infinite for a zero-speed departure).  It
      is the non-circular case only.  Read in full for this correction; a
      proposed hand proof, not a strict theorem here.
  J2. The chain gives C(H, D) > 2H+5 (planar), > 2H+6 (space), and
      > 2H+7+2 delta with the note-182 eccentricity R^(-1/2-delta):
      r2-g6-r-ch-exponent-chain.md sections 2 and 6.
  J3. The degree-D Borel-Cantelli threshold (D+1)H+1 and its D = 1 value 2H+1:
      r2-g6-r-ch-use-of-degree-and-height-tradeoff.md section 5.
  J4. X(R) = Gamma(M(R)) + rho(R), |rho| <= R^-1/2, with a free phase and
      tau not in the limit data: note 41 quoted, ap-height leaf section 4.
  J5. Monotonicity of t -> R^-t for R > 1.
  J6. Borel-Cantelli and countable unions of null sets (model statements only).
  J7. The tail quantifier: Ex on every integer R >= R0 and W at infinitely many
      R force at least one W radius >= R0.  Equivalently, Ex denies even one
      sufficiently large radius, hence the single-R form and the infinite form.

Checked here, all exact and with no sorry: the boundary of the dichotomy and its
strict/weak separation; the scalar exponent split; the chain, grid, slope-one and
Dirichlet exponent comparisons; the degree-D count threshold, its offset, its
degree-one summability and its large-degree inconclusiveness; a concrete exact
instance showing the grid bound does not imply the child; the noncircular/circular
split; and the model-(N) summability and shared slack.  These are scalar facts
used by the hand argument; none of them is a formal refutation of W.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim):
    """Exact arithmetic claim.  `show` returns a plain bool unchecked, so fail loudly."""
    if not claim:
        raise AssertionError("exact arithmetic claim is false")
    return True


# =====================================================================
# Part 1.  The boundary A = C, the scalar exponent split, and strict/weak.
# =====================================================================

A = unknown("A", above=0)  # exponent at which Claim W is offered
C = unknown("C", above=0)  # an exponent at which an exclusion is available
dist = unknown("dist")  # distance from X(R) to A_{R^H}
rA = unknown("R^ minus A")  # the approximant radius
rC = unknown("R^ minus C")  # the exclusion radius


@theorem
def an_approximant_at_or_past_the_exclusion_conflicts_with_it():
    """If the approximant radius is at most the exclusion radius, dist < R^-A and
    dist > R^-C cannot both hold.  With A >= C and R > 1 an approximant at A is
    contradictory with Ex(C).  The child fixes A = C(H, D), the boundary case."""
    with given(rA <= rC):
        return show(not (dist < rA and dist > rC))


@theorem
def the_boundary_exponent_a_equal_to_c_has_no_room():
    """At A = C the two radii coincide: dist < R^-C and dist > R^-C are the two
    strict sides of one comparison.  Claim W is exactly this boundary case."""
    with given(rA == rC):
        return show(not (dist < rA and dist > rC))


@theorem
def the_exponent_reaches_the_exclusion_exactly_at_or_above_it():
    """On the exponents: A >= C iff not (A < C).  This is the arithmetic of the
    corrected dichotomy, whose boundary is Claim W."""
    with given(A >= C):
        return show(not (A < C))


@theorem
def below_the_exclusion_the_approximant_does_not_reach_it():
    """If A < C the approximant radius is larger than the exclusion radius.  An
    approximant at such a lower exponent is a different, weaker statement: it is
    compatible with Ex(C) and excludes nothing.  It is not the child, whose
    exponent is fixed at C(H, D), so proving it cannot close node R."""
    with given(A < C):
        return show(not (A >= C))


@theorem
def the_two_horns_exhaust_the_exponents():
    """Every free exponent pair (A, C) satisfies A >= C or A < C; there is no
    third case.  This is scalar arithmetic about a free pair.  It does not give
    the child a second exponent: the child's A is fixed at C(H, D)."""
    if A >= C:
        return show(A >= C)
    return show(A < C)


@theorem
def a_strict_approximant_is_also_a_weak_one():
    """dist < R^-C implies dist <= R^-C: the weak failure of the exclusion is
    implied by the strict approximant, so W is at least as strong as the weak
    negation of Ex at the same exponent."""
    with given(dist < rC):
        return show(dist <= rC)


@theorem
def at_the_exact_radius_neither_strict_comparison_holds():
    """At dist = R^-C both the strict approximant and the strict exclusion fail.
    So the weak form is strictly weaker than Claim W at the boundary radius."""
    with given(dist == rC):
        return show(not (dist < rC)) and show(not (dist > rC)) and show(dist <= rC)


@theorem
def the_child_at_the_exclusion_exponent_is_the_boundary_case():
    """Claim W is App at A = C(H, D).  That is A >= C and not A < C: the boundary
    of the dichotomy, the sharp side of a strict/non-strict split."""
    with given(A == C):
        return show(A >= C) and show(not (A < C))


# =====================================================================
# Part 2.  Chain, grid, slope one and Dirichlet: every bound is coarser.
# =====================================================================

H = unknown("H", above=0)  # height exponent of the algebraic class
D = unknown("D", above=0)  # entry degree bound
delta = unknown("delta", above=0)  # note-182 eccentricity exponent


@theorem
def the_chain_bound_is_above_the_height_and_above_one_half():
    """C > 2H+5 (plane) and C > 2H+6 (space) give C > H and C > 1/2 for every
    H >= 0.  So the exclusion radius R^-C is below both the grid scale R^-H and
    the curve remainder scale R^-1/2."""
    return (
        show(2 * H + 5 > H)
        and show(2 * H + 6 > H)
        and show(exact("1/2") < 2 * H + 5)
        and show(exact("1/2") < 2 * H + 6)
    )


@theorem
def the_spatial_bound_exceeds_the_planar_one():
    """The spatial chain bound 2H+6 is strictly above the planar 2H+5."""
    with given(H >= 0):
        return show(2 * H + 6 > 2 * H + 5)


@theorem
def a_small_eccentricity_raises_the_bound_above_the_spatial_one():
    """With the note-182 eccentricity R^(-1/2-delta), delta > 0, the bound is
    > 2H+7+2 delta, above 2H+6.  The count margin grows to 6+2 delta."""
    with given(delta > 0):
        return show(2 * H + 7 + 2 * delta > 2 * H + 6)


@theorem
def the_grid_exponent_never_reaches_the_chain_exclusion():
    """The grid supplies App(H).  H < 2H+5, so it never conflicts with the chain
    exclusion.  The box alone cannot supply Claim W."""
    return show(H < 2 * H + 5) and show(not (H >= 2 * H + 5))


@theorem
def a_slope_one_expansion_stops_below_the_exclusion():
    """An expansion in R^(-1/2) with R-independent coefficients gives at best
    A <= H + 1/2 < 2H + 5.  The dynamics' own expansion cannot reach C."""
    A_one = unknown("A_one", above=0)
    with given(A_one <= H + exact("1/2"), H >= 0):
        return show(A_one < 2 * H + 5)


@theorem
def simultaneous_dirichlet_stops_below_the_exclusion():
    """Simultaneous Dirichlet for a four-tuple gives exponent H/4 at height R^H.
    H/4 < 2H+5 <= C, so it locates an algebraic point but not within R^-C."""
    with given(H >= 0):
        return show(H / 4 < 2 * H + 5) and show(H / 4 < 2 * H + 6)


@theorem
def the_grid_bound_is_too_coarse_at_an_exact_instance():
    """R = 2, H = 1, C = 5, B = 1.  The grid bound is (B+1) R^-H = 1; the
    exclusion radius is R^-C = 1/32.  A distance 1/2 is inside the grid bound and
    strictly outside the exclusion radius.  So the only inference the grid route
    offers, 'dist <= (B+1) R^-H therefore dist < R^-C', is false."""
    grid_bound = (Frac(1) + 1) * Frac(2) ** (-1)
    exclusion = Frac(2) ** (-5)
    witness = Frac(1, 2)
    must(grid_bound == Frac(1))
    must(exclusion == Frac(1, 32))
    must(witness <= grid_bound)
    must(witness > exclusion)
    must(not (witness < exclusion))
    return True


# =====================================================================
# Part 3.  The degree-D count: threshold, offset, summability, large D.
# =====================================================================


@theorem
def the_degree_one_count_threshold_is_two_h_plus_one():
    """At D = 1 the count threshold (D+1)H+1 is 2H+1."""
    with given(D == 1):
        return show((D + 1) * H + 1 == 2 * H + 1)


@theorem
def the_degree_one_count_threshold_is_below_the_chain_bound():
    """2H+1 < 2H+5: the degree-one threshold is below every admissible chain
    exponent, so at D = 1 the count is in its summable regime."""
    with given(H >= 0):
        return show(2 * H + 1 < 2 * H + 5)


@theorem
def the_degree_d_count_offset_is_d_minus_one_times_h_minus_four():
    """The degree-D threshold (D+1)H+1 minus the chain bound 2H+5 is the offset
    (D-1)H-4.  For D >= 2 this can be positive, so the count may be silent."""
    return show(((D + 1) * H + 1) - (2 * H + 5) == (D - 1) * H - 4)


@theorem
def the_degree_one_union_is_summable_at_the_exclusion():
    """With C > 2H+5 the degree-one tail exponent is 2H-C < -1: the bad offsets
    are summable, so W at D = 1 is generically false in the model."""
    C_one = unknown("C_one", above=0)
    with given(C_one > 2 * H + 5, H >= 0):
        return show(2 * H - C_one < -1) and show(C_one > 1)


@theorem
def large_degree_can_meet_the_planar_bound():
    """D >= 2 and H >= 4 give (D+1)H+1 >= 3H+1 >= 2H+5.  The count threshold can
    meet or exceed the planar bound, so counting is inconclusive there."""
    with given(D >= 2, H >= 4):
        return show((D + 1) * H + 1 >= 2 * H + 5)


@theorem
def the_count_is_settled_exactly_above_its_threshold():
    """The bad-set exponent is (D+1)H-C; it is summable exactly when
    C > (D+1)H+1."""
    C_two = unknown("C_two", above=0)
    if C_two > (D + 1) * H + 1:
        return show((D + 1) * H - C_two < -1)
    return show((D + 1) * H - C_two >= -1)


@theorem
def large_degree_leaves_the_exclusion_comparison_undecided():
    """H = 2, D = 5: the threshold is 13 and the chain bound is 9.  Both C = 10
    (below the threshold) and C = 20 (above it) are consistent with C > 9.  The
    notes give only a lower bound on C, so the comparison is undecided."""
    must((5 + 1) * 2 + 1 == 13)
    must(2 * 2 + 5 == 9)
    must(9 < 10 < 13)
    must(13 < 20)
    must(9 < 20)
    return True


# =====================================================================
# Part 4.  The non-circular split and the structural residue.
# =====================================================================


@theorem
def a_zero_speed_leg_is_noncircular_or_circular():
    """A zero-speed departure has e_inf >= 0, so it is noncircular (e_inf > 0)
    or circular (e_inf = 0), exclusively.  W is the noncircular case; the
    circular case is Statement P and outside this child."""
    e_inf = unknown("e_inf")
    with given(e_inf >= 0):
        return show(e_inf > 0 or e_inf == 0)


@theorem
def the_noncircular_limit_is_a_genuine_ellipse():
    """0 < e_inf < 1 gives 1 - e_inf^2 > 0: the limit orbit is a genuine ellipse,
    the phase map is injective and Gamma' never vanishes."""
    e = unknown("e")
    with given(e > 0, e < 1):
        return show(1 - e**2 > 0)


@theorem
def a_fixed_algebraic_phase_costs_no_height():
    """A point of Gamma at a fixed algebraic phase has height O(1), so it lies in
    A_{R^H} for every H >= 0 once R^H covers that constant.  Checked at H = 0."""
    R = unknown("R", above=0)
    with given(R > 0):
        return show(R**0 == 1)


@theorem
def model_n_bad_phase_measure_is_summable():
    """Model (N): O(R^H) low-height phases, each met within R^-(2H+6) by a window
    of length R^-(2H+6), give a bad set O(R^-(H+6)).  This is summable because
    H+6 > 1.  So the structure admits a W-failure at degree one."""
    with given(H > 0):
        return show(H + 6 > 1)


@theorem
def the_two_models_share_the_transverse_slack():
    """Model (P) (the grid point, slack <= R^-H) and model (N) (the exact curve,
    slack 0) both lie inside |rho| <= R^-1/2 for H >= 1/2.  They disagree on W,
    so W is not a consequence of the structural form alone."""
    must(Frac(0) <= Frac(1, 2))
    with given(2 * H >= 1):
        return show(-exact("1/2") >= -H)


# =====================================================================
# Part 5.  The scalar exponent split, at the child's fixed exponent.
# =====================================================================


@theorem
def no_exponent_is_both_true_at_the_record_and_sufficient():
    """For a free pair (A, C) exactly one of A >= C, A < C holds (the name is a
    shorthand for that scalar split).  Read at the child's fixed A = C(H, D), it
    says the child sits on the boundary: granted Ex(C), the child is false on the
    tail, not a true statement about the record.  It does not assert that W has a
    second exponent or that W is refuted unconditionally."""
    if A >= C:
        return show(not (A < C))
    return show(not (A >= C))


@theorem
def the_parent_needs_an_exclusion_at_or_below_the_childs_exponent():
    """If a certified exclusion sits at or below the approximant exponent,
    C <= A, then A >= C.  For the child A = C(H, D), so this is equality: the
    child's exponent is exactly the exclusion's, and the two are contradictory.
    This is the scalar part of the route circularity; it does not refute W."""
    with given(C <= A):
        return show(A >= C)


# =====================================================================
# Prints:
#
#     b6-focus-r-claim-w: exact scalar and exponent arithmetic only; the verdict
#     is by hand.  Claim W is open, not proved.  Conditional on note 132's
#     proposed first-leg exclusion, at the same C(H,D) and under its hypotheses,
#     the child's approximant is incompatible with the record on the tail;
#     without that exclusion W is a Diophantine condition on tau, generically
#     false at degree one, undecided at degree >= 2.  This program checks no
#     orbit and no note 132, and does not refute W.  No sorry.
#
@main
def b6_focus_r_claim_w():
    print(
        "b6-focus-r-claim-w: exact scalar and exponent arithmetic only; the verdict "
        "is by hand.  Claim W is open, not proved.  Conditional on note 132's "
        "proposed first-leg exclusion, at the same C(H,D) and under its hypotheses, "
        "the child's approximant is incompatible with the record on the tail; "
        "without that exclusion W is a Diophantine condition on tau, generically "
        "false at degree one, undecided at degree >= 2.  This program checks no "
        "orbit and no note 132, and does not refute W.  No sorry."
    )
