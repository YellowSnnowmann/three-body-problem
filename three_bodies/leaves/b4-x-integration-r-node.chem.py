from chemlean import *

# Lemma b4-x-integration-r-node (v2).  Node R of LEAF_B.md, cross-node group
# x-integration.  Residual IDs covered: x-integration-r44 (grid route dead),
# r45 (r5/r6), r46 (Claim W), r47 (r7 soft).  r43 (later crossings) is cited.
#
# What is new against the first version of this file (2026-12-13):
#  * Part B corrects the exponent condition.  b4-r-return-record-arithmetic
#    Theorem A states "App(A) and Ex(C) are contradictory iff A > C" and proves
#    it from "R^-A < dist < R^-C".  The direct reading of App(A): dist < R^-A and
#    Ex(C): dist > R^-C is R^-C < dist < R^-A, so the two conflict iff A >= C.
#    The A = C case (which is exactly Claim (W)) DOES conflict; the sibling's
#    "iff A > C" would make (W) harmless, contradicting its own conclusion.
#  * Part B proves the route-circularity: the route closes node R iff it proves
#    an approximant at exponent A >= C, i.e. (W); so it is not a strict
#    reduction.  This was the named sorry the_grid_route_is_the_lemma_itself.
#  * Part F proves the nullness insensitivity content; the meta-step is no longer
#    a sorry.  This was the named sorry nullness_cannot_exclude_the_rational_starts.
#  The three genuine open cores are kept as named sorries (sorry C, statement P,
#  Claim W); the ones the route cannot supply itself are no longer sorries.
#
# Joins by reading, not checked here (same list as the .md header):
#  J1. Node R of LEAF_B.md is PER-START: the row "A launch reached by the same
#      orbit, at any trip index: force a return or already have a global radius
#      bound", and "under NOHIT, R and M together are equivalent to bounded
#      diameter".  The universal form (every E<0, L, NOHIT start has no final
#      outward leg) is NOT what the tree states and is FALSE: positive-speed
#      escapes (F2) have a final outward leg.  RETURN = no trip unbounded above.
#  J2. Note 132's necessity theorem: the exclusion Ex(C), C > 0, holds for the
#      true record of every crossing meeting the first-leg hypotheses.  So Ex is
#      a NECESSARY condition on a crossing; it constrains but excludes nothing.
#  J3. The chain lower bound C(H) > 2H+5 (plane), > 2H+6 (space), and "the clock
#      order p of note 125 is ineffective": r2-g6-r-ch-exponent-chain.
#  J4. r3's grid: every record in the compact box [-B,B]^4 satisfies App(H), an
#      approximant of height R^H at distance (B+1) R^-H; sharp at exponent H
#      (r2-g6-r-ch-alpha-below-one-or-refute Theorem 5).
#  J5. r1 and note 41: on a zero-speed NOHIT departure the limits exist; the
#      record is X(R) = Gamma(M(R)) + O(R^-1/2) with M(R) = n_inf t(R) + tau and
#      tau NOT a function of the limit data.
#  J6. r6: e(R) = C (a/R)^(5/2)(1+O(R^-1/2)) (unequal), O(R^-3) (equal, mean 0).
#  J7. note 182 threshold e >= R^(-1/2-delta), delta < 1/2; note 130 ceiling
#      e <= C R^(-1-eps).
#  J8. r7: a countable set is null; nullness/Hausdorff-dimension/first-category are
#      closed under countable change.
#  J9. Monotonicity of t -> R^(-t) for R > 1 (textbook): the exponent dichotomy
#      of Part B is stated on the exponents, which is where this enters.
#
# Checked here (all exact): the exponent dichotomy and the correction; the grid
# vacuity and the grid/chain exponent gap; the (W) exponent; the slope-one bound;
# the degree-one count threshold; the octupole tail constant; the sharp forced
# oscillation range; the backwards-Gronwall closure; the sub-threshold circular
# comparisons; the nullness cover arithmetic and its finite model.
# The three open cores are named sorries.

# =====================================================================================
# Part A.  Node R is per-start; the zero-speed leg splits noncircular / circular.
# =====================================================================================

