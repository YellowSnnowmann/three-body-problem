"""b4-r-return-later-crossing-joins: the exact scalar cores.

See b4-r-return-later-crossing-joins.md.  Only the exact arithmetic and the
symbolic cancellations are checked here.  Everything analytic is a join named
in the .md (notes 41, 125, 131, 132, 178, 179, 182; the three note-179 audit
leaves r2-g6-r-note179-sec{1-2,3-4,5}; the ODE/symmetry preservation of Part A;
the soundness joins of settled_by in Part B).

Result: `uv run chemlean` and `--sorries` both report "ok", no `sorry`.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part A.  S2: the equal-mass spatial projection |Proj e_inf|.
# ---------------------------------------------------------------------------


@theorem
def the_projection_vanishes_exactly_on_the_axial_direction():
    """With e, s_hat unit vectors and c = e . s_hat, note 182's |Proj e|^2 is
    1 - c^2.  It lies in [0,1] and is 0 exactly when c^2 = 1, i.e. e parallel
    to the binary axis.  (Same identity as b4-a-admission §1.4.)"""
    c = unknown("e dot s_hat")
    with given(c >= -1, c <= 1):
        return show(1 - c**2 >= 0) and show(1 - c**2 <= 1)


@theorem
def the_net_force_on_the_third_body_is_axial_in_the_axial_configuration():
    """Let m1 = m2 = m and put x3 - x1 = (-a,-b,c), x3 - x2 = (a,b,c).  The two
    squared distances are equal, so the two inverse cubes w = 1/|x3-x1|^3 =
    1/|x3-x2|^3 agree.  The force on body 3,
    -m[ (x3-x1)/|x3-x1|^3 + (x3-x2)/|x3-x2|^3 ], then has x- and y-components
    -m(-a w + a w) = 0 and -m(-b w + b w) = 0.  So the third body starts, and
    stays, on the z-axis."""
    a, b, m = unknown("a"), unknown("b"), unknown("m", above=0)
    w = unknown("1 over R^3", above=0)  # equal for the two pairs
    fx = -m * (-a * w + a * w)
    fy = -m * (-b * w + b * w)
    return show(fx == 0) and show(fy == 0)


@theorem
def the_binary_spin_is_axial_in_the_axial_configuration():
    """q = x2 - x1 = (2a,2b,0) and u = q' = (2p,2q,0) lie in the z = 0 plane,
    so s = q x u = (0, 0, 4(ap - bq)) is along the z-axis.  With e along z the
    two are parallel and |Proj e| = 0."""
    a, b, p, q = unknown("a"), unknown("b"), unknown("p"), unknown("q")
    spin_z = (2 * a) * (2 * q) - (2 * b) * (2 * p)
    return show(spin_z == 4 * (a * q - b * p))


@theorem
def the_axial_projection_stays_zero_for_all_time():
    """Under the rotation by pi about the z-axis the axial data is invariant
    (x1 <-> x2, v1 <-> v2, x3 and v3 fixed), so by uniqueness of the flow the
    image is the same motion: x3(t) stays on the z-axis and s(t) stays axial.
    Hence Proj e(t) = 0 for every t, in particular at the parabolic limit.
    (The preservation step is the ODE join of the .md; here only the algebra
    e = +-(0,0,1), s = (0,0,sigma) with sigma != 0 gives c = e . s_hat = +-1.)"""
    sigma = unknown("sigma", above=0)
    s_hat_z = sigma / sigma
    return show(s_hat_z == 1) and show((0 - 0) ** 2 + (0 - 0) ** 2 + (1 - 1) ** 2 == 0)


# ---------------------------------------------------------------------------
# Part B.  S4: the true NOHIT predicate against the reported hit answer.
# ---------------------------------------------------------------------------


@theorem
def the_program_hit_threshold_is_one_percent_above_the_size():
    """settled_by and any_start report A when a squared distance is at most
    (near * 101/100)^2, i.e. a distance at most near * 101/100.  Squaring the
    factor: (101/100)^2 = 10201/10000."""
    near = unknown("near", above=0)
    return show((near * 101 / 100) ** 2 == near**2 * (101**2) / (100**2))


@theorem
def a_floor_of_d_makes_the_program_silent_at_the_matching_size():
    """NOHIT at floor d means every true distance is greater than d, for all
    time.  Run the program at size n = d * 100/101.  Its threshold is
    n * 101/100 = d, so a reported hit would need a true distance at most d,
    contradicting NOHIT.  Hence the program reports no hit.  (d > 0.)"""
    d = unknown("d", above=0)
    n = d * 100 / 101
    return show(n * 101 / 100 == d)


@theorem
def a_reported_hit_is_a_true_near_pass_with_one_percent_slack():
    """A reported hit at size n means some true distance is at most
    n * 101/100, and n * 101/100 > n.  So the program can falsify NOHIT(n),
    but only up to one percent above the size: it is sound, not exact."""
    n = unknown("n", above=0)
    return show(n * 101 / 100 > n) and show(n * 101 / 100 - n == n / 100)


@theorem
def a_finite_prefix_gives_a_floor_only_until_its_horizon():
    """A run to time T returns C only when no sampled pair came within n before
    T; that is a floor on [0,T] alone.  A later time T2 > T is not covered, and
    a timeout returns nothing final.  Arithmetic core: the horizon can be
    enlarged, T2 = T + s with s > 0."""
    T = unknown("T", above=0)
    s = unknown("s", above=0)
    T2 = T + s
    return show(T2 > T)


@theorem
def every_hit_is_reported_at_the_first_sampled_moment_after_the_true_one():
    """The reported hit time is the end of a step, hence a little later than the
    first true within-margin moment (time rounded down by < 2^-64 of itself).
    So the reported time is an upper bound for the true first-pass time.
    Arithmetic core: t_true <= t_reported."""
    t_true = unknown("t_true", above=0)
    lag = unknown("lag", above=0)
    t_reported = t_true + lag
    return show(t_reported >= t_true)


# ---------------------------------------------------------------------------
# Part C.  S3: the explicit dependence of C and the clock order p.
# ---------------------------------------------------------------------------


@theorem
def a_space_exponent_above_p_plus_four_also_exceeds_p_plus_three():
    """Note 178 needs C > p + 4 in space (note 132 needs C > p + 3 in the
    plane).  Since p + 4 > p + 3, any space-valid C also serves the plane."""
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p + 4 < C):
        return show(p + 3 < C)


@theorem
def the_orbit_exponent_exceeds_twice_the_height_by_more_than_five():
    """r4 Theorem B: a Lipschitz first-leg test with a zero has margin at most
    of order R^-H at height R^H, and note 132 needs margin > 2 error_p with
    error_p >= c0 R^-((p-2)/2); so (p-2)/2 >= H, i.e. p >= 2H + 2.  With
    C > p + 4 this gives C > 2H + 5.  This is the explicit H-dependence of C:
    C grows at least linearly in H."""
    H = unknown("H", above=0)
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p >= 2 * H + 2, p + 4 < C):
        return show(C > 2 * H + 5)


@theorem
def a_smaller_eccentricity_raises_the_needed_exponent():
    """Note 182's eccentricity R^(-1/2-delta): the margin scales to order
    R^(-H-1/2-delta), so p >= 2H + 3 + 2 delta, and C > p + 4 gives
    C > 2H + 6 + 2 delta.  A smaller eccentricity raises the order needed."""
    H = unknown("H", above=0)
    delta = unknown("delta", above=0)
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p >= 2 * H + 3 + 2 * delta, p + 4 < C):
        return show(2 * H + 6 + 2 * delta < C)


@theorem
def the_orbit_exponent_carries_all_the_orbits_data():
    """C = C(H, D, E, L, d, eta, masses), an orbit-dependent constant, not a
    universal one: p = p(H, D, masses, E, L, d, eta) through the first-leg
    interface FL-eq, C = max(p + 4, ...) after p, and the spin and comparison
    floors enter p and R0 and the r1 constants c2, c_J, V0, S.  Arithmetic core:
    a lower bound 2H + 5 + extra for any positive extra still gives C > 2H + 5,
    so no dependence on D, E, L, d, eta, masses can lower the H-growth."""
    H, extra = unknown("H", above=0), unknown("extra", above=0)
    C = unknown("C", above=0)
    with given(2 * H + 5 + extra < C):
        return show(C > 2 * H + 5)


@theorem
def the_clock_order_is_ineffective_in_the_notes():
    """Note 125 gets no effective p or R0: the descent proves "there is a fixed
    p", not its value.  So C = C(...) is an existence statement; a smaller
    effective C is open.  Arithmetic core: p can be taken larger, and any
    larger order keeps a power margin (note 131 section 2), so C is not
    minimal."""
    p = unknown("p", above=0)
    p2 = unknown("p2", above=0)
    C = unknown("C", above=0)
    with given(p2 >= p, p2 + 4 < C):
        return show(p + 4 < C)
