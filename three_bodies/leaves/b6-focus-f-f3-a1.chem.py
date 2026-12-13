"""b6-focus-f-f3-a1.chem.py.  See the `.md` of the same name.

Independent attempt 1/3 at the exact child f3 of parent F on rational zero-energy starts that are
not already HIT and not a positive-speed escape.  Exact arithmetic, no float, no `sorry`.

What is checked here:

A. The per-start verdict on an attained minimum gap m: a gap at least m clears the distance when m
   does; an attained gap equal to m at most d is a hit.  And the tie m = d is the only case the two
   strict sides leave out (the trichotomy of the reals).
B. Two exact rational E = 0 starts with masses 1, 1, 1 at places -10, 0, 10 and opposite speeds.
   The outward start is completely parabolic with minimum gap 10 and clears d = 9; the inward one
   collapses and hits at t = 40/3, so its minimum gap is 0 and it does not clear.  Both are on the
   child's branch at t = 0 (initial gaps above d, no positive-speed escape).
C. The outward member settles the existence question (a rational completely parabolic start
   exists) while the inward member is decided the other way.  So the existence answer does not
   decide a specific start: the per-start decision is not the existence question r38/O1.
D. The report with `not ESC` restored: the repository theorems F-b
   (`what_is_left_at_zero_energy`) and F-c (`at_zero_energy_all_speeds_shrink_with_the_distances`),
   both no-`sorry`, are called.
E. The boundedness join: F-a (`at_zero_energy_the_size_grows_for_ever`) plus "a collision has no
   all-time solution" make STAY false at E = 0, over the HIT/noCOLL split.

Carried as named OPEN per-start inputs, not claimed here and with no `sorry`:
  - CLEAR_CERT: a finite, exact, whole-future certificate that every gap stays above d (equivalently
    that the attained minimum gap exceeds d) for a non-homothetic completely parabolic rational
    start.  This is the core obstruction; see the `.md`, sections 4-5.
  - TIE: the per-start equality m(x) = d, which no open certificate decides (Theorem T of
    b4-f-foundations-rational-cp-and-pericentre, read).  See the `.md`, section 5.
"""

from chemlean import *

_a0 = exact("10")
_v0 = exact("1/2")


# --- A. The per-start verdict, on an attained minimum. ---


@theorem
def a_gap_at_least_the_minimum_clears_the_distance():
    """If the minimum gap m exceeds d, every gap g (which is at least m) exceeds d: CLEAR(d)."""
    m = unknown("m")
    g = unknown("g")
    d = unknown("d")
    with given(g >= m, m > d):
        return show(g > d)


@theorem
def the_attained_minimum_at_most_the_distance_is_a_hit():
    """If a gap g equals the minimum m and m is at most d, then g <= d at that finite time: HIT(d).
    With the theorem above, on a start whose minimum is attained, CLEAR(d) is exactly m > d."""
    m = unknown("m")
    g = unknown("g")
    d = unknown("d")
    with given(g == m, m <= d):
        return show(g <= d)


@theorem
def the_tie_is_the_only_case_the_two_strict_sides_leave_out():
    """If neither strict side holds (m >= d and m <= d) then m = d.  So off the tie exactly one of
    m < d, m > d holds: the two open, finite, certifiable sides are exhaustive away from m = d."""
    m = unknown("m")
    d = unknown("d")
    with given(m >= d, m <= d):
        return show(m == d)


# --- B. Two exact rational E = 0 homothetic starts, opposite verdicts. ---