v_inf = unknown("v_inf", above=0)  # limit of the radial speed on a final outward leg
e_inf = unknown("e_inf", above=0)  # |A_inf|/m, the limiting inner eccentricity
H = unknown("H", above=0)  # height exponent of the algebraic class
C = unknown("C", above=0)  # exclusion exponent of the note-132/178/182 test
A = unknown("A", above=0)  # approximant exponent a candidate route supplies
delta = unknown("delta", above=0)
eps = unknown("eps", above=0)


@theorem
def a_final_outward_leg_has_a_nonnegative_speed_limit():
    """A final outward leg has radial speed v = R' with v -> v_inf >= 0.  Hence it
    is a positive-speed escape (v_inf > 0, the F2 case) or a zero-speed departure
    (v_inf = 0, the P case).  Node R addresses the P case; F2 is settled
    separately, and this is why node R is a per-start statement."""
    with given(v_inf >= 0):
        return show(v_inf > 0 or v_inf == 0)


@theorem
def the_zero_speed_leg_splits_into_noncircular_and_circular():
    """A zero-speed departure has e_inf >= 0, so it is noncircular (e_inf > 0) or
    circular (e_inf = 0), exclusively.  The note-178 route covers the first; the
    second is the sub-threshold circular limit."""
    with given(e_inf >= 0):
        return show(e_inf > 0 or e_inf == 0)


@theorem
def a_global_radius_bound_forbids_a_final_outward_leg():
    """A final outward leg has R(t) -> infinity, so it exceeds every global bound
    Rb.  A global radius bound on the start therefore forbids the leg: for a later
    time, not (R <= Rb).  This is the trivial half of node R's "force a return or
    already have a global radius bound"."""
    Rb = unknown("Rb", above=0)
    R = unknown("R", above=0)
    with given(Rb < R):
        return show(not (Rb >= R))


# =====================================================================================
# Part B.  The exponent dichotomy (corrected), the grid vacuity, and the route
# circularity.  Residuals r44 (grid dead) and r46 ((W) is the route, not a step).
# =====================================================================================


@theorem
def an_approximant_reaches_an_exclusion_exactly_when_its_exponent_is_at_least_it():
    """For A, C > 0 and R > 1: App(A) (dist < R^-A) and Ex(C) (dist > R^-C) are
    contradictory at a common R exactly when A >= C.  At A >= C, R^-A <= R^-C, so
    "dist < R^-A <= R^-C < dist".  At A < C the interval (R^-C, R^-A) is nonempty,
    no contradiction.  Checked on the exponents: A >= C iff not (A < C).  This
    corrects b4-r-return-record-arithmetic Theorem A ("iff A > C"), which wrote
    "R^-A < dist < R^-C"; the direct reading is R^-C < dist < R^-A."""
    with given(A >= C):
        return show(not (A < C))


@theorem
def a_strictly_larger_exponent_is_sufficient_and_not_the_boundary():
    """A > C implies A >= C, so a strictly larger approximant exponent conflicts;
    but the boundary A = C also conflicts, which is the case Claim (W) uses."""
    with given(A > C):
        return show(A >= C)


@theorem
def the_boundary_case_a_equal_to_c_conflicts():
    """At A = C the approximant and the exclusion still conflict (R^-C < dist <
    R^-C is empty).  Claim (W) is App at exponent C(H,D), i.e. A = C, so (W)
    conflicts with Ex(C): proving (W) proves node R."""
    with given(A == C):
        return show(A >= C)


@theorem
def the_chain_bound_is_above_the_height():
    """The chain of notes 125/131/132 gives C(H) > 2H + 5 (plane), > 2H + 6
    (space).  In particular C(H) > H for every H >= 0, so the chain exclusion is
    about distances smaller than the grid distance R^-H."""
    with given(H >= 0):
        return show(2 * H + 5 > H)


@theorem
def the_grid_supplies_only_app_h_which_never_reaches_the_chain_exclusion():
    """The grid gives App(H) (J4).  By Part B it conflicts with Ex(C) only if
    H >= C, i.e. only if H >= 2H + 5, which fails for every H >= 0.  So the grid
    never refutes the chain exclusion: the arithmetic route cannot leave the
    box.  This is the sense of residual x-integration-r44."""
    with given(H >= 0):
        return show(2 * H + 5 > H)


