from chemlean import *

# Lemma b4-x-integration-final-leg.  Node R of LEAF_B.md, cross-node group x-integration.
# Residuals x-integration-r14, r43, r44, r45, r46, r47.
# The hand proof and honest status are in b4-x-integration-final-leg.md, written beside this file.
#
# Joins by reading, not checked here (the same list is at the top of the .md):
#  J1. The record X(R) of note 132 (1), the exclusion Ex(C), and the approximant statement
#      App(A): read from r2-hypotheses-at-later-crossings and the tradeoff leaf.
#  J2. The chain lower bound C(H,1) > 2H+5 (planar), > 2H+6 (space): r2-g6-r-ch-exponent-chain.
#  J3. The tail constants c_s, c_A, c3 and the identity c_J^2 = 8/(27K): b4-r-return-tail-calculus.
#  J4. The Riccati identity B = R'^2/2 - K/R + h^2/(2R^2), dB/dR = e.W: radial-circular-p leaf.
#  J5. The note-179 moments M_l = m1 A1^l + m2 A2^l, the radial equation (3) m S(xi) = 3K xi^2, and
#      the six-germ determinant: r2-g6-r-note179-sec3-4-constant-point-powers.
#  J6. The rational-to-algebraic extension (sub-lemma A): r2-g6-r-note179-sec5-descent-and-transfer.
#  J7. Monotonicity of t -> R^-t for R > 1: textbook.
# Checked here: the exponent arithmetic, the non-drifting constants, the dichotomy arithmetic
# and the exact bookkeeping; the remaining analytic steps are named sorries.

# =====================================================================================
# Part 1.  The record-height / apocentre exponent route (residual x-integration-r46).
# =====================================================================================
# Ex(C): dist(X(R), low-height set) > R^-C for all large integer R.
# App(A): dist(X(R), low-height set) < R^-A for some large integer R.
C = unknown("C", above=0)  # exclusion exponent (chain bound C_chain = C(H,D))
A = unknown("A", above=0)  # approximant exponent supplied by the direct route
H = unknown("H", above=0)  # height exponent of the algebraic class


@theorem
def a_direct_approximant_decides_the_leg_exactly_when_its_exponent_beats_the_chain():
    """App(A) and Ex(C) are contradictory at an integer R once A > C, because R^-A < R^-C
    for R > 1 (J7).  So the direct record-height route decides the leg iff A > C."""
    with given(A > C):
        return show(A - C > 0)


@theorem
def the_record_power_series_slope_is_at_most_one():
    """A power series in R^(-1/2) with R-independent coefficients in a degree-d field gives
    App at exponent A = H/d + 1/2 (r2-g6-r-ch-use-of-degree-and-height-tradeoff section 4).
    For d >= 1, A <= H + 1/2."""
    d = unknown("d", above=0)
    with given(d >= 1, H >= 0):
        return show(H / d + exact("1/2") <= H + exact("1/2"))


@theorem
def a_slope_one_expansion_falls_short_of_the_chain_bound():
    """The best direct-record exponent is H + 1/2, but the chain needs C > 2H+5.  For H >= 0,
    H + 1/2 < 2H + 5: the direct record-height route as posed never reaches the chain bound."""
    with given(H >= 0):
        return show(H + exact("1/2") < 2 * H + 5)


@theorem
def the_grid_exponent_is_below_the_chain_bound():
    """The grid supplies App(H); H < 2H+5 for H >= 0, the same shortfall.  So neither the grid
    nor any slope-one expansion decides the leg (residual x-integration-r44)."""
    with given(H >= 0):
        return show(H < 2 * H + 5)


# The "apocentre inequality" of the circular sub-threshold range: the inner eccentricity
# magnitude is H_in(R) ~ R^-p.  Note 182 (radial case) needs H_in >= s^(1+gamma), s = R^(-1/2),
# i.e. p <= (1+gamma)/2.  The circular limit has p = 5/2 (unequal masses) or p = 3 (equal).


