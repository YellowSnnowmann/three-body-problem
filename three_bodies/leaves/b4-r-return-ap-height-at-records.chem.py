from chemlean import *

# Lemma b4-r-return-ap-height-at-records (revision 2).  See the .md.
#
# Node R (and M0) of LEAF_B.md, residual r-return-r1.  For the true integer-radius
# records X(R) of a zero-speed final departure with e_inf > 0, the lemma asks to prove
# ONE of
#   (a) X(R) is algebraic of bounded degree and height <= R^H;
#   (b) low-height algebraic approximants within R^(-(2H+6)) of X(R) for infinitely
#       many integer R (AP);
#   (c) a first-leg test of a different shape, using the orbit and not only the box.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. The record X(R) (note 132 (1)), the exclusion Ex(C), and the grid exponent H:
#      note 132 section 3, through r3-grid-approximation.md sections 1-3 and
#      r4-exponent-comparison.md section 1.  Read in those leaves.
#  J2. The chain lower bound C(H,D) > 2H+5 (planar), > 2H+6 (space), and "no effective
#      upper bound on C": r2-g6-r-ch-exponent-chain.md sections 2 and 6.  Read.
#  J3. The curve form X(R) = Gamma(M(R)) + O(R^-1/2) with M(R) a fast phase and a free
#      constant tau: r2-g6-r-ch-use-of-degree-and-height-tradeoff.md sections 2-3.  Read.
#  J4. A zero-speed departure with e_inf > 0 is the parabolic-elliptic final motion
#      (kind P): LEAF_B.md node P and CORE-c3-p2.md section 1.  Read.
#  J5. Monotonicity of t -> R^-t for R > 1: textbook, quoted.
#  J6. Borel-Cantelli, "a countable union of null sets is null", and Hermite-Lindemann:
#      textbook, quoted, not formalised here.  They are the named sorries of Part 5.
# Checked here: the exponent and transverse-slack arithmetic, and the logical
# combinations only.

# ---- Part 1. Exponent compatibility of an approximant and an exclusion. ----
C = unknown("C", above=0)  # exclusion exponent of note 132 / 178
A = unknown("A", above=0)  # approximant exponent of outcome (b)
H = unknown("H", above=0)  # height exponent


@theorem
def an_approximant_refutes_the_exclusion_when_its_exponent_is_larger():
    """App(A): dist < R^-A.  Ex(C): dist > R^-C.  Both hold at one R only if
    R^-C < R^-A, i.e. A > C; at A = C the strict inequalities already contradict.
    So App(A) and Ex(C) are inconsistent at a common large R iff A >= C.  The
    program shows the strict half A > C; every conclusion below uses A > C, so the
    boundary case does not change them."""
    with given(A > C):
        return show(A - C > 0)


@theorem
def the_grid_exponent_falls_short_of_the_chain_bound():
    """The grid of r3 supplies App(H).  For H >= 0, H < 2H+5 < C: the grid alone never
    conflicts with the chain exclusion."""
    with given(H >= 0):
        return show(H < 2 * H + 5)


# ---- Part 2. The inventory exponent 2H+6 of outcome (b). ----


@theorem
def the_inventory_exponent_wins_only_in_the_planar_window():
    """If the true constant satisfies C < 2H+6 (in particular inside the planar window
    2H+5 < C < 2H+6), then A = 2H+6 > C: App(2H+6) contradicts Ex(C) and closes R."""
    with given(C < 2 * H + 6):
        return show(2 * H + 6 > C)


@theorem
def the_inventory_exponent_loses_in_space():
    """Spatial chain: C > 2H+6.  So A = 2H+6 < C and App(2H+6) does NOT contradict
    Ex(C).  Outcome (b) at the literal exponent 2H+6 cannot close node R in space."""
    with given(C > 2 * H + 6):
        return show(2 * H + 6 < C)


dlt = unknown("delta", above=0)


@theorem
def a_smaller_eccentricity_raises_the_spatial_bound():
    """Note 182 lowers the eccentricity to R^(-1/2-delta).  S3 raises the spatial bound
    to C > 2H+7+2 delta, above 2H+6 for every delta > 0."""
    with given(dlt > 0, H >= 0):
        return show(2 * H + 7 + 2 * dlt > 2 * H + 6)


@theorem
def no_fixed_exponent_beats_every_chain_constant():
    """For any A > 0 a larger constant C = A + 1 is allowed, with A < C, so App(A) is
    consistent with Ex(C).  No single exponent closes R for all data."""
    with given(A > 0):
        return show(A < A + 1)


@theorem
def an_exact_record_is_a_zero_error_approximant():
    """(a): X(R) itself is algebraic of degree <= D, height <= R^H.  Its distance to the
    low-height set is 0 < R^-A for every A > 0: that is outcome (b) at every exponent.
    So (a) is contained in (b)."""
    with given(A > 0):
        return show(A > 0)


# ---- Part 3. Cover-exclusion duality: a box/density approximant never beats an
#      exclusion that the same box forces. ----
a = unknown("a", above=0)  # cover exponent: dist(X, S) <= R^-a for every X in the box


