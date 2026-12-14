"""Leaf b6-focus-f-f3-a2: an independent audit of child F3 (zero-energy clearance).

Child F3 of parent F: on a rational E = 0 start that is not already a HIT or a
positive-speed ESC, decide clearance. The four named residuals are the attained
future gap m(x) > d, the positive limiting/scattering spin floor, the report join
`conditional_report_is_sound` (with not-ESC), and `no_bounded_orbit_at_zero_energy`
(joining HIT / NOHIT). The full argument, the counterexample search and the
blockers are in b6-focus-f-f3-a2.md.

What this program checks by exact arithmetic (no float is used):

1.  The apsis bound for a bound pair.  At a radial turning point with pair energy
    per reduced mass h = -H < 0 and spin c, the smaller root q- of
    2 H x^2 - 2 g x + c^2 = 0 satisfies c^2/(2 g) <= q- <= c^2/g.  Hence a
    limiting spin c_inf = 0 forces every pericentre to 0 (the hand limit step in
    the .md).  Section 1.
2.  The exact clearance threshold at an apsis: with c^2 = 2 g q- - 2 H q-^2 and
    q- > d, the gap d is below q- exactly when c^2 > 2 g d - 2 H d^2.  Equality is
    the tail tie (section 1).  Section 2.
3.  A counterexample to the *proof step* "HIT(d) has no all-time solution", used in
    the upstream `no_bounded_orbit_at_zero_energy`: the exact rational expanding
    homothetic start of masses 2, 1, 2 has E = 0, its smallest gap is 3, so with
    d = 10 it is HIT(10) at t = 0, yet the homothetic motion lives for all t >= 0
    with a scale s(t) >= 1.  Section 3.
4.  The corrected boundedness algebra: on a bounded configuration every pull term
    is at least m_i m_j / S0, so U >= (sum m_i m_j)/S0 > 0.  With I'' = U at
    E = 0 this rules out a bounded non-colliding motion.  Section 4.
5.  The exact three-dimensional Lagrange configuration with rational places,
    (1,0,0), (0,1,0), (0,0,1): it is a rational non-collinear central
    configuration, so the upstream sentence "the only central configurations with
    rational places are the collinear Euler ones" is false in space.  Its
    kappa = 3/(2 sqrt 2) is irrational, so it yields no rational homothetic start.
    Section 5.

The one named sorry is the open child itself; it is the blocker, not a gap hidden
in the algebra.
"""

from chemlean import *

# ============================================================ 1. The apsis bound
# A bound pair: energy per reduced mass h = -H < 0, spin c, pull g = G(m1 + m2) > 0.
# The apsides solve 2 H x^2 - 2 g x + c^2 = 0.  q- is the smaller root.

H = unknown("H", "", above=0)  # -h, the positive pair energy
g_pair = unknown("g", "", above=0)  # G (m1 + m2)
c_spin = unknown("c", "", above=0)
q_minus = unknown("q minus", "", above=0)


@theorem
def the_smaller_apsis_is_at_least_c_squared_over_two_g():
    """c^2 <= 2 g q- follows from c^2 = 2 g q- - 2 H q-^2 and H q-^2 >= 0."""
    with given(c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2):
        return show(c_spin**2 / (2 * g_pair) <= q_minus)


@theorem
def the_smaller_apsis_is_at_most_c_squared_over_g():
    """q- <= c^2/g follows from q- <= g/(2H) (q- is the smaller apsis)."""
    with given(
        c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2,
        2 * H * q_minus <= g_pair,
    ):
        return show(q_minus <= c_spin**2 / g_pair)


@theorem
def a_zero_spin_limit_puts_the_pericentre_below_d():
    """If q- <= c^2/g and c^2 < g d then q- < d.  So c_inf = 0 forces a hit."""
    d_gap = unknown("d", "", above=0)
    with given(q_minus <= c_spin**2 / g_pair, c_spin**2 < g_pair * d_gap):
        return show(q_minus < d_gap)


@theorem
def a_positive_pericentre_floor_gives_a_positive_spin_floor():
    """If every apsis is at least q0 > 0, then c^2 >= g q0 > 0.  This is the
    positivity half of the limiting spin floor, not the clearance threshold."""
    q0 = unknown("q0", "", above=0)
    with given(q_minus <= c_spin**2 / g_pair, q_minus >= q0):
        return show(c_spin**2 >= g_pair * q0) and show(g_pair * q0 > 0)


# ============================================================ 2. The exact threshold
# At an apsis q- and a proposed distance d: c^2 - (2 g d - 2 H d^2) factors through
# (q- - d) and (g - H (q- + d)).