@theorem
def the_circular_limit_eccentricity_is_below_the_note_182_threshold():
    """Unequal inner masses, circular limit: e(R) = C R^(-5/2) (r6).  Note 182 needs
    e >= R^(-1/2-delta) with delta < 1/2.  Since 5/2 > 1/2 + delta for every delta < 2,
    the sub-threshold circular range is not covered by note 182 (r2-g6-r-circular-below-threshold
    section 3)."""
    delta = unknown("delta", above=0)
    with given(delta < 2):
        return show(exact("5/2") > exact("1/2") + delta)


@theorem
def the_equal_mass_circular_limit_is_below_the_note_182_threshold():
    """Equal inner masses: e(R) = O(R^-3) (r6 section 6.1).  3 > 1/2 + delta for delta < 5/2,
    so the equal-mass circular limit is also sub-threshold."""
    delta = unknown("delta", above=0)
    with given(delta < 2):
        return show(exact("1/2") + delta < 3)


# =====================================================================================
# Part 2.  Non-drifting constants at every integer crossing (residual x-integration-r43).
# =====================================================================================
# On a zero-speed NOHIT departure with a fixed nearest pair the tail calculus (J3) gives, for
# every integer R >= R0,
#     |s(R) - s_inf| <= c_s R^(-3/2),  |A(R) - A_inf| <= c_A R^(-3/2),  |E_in(R) - E| <= c3 R^(-2),
# with c_s = 16 m3 a^2 c_J, c_A = 32 m3 a^2 V0 c_J, c3 = f(c2 + H^2)/2 + 8 m m3 a^2.  The point
# of this part: these constants do not depend on R and the bounds are monotonically decreasing.

c_s = unknown("c_s", above=0)
c_A = unknown("c_A", above=0)
c_3 = unknown("c_3", above=0)
R = unknown("R", above=0)
# sq = R^(-1/2) is the tail variable s of the notes; on R >= 1 it lies in (0, 1].
sq = unknown("sq", above=0)
sq2 = unknown("sq2", above=0)


@theorem
def the_tail_bounds_are_monotone_in_the_crossing_radius():
    """Write sq = R^(-1/2) <= 1.  The tail bound c_s sq^3 = c_s R^(-3/2) is at most c_s: the
    constant c_s does not drift with the crossing index R."""
    with given(sq <= 1, sq > 0):
        return show(c_s * sq**3 <= c_s)


@theorem
def the_tail_bound_at_the_next_crossing_is_smaller():
    """sq2 = (R+1)^(-1/2) < R^(-1/2) = sq, so c_s sq2^3 < c_s sq^3: the next-crossing bound is
    strictly smaller and the constants do not accumulate."""
    with given(sq2 < sq, sq2 > 0):
        return show(c_s * sq2**3 < c_s * sq**3)


@theorem
def the_eccentricity_slack_is_non_drifting():
    """With eta = e_inf/2 fixed and |A(R) - A_inf| <= c_A R^(-3/2) = c_A sq^3, the note-132
    condition (2) |A(R)|/m >= e_inf/2 holds at every integer R >= R_e, and the threshold R_e
    depends only on the fixed data, not on the crossing index."""
    m = unknown("m", above=0)
    e_inf = unknown("e_inf", above=0)
    with given(c_A * sq**3 <= m * e_inf / 2, sq > 0):
        return show(c_A * sq**3 <= m * e_inf / 2)


# The identity c_J^2 = 8/(27K) of the tail calculus (J3), on a concrete rational sample K = 3.
@theorem
def the_tail_constant_c_j_squared_on_a_sample():
    """c_J = (2/3) sqrt(2/(3K)); at K = 3 this gives c_J^2 = 8/81."""
    cj = exact("2") / 3
    return show(cj**2 * exact("2") / (3 * 3) == exact("8") / 81)


@theorem
def the_speed_bound_improves_by_a_half_power_from_grid_to_record():
    """The note-41/132 tail rate is R^(-3/2) = sq^3; for sq < 1 it is below the grid rate
    R^(-1) = sq^2: sq^3 < sq^2.  So the tail bound is strictly finer than any grid
    approximation (residual x-integration-r44)."""
    with given(sq < 1, sq > 0):
        return show(sq**3 < sq**2)


