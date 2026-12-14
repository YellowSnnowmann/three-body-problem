"""b6-focus-f-f3.chem.py: canonical verdict on child f3 of parent F (zero-energy clearance).

Child f3 of F of LEAF_B.md: on rational zero-energy starts that the parent has not resolved as a
hit or as a positive-speed escape, decide clearance. The exact statement, the reduction, the
corrections and the precise blockers are in b6-focus-f-f3.md. This program is exact (no float).

What is checked here, with no sorry except the one open per-start decision:

A. The per-start verdict on an attained minimum gap m (Lemma V): a gap at least m clears d when
   m exceeds d; an attained gap equal to m at most d is a hit; and m = d is the only value the two
   strict sides leave out.
B. Two exact rational E = 0 homothetic starts on masses 1,1,1 at -10,0,10. The outward one has
   gaps 10,10,20, smallest gap 10, and clears d = 9. The inward one collapses and hits at t = 40/3.
   The scaling family shows no horizon fixed from the coarse data certifies clearance.
C. On the whole outward homothetic slice the minimum gap is the initial gap, because the scale is
   at least 1 (hand, J3); the instance is checked. The tie m = d is attained by exact rational data
   (masses 2,1,2 at -3,0,3 with velocities -1,0,1; smallest gap 3).
D. The corrected boundedness split: HIT(d) with d > 0 is not a collision (exact rational witness
   that HITs d = 10 at t = 0 and has an all-time solution); the true split is collision /
   no-collision; a bounded configuration has a positive pull floor.
E. The apsis bounds of a bound pair, the exact clearance threshold at an apsis, and the positivity
   half of the limiting spin floor on the no-hit escape branch.
F. A rational three-dimensional Lagrange configuration, which corrects the source sentence that the
   only rational central configurations are collinear.
G. The mathematical content of the zero-energy report, by calling F-a, F-b, F-c of
   fact_what_is_left (that file has no sorry); only the model-to-code reading remains a read join.
H. The open child itself, named as one sorry: decide, for every exact rational E = 0 start, whether
   some gap is at most d at a finite time (equivalently whether the attained minimum gap exceeds d
   on the parabolic branch). It is a per-start limit condition, not the upstream existence question
   r38/O1.
"""

from chemlean import *

# ============================================================ A. The per-start verdict


@theorem
def a_gap_at_least_the_attained_minimum_clears_the_distance():
    """If the attained minimum gap m exceeds d, every gap g (at least m) exceeds d: CLEAR(d)."""
    m = unknown("m")
    g = unknown("g")
    d = unknown("d")
    with given(g >= m, m > d):
        return show(g > d)


@theorem
def the_attained_minimum_at_most_the_distance_is_a_hit():
    """If a gap g equals the attained minimum m and m is at most d, then g <= d at that finite time:
    HIT(d). With the theorem above, on a start whose minimum is attained, CLEAR(d) is m > d."""
    m = unknown("m")
    g = unknown("g")
    d = unknown("d")
    with given(g == m, m <= d):
        return show(g <= d)


@theorem
def off_the_tie_one_strict_side_holds():
    """If neither strict side holds (m >= d and m <= d) then m = d. So away from the tie m = d
    exactly one of the two strict, open, certifiable sides m < d and m > d holds."""
    m = unknown("m")
    d = unknown("d")
    with given(m >= d, m <= d):
        return show(m == d)


# ============================================================ B. Exact homothetic data


_a0 = exact("10")
_v0 = exact("1/2")