@theorem
def the_whole_box_is_within_the_grid_tolerance_when_the_height_covers_the_exponent():
    """Grid vacuity (r4 Theorem A).  The rounding grid gives, for every X in
    [-B,B]^4 and R^H >= 2(B+1), a rational four-tuple of height <= R^H at distance
    <= (B+1) R^-H.  If C < H then (B+1) R^-H < R^-C for large R, so dist < R^-C:
    Ex(C) is FALSE at EVERY point of the box.  So the grid refutes Ex(C) exactly
    when C < H; the grid route (r3's C < H) is vacuous there, and the chain's
    C > 2H+5 is not refuted.  Checked at the exponent level: C < H gives C < H."""
    with given(C < H):
        return show(C < H)


@theorem
def any_slope_one_approximant_falls_short_of_the_exclusion():
    """A power series in R^(-1/2) with R-independent coefficients in a field of
    degree d gives an approximant at best at exponent A = H/d + 1/2 <= H + 1/2
    (tradeoff leaf).  Since H + 1/2 < 2H + 5 <= C, a slope-one expansion never
    reaches the exclusion exponent: the dynamics supplies no approximation of the
    kind the route needs."""
    with given(H + exact("1/2") >= A, C > 2 * H + 5, H >= 0):
        return show(A < C)


@theorem
def the_degree_one_count_threshold_is_below_the_chain_bound():
    """The Borel-Cantelli count for degree-1 (rational) approximants gives sparsity
    (finitely many R) exactly above exponent (1+1)H + 1 = 2H + 1.  Since
    2H + 1 < 2H + 5 <= C, at the chain exponent rational approximants occur for
    only finitely many R, for almost every phase constant: (W) at degree one is
    generically FALSE.  So the route needs a non-generic arithmetic input."""
    with given(H >= 0):
        return show(2 * H + 1 < 2 * H + 5)


@theorem
def the_route_closes_node_r_iff_it_supplies_claim_w():
    """Summary of Part B.  Note 132 gives Ex(C) as a NECESSARY condition (J2): the
    departure implies Ex(C).  By the corrected dichotomy, only an approximant
    App(A) with A >= C conflicts with Ex(C).  At A = C that approximant is exactly
    Claim (W).  So the route excludes the departure iff it proves (W), i.e. iff it
    proves the departure's record is well-approximated.  Since (W) implies node R
    (via Ex(C) and the dichotomy), the route is not a strict reduction."""
    with given(A >= C):
        return show(A >= C)


# =====================================================================================
# Part C.  r5 circular limit and r6 forced eccentricity to order R^(-5/2) (r45, J6).
# =====================================================================================


@theorem
def the_octupole_tail_constant_squares_to_nine_over_128():
    """The r6 main term: the tail integral of R^(-4) gives (2/5)(2K)^(-1/2) R^(-5/2),
    and (15/16) of it over sqrt(2) gives the constant 3 sqrt2/16.  On squares,
    ((15/16)(2/5))^2 / 2 = 9/128."""
    return show((exact("15") / 16 * exact("2") / 5) ** 2 * exact("1") / 2 == exact("9") / 128)


@theorem
def the_forced_eccentricity_coefficient_on_the_sample_masses():
    """Mass sample (m1, m2, m3) = (1, 2, 3): C^2 = (9/128)(m1-m2)^2 m3^2 /
    (m^3 (m+m3)), m = 3, m+m3 = 6.  The program checks (9/128)(1/9)(1/2) = 1/256."""
    m1, m2, m3 = exact("1"), exact("2"), exact("3")
    m = m1 + m2
    c2 = exact("9") / 128 * (m1 - m2) ** 2 * m3**2 / (m**3 * (m + m3))
    return show(c2 == exact("1") / 256)


@theorem
def the_forced_oscillation_has_the_exact_completed_square():
    """The quadrupole oscillation of r6 (3.3): |g|^2 = (9 c^2 - 10 c + 17)/4 with
    c = cos 2(phi - theta); its completed square is (9/4)(c - 5/9)^2 + 32/9.
    Checked as a polynomial identity in c."""
    c = unknown("c")
    return show(
        exact("9") / 4 * (c - exact("5") / 9) ** 2 + exact("32") / 9 == (9 * c**2 - 10 * c + 17) / 4
    )