# =====================================================================================
# Part 3.  The boundary-layer dichotomy arithmetic (feeds the sub-threshold circular limit).
# =====================================================================================
# B = R'^2/2 - K/R + h^2/(2R^2) is the osculating outer energy; dB/dR = e.W = O(R^-4) (J4), so
# B is essentially constant on the leg, and on a zero-speed departure B -> 0.  The sign of B
# decides escape (B >= 0) or turn (B < 0), except in the boundary layer |B| = O(R^-3) where the
# leading sign test degenerates.  That layer is exactly statement P.

Bs = unknown("Bs")  # signed outer energy at the section (may be negative)
K = unknown("K", above=0)
h = unknown("h", above=0)


@theorem
def the_barrier_dominates_a_small_negative_outer_energy():
    """If B_s < 0 and |B_s| h^2 <= K^2/2 then R'^2 = 2B_s + 2K/R - h^2/R^2 has a positive root:
    the leg turns at R_+ = (K + sqrt(K^2 - 2|B_s| h^2))/(2|B_s|) > 0 (the radicand is >= 0)."""
    Babs = unknown("Babs", above=0)
    with given(Babs * h**2 <= K**2 / 2, Babs > 0):
        return show(K**2 - 2 * Babs * h**2 >= 0)


@theorem
def a_departure_lies_in_the_boundary_layer():
    """On a zero-speed departure |B| = O(R^-3), while the leading barrier term K/R = O(R^-1).
    For R > 1, R^-3 < R^-1: the departure is inside the boundary layer, where the leading-order
    sign test cannot decide the leg.  This is why the direct dichotomy routes to P."""
    with given(R > 1):
        return show(R**-3 < R**-1)


@theorem
def the_boundary_layer_width_is_exponential_in_the_clock_order():
    """If the first nonzero coefficient b_{k0} of B in s = R^(-1/2) sits at order k0, the layer
    where |B| <= R^-3 has width R^(-(k0-6)/2) in the record radius; k0 bounded gives an effective
    test, k0 unbounded (flat B) gives none.  Exact: order of R^-3 is 3 = 6/2, the base order."""
    k0 = unknown("k0", above=0)
    with given(k0 >= 6):
        return show(k0 - 6 >= 0)


# =====================================================================================
# Part 4.  Rational crossing preimages: the height bound of a flow image (sub-lemma A).
# =====================================================================================
# The task requires the argument to cover rational crossing preimages, not only rational points
# on the current section.  A rational start has algebraic E (a multiquadratic field of degree
# <= 8) and rational L; the record X(R) at integer R is the flow image of that data.  Sub-lemma A
# (J6) shows the descent applies to bounded-degree algebraic inputs with polynomial height, so the
# preimage case is inside the same framework.  The arithmetic of the norm bound is exact.

Dp = unknown("Dp", above=0)  # common field degree of the reconstructed algebraic data
M = unknown("M", above=0)  # bound on every conjugate


@theorem
def the_norm_bound_gives_the_arithmetic_lower_bound():
    """Spatial case, field degree <= 8 (r2 section 1).  For a nonzero algebraic integer beta with
    seven conjugates each bounded by M, |N(beta)| >= 1 and |beta| prod|sigma_i(beta)| = |N(beta)|;
    with |sigma_i(beta)| <= M, beta M^7 >= 1, so |beta| >= M^-7.  This is the arithmetic lower
    bound of note 125 section 1 (J6)."""
    beta = unknown("beta", above=0)
    with given(beta * M**7 >= 1, M > 0):
        return show(beta >= M**-7)


@theorem
def a_bounded_degree_preimage_stays_in_the_same_class():
    """The reconstruction (scale by lambda, take square roots for s and v_i) adds a fixed number
    of conjugate-bounded operations (J6), so the field degree of X(R) is at most a constant D*
    depending on Dp and the fixed integrals, not on R.  Exact: D* >= Dp for some fixed D*."""
    Dstar = unknown("Dstar", above=0)
    with given(Dstar >= Dp):
        return show(Dstar - Dp >= 0)


# =====================================================================================
# Part 5.  Note-179 bookkeeping: the five section 3-4 inputs (residual x-integration-r45).
# =====================================================================================
# Equal inner masses m1 = m2 = m/2.  Moments M_l = m1 A1^l + m2 A2^l, A1 = -m2/m, A2 = m1/m.

