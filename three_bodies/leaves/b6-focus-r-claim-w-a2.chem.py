"""Checks for b6-focus-r-claim-w-a2: Claim (W), the noncircular departure approximant.

Independent attempt 2/3 on the exact child claim-w of node R.  The child asks for
Claim (W): the noncircular departure record X(R) has a real algebraic four-tuple of
entry degree <= D and entry height <= R^H within R^(-C(H,D)) of X(R), for infinitely
many integers R.

The result is a precise blocker, not a proof.  Everything below is exact rational
arithmetic and linear-exponent bookkeeping; no float is used.

What the program checks:

* Part A.  The noncircular departure splits from the circular one, and the
  noncircular limit is a genuine ellipse (e_inf in (0, 1)), so a phase exists.
* Part B.  The boundary case A = C: Claim (W) sits exactly at the exclusion
  exponent, where the strict approximant and the strict exclusion both fail at the
  single radius.  The strict approximant is what contradicts the exclusion; the
  weak form (distance <= R^-C) is strictly weaker.
* Part C.  The exponent arithmetic.  The chain exclusion is above the height
  (2H + 5 > H), the grid and any slope-one expansion stay below the chain, and the
  degree-D count threshold (D + 1)H + 1 is settled exactly when C exceeds it.  At
  D = 1 the chain exponent is always in the settled (summable) regime.
* Part D.  The summability arithmetic behind Borel-Cantelli: the square-reciprocal
  telescoping bound and exact finite partial sums.
* Part E.  Monotonicity of the exclusion in the degree bound, and the no-free-lunch
  core: a strict approximant at the exclusion radius and the exclusion cannot both
  hold at the same radius.

Joins by reading, not checked here, are listed in the markdown header (J1 to J8):
the record X(R) of note 132, its phase form X(R) = Gamma(M(R)) + O(R^-1/2) with
M(R) = n_inf t(R) + tau and tau not a function of the limit data (notes 41, 132,
r1, r2-g6); the count of algebraic numbers of bounded degree and height; and the
Borel-Cantelli step.  No external paper is read.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------
# Part A.  The noncircular departure and its phase.
# ---------------------------------------------------------------------------

e_inf = unknown("e_inf", above=0)  # limiting inner eccentricity |A_inf|/kapppa
v_inf = unknown("v_inf", above=0)  # limiting radial speed on a final outward leg


@theorem
def a_zero_speed_leg_is_noncircular_or_circular():
    """A zero-speed departure has e_inf >= 0, so it is noncircular (e_inf > 0) or
    circular (e_inf = 0), exclusively.  Claim (W) is the noncircular case; the
    circular case (e_inf = 0) is statement P and is outside this child."""
    with given(e_inf >= 0):
        return show(e_inf > 0 or e_inf == 0)


@theorem
def the_noncircular_limit_is_a_genuine_ellipse():
    """r1 part (b) gives e_inf < 1 and e_inf^2 = 1 - 2|E| s_inf^2/(m1 m2 m).
    With 0 < e_inf < 1, 1 - e_inf^2 = (1 - e_inf)(1 + e_inf) > 0: the limiting
    orbit is a genuine ellipse, the phase map is injective, and Gamma' never
    vanishes.  This is exactly the case in which the phase M(R) is defined."""
    e = unknown("e")
    with given(e > 0, e < 1):
        return show(1 - e**2 > 0) and show(1 - e > 0) and show(1 + e > 0)


@theorem
def a_fixed_algebraic_phase_costs_no_height():
    """A point of Gamma at a fixed algebraic phase has entry heights bounded by a
    constant h0 independent of R, so it lies in A_{R^H} for every H >= 0 once
    R^H >= h0.  Checked for H = 0: R^0 = 1, the height-1 algebraics."""
    R = unknown("R", above=0)
    with given(R > 0):
        return show(R**0 == 1)


# ---------------------------------------------------------------------------
# Part B.  The boundary A = C: what Claim (W) exactly contradicts.
# ---------------------------------------------------------------------------

A = unknown("A", above=0)  # approximant exponent a candidate route supplies
C = unknown("C", above=0)  # exclusion exponent of note 132


@theorem
def the_approximant_exponent_reaches_the_exclusion_exactly_at_or_above_it():
    """App(A) is dist < R^-A and Ex(C) is dist > R^-C.  At A >= C, R > 1 gives
    R^-A <= R^-C, so the two conflict.  Checked on the exponents: A >= C iff not
    (A < C).  Claim (W) uses A = C(H,D), the boundary A = C."""
    with given(A >= C):
        return show(not (A < C))


@theorem
def the_boundary_case_a_equal_to_c_conflicts():
    """At A = C the approximant and the exclusion still conflict: the interval
    R^-C < dist < R^-C is empty.  Claim (W) is App at exponent C(H,D), i.e. A = C,
    so (W) contradicts Ex(C) and, if proved, would prove node R."""
    with given(A == C):
        return show(A >= C) and show(not (A < C)) and show(not (A > C))


d = unknown("d")  # a distance
e = unknown("e")  # a radius threshold


@theorem
def a_strict_approximant_is_also_a_weak_one():
    """dist < R^-C implies dist <= R^-C.  So the weak failure of the exclusion is
    implied by the strict approximant: Claim (W) is at least as strong as the
    negation of Ex at the same exponent."""
    with given(d < e):
        return show(d <= e)


@theorem
def the_strict_approximant_forbids_the_exclusion_at_the_same_radius():
    """Ex at a radius is dist > R^-C; App is dist < R^-C.  A strict approximant
    therefore contradicts the exclusion at that same radius: not (dist > R^-C)."""
    with given(d < e):
        return show(not (d > e))


@theorem
def at_the_exact_radius_neither_the_strict_approximant_nor_the_exclusion_holds():
    """If dist = R^-C exactly, then both dist < R^-C and dist > R^-C fail.  This is
    the whole content of the boundary A = C: the weak failure of the exclusion
    (dist <= R^-C) is strictly weaker than Claim (W) at the single boundary radius.
    All cases: strict less, equal, strict greater."""
    with given(d == e):
        return show(not (d < e)) and show(not (d > e)) and show(d <= e)


@theorem
def the_three_radius_cases_are_exhaustive():
    """Every distance is below, equal to, or above the exclusion radius; the
    approximant is the first, the exclusion the third, and the second is the
    boundary that decides neither."""
    if d < e:
        return show(d < e)
    if d == e:
        return show(d == e)
    return show(d > e)


# ---------------------------------------------------------------------------
# Part C.  Exponent arithmetic: grid, slope one, chain, and the count threshold.
# ---------------------------------------------------------------------------

H = unknown("H", above=0)  # height exponent
D = unknown("D", above=0)  # degree bound


@theorem
def the_chain_bound_is_above_the_height():
    """The chain of notes 125/131/132 gives C(H) > 2H + 5 (plane), > 2H + 6
    (space).  In particular C(H) > H for every H >= 0, so the exclusion is about
    distances smaller than the grid distance R^-H."""
    with given(H >= 0):
        return show(2 * H + 5 > H)


@theorem
def the_grid_exponent_never_reaches_the_chain_exclusion():
    """The grid supplies App(H), distance at most (B+1) R^-H.  By Part B it
    conflicts with Ex(C) only if H >= C, i.e. only if H >= 2H + 5, which fails for
    every H >= 0.  So the box never supplies Claim (W)."""
    with given(H >= 0):
        return show(H < 2 * H + 5) and show(not (H >= 2 * H + 5))


@theorem
def any_slope_one_approximant_stays_below_the_chain():
    """An expansion in powers of R^(-1/2) with R-independent algebraic coefficients
    gives at best A = H/d_S + 1/2 <= H + 1/2.  Since H + 1/2 < 2H + 5 <= C, the
    dynamics supplies no approximant at the exclusion exponent."""
    A_one = unknown("A_one", above=0)
    with given(A_one <= H + Frac(1, 2), H >= 0):
        return show(A_one < 2 * H + 5)


@theorem
def the_degree_bound_raises_the_count_threshold():
    """The count of algebraic numbers of degree <= D and entry height <= N grows
    like N^(D+1), so the degree-D count threshold is (D+1)H + 1 at height R^H.
    For D >= 1 it is at least the degree-one threshold 2H + 1."""
    with given(D >= 1, H >= 0):
        return show((D + 1) * H + 1 >= 2 * H + 1)


@theorem
def rational_approximants_at_the_chain_exponent_are_a_thin_set():
    """At D = 1 the count threshold is 2H + 1 < 2H + 5 <= C.  So at the chain
    exponent the count is in its settled (summable) regime: for almost every phase
    offset there are only finitely many R with a rational approximant of height
    R^H within R^-C.  Claim (W) at degree one is generically false."""
    with given(H >= 0):
        return show(2 * H + 1 < 2 * H + 5)


@theorem
def the_degree_d_count_is_settled_exactly_above_its_threshold():
    """For fixed H, D the exponent in the bad-set measure bound is (D+1)H - C.
    The geometric-type sum over R converges exactly when (D+1)H - C < -1, i.e.
    C > (D+1)H + 1.  This is a case split: settled above, open at or below."""
    C_d = unknown("C_d", above=0)
    if C_d > (D + 1) * H + 1:
        return show((D + 1) * H - C_d < -1)
    return show((D + 1) * H - C_d >= -1)


@theorem
def the_chain_exponent_is_in_the_settled_regime_at_degree_one():
    """With C > 2H + 5 and H >= 0, the degree-one exponent is 2H - C < -5 < -1.
    This is the exact statement that degree one cannot carry Claim (W)."""
    C_d = unknown("C_d", above=0)
    with given(C_d > 2 * H + 5, H >= 0):
        return show(2 * H - C_d < -1) and show(C_d > 1)


@theorem
def a_uniform_approximant_at_the_exclusion_exponent_would_refute_the_exclusion():
    """If every X in the box had a point of A_{R^H} within R^-C, then Ex(C) would be
    false at every X.  The core is the pincer: dist < e and dist > e cannot both
    hold.  So note 132's exclusion and a box-uniform Claim (W) cannot coexist at
    the same (H, D); at least one of them fails."""
    with given(d < e):
        return show(not (d > e))


# ---------------------------------------------------------------------------
# Part D.  Summability: the Borel-Cantelli threshold arithmetic.
# ---------------------------------------------------------------------------

R = unknown("R", above=0)


@theorem
def the_square_reciprocal_is_at_most_the_telescoping_term():
    """For R >= 2, 1/R^2 <= 1/(R(R-1)); summing gives a telescoping bound.  This is
    the elementary convergence check behind the count, s > 1."""
    with given(R >= 2):
        return show(1 / R**2 <= 1 / (R * (R - 1))) and show(R * (R - 1) <= R * R)


@theorem
def the_first_thirty_partial_sums_of_the_square_reciprocals_stay_below_two():
    """sum_{R=1}^N 1/R^2 < 2 for N = 1, ..., 30, exact.  The telescoping bound
    1 + sum_{R=2}^N 1/(R(R-1)) = 2 - 1/N < 2 makes it true for every N; here it is
    checked exactly on the first thirty.  This is a convergence sanity check, not a
    proof of Borel-Cantelli."""
    return all(sum((Frac(1, n * n) for n in range(1, N + 1)), Frac(0)) < 2 for N in range(1, 31))


@theorem
def the_shrinking_target_has_a_finite_expected_hit_count():
    """For C > 1 the total target measure sum_R R^-C is finite: the exponent is
    below -1.  Borel-Cantelli then gives, for almost every free phase, only
    finitely many hits.  Checked as the exponent inequality -(C) < -1."""
    C_s = unknown("C_s", above=0)
    with given(C_s > 1):
        return show(-C_s < -1)


# ---------------------------------------------------------------------------
# Part E.  Monotonicity in the degree bound, and the fixed-point route.
# ---------------------------------------------------------------------------


@theorem
def the_exclusion_is_monotone_in_the_degree_bound():
    """A_{N}(D-1) is a subset of A_{N}(D), so the distance to the larger set is at
    most the distance to the smaller: a <= b.  If the distance a to A_N(D) already
    exceeds R^-C, then the distance b to A_N(D-1) also exceeds it.  Hence a longer
    degree bound makes the exclusion harder to prove, never easier."""
    a_small = unknown("dist_to_larger_set")
    b_large = unknown("dist_to_smaller_set")
    with given(a_small <= b_large, a_small > e):
        return show(b_large > e)


@theorem
def a_fixed_algebraic_point_route_still_needs_a_summable_phase_target():
    """Even choosing one fixed algebraic point of Gamma (height O(1), any H >= 0),
    Claim (W) needs the phase M(R) within R^-C of a fixed phase for infinitely many
    R.  Since C > 2H + 5 >= 5 > 1, the target sequence R^-C is summable, so this
    fixed-point route is also generically finite.  Checked: C > 1."""
    C_f = unknown("C_f", above=0)
    with given(C_f > 2 * H + 5, H >= 0):
        return show(C_f > 1) and show(-C_f < -1)


# ---------------------------------------------------------------------------
# Main.
# ---------------------------------------------------------------------------


@main
def show_it():
    print(
        "b6-focus-r-claim-w-a2: Claim (W) of node R, the noncircular departure approximant. "
        "The child is the route target, not a smaller arithmetic step.  The boundary A = C is "
        "identified: the strict approximant contradicts the exclusion, while the weak form "
        "(distance <= R^-C) is strictly weaker at equality.  The exponent arithmetic is exact: "
        "the chain gives C > 2H+5 > H, the grid and slope-one expansions never reach C, and the "
        "degree-D count threshold is (D+1)H+1, settled for C > (D+1)H+1.  At degree one "
        "2H+1 < 2H+5 <= C, so Claim (W) at D=1 is a thin set, generically false.  The precise "
        "blocker is the Diophantine property of the departure phase constant tau; no route "
        "supplies it, and a box-uniform approximant at C would refute note 132.  Not proved."
    )