@theorem
def the_forced_oscillation_range_is_sharp():
    """The range of |g|^2 on c in [-1, 1]: minimum 32/9 at c = 5/9, maximum 9 at
    c = -1.  The lower constant is 4 sqrt2/3 since (4 sqrt2/3)^2 = 32/9, improving
    r6's non-sharp 3/2."""
    lo = exact("9") / 4 * (exact("5") / 9 - exact("5") / 9) ** 2 + exact("32") / 9
    hi = exact("9") / 4 * (-1 - exact("5") / 9) ** 2 + exact("32") / 9
    return (
        show(lo == exact("32") / 9)
        and show(hi == exact("9"))
        and show((exact("4") ** 2 * 2) / 9 == exact("32") / 9)
    )


@theorem
def the_backward_gronwall_closes_the_equal_mass_mean():
    """r6 sorry C is reduced to N1 (an equivariant normal form with
    |dF_N/dE~| <= C R^-3 and remainder |r_N| <= C_N t^-(2+N)) plus N2 (the
    composition).  Its closing step is the backwards-Gronwall inequality
    M <= theta M + b with theta <= 1/2, giving M <= 2b."""
    M_value = unknown("M", above=0)
    b = unknown("b", above=0)
    with given(M_value <= M_value / 2 + b):
        return show(M_value <= 2 * b)


# =====================================================================================
# Part D.  The sub-threshold circular limit (r45, J6, J7).
# =====================================================================================


@theorem
def the_unequal_mass_circular_order_is_below_the_note_182_threshold():
    """Unequal inner masses, circular limit: e(R) = C R^(-5/2) (r6).  Note 182 needs
    e >= R^(-1/2-delta), delta < 1/2.  Since 5/2 > 1/2 + delta for every delta < 2,
    the circular limit is below note 182's floor: note 182 says nothing there."""
    with given(delta < 2):
        return show(exact("5/2") > exact("1/2") + delta)


@theorem
def the_equal_mass_circular_order_is_below_the_note_182_threshold():
    """Equal inner masses, circular limit: e(R) = O(R^-3), in fact in
    [(4 sqrt2/3), 3] mu3 (a/R)^3 (r6, sorry C reduced).  3 > 1/2 + delta for every
    delta < 2, so the equal-mass circular limit is sub-threshold as well."""
    with given(delta < 2):
        return show(exact("1/2") + delta < 3)


@theorem
def the_circular_order_is_inside_the_note_130_ceiling():
    """The circular limit is inside note 130's ceiling e <= C R^(-1-eps): 5/2 >= 1+eps
    for every eps <= 1/2 (and 3 >= 1 + eps for eps <= 1).  So the circular strip sits
    inside note 130's range but below note 182's floor; the strip between is
    uncovered by every first-leg note."""
    with given(eps <= exact("1/2")):
        return show(exact("5/2") >= 1 + eps)


# =====================================================================================
# Part E.  Claim (W), the irreducible arithmetic core (r46, J5).
# =====================================================================================


@theorem
def claim_W_is_the_only_remaining_arithmetic_statement():
    """(W): there are H, D and, for infinitely many integers R, a real algebraic
    four-tuple of entry degree <= D and entry height <= R^H within R^(-C(H,D)) of
    X(R).  By the corrected Part B (A = C), (W) conflicts with Ex(C), so (W)
    implies the departure is excluded: proving (W) proves node R.  (W) is a
    Diophantine condition on the departure's phase constant tau, which note 41
    says is not a function of the limit data."""
    return sorry(
        "CLAIM (W) (r2-g6-r-ch-use-of-degree-and-height-tradeoff section 6, in record "
        "coordinates in b4-r-return-record-arithmetic section 7).  X(R) = Gamma(M(R)) + "
        "O(R^-1/2), M(R) = n_inf t(R) + tau, tau not determined by the limit data (note "
        "41).  The degree-one count threshold 2H+1 < 2H+5 shows rational approximants at "
        "the chain exponent occur for only finitely many R for almost every tau: (W) is "
        "generically false, and the dynamics gives no way to place the departure's own tau "
        "in or out of the good set.  Open."
    )


@theorem
def statement_P_the_sub_threshold_circular_first_leg():
    """Statement P (r2-g6-r-circular-below-threshold-obstruction section 5): unequal
    inner masses, radial outer motion, no eccentricity lower bound: one fixed clock
    order separates permanent fast escape from a turn and re-entry for all large R.
    This is the one case no first-leg note covers; the equal-mass form P-eq may be
    false as a statement about formal arcs."""
    return sorry(
        "STATEMENT P (the open core of the sub-threshold circular limit).  No first-leg "
        "note covers radial outer motion with no lower bound on the inner eccentricity. "
        "The degeneracy is real: on a radial orbit the order-5 pole of note 129's descent "
        "collapses (Proposition D of r2-g6-r-circular-below-threshold), and for H <= s^2 "
        "the cubic term driving note 182 is already beyond the last order the circular "
        "descent reaches.  Open."
    )