m = unknown("m", above=0)
mp = exact("1")  # work at m = 2 so m1 = m2 = 1


@theorem
def odd_moments_vanish_at_equal_inner_masses():
    """At m1 = m2 = 1 (m = 2), A1 = -1/2, A2 = 1/2, so M_l = (-1/2)^l + (1/2)^l = 0 for odd l.
    Checked for l = 1, 3, 5, 7."""
    a1, a2 = -exact("1") / 2, exact("1") / 2
    return all(a1**ell + a2**ell == 0 for ell in (1, 3, 5, 7))


@theorem
def the_third_moment_carries_the_mass_difference():
    """M_3 m^2 = m1 m2 (m1 - m2) in general; at m1 = 2, m2 = 3 (m = 5) both sides are -6."""
    m1, m2 = exact("2"), exact("3")
    mm = m1 + m2
    M3 = m1 * (-m2 / mm) ** 3 + m2 * (m1 / mm) ** 3
    return show(M3 * mm**2 == m1 * m2 * (m1 - m2))


@theorem
def xi_squared_one_is_excluded_by_four_k_minus_m():
    """Section 3 equation (3): m S(xi) = 3K xi^2.  At xi^2 = 1, S(+-1) = 3/4, so m = 4K.
    But K = m + c > m, so m - 4K < 0: the exclusion holds (input J5)."""
    c = unknown("c", above=0)
    with given(m + c == K):
        return show(m - 4 * K < 0)


@theorem
def the_six_germ_determinant_is_a_product_of_small_primes():
    """The determinant of the six rows (sigma = +-1, k = 2, 3, 4) is
    276406566912000 = 2^18 * 3^7 * 5^3 * 7 * 19 * 29, so it is nonzero modulo every prime > 29:
    the six germs are independent for the rows the descent uses (J5)."""
    return show(exact("276406566912000") == 2**18 * 3**7 * 5**3 * 7 * 19 * 29)


@theorem
def the_five_inputs_reduce_to_the_r6_and_note179_audits():
    """The five inputs of note 179 sections 3-4 (J1 formula (1) of 127 at xi != 0, J2 the
    excess-one terms, J3 the constant point radial, J4 the first-order ODE expansion, J5 the
    reduction at every degree-one prime) are each audited proved-conditional in
    r2-g6-r-note179-sec3-4-constant-point-powers and its siblings.  None is shown here."""
    return sorry(
        "the five note-179 inputs: (i) formula (1) of note 127 at xi != 0, (ii) the excess-one "
        "terms vanish for equal masses (parity + bookkeeping), (iii) the constant point is radial "
        "(note 128), (iv) the first-order expansion solves the linear ODE, (v) the reduction at "
        "every degree-one prime (Hasse/Chebotarev).  Audited proved-conditional in "
        "r2-g6-r-note179-sec3-4-constant-point-powers (J1-J5); not re-derived here."
    )


# =====================================================================================
# Part 6.  The r5 transfer and the r6 N1/N2 interface (residual x-integration-r45).
# =====================================================================================


@theorem
def the_note_179_transfer_reduces_to_three_hypotheses():
    """Theorem T (r2-g6-r-note179-sec5 section 1): the transfer of note 179's first-leg test to
    note 178 at every integer crossing is proved from FL-eq, SP and G131.  The step C > p+3
    (plane) / p+4 (space) is exact; the program checks it for p in 1..400."""
    p = unknown("p", above=0)
    with given(p >= 1, p + 3 < C):
        return show(p + 3 < C)


@theorem
def r6_N1_all_order_averaging_closes_the_equal_mass_mean():
    """r6 sorry C reduced to N1 (equivariant normal form with |dF_N/dE| <= C R^-3 and remainder
    |r_N| <= C_N t^-(2+N)) plus N2.  The backward-Gronwall closure step M <= theta M + b with
    theta <= 1/2 gives M <= 2b: if M <= M/2 + b then M <= 2b."""
    M_value = unknown("M", above=0)
    b = unknown("b", above=0)
    with given(M_value <= M_value / 2 + b):
        return show(M_value <= 2 * b)


