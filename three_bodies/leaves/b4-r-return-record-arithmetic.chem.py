from chemlean import *

# Lemma b4-r-return-record-arithmetic.  See b4-r-return-record-arithmetic.md.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. The record X(R) (note 132 (1)), its exclusion Ex(C,H,D,R), and the inventory's
#      R^(-2H-6) approximant form: read from r4-exponent-comparison.md and
#      r2-g6-r-ch-exponent-chain.md.
#  J2. The chain lower bound C(H,1) > 2H+5 (planar), > 2H+6 (space): r2-g6-r-ch-exponent-chain.
#  J3. The degree-D count threshold (D+1)H+1: r2-g6-r-ch-use-of-degree-and-height-tradeoff section 5.
#  J4. The curve form X(R) = Gamma(M(R)) + O(R^-1/2): same leaf, section 2.
#  J5. Monotonicity of the power t -> R^-t for R > 1: textbook, quoted.
# Checked here: the exponent arithmetic and the logical combinations only.

# ---- Part 1. Exponent compatibility of an approximant and an exclusion. ----
# Ex(C): dist(X(R), low-height set) > R^-C for all large R.
# App(A): dist(X(R), low-height set) < R^-A for some large R.
C = unknown("C", above=0)   # exclusion exponent
A = unknown("A", above=0)   # approximant exponent
H = unknown("H", above=0)   # height exponent


@theorem
def an_approximant_refutes_the_exclusion_exactly_when_its_exponent_is_larger():
    """App(A) and Ex(C) conflict once A > C: R^-A < R^-C for R > 1 (J5)."""
    with given(A > C):
        return show(A - C > 0)


@theorem
def the_grid_gives_exponent_h():
    """The grid of r3 supplies rational approximants at error exponent H."""
    with given(H >= 0):
        return show(H - H == 0)


@theorem
def the_grid_exponent_falls_short_of_the_planar_chain_bound():
    """Grid A = H; chain needs C > 2H+5.  For H >= 0, H < 2H+5."""
    with given(H >= 0):
        return show(H < 2 * H + 5)


@theorem
def inventory_exponent_exceeds_the_planar_chain_bound_by_under_one():
    """A = 2H+6 vs C > 2H+5: A - C < 1."""
    with given(C > 2 * H + 5):
        return show(2 * H + 6 - C < 1)


@theorem
def inventory_exponent_beats_the_exclusion_in_the_window_only():
    """A = 2H+6 beats Ex(C) iff C < 2H+6; with C > 2H+5 the window is (2H+5, 2H+6)."""
    with given(C < 2 * H + 6):
        return show(2 * H + 6 > C)


@theorem
def inventory_exponent_does_not_beat_the_spatial_chain_bound():
    """Space: C > 2H+6; A = 2H+6 gives A - C < 0, so a larger exponent is needed."""
    with given(C > 2 * H + 6):
        return show(2 * H + 6 - C < 0)


# ---- Part 2. Outcome (a) implies outcome (b). ----
@theorem
def an_exact_low_height_record_is_a_zero_error_approximant():
    """(a): X(R) itself algebraic of degree <= D, height <= R^H.  Then for every A > 0 the
    distance to the low-height set is 0 < R^-A, which is (b) at exponent A."""
    with given(A > 0):
        return show(0 < A)


# ---- Part 3. Combination with the audited exclusion. ----
@theorem
def grid_app_and_chain_exclusion_do_not_conflict():
    """App(H) and Ex(C) with C > 2H+5: H < C, so there is no conflict.  This is r4 read
    from the approximation side."""
    with given(C > 2 * H + 5, H >= 0):
        return show(H < C)


# ---- Part 4. The degree-D count threshold. ----
D = unknown("D", above=0)


@theorem
def the_degree_d_count_threshold_offset():
    """The Borel-Cantelli count for degree-D tuples needs A > (D+1)H + 1 (tradeoff section 5);
    its offset from the chain bound 2H+5 is (D-1)H - 4."""
    with given(D >= 1, H > 0):
        return show((D + 1) * H + 1 - (2 * H + 5) == (D - 1) * H - 4)


@theorem
def the_count_does_not_settle_large_degree():
    """For D > 1 + 4/H the threshold (D+1)H+1 exceeds the chain bound 2H+5."""
    with given(D > 1 + 4 / H, H > 0):
        return show((D + 1) * H + 1 > 2 * H + 5)


# ---- Part 5. The replacement conclusion: a global radius bound. ----
Rb = unknown("Rb", above=0)


@theorem
def an_unbounded_radius_exceeds_any_global_bound():
    """A departure has R unbounded; a global bound Rb >= 0 is exceeded (R = Rb + 1 > Rb)."""
    with given(Rb >= 0):
        return show(Rb + 1 > Rb)


# ---- Part 6. Named unshown steps. ----
@theorem
def limits_of_the_record_are_not_algebraic_in_general():
    return sorry(
        "The record X(R) = Gamma(M(R)) + O(R^-1/2) carries the inner phase M(R) = n_inf t(R) + tau; "
        "tau is not a function of the limit data (note 41 section 2, quoted), and an algebraic point "
        "of Gamma forces M transcendental (Hermite-Lindemann).  So X(R) is not algebraic of bounded "
        "degree and height in general: outcome (a) is false away from a special tau "
        "(r2-g6-r-ch-use-of-degree-and-height-tradeoff sections 2 and 3, read)."
    )


@theorem
def the_true_offset_gives_no_low_height_approximant():
    return sorry(
        "For Lebesgue-almost every offset the record has only finitely many low-height algebraic "
        "approximants at exponent above (D+1)H+1 (Borel-Cantelli count, "
        "r2-g6-r-ch-use-of-degree-and-height-tradeoff section 5, quoted).  Nothing in the algebra "
        "places the departure's own offset outside that null set: outcome (b) at the required "
        "exponent is open.  This is statement (W) of the tradeoff leaf."
    )


@theorem
def no_exact_rational_parabolic_witness_is_known():
    return sorry(
        "No exact rational start is known to lie in the parabolic-elliptic set W (CORE-c3-p2 "
        "section 2: existence is the open question Q1).  So the counterexample route to P is not "
        "available here: nothing in this leaf builds a rational witness."
    )