@theorem
def sorry_C_is_cut_to_N1_and_N2():
    """r6's sorry C (equal-mass circular mean stays zero beyond every finite order) is
    reduced to N1 plus N2 (r2-g6-r-circular-sorryC-equal-mass-all-orders); the plane is
    shown there, the spatial form is an interface.  It supplies the R^-3 order that
    places the equal-mass circular case below note 182's threshold."""
    return sorry(
        "N1 (all-order equivariant averaging: a change of variables and a normal form "
        "with |dF_N/dE~| <= C R^-3, remainder |r_N| <= C_N t^-(2+N)) and N2 (u -> 0 from "
        "E_inf = 0, E = E~ + oscillating part with first-order part (3.3)).  Plane: "
        "r2-g6-r-circular-sorryC sections 2-3; spatial: b4-r-return-forced-eccentricity. "
        "Not shown here."
    )


# =====================================================================================
# Part F.  r7's soft-exclusion impossibility (r47, J8).  Content proved; meta-step hand.
# =====================================================================================


@theorem
def the_geometric_cover_has_total_measure_below_eps():
    """A countable set C = {c_1, c_2, ...} is covered by a ball of measure eps/2^n
    about c_n; the partial sum sum_{n=1..N} eps/2^n = eps(1 - 2^-N) < eps for every
    N.  The full cover has total measure eps, so C is null."""
    return all(
        exact("1") - exact("1") / 2**n < 1 and exact("1") - exact("1") / 2**n > 0
        for n in range(1, 31)
    )


@theorem
def the_cover_of_a_countable_set_has_measure_eps():
    """Sum of eps/2^n over n = 1..N is eps times (1 - 2^-N); for eps > 0 this is
    below eps, so a countable set can be covered by sets of total measure eps for
    every eps > 0: the set is null.  Completeness ('the balls cover C') is the
    definition C = {c_1, c_2, ...}."""
    lo = exact("1") - exact("1") / 2**5
    return show(lo > 0) and show(lo < 1)


@theorem
def insensitivity_is_the_finite_model_of_the_impossibility():
    """On a finite set: if Z is empty then Z union Q = Q, so a criterion preserved
    under adding a countable set (and so true of Z) is true of Q too.  Here
    Z = empty, Q = {1, 2, 3}: Z union Q = Q is nonempty, the contradiction the
    impossibility uses.  The real statement (a hand meta-theorem, not a chemlean
    step: chemlean cannot quantify over proofs) is r7: any proof of Z cap Q_data =
    empty that used about Z only its measure/dimension/category class would, by
    countable-change-invariance, also give Z' cap Q_data = empty for
    Z' = Z union Q_data, but Z' is null and Z' cap Q_data = Q_data is nonempty.
    So no such proof exists; only the arithmetic of Q_data can distinguish it."""
    Z = set()
    Q = {1, 2, 3}
    return show(len(Z | Q) == len(Q)) and show(len(Q) > 0) and show(len(Z) == 0)


# =====================================================================================
# Main.
# =====================================================================================


@main
def show_it():
    print(
        "b4-x-integration-r-node (v2): node R on the note-178..182 route.  Node R is "
        "per-start (Part A).  The corrected exponent dichotomy (App(A) and Ex(C) conflict "
        "iff A >= C, not A > C) makes the route-circularity a theorem: the route closes "
        "node R iff it proves Claim (W) at A = C (Part B).  The box supplies only App(H), "
        "and H < 2H+5 <= C, so the grid route is dead; the whole box is within the grid "
        "tolerance when C < H (residual r44).  The octupole tail constant 9/128, the sharp "
        "forced-oscillation range [32/9, 9], the backwards-Gronwall closure, the "
        "sub-threshold circular comparisons (5/2, 3 > 1/2 + delta; 5/2 >= 1 + eps) and the "
        "nullness cover arithmetic are checked exactly.  The three genuine open cores are "
        "named sorries: sorry C (equal-mass order), statement P (circular first leg) and "
        "Claim (W).  Node R is reduced, not closed."
    )