@theorem
def the_threshold_gap_factors_through_the_apsis():
    """c^2 - 2 g d + 2 H d^2 = 2 (q- - d)(g - H (q- + d)) when c^2 = 2 g q- - 2 H q-^2."""
    d_gap = unknown("d", "", above=0)
    with given(c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2):
        return show(
            c_spin**2 - 2 * g_pair * d_gap + 2 * H * d_gap**2
            == 2 * (q_minus - d_gap) * (g_pair - H * (q_minus + d_gap))
        )


@theorem
def a_gap_below_the_smaller_apsis_is_above_the_threshold():
    """With q- > d, q- <= g/(2H) and the apsis equation: c^2 > 2 g d - 2 H d^2.

    So the strict threshold is sufficient for clearance.  At equality d = q- is the
    tail tie: the pericentres tend to d from above, so every gap is > d and the
    verdict is CLEAR even though the strict inequality fails.  The sharp condition
    is therefore >= on a no-hit branch, and = is the open tie r37.
    """
    d_gap = unknown("d", "", above=0)
    with given(
        c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2,
        2 * H * q_minus <= g_pair,
        q_minus > d_gap,
    ):
        factor = 2 * (q_minus - d_gap) * (g_pair - H * (q_minus + d_gap))
        return show(c_spin**2 > 2 * g_pair * d_gap - 2 * H * d_gap**2, using=[factor >= 0])


# ============================================================ 3. HIT(d) is not a collision
# The upstream join `no_bounded_orbit_at_zero_energy` says "a hit leaves no all-time
# solution".  That is false for HIT(d) with d > 0: a gap at most d is not a collision.
# Exact rational witness: masses 2, 1, 2 at -3, 0, 3 with speeds -1, 0, 1.  It is the
# expanding homothetic Euler orbit (lambda = 1/3 > 0), E = 0, smallest gap 3.  With
# d = 10 it is HIT(10) at t = 0, and the homothetic solution s(t) has s(t) >= 1 for
# every t >= 0, so the motion is defined for all time.


@theorem
def the_proof_step_hit_implies_no_all_time_solution_is_false():
    """An exact rational E = 0 start with HIT(10) at t = 0 and an all-time homothetic
    motion with scale s >= 1.  So HIT(d) does not end the motion."""
    one, two, three = exact("1"), exact("2"), exact("3")
    d_gap = exact("10")
    places = [exact("-3"), exact("0"), exact("3")]
    masses = [two, one, two]
    speeds = [exact("-1"), exact("0"), exact("1")]
    lam = one / three

    kinetic = sum(m * v**2 for m, v in zip(masses, speeds, strict=True)) / 2
    u_pot = (
        masses[0] * masses[1] / (places[1] - places[0])
        + masses[0] * masses[2] / (places[2] - places[0])
        + masses[1] * masses[2] / (places[2] - places[1])
    )
    gaps = [places[1] - places[0], places[2] - places[1], places[2] - places[0]]
    homothetic = speeds[0] == lam * places[0] and speeds[2] == lam * places[2]

    # s(t)^(3/2) = 1 + (3/2) lam t at lam = 1/3, so s^3 = (1 + t/2)^2 >= 1.
    t_clock = unknown("t", "", above=0)  # dimensionless time
    scale_cubed = (1 + lam * exact("3") * t_clock / exact("2")) ** 2

    return (
        kinetic == exact("2")
        and u_pot == exact("2")
        and kinetic - u_pot == 0
        and homothetic
        and lam > 0
        and gaps[0] == exact("3")
        and gaps[1] == exact("3")
        and gaps[2] == exact("6")
        and min(gaps) <= d_gap
        and show(scale_cubed >= exact("1"))
    )


# ============================================================ 4. The corrected bounded algebra
# If every distance is at most S0 > 0, each pull term m_i m_j / r_ij is at least
# m_i m_j / S0.  So U >= (sum m_i m_j)/S0 > 0.  With I'' = U at E = 0 the size is
# pushed past every bound (the repo's a_quantity_pushed_by_at_least_c_goes_past_every_bound),
# so a bounded non-colliding E = 0 motion is impossible.  This is the corrected
# collision / noCOLL split; the HIT(d) / NOHIT version was the false step.

m1 = unknown("m1", "kg", above=0)
m2 = unknown("m2", "kg", above=0)
m3 = unknown("m3", "kg", above=0)
r12 = unknown("r12", "m", above=0)
r13 = unknown("r13", "m", above=0)
r23 = unknown("r23", "m", above=0)
S0 = unknown("S0", "m", above=0)


