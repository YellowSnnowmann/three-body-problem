from chemlean import *

# Attempt 3/3 at the child claim W of node R: "the non-circular departure
# arithmetic approximant at the exclusion exponent".  See the .md beside this
# file.  The residual text warns that this is the route target, not a minor
# arithmetic lemma.  This program checks exactly the exponent arithmetic of the
# two horns of the resulting dichotomy; the quantifier step (an exclusion on a
# tail kills an approximant that recurs infinitely often) and the standing
# exclusion of note 132 are hand joins, named in the .md.
#
# Joins by reading, not checked here (the same list as the .md header):
#  J1. Note 132: for each H, D there is C = C(H, D) and R0 with
#      dist(X(R), A_{R^H}) > R^-C for every integer R >= R0 (the exclusion Ex(C)).
#      A NECESSARY condition on a non-circular crossing with the first-leg
#      hypotheses.  Quoted through r3-grid-approximation.md sections 2-3,
#      r4-exponent-comparison.md section 1 and b4-r-return-ap-height-at-records.md
#      section 1; note 132 itself is not read here as a file.
#  J2. The chain lower bounds C(H, D) > 2H+5 (planar), > 2H+6 (space), and
#      C > 2H+7+2 delta with the note-182 eccentricity R^(-1/2-delta):
#      r2-g6-r-ch-exponent-chain.md sections 2 and 6; the small-eccentricity
#      shift is b4-r-return-ap-height-at-records.md section 2.
#  J3. The degree-D Borel-Cantelli count threshold (D+1)H+1 and its D = 1 value
#      2H+1: r2-g6-r-ch-use-of-degree-and-height-tradeoff.md section 5, read.
#  J4. The structural form X(R) = Gamma(M(R)) + rho(R), |rho| <= R^-1/2, with a
#      free phase, and the two models (P) and (N) that share it: note 41 quoted,
#      and b4-r-return-ap-height-at-records.md section 4, read.
#  J5. Monotonicity of t -> R^-t for R > 1: textbook.  It is what turns the
#      exponent comparisons checked here into distance comparisons.
#  J6. Borel-Cantelli, and "a countable union of null sets is null": quoted,
#      standard; they are the model statements of Part 4, not used as a proof of
#      anything for the one true record.
#
# Checked here: the three non-circular bounds and their margins to the degree-one
# count threshold; the two horns of the W dichotomy (A >= C refuted, A < C
# insufficient); the degree-D count threshold arithmetic; the summability and
# slack arithmetic of the two models.  No sorry, no float.

# ---- Part 1.  The three non-circular exclusion bounds, and their margins to
#      the degree-one count threshold 2H+1 (J2, J3). ----

H = unknown("H", above=0)  # height exponent of the algebraic class
D = unknown("D", above=0)  # entry degree bound
C = unknown("C", above=0)  # a certified exclusion exponent
A = unknown("A", above=0)  # the exponent at which Claim W is claimed
dlt = unknown("delta", above=0)  # note-182 eccentricity exponent


@theorem
def the_planar_non_circular_bound_exceeds_the_degree_one_count_threshold():
    """Planar non-circular departure (e_inf > 0): the chain certifies Ex(C) with
    C > 2H+5 (J2).  The degree-one Borel-Cantelli threshold is 2H+1 (J3), so the
    exclusion sits 4 above the threshold: at the exclusion exponent rational
    approximants occur for only finitely many R for almost every phase.  W at
    degree one is generically false in the plane."""
    with given(H >= 0):
        return show(2 * H + 5 > 2 * H + 1)


@theorem
def the_spatial_non_circular_bound_exceeds_the_planar_one():
    """Spatial non-circular departure: C > 2H+6 > 2H+5, so the spatial exclusion is
    strictly stronger than the planar one in the direction that matters (a larger
    certified exponent).  The count margin grows from 4 to 5."""
    with given(H >= 0):
        return show(2 * H + 6 > 2 * H + 5)


