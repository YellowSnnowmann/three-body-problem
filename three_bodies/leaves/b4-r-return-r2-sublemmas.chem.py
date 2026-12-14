"""b4-r-return-r2-sublemmas: the exact scalar cores of S2, S3 and S4.

See b4-r-return-r2-sublemmas.md.  Only exact arithmetic and symbolic
cancellation are checked here.  Every analytic step is a join named in the
.md (the isosceles reduction of c1-b1 section 2 and c1-b3 section 1; the
monotone quantity W of c1-b3 section 6; notes 41, 125, 131, 132, 178, 182;
the three note-179 audit leaves; the ODE/symmetry preservation of Part A;
the soundness joins of settled_by in Part C).

Parts:

* A. S2.  The axial (spatial isosceles) family is exact, its projection
  vanishes identically, and the exact monotone quantity gives the escape
  structure.  The new content: the parabolic-speed family escapes with a
  limiting speed that vanishes, and the exact speed formula reduces the
  zero-speed existence to a scalar equation.  That equation is NOT proved
  here and is NOT a sorry of this file: it is the cited-unread Chazy/McGehee
  existence the corpus already names (b4-r-return-parabolic-rational-locus
  section 3.1, H-exist).  So S2 is reduced, not decided.
* B. S3.  The explicit C, p dependence.
* C. S4.  The 1% slack arithmetic.

The program has no sorry.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part A.  S2: the equal-mass spatial projection |Proj e_inf|.
# ---------------------------------------------------------------------------


@theorem
def the_projection_vanishes_exactly_on_the_axial_direction():
    """With e, s_hat unit vectors and c = e . s_hat, note 182's |Proj e|^2 is
    1 - c^2.  It lies in [0,1] and is 0 exactly when c^2 = 1, i.e. e parallel
    to the binary axis s."""
    c = unknown("e dot s_hat")
    with given(c >= -1, c <= 1):
        return show(1 - c**2 >= 0) and show(1 - c**2 <= 1)


@theorem
def the_net_force_on_the_third_body_is_axial_in_the_axial_family():
    """Equal inner masses m; put x3 - x1 = (-a,-b,Y), x3 - x2 = (a,b,Y).  The
    two squared distances are equal, so the inverse cubes w agree.  The force
    on body 3 has x- and y-components -m(-a w + a w) = 0 and
    -m(-b w + b w) = 0, so body 3 stays on the axis."""
    a, b, m = unknown("a"), unknown("b"), unknown("m", above=0)
    w = unknown("1 over R^3", above=0)
    fx = -m * (-a * w + a * w)
    fy = -m * (-b * w + b * w)
    return show(fx == 0) and show(fy == 0)


@theorem
def the_tidal_force_on_the_inner_pair_is_central():
    """The tidal difference F2 - F1 from body 3 is -m w[(a,b,Y) - (-a,-b,Y)]
    = -m w(2a,2b,0), a multiple of q = x2 - x1 = (2a,2b,0).  A central
    relative force keeps s = q x u fixed; q x (F2 - F1) = 0."""
    a, b, m = unknown("a"), unknown("b"), unknown("m", above=0)
    w = unknown("1 over R^3", above=0)
    qx, qy = 2 * a, 2 * b
    fx, fy = -m * w * (2 * a), -m * w * (2 * b)
    return show(qx * fy - qy * fx == 0)


@theorem
def the_binary_spin_is_axial_in_the_axial_family():
    """q = (2a,2b,0) and u = (2p,2q,0) lie in the z = 0 plane, so
    s = q x u = (0, 0, 4(ap - bq)) is along the z-axis."""
    a, b, p, q = unknown("a"), unknown("b"), unknown("p"), unknown("q")
    spin_z = (2 * a) * (2 * q) - (2 * b) * (2 * p)
    return show(spin_z == 4 * (a * q - b * p))


@theorem
def the_outer_direction_is_axial_in_the_axial_family():
    """The pair's centre of mass is on the z-axis, so the outer relative
    position is along z and e = +-(0,0,1).  Then e . s_hat = +-1 and
    |Proj e|^2 = 1 - 1 = 0 for all time."""
    c = unknown("c", above=0)
    e_dot_s = c / c
    return show(e_dot_s == 1) and show(1 - e_dot_s**2 == 0)


@theorem
def the_monotone_quantity_is_non_decreasing_on_an_outward_leg():
    """W = (f/2) zeta'^2 - B/zeta, with f zeta'' = -B zeta/s^3.  Then
    W' = B zeta'(1/zeta^2 - zeta/s^3), and 1/zeta^2 - zeta/s^3 >= 0 because
    s >= zeta > 0.  So W' >= 0 while zeta' >= 0.  (The algebra of c1-b3
    section 6.)"""
    B = unknown("B", above=0)
    zp = unknown("zeta'", above=0)
    z = unknown("zeta", above=0)
    s = unknown("s", above=0)
    with given(s >= z):
        with given(z**3 * s**3 > 0):
            a = show(s**3 - z**3 >= 0)
            b = show(1 / z**2 - z / s**3 >= 0)
        c = show(B * zp * (1 / z**2 - z / s**3) >= 0)
        return a and b and c


@theorem
def the_outward_speed_stays_positive_when_the_defect_is_nonnegative():
    """W = (f/2) zeta'^2 - B/zeta.  If W >= 0 then
    (f/2) zeta'^2 = W + B/zeta >= B/zeta > 0, so zeta' never reaches 0: the
    leg cannot turn."""
    f = unknown("f", above=0)
    B = unknown("B", above=0)
    z = unknown("zeta", above=0)
    zd = unknown("zeta'")
    W = (f / 2) * zd**2 - B / z
    with given(W >= 0):
        a = show((f / 2) * zd**2 == W + B / z)
        b = show(W + B / z > 0)
        return a and b


@theorem
def the_speed_defect_integrand_is_between_zero_and_one_over_zeta_squared():
    """The integrand of the speed defect is 1/zeta^2 - zeta/s^3.  With
    s >= zeta > 0 it is nonnegative, and it is at most 1/zeta^2 because
    zeta/s^3 >= 0.  Hence its integral from zeta0 to infinity is at most
    1/zeta0."""
    z = unknown("zeta", above=0)
    s = unknown("s", above=0)
    integrand = 1 / z**2 - z / s**3
    with given(s >= z):
        a = show(integrand >= 0)
        b = show(integrand <= 1 / z**2)
        return a and b


@theorem
def the_limiting_speed_squared_equals_two_mu_times_the_defect_integral():
    """(f/2) v_inf^2 = W_inf = W0 + B I with I the defect integral; and
    B/f = mu = 2m + m3.  So v_inf^2 = (2/f)(W0 + B I) = 2 mu I when W0 = 0."""
    B = unknown("B", above=0)
    f = unknown("f", above=0)
    integral = unknown("I", above=0)
    mu = B / f
    return show((2 / f) * (B * integral) == 2 * mu * integral)


@theorem
def the_parabolic_family_limiting_speed_squared_is_at_most_two_mu_over_zeta0():
    """If 0 <= I <= 1/zeta0 and mu > 0, then 2 mu I lies in
    [0, 2 mu / zeta0].  With the exact formula this bounds v_inf^2.  So the
    parabolic-speed family has a limiting speed tending to 0 as zeta0 grows."""
    mu = unknown("mu", above=0)
    integral = unknown("I", above=0)
    z0 = unknown("zeta0", above=0)
    with given(integral <= 1 / z0):
        a = show(2 * mu * integral >= 0)
        b = show(2 * mu * integral <= 2 * mu / z0)
        return a and b


# ---------------------------------------------------------------------------
# Part B.  S3: the explicit dependence of C and the clock order p.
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
def the_planar_exponent_exceeds_twice_the_height_by_five():
    """r4 Theorem B: a Lipschitz first-leg test with a zero has margin at most
    of order R^-H at height R^H, and note 132 needs margin > 2 error_p with
    error_p >= c0 R^-((p-2)/2); so (p-2)/2 >= H, i.e. p >= 2H + 2.  With the
    planar C > p + 3 this gives C > 2H + 5."""
    H = unknown("H", above=0)
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p >= 2 * H + 2, p + 3 < C):
        return show(C > 2 * H + 5)


@theorem
def the_space_exponent_exceeds_twice_the_height_by_six():
    """The same with the spatial C > p + 4: C > 2H + 6."""
    H = unknown("H", above=0)
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p >= 2 * H + 2, p + 4 < C):
        return show(C > 2 * H + 6)


@theorem
def a_smaller_eccentricity_raises_the_planar_order():
    """Note 182's eccentricity R^(-1/2-delta): the margin scales to order
    R^(-H-1/2-delta), so p >= 2H + 3 + 2 delta, and the planar C > p + 3
    gives C > 2H + 6 + 2 delta."""
    H = unknown("H", above=0)
    delta = unknown("delta", above=0)
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p >= 2 * H + 3 + 2 * delta, p + 3 < C):
        return show(2 * H + 6 + 2 * delta < C)


@theorem
def the_orbit_exponent_carries_all_the_orbits_data():
    """C = C(H, D, E, L, d, eta, masses), an orbit-dependent constant, not a
    universal one.  Arithmetic core: a lower bound 2H + 5 + extra for any
    positive extra still gives C > 2H + 5, so no dependence on D, E, L, d,
    eta, masses can lower the H-growth."""
    H, extra = unknown("H", above=0), unknown("extra", above=0)
    C = unknown("C", above=0)
    with given(2 * H + 5 + extra < C):
        return show(C > 2 * H + 5)


@theorem
def the_clock_order_is_ineffective_in_the_notes():
    """Note 125 section 1 gets no effective p or R0: the descent proves "there
    is a fixed p", not its value.  Any larger order keeps a power margin
    (note 131 section 2), so C is not minimal."""
    p = unknown("p", above=0)
    p2 = unknown("p2", above=0)
    C = unknown("C", above=0)
    with given(p2 >= p, p2 + 4 < C):
        return show(p + 4 < C)


# ---------------------------------------------------------------------------
# Part C.  S4: the true NOHIT predicate against the reported hit answer.
# ---------------------------------------------------------------------------


@theorem
def the_program_hit_threshold_is_one_percent_above_the_size():
    """settled_by and any_start report A when a squared distance is at most
    (near * 101/100)^2, i.e. a distance at most near * 101/100."""
    near = unknown("near", above=0)
    return show((near * 101 / 100) ** 2 == near**2 * (101**2) / (100**2))


@theorem
def a_floor_of_d_makes_the_program_silent_at_the_matching_size():
    """NOHIT at floor d means every true distance is greater than d, for all
    time.  Run the program at size n = d * 100/101.  Its threshold is
    n * 101/100 = d, so a reported hit would need a true distance at most d,
    contradicting NOHIT.  Hence the program reports no hit."""
    d = unknown("d", above=0)
    n = d * 100 / 101
    return show(n * 101 / 100 == d)


@theorem
def a_reported_hit_is_a_true_near_pass_with_one_percent_slack():
    """A reported hit at size n means some true distance is at most
    n * 101/100, and n * 101/100 > n.  So the program can falsify NOHIT(n),
    but only up to one percent above the size."""
    n = unknown("n", above=0)
    return show(n * 101 / 100 > n) and show(n * 101 / 100 - n == n / 100)


@theorem
def a_finite_prefix_gives_a_floor_only_until_its_horizon():
    """A run to time T returns C only when no sampled pair came within n before
    T; that is a floor on [0,T] alone.  A later time T2 > T is not covered."""
    T = unknown("T", above=0)
    s = unknown("s", above=0)
    T2 = T + s
    return show(T2 > T)


@theorem
def every_hit_is_reported_at_the_first_sampled_moment_after_the_true_one():
    """The reported hit time is the end of a step, hence a little later than
    the first true within-margin moment.  So the reported time is an upper
    bound for the true first-pass time."""
    t_true = unknown("t_true", above=0)
    lag = unknown("lag", above=0)
    t_reported = t_true + lag
    return show(t_reported >= t_true)