@theorem
def a_bounded_configuration_has_a_positive_pull_floor():
    """r12, r13, r23 <= S0 gives U >= (m1 m2 + m1 m3 + m2 m3)/S0 > 0."""
    with given(r12 <= S0, r13 <= S0, r23 <= S0):
        pull = m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23
        floor = (m1 * m2 + m1 * m3 + m2 * m3) / S0
        return show(
            pull >= floor,
            using=[
                m1 * m2 / r12 >= m1 * m2 / S0,
                m1 * m3 / r13 >= m1 * m3 / S0,
                m2 * m3 / r23 >= m2 * m3 / S0,
            ],
        ) and show(floor > 0)


# ============================================================ 5. A rational 3D Lagrange config
# Equal masses at (1,0,0), (0,1,0), (0,0,1): rational places, equilateral (side sqrt 2),
# so it is a rational non-collinear central configuration in space.  The acceleration
# on body 1 is (-2,1,1)/(2 sqrt 2) = -kappa (place_1 - centre) with kappa = 3/(2 sqrt 2),
# which is irrational.  Hence lambda^2 = 2 kappa is irrational and there is no rational
# homothetic start from this configuration.  The exact vector identity is checked here.


@theorem
def a_rational_three_dimensional_lagrange_configuration_exists():
    """Equal masses at (1,0,0), (0,1,0), (0,0,1): rational places, squared distances all
    2 (equilateral, side sqrt 2), and the force direction on body 1 is
    (0,1,0)+(0,0,1)-2(1,0,0) = (-2,1,1), because the two pulled distances are equal.
    The central direction is -3(place_1 - centre) = (-2,1,1).  So the force is
    -kappa (place_1 - centre) with kappa = 3/(2 sqrt 2) > 0.  Rational places,
    non-collinear, and kappa irrational: no rational homothetic start."""
    one, two, three = exact("1"), exact("2"), exact("3")
    p1 = (one, exact("0"), exact("0"))
    p2 = (exact("0"), one, exact("0"))
    p3 = (exact("0"), exact("0"), one)
    centre = tuple((p1[k] + p2[k] + p3[k]) / three for k in range(3))

    def sq(v):
        return v[0] ** 2 + v[1] ** 2 + v[2] ** 2

    d12 = tuple(p2[k] - p1[k] for k in range(3))
    d13 = tuple(p3[k] - p1[k] for k in range(3))
    d23 = tuple(p3[k] - p2[k] for k in range(3))
    force_dir = tuple(d12[k] + d13[k] for k in range(3))  # common denominator 2 sqrt 2
    central_dir = tuple(-three * (p1[k] - centre[k]) for k in range(3))
    cross = (
        d12[1] * d13[2] - d12[2] * d13[1],
        d12[2] * d13[0] - d12[0] * d13[2],
        d12[0] * d13[1] - d12[1] * d13[0],
    )

    return (
        sq(d12) == two
        and sq(d13) == two
        and sq(d23) == two
        and force_dir == (exact("-2"), one, one)
        and central_dir == force_dir
        and cross != (exact("0"), exact("0"), exact("0"))  # not collinear
    )


# ============================================================ 6. The open child


@theorem
def the_child_clearance_decision():
    """OPEN.  For every rational E = 0 start that is not already HIT or positive-speed
    ESC, decide clearance.  This is not closed here.

    On the CP part it is r38/O1 (rational parabolic membership) together with r37 (the
    gap comparison / tie).  On the ESC part it is the limiting-spin comparison
    c_inf^2 against Theta(d) = 2 g d + 2 h_inf d^2, with equality the tail tie r37.
    Both are values of limits at rational points, not finite-time data.  See the .md.
    """
    return sorry(
        "open: decide m(x) > d on the rational CP branch (r38/O1 + r37) and the "
        "limiting-spin comparison c_inf^2 vs Theta(d) on the no-hit ESC branch (r37 at "
        "equality).  Positivity of c_inf is proved in the .md by the apsis bound; the "
        "quantitative limit and the model-to-code report join remain open"
    )


# Prints:
#
#     audit done: apsis bound and threshold checked; HIT(d) is not a collision;
#     corrected boundedness algebra checked; 3D rational Lagrange config checked;
#     child clearance decision named open
#
@main
def show_it():
    print(
        "audit done: apsis bound and threshold checked; HIT(d) is not a collision; "
        "corrected boundedness algebra checked; 3D rational Lagrange config checked; "
        "child clearance decision named open"
    )