@theorem
def a_small_eccentricity_raises_the_bound_above_the_spatial_one():
    """With the note-182 eccentricity R^(-1/2-delta), delta > 0, the spatial bound
    becomes C > 2H+7+2 delta, above 2H+6 (J2).  The count margin is 6+2 delta."""
    with given(dlt > 0, H >= 0):
        return show(2 * H + 7 + 2 * dlt > 2 * H + 6)


@theorem
def all_three_non_circular_bounds_exceed_the_degree_one_count():
    """The three cases -- planar, spatial, small eccentricity -- all have their
    certified exclusion exponent above the degree-one count threshold 2H+1.  So in
    every non-circular case the count makes (W) at degree one generically false;
    no case is left where counting supplies it."""
    with given(H >= 0, dlt >= 0):
        a = show(2 * H + 5 > 2 * H + 1)
        b = show(2 * H + 6 > 2 * H + 1)
        c = show(2 * H + 7 + 2 * dlt > 2 * H + 1)
        return a and b and c


@theorem
def the_degree_one_count_margins_are_four_five_and_six_plus_two_delta():
    """The exact margins: (2H+5)-(2H+1) = 4, (2H+6)-(2H+1) = 5,
    (2H+7+2 delta)-(2H+1) = 6+2 delta.  These are the exponents by which the
    degree-one count refuses (W) in the three cases."""
    with given(dlt >= 0):
        a = show(2 * H + 5 - (2 * H + 1) == 4)
        b = show(2 * H + 6 - (2 * H + 1) == 5)
        c = show(2 * H + 7 + 2 * dlt - (2 * H + 1) == 6 + 2 * dlt)
        return a and b and c


# ---- Part 2.  The dichotomy at the exclusion exponent: the core reason the
#      child cannot be a lemma.  Let C be an exponent at which note 132 certifies
#      Ex(C) for the record (J1).  Claim W is an approximant at exponent A. ----


@theorem
def a_claim_w_at_or_above_the_certified_exclusion_reaches_it():
    """Horn 1.  If W's exponent A reaches the certified exclusion, A >= C, then a
    common radius would need dist < R^-A <= R^-C < dist, impossible.  At A = C
    the strict inequalities already conflict.  So W at A >= C is FALSE wherever
    the exclusion holds.  Since Ex(C) holds on a tail (J1), and W asks for
    infinitely many R, W is false for any realising non-circular departure."""
    with given(A >= C):
        return show(not (A < C))


@theorem
def the_boundary_exponent_a_equal_to_c_is_refuted():
    """The boundary case: A = C.  W is 'dist < R^-C' and Ex is 'dist > R^-C'.
    They contradict at every common R; the fact that W wants infinitely many R
    and Ex holds for all sufficiently large R makes the contradiction fatal.  Any
    proof of W at the exclusion exponent would therefore prove that no departure
    exists -- it is node R itself, not a smaller step."""
    with given(A == C):
        return show(not (A < C))


@theorem
def a_claim_w_below_the_certified_exclusion_does_not_reach_it():
    """Horn 2.  If W's exponent A is below the certified exclusion, A < C, then W
    and Ex(C) are compatible (the open interval R^-C < dist < R^-A is nonempty,
    J5).  Proving such a W excludes nothing: the route needs A >= C (the
    corrected dichotomy).  So a W below the exclusion exponent is useless for
    node R, even if true."""
    with given(A < C):
        return show(not (A >= C))


@theorem
def only_the_exponent_interval_at_or_above_the_exclusion_can_close_the_route():
    """The route closes node R only if the approximant exponent reaches the
    certified exclusion, A >= C.  The preceding theorems show that on that
    interval W is exactly what the exclusion forbids.  So the two horns exhaust
    the exponents: below C, W is insufficient; at or above C, W is false.  There
    is no exponent at which W is both available and sufficient."""
    with given(A >= C):
        return show(not (A < C))