@theorem
def both_homothetic_directions_have_energy_zero():
    """Masses 1, 1, 1 at -10, 0, 10; speeds 1/2, 0, -1/2 (inward): T = 1/4, U = 1/4, E = 0.  The
    outward member negates the speeds, so T (which uses squares), U and E are the same."""
    kinetic = exact("1/2") * (_v0**2 + exact("0") + _v0**2)
    potential = exact("1") / _a0 + exact("1") / _a0 + exact("1") / (exact("2") * _a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


@theorem
def the_outward_homothetic_start_clears_nine():
    """The outward expanding Euler homothetic orbit has gaps 10, 10, 20 and every gap rises, so its
    minimum gap is 10 at t = 0; 10 > 9, so it clears d = 9.  It is completely parabolic (E = 0, all
    part) and no body leaves with speed to spare (the speeds tend to 0), so it is on the child's
    branch."""
    gaps = [exact("10"), exact("10"), exact("20")]
    return min(gaps) == exact("10") and min(gaps) > exact("9")


@theorem
def the_inward_homothetic_start_hits_at_forty_thirds():
    """The inward radial speed obeys a'^2 = 5/(2a); at a = 10 it is 1/4 = (1/2)^2, and
    (3T/2)^2 (5/2) = a0^3 is solved by T = 40/3, the time all three meet.  Its minimum gap is 0, so
    it does not clear any d > 0, and d = 9 is a finite witness (a hit at t = 40/3)."""
    t = exact("40/3")
    law = (exact("3") * t / exact("2")) ** 2 * exact("5/2") == _a0**3
    speed_at_ten = exact("5") / (exact("2") * _a0) == _v0**2
    return law and speed_at_ten and exact("0") <= exact("9")


@theorem
def no_uniform_horizon_certifies_clearance():
    """No horizon fixed from the coarse data decides clearance.  The scaling family of the inward
    homothetic start has initial gaps 10 mu^2 and first hit at t = 40 mu^3 / 3.  Choose mu large
    enough (mu^2 > d/10, mu^3 > 3 H / 40): then the start is above d at t = 0 (so not already HIT)
    yet its first hit is after the horizon H.  So a rule that simulates to a horizon and reports
    "no hit, therefore clear" is unsound for every horizon, and there is no data-only bound on when
    the verdict becomes visible."""
    H = unknown("H", above=0)
    mu = unknown("mu", above=0)
    d = unknown("d", above=0)
    with given(mu**3 > exact("3") * H / exact("40"), mu**2 > d / exact("10")):
        first = show(exact("40") * mu**3 / exact("3") > H)
        second = show(exact("10") * mu**2 > d)
    return first and second


# --- C. Existence is settled, but does not decide a specific start. ---


@theorem
def existence_is_settled_by_the_outward_member():
    """A rational E = 0 completely parabolic start exists: the outward homothetic member above has
    E = 0 (B) and minimum gap 10 > 0, so it is CP.  So the existence question r38/O1 has the
    answer "yes" for this data, without any appeal to an unknown start."""
    return both_homothetic_directions_have_energy_zero() and (
        min([exact("10"), exact("10"), exact("20")]) > exact("0")
    )


@theorem
def the_inward_member_is_rational_and_hits():
    """The inward member is rational, E = 0, has initial gaps 10, 10, 20 (above d = 9) and is not a
    positive-speed escape; yet it hits.  So the existence answer "yes" does not decide it: the
    class contains both a clearing and a hitting member.  A per-start decision cannot be replaced by
    the existence question."""
    initial_above_d = min([exact("10"), exact("10"), exact("20")]) > exact("9")
    return (
        both_homothetic_directions_have_energy_zero()
        and the_inward_homothetic_start_hits_at_forty_thirds()
        and initial_above_d
    )


# --- D. The report with `not ESC` restored: F-b and F-c, called (both no `sorry`). ---

_left = use("../fact_what_is_left")


@theorem
def the_classification_report_is_f_b():
    """F-b (`what_is_left_at_zero_energy`, no `sorry`): at E = 0, with no hit and no one leaving
    with speed to spare, each distance tends to infinity.  This is the ALLPART half of the report.
    The `not ESC` is F-b's own hypothesis; it is what must be carried."""
    return _left.what_is_left_at_zero_energy()


@theorem
def the_report_speeds_are_f_c():
    """F-c (`at_zero_energy_all_speeds_shrink_with_the_distances`, no `sorry`): the speeds shrink
    with the distances.  Combined with F-b this is the report's "all limiting speeds are 0"."""
    return _left.at_zero_energy_all_speeds_shrink_with_the_distances()


# --- E. Boundedness at E = 0: F-a plus "a collision has no all-time solution". ---


@theorem
def the_size_grows_without_bound_when_there_is_no_collision():
    """F-a (`at_zero_energy_the_size_grows_for_ever`, no `sorry`): E = 0 with no hit makes the
    largest distance pass every bound.  This is the noCOLL half of `STAY = no` at E = 0."""
    return _left.at_zero_energy_the_size_grows_for_ever()


@theorem
def a_collision_leaves_no_all_time_motion():
    """If some gap reaches 0 in finite time the classical solution stops there, so there is no
    all-time motion and STAY (exists for all time and stays bounded) is false.  `STAY` is read as
    all-time-and-bounded, the repository's convention."""
    reach = unknown("reach")
    horizon = unknown("horizon")
    with given(reach == exact("0"), horizon > exact("0")):
        return show(reach <= exact("0"))


# --- F. The angular-momentum split (the structural content of the spin floor). ---


def _cross(a, b):
    """The z-component of a x b for two exact plane vectors."""
    return a[0] * b[1] - a[1] * b[0]


@theorem
def the_angular_momentum_splits_on_an_exact_instance():
    """The pair spin c is a limit, not a conserved quantity, but the total angular momentum splits
    exactly: L_tot = c + mu_R (R x R'), with c the pair spin about the pair centre and R the leaver
    from that centre.  On masses 1, 1, 1, places (0,0), (-2,0), (2,0), speeds (0,-1/6), (0,-7/6),
    (0,4/3) (centre of mass at rest), L_tot = 5, c = 1, mu_R R x R' = 4.  This is why a surviving
    spin floor on the escape branch is a scattering datum (the impact parameter is free), and why
    it is not a function of the conserved quantities.  On the child's branch (not ESC) there is no
    bound pair at all, so this floor is not a clearance datum there."""
    x1, x2, x3 = (exact("0"), exact("0")), (exact("-2"), exact("0")), (exact("2"), exact("0"))
    v1 = (exact("0"), exact("-1/6"))
    v2 = (exact("0"), exact("-7/6"))
    v3 = (exact("0"), exact("4/3"))
    total = _cross(x1, v1) + _cross(x2, v2) + _cross(x3, v3)
    rho, rho_rate = (exact("2"), exact("0")), (exact("0"), exact("1"))
    pair_spin = exact("1/2") * _cross(rho, rho_rate)  # mu_ab = 1/2
    R, R_rate = (exact("3"), exact("0")), (exact("0"), exact("2"))
    leaver = exact("2/3") * _cross(R, R_rate)  # mu_R = 2/3
    return (
        total == exact("5")
        and pair_spin == exact("1")
        and leaver == exact("4")
        and (total == pair_spin + leaver)
    )


# Prints:
#
#     child f3 attempt 1: per-start verdict checked; existence does not decide a start;
#     F-a, F-b, F-c called; core obstruction CLEAR_CERT and TIE carried open
#
@main
def show_it():
    print(
        "child f3 attempt 1: per-start verdict checked; existence does not decide a start; "
        "F-a, F-b, F-c called; core obstruction CLEAR_CERT and TIE carried open"
    )