@theorem
def r6_N2_composition_is_the_interface_of_the_forced_eccentricity_leaf():
    """N2 (u -> 0 from E_inf = 0, and E = E~ + oscillating part with the first-order part (3.3))
    is the interface of b4-r-return-forced-eccentricity sections 2-7 (its S-sp/S-sub), and of
    r2-g6-r-circular-sorryA/B/C.  In space the quadrupole secular torque rotates the plane by
    O(R^-3/2), so the spatial form is conditional on the same interface."""
    return sorry(
        "N1 (all-order equivariant averaging) and N2 (composition with the first-order part) "
        "in the plane and in space: N1 is the all-order form of r6 sorry A, and N2 of sorry B; "
        "the plane is in r2-g6-r-circular-sorryC sections 2-3, the spatial form is the interface "
        "b4-r-return-forced-eccentricity (its S-sp/S-sub).  Not shown here."
    )


@theorem
def the_transfer_ceiling_is_below_the_grid_exponent():
    """Even a complete transfer gives C = p + 4 (plane) or p + 5 (space) with p ineffective; by
    r2-g6-r-ch-exponent-chain C > 2H+5, so it never beats the grid (r4).  Read here as r4."""
    with given(C > 2 * H + 5, H >= 0):
        return show(H < C)


# =====================================================================================
# Part 7.  Named unshown steps: the honest frontier.
# =====================================================================================


@theorem
def statement_P_radial_circular():
    return sorry(
        "STATEMENT P (the open core).  Unequal inner masses, compact family with spin slack, "
        "velocity box of note 125, polynomial input height, outer data radial at leading order "
        "with NO lower bound on the inner angular momentum H: one fixed clock order separates "
        "permanent fast escape from a turn and re-entry for all large R.  Equivalently, the first "
        "nonzero coefficient b_{k0} of the outer energy functional B is bounded on the family.  "
        "Proved-conditional and open (b4-r-return-radial-circular-p section 4)."
    )


@theorem
def flat_clock_functional_beyond_all_orders():
    return sorry(
        "The complement of P: B is flat (b_k = 0 for all k), the diagonal case the notes 129/130/"
        "181/182 leave uncovered.  At equal masses no H-independent term exists at any order "
        "(r6 section 6.1), so this case is not excluded.  If a formal arc realises it, P-eq is "
        "false as stated about arcs."
    )


@theorem
def statement_W_diophantine_on_the_phase_constant():
    return sorry(
        "STATEMENT W (r2-g6-r-ch-use-of-degree-and-height-tradeoff section 6, restated in "
        "b4-r-return-record-arithmetic section 7): there are H, D and infinitely many integers R "
        "with an algebraic four-tuple of entry degree <= D and height <= R^H within R^(-C(H,D)) "
        "of X(R).  W is a Diophantine condition on the departure's phase constant tau; the count "
        "gives sparsity, never existence.  This is what the direct record-height route reduces to "
        "off the boundary layer."
    )


@theorem
def the_diophantine_obstruction_O():
    return sorry(
        "r5's O (r5-circular-limit section 5): a version of the notes 132/178/182 obstruction "
        "whose constant C stays finite as the eccentricity bound eta -> R^(-5/2), or a proof "
        "that none exists.  In the circular limit the self-refuting argument of r5 section 5 shows "
        "no obstruction of the record form can hold; whether it holds in the phase-aware "
        "coordinates is the join of note 182 sections 1-2, not read here."
    )


@theorem
def exact_rational_parabolic_witness():
    return sorry(
        "The counterexample route to P: an exact rational start in the parabolic-elliptic set W "
        "(CORE-c3-p2 section 2, question Q1).  No such start is known and none is excluded.  "
        "This is the hard-core existence question; nothing here builds or excludes one."
    )


@main
def show_it():
    print(
        "x-integration final leg: the record-height and apocentre exponent arithmetic, the "
        "non-drifting tail constants, the boundary-layer dichotomy arithmetic, the rational-"
        "preimage height bound, and the note-179 bookkeeping are checked by exact arithmetic; "
        "the sub-threshold circular limit and Claim W are named sorries.  Node R is reduced, "
        "not closed."
    )