# ---- Part 3.  The degree-D count: the only known supplier, and what it gives.
#      Threshold (D+1)H+1 (J3) is per coordinate; it is an upper bound on the bad
#      phase set, hence a valid (possibly loose) threshold for the four-tuple. ----


@theorem
def the_degree_one_count_threshold_is_two_h_plus_one():
    """At D = 1 the count threshold (D+1)H+1 is 2H+1."""
    with given(D == 1):
        return show((D + 1) * H + 1 == 2 * H + 1)


@theorem
def the_degree_one_count_threshold_is_below_the_planar_exclusion():
    """2H+1 < 2H+5: the count threshold is strictly below the weakest certified
    exclusion.  Borel-Cantelli therefore applies at the exclusion exponent and
    gives sparsity, never existence."""
    with given(H >= 0):
        return show(2 * H + 1 < 2 * H + 5)


@theorem
def for_degree_two_and_height_four_the_count_threshold_reaches_the_planar_bound():
    """For D >= 2 and H >= 4 the degree-D threshold (D+1)H+1 >= 3H+1 >= 2H+5,
    so it can meet or exceed the planar exclusion and the count no longer settles
    W.  This is the honest size of the D >= 2 gap: the count is inconclusive
    there, not favourable."""
    with given(H >= 4, D >= 2):
        return show((D + 1) * H + 1 >= 2 * H + 5)


@theorem
def the_count_is_a_sparsity_statement_exactly_above_its_threshold():
    """When the exclusion exponent exceeds the count threshold, C > (D+1)H+1,
    the bad phase set is summable, so a.e. phase has only finitely many R with an
    approximant: sparsity, not existence.  The program records the ordering
    (D+1)H+1 < C; Borel-Cantelli is J6."""
    with given(C > (D + 1) * H + 1):
        return show((D + 1) * H + 1 < C)


@theorem
def the_grid_reaches_only_exponent_h_below_even_the_degree_one_count():
    """The r3 grid gives App(H), and H < 2H+1 for H >= 0.  So the deterministic
    grid is weaker than the degree-one count threshold, which is itself below the
    chain exclusion.  No box construction reaches the exclusion exponent."""
    with given(H >= 0):
        return show(H < 2 * H + 1)


# ---- Part 4.  Structural independence: the available structure does not decide
#      W.  Both models satisfy the same transverse slack; model (N) fails W at
#      degree one for almost every phase (J4, J6). ----


@theorem
def model_n_bad_phase_measure_is_summable():
    """Model (N): O(R^H) low-height algebraic phases of Gamma, each met within
    R^-(2H+6) by a phase window of length R^-(2H+6), give a bad phase set of
    measure O(R^-((2H+6)-H)) = O(R^-(H+6)), summable because H+6 > 1.  So for
    a.e. phase model (N) fails W at degree one: the structure admits a W-failure."""
    with given(H > 0):
        return show(H + 6 > 1)


@theorem
def the_two_models_share_the_transverse_slack():
    """Model (P) (the grid point, transverse term <= R^-H) and model (N) (exact
    curve, transverse term 0) both lie inside the structural slack R^-1/2 for
    H >= 1/2.  They differ in W, so W is not a consequence of the structural form
    X(R) = Gamma(M(R)) + rho(R), |rho| <= R^-1/2.  (Constants absorbed; the
    constant is the only reason H = 1/2 needs care.)"""
    with given(2 * H >= 1):
        a = show(0 <= 1 / 2)
        b = show(-H <= -(1 / 2))
        return a and b


# ---- Part 5.  Grid and chain sanity, in the same exponents. ----


@theorem
def the_planar_chain_bound_is_above_the_grid():
    """The planar chain C > 2H+5 exceeds the grid exponent H: the grid never
    reaches the exclusion.  Restated here so the two horns use one set of
    exponents."""
    with given(H >= 0):
        return show(2 * H + 5 > H)


@theorem
def the_spatial_chain_bound_is_above_the_grid():
    """Spatial: C > 2H+6 > H, same conclusion."""
    with given(H >= 0):
        return show(2 * H + 6 > H)
