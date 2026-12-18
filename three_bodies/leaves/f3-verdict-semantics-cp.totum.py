from totum import *

# Lemma f3-verdict-semantics-cp.  See f3-verdict-semantics-cp.md.
#
# What this file checks: exact arithmetic of the rational E = 0 start with a hit (equal masses,
# G = 1, bodies on a line at -a, 0, a, speeds +v, 0, -v, a = 10, v = 1/2), and its scaling
# family. It is the witness that a timeout cannot certify NOHIT at E = 0.
#
# Joins by reading, not checked here:
#  J0. (2026-12-17) The two hand joins are calls now: F-b and F-c (`what_is_left_at_zero_energy`,
#      `at_zero_energy_all_speeds_shrink_with_the_distances`) for the report, F-a
#      (`at_zero_energy_the_size_grows_for_ever`) for boundedness, all of fact_what_is_left, with
#      no sorry. Read: NOHIT here is no collision (no gap reaches 0, the motion goes on for all
#      t >= 0), and F-b is stated for gaps that stay at least some d > 0. F-b uses that floor only
#      for the spin of the far body in its second case, where the pair is bound; the no-floor spin
#      bound of b4-f-foundations-f3-clearance-of-parabolic-orbits (checked there) takes its place,
#      and the far-body theorems take any bound on that spin. F-a takes no floor (no theorem it
#      calls is given anything about d). The words of the report (E = 0, ESC, ALLPART, speeds to 0)
#      and STAY (all time and bounded) are those of F-a, F-b, F-c.
#  J1. The ansatz x_i = s_i a(t), s = (-1, 0, 1), closes: body 3 feels 1/(4a^2) + 1/a^2 =
#      5/(4a^2), body 2 feels 0 by symmetry. So a'' = -5/(4 a^2) and E = 0 gives a'^2 = 5/(2a).
#  J2. Scaling x -> L x, v -> v / sqrt(L), t -> L^(3/2) t maps solutions to solutions, E = 0 to
#      E = 0, hits to hits. With L = mu^2 and mu an integer all data stay rational.
#  J3. Facts (i) and the E = 0 no-bound statement are imported from fact_what_is_left by name,
#      not re-proved here. See the .md.
#  J5. (2026-12-18) `f3_clearance_of_parabolic_orbits` is a call now, to the same open step of
#      b4-f-foundations-f3-clearance-of-parabolic-orbits. Its NOHIT and hit are at the hit
#      distance d, the repository's hit convention (LEAF_B.md, F1 to F3), as its name (clearance)
#      and the .md sections 5 to 7 ("clears", "a pair floor") use them: NOHIT(d) is CLEAR(d), all
#      gaps above d for all time. J0's "no collision" is the weakest reading, for claims 1 and 2
#      only: CP under it gives CP under NOHIT(d). There, `effective_clearance_on_the_residual_
#      branch` (a named sorry) decides m(x) > d for every exact rational E = 0 start with no
#      positive-speed escape, homothetic or not, so for every start here; and
#      `clearance_on_the_residual_branch_is_the_gap_comparison` (resting on F-b and the named
#      attainment sorry there) gives CLEAR(d) iff m(x) > d, and a hit at a finite time if m(x) <= d.
#      So the decision is a NOHIT(d) or a hit verdict. Read: the instantiation, and that an exact
#      start is an exact rational one, as everywhere in node F.

_left = use("../fact_what_is_left")
_parabolic = use("b4-f-foundations-f3-clearance-of-parabolic-orbits")

a0 = exact("10")
v0 = exact("1/2")


@theorem
def example_has_energy_zero():
    """Masses 1, 1, 1; positions -10, 0, 10; speeds 1/2, 0, -1/2. T = 1/4, U = 1/4."""
    kinetic = exact("1/2") * (v0**2 + exact("0") + v0**2)
    potential = exact("1") / a0 + exact("1") / a0 + exact("1") / (2 * a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


@theorem
def example_speed_matches_parabolic_law():
    """a'^2 = 5 / (2 a) at a = 10 is 1/4, so a' = 1/2 (J1)."""
    return exact("5") / (2 * a0) == v0**2


@theorem
def example_hits_at_time_forty_thirds():
    """(2/3) a0^(3/2) = sqrt(5/2) T; squared, (3 T / 2)^2 (5/2) = a0^3, and T = 40/3 solves it."""
    t = exact("40/3")
    return (exact("3") * t / 2) ** 2 * exact("5/2") == a0**3


@theorem
def scaled_example_hits_late():
    """Scale by L = mu^2: a = 10 mu^2, v = 1/(2 mu), hit time 40 mu^3 / 3. Checked at mu = 1, 2, 10."""
    ok = True
    for mu in (exact("1"), exact("2"), exact("10")):
        a = a0 * mu**2
        v = v0 / mu
        t = exact("40/3") * mu**3
        energy_zero = exact("1") * v**2 - (exact("2") / a + exact("1") / (2 * a)) == 0
        time_law = (exact("3") * t / 2) ** 2 * exact("5/2") == a**3
        speed_law = v**2 == exact("5") / (2 * a)
        ok = ok and energy_zero and time_law and speed_law
    return ok


@theorem
def hit_time_is_cubic_in_the_data():
    """Hit time T = (40/3) (a / 10)^(3/2), as a function of a: T^2 = (1600/9)(a/10)^3."""
    a = unknown("a", above=0)  # in the units where G = 1 and the masses are 1
    t = unknown("t", above=0)
    with given(t**2 == exact("1600/9") * (a / 10) ** 3, example=[a == 10, t == exact("40/3")]):
        return show(t**2 * 9 == 1600 * (a / 10) ** 3)


# The two hand joins, as calls (J0). None of them is a new claim.


@theorem
def conditional_report_is_sound():
    """(i): E = 0, NOHIT, no escape with speed to spare => all three part and speeds tend to 0.

    F-b gives all three part, F-c the speeds; F-b's floor on the gaps is used only for the far
    body's spin, which the no-floor bound gives here (J0)."""
    return (
        _left.what_is_left_at_zero_energy()
        and _parabolic.a_bound_pair_bounds_the_spin_of_the_far_body_with_no_floor()
        and _left.at_zero_energy_all_speeds_shrink_with_the_distances()
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """E = 0 => not (all-time solution and bounded). Needs only NOHIT, then size -> infinity.

    A hit leaves no all-time solution; with NOHIT, F-a makes the size pass every bound (J0)."""
    return _left.at_zero_energy_the_size_grows_for_ever()


@theorem
def f3_clearance_of_parabolic_orbits():
    """OPEN. E = 0, NOHIT unknown, no escape with speed to spare, not homothetic: decide NOHIT.

    A named sorry here until 2026-12-18 ("open: a finite certificate of NOHIT (or of a hit) for
    every exact E = 0 start with no positive-speed escape. Not covered by what_is_left_is_open,
    which lists kinds for E < 0 and does not ask for clearance"). It now calls the same open step
    of b4-f-foundations-f3-clearance-of-parabolic-orbits, which covers homothetic starts too:
    `effective_clearance_on_the_residual_branch` (decide m(x) > d, a named sorry there) and
    `clearance_on_the_residual_branch_is_the_gap_comparison` (CLEAR(d) iff m(x) > d). Joined by
    reading: J5."""
    return (
        _parabolic.effective_clearance_on_the_residual_branch()
        and _parabolic.clearance_on_the_residual_branch_is_the_gap_comparison()
    )


@main
def show_it():
    print("example, scaling and timeout witness checked; the joins and the open step are calls")