@theorem
def the_cover_puts_the_exclusion_exponent_above_the_cover_exponent():
    """(Cov_a): dist(X,S) <= R^-a for every admissible X (r3 supplies this only up to
    the constant B+1, i.e. a = H-eps for every eps > 0).  Ex(C) at some X needs
    dist(X,S) > R^-C, so R^-C < dist <= R^-a, hence C > a.  The box forces the exclusion
    exponent to exceed the cover exponent.  The step from the two distance inequalities
    to C > a is monotonicity of t -> R^-t (J5), read; the program only checks the
    ordering arithmetic given a < C."""
    with given(a < C):
        return show(C - a > 0)


@theorem
def a_cover_approximant_never_beats_a_cover_consistent_exclusion():
    """App(A) supplied by the cover (Cov_a) holds for A <= a; an exclusion consistent
    with (Cov_a) has C > a.  Then A <= a < C, so A < C: a cover-based approximant can
    never refute the exclusion it is derived from.  Only the dynamics, giving a special
    X(R), can produce A > C."""
    with given(a >= A, a < C):
        return show(A < C)


# ---- Part 4. The transverse slack: the geometry of the two models. ----


@theorem
def the_grid_point_lies_inside_the_transverse_slack():
    """Model (P): the r3 grid point is within (B+1) R^-H of Gamma(M(R)) and the
    structural slack is R^-1/2.  In the lemma's regime H >= 1 the constant B+1 is
    absorbed by large R: (B+1) R^-H <= R^-1/2.  So the grid point is a model record:
    algebraic of degree 1, height <= R^H, within the slack, and outcome (a) HOLDS in
    the model.  The program checks the pure power step R^-H <= R^-1/2, i.e. -H <= -1/2
    (already true for H >= 1/2; the constant is the only reason H = 1/2 needs care)."""
    with given(2 * H >= 1):
        return show(-H <= -(1 / 2))


@theorem
def the_two_models_share_the_transverse_slack():
    """Model (N) has transverse term 0; model (P) has transverse term <= R^-H, which
    for H >= 1 (after absorbing B+1 into R, see the grid-point theorem) is <= R^-1/2.
    Both are within the structural slack R^-1/2, so the structure admits both.  Shown
    as the pure power pair 0 <= 1/2 and -H <= -1/2 for H >= 1/2."""
    with given(2 * H >= 1):
        a0 = show(0 <= 1 / 2)
        ah = show(-H <= -(1 / 2))
        return a0 and ah


@theorem
def the_bad_phase_measure_of_model_n_is_summable():
    """Model (N): at radius R there are about R^H low-height algebraic phases of Gamma,
    each meeting a phase-window of length R^-(2H+6); the bad tau-set there has measure
    about R^-((2H+6)-H) = R^-(H+6).  Sum over R is finite since H+6 > 1.  By
    Borel-Cantelli (J6), for a.e. tau only finitely many R carry an approximant."""
    with given(H > 0):
        return show(H + 6 > 1)


# ---- Part 5. Named unshown steps. ----


@theorem
def the_record_carries_a_free_phase():
    return sorry(
        "X(R) = Gamma(M(R)) + rho(R), Gamma the algebraic limit Kepler curve, M(R) a fast "
        "inner phase with algebraic-coefficient Puiseux part and a real constant tau not "
        "fixed by the limit data, and |rho(R)| <= R^-1/2 the transverse slack (note 41 "
        "section 2 quoted; tradeoff leaf sections 2-3 read).  This is the structural "
        "hypothesis both models of Part 4 satisfy."
    )


@theorem
def the_phase_avoids_the_algebraic_phases_for_almost_every_tau():
    return sorry(
        "Model (N): X(R) = Gamma(M(R)) exactly.  Gamma is algebraic with |Gamma'| >= g0 > 0 "
        "(non-circular limit, e_inf > 0), so Gamma(M(R)) is algebraic iff M(R) lies in the "
        "countable set of phases of the algebraic points of Gamma.  For each integer R the "
        "set of tau with M(R) in that set is countable, hence null; the union over R is a "
        "countable union of null sets, hence null.  So for a.e. tau, model (N) fails (a) "
        "(Hermite-Lindemann, quoted, is what makes the algebraic phases countable and "
        "disjoint from the generic phase)."
    )


@theorem
def the_low_height_approximants_are_summable_for_almost_every_tau():
    return sorry(
        "Model (N), curve-restricted: an algebraic point of Gamma within R^-(2H+6) of "
        "Gamma(M(R)) corresponds to a low-height phase within R^-(2H+6)/g0 of M(R) mod 2*pi. "
        "The count of such phases at height R^H is O(R^H) (points of the curve Gamma; tradeoff "
        "section 3), each bad tau-set has measure O(R^-(2H+6)), so the measure is O(R^-(H+6)); "
        "summable (Part 4).  Borel-Cantelli (J6) gives that for a.e. tau only finitely many R "
        "occur, so model (N) fails the curve-restricted (b), and the lemma's (b) for D = 1.  "
        "For D >= 2 the count of ALL algebraic tuples has threshold (D+1)H+1 > 2H+6, so it does "
        "NOT settle the lemma's (b); that case is open (see the .md, section 4, correction)."
    )


@theorem
def no_exact_rational_parabolic_witness_is_known():
    return sorry(
        "A zero-speed departure with e_inf > 0 is the parabolic-elliptic final motion "
        "(kind P).  No rational start is known with or without such a final escape "
        "(CORE-c3-p2 section 1, questions Q1, Q2).  So outcome (c), a first-leg test of a "
        "different shape, has no instance: nothing here builds a rational witness or "
        "excludes one."
    )