@theorem
def both_homothetic_directions_have_energy_zero():
    """Masses 1,1,1 at -10,0,10; speeds 1/2,0,-1/2 (inward): T = 1/4, U = 1/4, so E = 0. The
    outward member negates the speeds, and T uses squares, so its energy is 0 too."""
    kinetic = exact("1/2") * (_v0**2 + exact("0") + _v0**2)
    potential = exact("1") / _a0 + exact("1") / _a0 + exact("1") / (exact("2") * _a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


@theorem
def the_outward_homothetic_start_clears_nine():
    """The outward expanding Euler homothetic orbit has gaps 10,10,20 and every gap rises (the scale
    s has s(0) = 1 and s' > 0, hand J3), so its minimum gap is 10 at t = 0; 10 > 9, so it clears
    d = 9. It is completely parabolic and not a positive-speed escape."""
    gaps = [exact("10"), exact("10"), exact("20")]
    return min(gaps) == exact("10") and min(gaps) > exact("9")


@theorem
def the_inward_homothetic_start_hits_at_forty_thirds():
    """The inward radial speed obeys a'^2 = 5/(2a); at a = 10 it is 1/4 = (1/2)^2, and
    (3T/2)^2 (5/2) = a0^3 is solved by T = 40/3, the time all three meet. Its minimum gap is 0,
    so it does not clear any d > 0; d = 9 is a finite witness."""
    t = exact("40/3")
    law = (exact("3") * t / exact("2")) ** 2 * exact("5/2") == _a0**3
    speed_at_ten = exact("5") / (exact("2") * _a0) == _v0**2
    return law and speed_at_ten and exact("0") <= exact("9")


@theorem
def no_horizon_from_the_data_certifies_clearance():
    """No horizon fixed from the coarse data decides clearance. The scaling family of the inward
    homothetic start has initial gaps 10 mu^2 and first hit at 40 mu^3 / 3. Choose mu with
    mu^2 > d/10 and mu^3 > 3 H / 40: the start is above d at t = 0 (so not already a hit) yet hits
    after H. So "simulate to a horizon, no hit found, therefore clear" is unsound for every H."""
    H = unknown("H", above=0)
    mu = unknown("mu", above=0)
    d = unknown("d", above=0)
    with given(mu**3 > exact("3") * H / exact("40"), mu**2 > d / exact("10")):
        first = show(exact("40") * mu**3 / exact("3") > H)
        second = show(exact("10") * mu**2 > d)
    return first and second


# ============================================================ C. The homothetic slice, and the tie


@theorem
def the_outward_homothetic_start_is_decided_by_its_initial_gap():
    """On an outward homothetic start x_i = s(t) a_i with s(0) = 1 and s >= 1 for all t (J3), every
    gap is s(t) r_ij(0) >= r_ij(0), so the minimum gap is min r_ij(0), attained at t = 0, and
    CLEAR(d) is exactly min r_ij(0) > d. Instance: gaps 10,10,20 give m = 10 > 9 = d."""
    gaps = [exact("10"), exact("10"), exact("20")]
    return min(gaps) == exact("10") and min(gaps) > exact("9")


@theorem
def the_rational_homothetic_start_is_a_tie_at_gap_three():
    """Masses 2,1,2 at -3,0,3 with velocities -1,0,1 have E = 0 (T = U = 2), the outward homothetic
    orbit with lambda = 1/3. The gaps are 3,3,6 and the minimum gap is 3, attained at t = 0. At
    d = 3 this is a HIT (gap 3 <= 3); at every rational d < 3 it clears. So the tie m = d is
    attained by exact rational data and a decider must carry the equality case."""
    two, one, three, six = exact("2"), exact("1"), exact("3"), exact("6")
    places = [exact("-3"), exact("0"), exact("3")]
    masses = [two, one, two]
    speeds = [exact("-1"), exact("0"), exact("1")]
    kinetic = sum(m * v**2 for m, v in zip(masses, speeds, strict=True)) / 2
    u = (
        masses[0] * masses[1] / (places[1] - places[0])
        + masses[0] * masses[2] / (places[2] - places[0])
        + masses[1] * masses[2] / (places[2] - places[1])
    )
    gap_left = places[1] - places[0]
    gap_mid = places[2] - places[1]
    gap_full = places[2] - places[0]
    return (
        kinetic == two
        and u == two
        and kinetic - u == 0
        and gap_left == three
        and gap_mid == three
        and gap_full == six
        and gap_left <= three
        and gap_left > exact("5/2")
    )


# ============================================================ D. The corrected boundedness split


@theorem
def a_hit_with_positive_distance_keeps_the_all_time_solution():
    """Masses 2,1,2 at -3,0,3 with velocities -1,0,1: E = 0 (T = U = 2). The gaps at t = 0 are
    3,3,6, all at most d = 10, so the start is HIT(10) at t = 0. The outward homothetic orbit has
    s(t) = (1 + t/2)^(2/3) >= 1 for all t >= 0, so it exists for all time. Hence HIT(d) with d > 0
    does not imply "no all-time solution"; only a collision does."""
    two, one = exact("2"), exact("1")
    masses = [two, one, two]
    places = [exact("-3"), exact("0"), exact("3")]
    speeds = [exact("-1"), exact("0"), exact("1")]
    u = (
        masses[0] * masses[1] / (places[1] - places[0])
        + masses[0] * masses[2] / (places[2] - places[0])
        + masses[1] * masses[2] / (places[2] - places[1])
    )
    kinetic = sum(m * v**2 for m, v in zip(masses, speeds, strict=True)) / 2
    d = exact("10")
    gaps = [places[1] - places[0], places[2] - places[1], places[2] - places[0]]
    return u == two and kinetic == two and kinetic - u == 0 and all(g <= d for g in gaps)


@theorem
def the_corrected_split_covers_every_start():
    """STAY is "the motion exists for all time and is bounded". The two facts are:
    a collision leaves no all-time solution (collision => not all-time), and with no collision F-a
    makes the size unbounded (no collision => not bounded). Over every truth value of
    (collision, all-time, bounded) meeting both facts, NOT STAY holds, and at least one value is
    met. So the split is collision / no-collision, not HIT(d) / NOHIT(d)."""
    seen = []
    for collision in (True, False):
        for all_time in (True, False):
            for bounded in (True, False):
                facts = (not collision or not all_time) and (collision or not bounded)
                if facts:
                    seen.append(int(not (all_time and bounded)))
    return len(seen) > 0 and all(x == 1 for x in seen)


@theorem
def a_bounded_configuration_has_a_positive_pull_floor():
    """If each distance is at most S0, then U >= (m1 m2 + m1 m3 + m2 m3)/S0 > 0. This is the
    algebra that, with I'' = U at E = 0 (the repo's I is half the moment of inertia), rules out a
    bounded non-colliding zero-energy motion."""
    m1 = unknown("m1", "kg", above=0)
    m2 = unknown("m2", "kg", above=0)
    m3 = unknown("m3", "kg", above=0)
    r12 = unknown("r12", "m", above=0)
    r13 = unknown("r13", "m", above=0)
    r23 = unknown("r23", "m", above=0)
    S0 = unknown("S0", "m", above=0)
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


# =================================================== E. Apsis bounds, threshold, spin floor

# A bound pair: energy per reduced mass h = -H < 0, spin c, pull g = G(m1 + m2) > 0, smaller apsis
# q-. The apsides solve 2 H x^2 - 2 g x + c^2 = 0.

H = unknown("H", "", above=0)
g_pair = unknown("g", "", above=0)
c_spin = unknown("c", "", above=0)
q_minus = unknown("q minus", "", above=0)


@theorem
def the_smaller_apsis_is_at_least_c_squared_over_two_g():
    """c^2 <= 2 g q- follows from c^2 = 2 g q- - 2 H q-^2 and H q-^2 >= 0, so c^2/(2g) <= q-."""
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
def a_positive_pericentre_floor_gives_a_positive_spin_floor():
    """If every apsis is at least q0 > 0, then c^2 >= g q0 > 0. This is the positivity half of the
    limiting spin floor on the no-hit branch; it is not the value of the limiting spin."""
    q0 = unknown("q0", "", above=0)
    with given(q_minus <= c_spin**2 / g_pair, q_minus >= q0):
        return show(c_spin**2 >= g_pair * q0) and show(g_pair * q0 > 0)


@theorem
def the_threshold_factors_through_the_apsis():
    """c^2 - 2 g d + 2 H d^2 = 2 (q- - d)(g - H (q- + d)) when c^2 = 2 g q- - 2 H q-^2."""
    d_gap = unknown("d", "", above=0)
    with given(c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2):
        return show(
            c_spin**2 - 2 * g_pair * d_gap + 2 * H * d_gap**2
            == 2 * (q_minus - d_gap) * (g_pair - H * (q_minus + d_gap))
        )


@theorem
def an_apsis_above_the_distance_is_above_the_threshold():
    """With q- > d, q- <= g/(2H) and the apsis equation, c^2 > 2 g d - 2 H d^2 =: Theta(d). So a
    limiting pericentre above d clears the gap, whatever the sign of the pair energy q. At equality
    the limit pericentre is d; on a no-hit branch every gap is still above d, so the sharp no-hit
    condition is c^2 >= Theta(d), and equality is the tail tie."""
    d_gap = unknown("d", "", above=0)
    with given(
        c_spin**2 == 2 * g_pair * q_minus - 2 * H * q_minus**2,
        2 * H * q_minus <= g_pair,
        q_minus > d_gap,
    ):
        factor = 2 * (q_minus - d_gap) * (g_pair - H * (q_minus + d_gap))
        return show(
            c_spin**2 > 2 * g_pair * d_gap - 2 * H * d_gap**2,
            using=[factor >= 0],
        )


@theorem
def the_clearance_threshold_rules_out_the_boundary():
    """With c^2 > Theta(d) = 2 g d - 2 H d^2 the boundary equation c^2 <= Theta(d) is false, so
    the distance cannot reach d: the pair clears d. No sign of the pair energy is used."""
    d_gap = unknown("d", "", above=0)
    with given(c_spin**2 > 2 * g_pair * d_gap - 2 * H * d_gap**2):
        return show(not (c_spin**2 <= 2 * g_pair * d_gap - 2 * H * d_gap**2))


# ================================================= F. A rational 3D Lagrange configuration


@theorem
def a_rational_three_dimensional_lagrange_configuration_exists():
    """Equal masses at (1,0,0), (0,1,0), (0,0,1): rational places, all squared distances 2, so the
    triangle is equilateral and non-collinear. The force on body 1 is (-2,1,1)/(2 sqrt 2), a
    positive multiple of -3(place_1 - centre) = (-2,1,1); so it is a central configuration with
    kappa = 3/(2 sqrt 2), which is irrational. Hence it gives no rational homothetic start. This
    corrects the source sentence that the only central configurations with rational places are the
    collinear Euler ones: it is false in space (true only in the plane)."""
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
    force_dir = tuple(d12[k] + d13[k] for k in range(3))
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
        and cross != (exact("0"), exact("0"), exact("0"))
    )


