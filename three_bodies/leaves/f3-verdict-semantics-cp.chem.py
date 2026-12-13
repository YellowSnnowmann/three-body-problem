from chemlean import *

# Lemma f3-verdict-semantics-cp.  See f3-verdict-semantics-cp.md.
#
# What this file checks: exact arithmetic of the rational E = 0 start with a hit (equal masses,
# G = 1, bodies on a line at -a, 0, a, speeds +v, 0, -v, a = 10, v = 1/2), and its scaling
# family. It is the witness that a timeout cannot certify NOHIT at E = 0.
#
# Joins by reading, not checked here:
#  J1. The ansatz x_i = s_i a(t), s = (-1, 0, 1), closes: body 3 feels 1/(4a^2) + 1/a^2 =
#      5/(4a^2), body 2 feels 0 by symmetry. So a'' = -5/(4 a^2) and E = 0 gives a'^2 = 5/(2a).
#  J2. Scaling x -> L x, v -> v / sqrt(L), t -> L^(3/2) t maps solutions to solutions, E = 0 to
#      E = 0, hits to hits. With L = mu^2 and mu an integer all data stay rational.
#  J3. Facts (i) and the E = 0 no-bound statement are imported from fact_what_is_left by name,
#      not re-proved here. See the .md.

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


# Hand joins named as sorries. None of them is a new claim; each stands for a step read, not run.


@theorem
def conditional_report_is_sound():
    """(i): E = 0, NOHIT, no escape with speed to spare => all three part and speeds tend to 0."""
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy and at_zero_energy_all_speeds_"
        "shrink_with_the_distances are `.chem.py` theorems with no sorry; that the hypotheses of"
        " the program's report are the hypotheses of those theorems is read, not checked"
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """E = 0 => not (all-time solution and bounded). Needs only NOHIT, then size -> infinity."""
    return sorry(
        "hand join: fact_what_is_left.at_zero_energy_the_size_grows_for_ever (no sorry) gives"
        " size unbounded under NOHIT; a hit leaves no all-time solution; the case split is read"
    )


@theorem
def f3_clearance_of_parabolic_orbits():
    """OPEN. E = 0, NOHIT unknown, no escape with speed to spare, not homothetic: decide NOHIT."""
    return sorry(
        "open: a finite certificate of NOHIT (or of a hit) for every exact E = 0 start with no"
        " positive-speed escape. Not covered by what_is_left_is_open, which lists kinds for E < 0"
        " and does not ask for clearance"
    )


@main
def show_it():
    print("example, scaling and timeout witness checked; three hand joins named as sorries")