# ============================================================ G. The zero-energy report, called

_left = use("../fact_what_is_left")


@theorem
def the_zero_energy_report_is_checked():
    """The mathematical content of conditional_report_is_sound: F-a (the size grows under no
    collision), F-b (E = 0, no collision and not ESC give all three part) and F-c (the speeds tend
    to 0), called from fact_what_is_left, which has no sorry. What remains is the model-to-code
    reading: that the report prints CP with exactly these hypotheses, including not ESC. Chemlean
    has no theory of Python programs, so that join cannot be a theorem."""
    return (
        _left.at_zero_energy_the_size_grows_for_ever()
        and _left.what_is_left_at_zero_energy()
        and _left.at_zero_energy_all_three_part_and_the_speeds_tend_to_0()
    )


# ============================================================ H. The open child


@theorem
def the_per_start_clearance_decision():
    """OPEN: the precise blocker of the child.

    For every exact rational E = 0 start decide whether some gap is at most d at a finite time;
    equivalently, on the no-collision not-ESC branch (where F-b makes the start completely
    parabolic and the minimum gap m is attained), decide m(x) > d.

    Not done here, and not replaced by an existence question:
    - m(x) is an attained infimum of the motion, not a finite-time datum. No finite exact
      whole-future certificate for m(x) > d is known off the homothetic slice (CLEAR_CERT).
    - At a tie m(x) = d no relatively open set certifies either verdict: the scaling ray
      x_lam = (lam^2 x, v/lam) has m(x_lam) = lam^2 m(x) and crosses d on both sides (Theorem T of
      b4-f-foundations-rational-cp-and-pericentre). The tie is attained by rational data (C).
    - Off the homothetic slice the CLEAR set has no known interior certificate; the U1/U2 statements
      of f3-no-open-clearance-near-euler-cp are open there.
    This is a per-start predicate, not r38/O1: the existence question evaluates nothing at a given
    start. It is the effective attained future-gap comparison m(x) > d.
    """
    return sorry(
        "open: decide whether some gap is at most d at a finite time, equivalently m(x) > d on "
        "the attained-minimum parabolic branch, for every exact rational E = 0 start off the "
        "homothetic slice. No finite whole-future certificate for a strict clearing parabolic "
        "state (CLEAR_CERT); no open certificate at the tie m = d (Theorem T), which rational "
        "data attain. This is a per-start predicate, not the upstream existence question r38/O1"
    )


# Prints:
#
#     child f3 verdict: per-start verdict and homothetic slice checked; HIT is not a collision;
#     apsis bounds and threshold checked; 3D rational Lagrange config checked; F-a/F-b/F-c called;
#     one open per-start clearance decision carried
#
@main
def show_it():
    print(
        "child f3 verdict: per-start verdict and homothetic slice checked; HIT is not a collision; "
        "apsis bounds and threshold checked; 3D rational Lagrange config checked; F-a/F-b/F-c "
        "called; one open per-start clearance decision carried"
    )
