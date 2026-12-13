"""b4-f-foundations-f3-clearance-of-parabolic-orbits.chem.py.  See the `.md` of the same name.

What this file checks, in exact arithmetic and with no float:

1. The clearance of a completely parabolic orbit is the comparison of its minimum gap m(x) with the
   hit distance d: a gap at least m exceeds d when m does, and an attained minimum at most d is a
   hit.  So the verdict on the parabolic set is decided by the single number m(x).
2. The strong reading "every parabolic orbit clears the fixed d" is FALSE: the expanding Euler
   homothetic orbit at shape (-1, 0, 1) is parabolic (E = 0, all part) and has a gap 1 <= 10 at
   t = 0, so it hits distance 10.
3. The clearing case, exactly: the expanding homothetic orbit at shape (-10, 0, 10) has gaps
   10, 10, 20, so its minimum gap is 10 and it clears every d < 10.
4. The timeout refutation: the collapsing homothetic orbit (speeds 1/2, 0, -1/2) is an E = 0 start
   that hits at t = 40/3, and its L = mu^2 scaling family hits at 40 mu^3 / 3, so no finite horizon
   certifies NOHIT at E = 0.
5. The energy split: a positive-speed escape forces a bound pair (negative pair energy), but not a
   clearance floor, so an escape certificate is not a NOHIT certificate.

The named `sorry`s are the split of the lemma:
  - the_parabolic_minimum_gap_is_attained            hand analysis (compactness); see the .md
  - conditional_report_is_sound                      read join to F-b and F-c (repo, no sorry)
  - no_bounded_orbit_at_zero_energy                  read join to F-a and the HIT/noCOLL split
  - clearance_on_the_residual_branch_is_the_gap_comparison   read join to F-b
  - effective_clearance_on_the_residual_branch       OPEN: the residual r27, carried not closed

Joins by reading, not checked here: the hypothesis matching in the first joins, that the letters of
the energy split are the Jacobi pair/leaver variables, that the homothetic ansatz solves Newton for
a central configuration (f3-exact-homothetic-clearance and its Euler splice, read), and the Kepler
pericentre step.  No source rests on an unread paper.
"""

from chemlean import *

a0 = exact("10")
v0 = exact("1/2")


# --- 1. The clearance of a parabolic orbit is the comparison m(x) vs d. ---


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
    """If the minimum gap m is at most d and is attained by a gap g (g = m), then g <= d at that
    finite time: HIT(d).  With the theorem above, CLEAR(d) iff m > d."""
    m = unknown("m")
    g = unknown("g")
    d = unknown("d")
    with given(g == m, m <= d):
        return show(g <= d)


# --- 2. The strong reading is false: a parabolic orbit can hit the fixed distance. ---


@theorem
def the_small_homothetic_parabolic_orbit_hits_distance_ten():
    """Shape (-1, 0, 1): the gaps are 1, 1, 2 and the smallest is 1.  The expanding Euler homothetic
    orbit (masses 1, 1, 1; E = 0; all part) has every gap rising, so its minimum gap is 1 at t = 0;
    with 1 <= 10 it is a hit for distance 10.  So "every parabolic orbit clears" is false."""
    gaps = [exact("1"), exact("1"), exact("2")]
    return min(gaps) == exact("1") and min(gaps) <= exact("10")


# --- 3. The clearing case, exactly. ---


@theorem
def the_clearing_homothetic_start_has_minimum_gap_ten():
    """Shape (-10, 0, 10): the gaps are 10, 10, 20 and the smallest is 10.  The expanding Euler
    homothetic orbit (masses 1, 1, 1; speeds -1/2, 0, +1/2; E = 0) has every gap rising, so its
    minimum gap is 10 and it clears every d < 10 (here d = 9)."""
    gaps = [exact("10"), exact("10"), exact("20")]
    return min(gaps) == exact("10") and min(gaps) > exact("9")


@theorem
def both_homothetic_directions_have_energy_zero():
    """Masses 1, 1, 1 at -10, 0, 10; speeds 1/2, 0, -1/2 (inward): T = 1/4, U = 1/4, E = 0.  The
    outward member is the same data with the speeds negated, so it also has E = 0 (T uses the
    squares); it is the member with every gap rising."""
    kinetic = exact("1/2") * (v0**2 + exact("0") + v0**2)
    potential = exact("1") / a0 + exact("1") / a0 + exact("1") / (2 * a0)
    return kinetic == exact("1/4") and potential == exact("1/4") and kinetic - potential == 0


# --- 4. The timeout refutation of NOHIT-by-timeout. ---


@theorem
def the_collapsing_start_is_parabolic_and_hits_at_forty_thirds():
    """The inward radial speed obeys a'^2 = 5/(2a); at a = 10 it is 1/4 = (1/2)^2.  The equation
    (3T/2)^2 (5/2) = a0^3 is solved by T = 40/3, the time all three meet at the origin."""
    t = exact("40/3")
    return exact("5") / (2 * a0) == v0**2 and (exact("3") * t / 2) ** 2 * exact("5/2") == a0**3


@theorem
def the_scaling_family_hits_after_any_horizon():
    """Scale by mu^2: a = 10 mu^2, v = 1/(2 mu), hit time T = (40/3) mu^3.  The law
    (3T/2)^2 (5/2) = a^3 holds for mu = 1, 2, 10, and T(2) = 8 T(1).  The hit times are unbounded,
    so for every horizon some member hits after it: a timeout certifies nothing at E = 0."""
    ok = True
    for mu in (exact("1"), exact("2"), exact("10")):
        t = exact("40/3") * mu**3
        a = a0 * mu**2
        ok = ok and (exact("3") * t / 2) ** 2 * exact("5/2") == a**3
    return ok and exact("40/3") * exact("2") ** 3 == 8 * exact("40/3")


# --- 5. The energy split: escape forces a bound pair, not a clearance floor. ---


@theorem
def escape_forces_a_negative_pair_energy():
    """E = 0 reads 0 = mu h + mu3 V^2 / 2 + U.  If the leaver speed is at least w and the separation
    is at least Lam, then mu h <= -mu3 w^2 / 2 + m3 M / Lam < 0: the pair is bound.  This bounds the
    pair's *energy*, not its *clearance*: a bound pair with small spin still comes within any d
    (Claim K of f3-no-open-clearance-near-euler-cp, read).  So the escape certificate is not a NOHIT
    certificate."""
    mu = unknown("mu", above=0)
    mu3 = unknown("mu3", above=0)
    h = unknown("h")
    V = unknown("V", above=0)
    w = unknown("w", above=0)
    U = unknown("U")
    m3 = unknown("m3", above=0)
    M = unknown("M", above=0)
    Lam = unknown("Lam", above=0)
    with given(
        exact("0") == mu * h + mu3 * V**2 / 2 + U,
        -m3 * M / Lam <= U,
        w <= V,
    ):
        bound = show(
            mu * h <= -(mu3 * w**2 / 2) + m3 * M / Lam,
            using=[w**2 <= V**2, m3 * M / Lam >= -U],
        )
    with given(
        mu * h <= -(mu3 * w**2 / 2) + m3 * M / Lam,
        mu3 * w**2 / 2 > m3 * M / Lam,
        mu > 0,
    ):
        negative = show(h < exact("0"))
    return bound and negative


# --- 6. The named sorries: the split of the lemma. ---


@theorem
def the_parabolic_minimum_gap_is_attained():
    """HAND ANALYSIS (shown in the .md, section 3): a completely parabolic orbit has all three gaps
    continuous, positive and tending to infinity, so each attains a positive minimum on
    [0, infinity); so does the smallest of the three.  Not machine-checked (real analysis, not the
    prover's language).  This is the one new step the literal clearance claim needs."""
    return sorry(
        "hand analysis: continuous on [0, infinity), positive and tending to infinity, attains a"
        " positive minimum (compactness); shown in the .md section 3, not in the prover"
    )


@theorem
def conditional_report_is_sound():
    """(i) READ JOIN: fact_what_is_left.what_is_left_at_zero_energy (no sorry) gives ALLPART from
    E = 0, noCOLL and not ESC; at_zero_energy_all_speeds_shrink_with_the_distances gives the speeds.
    Only the hypothesis matching is read, not the mathematics."""
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy (no sorry) gives ALLPART from"
        " E = 0, noCOLL, not ESC; at_zero_energy_all_speeds_shrink_with_the_distances gives the"
        " speeds. That the report's hypotheses are those theorems' hypotheses is read"
    )


@theorem
def no_bounded_orbit_at_zero_energy():
    """(ii) READ JOIN: if noCOLL, fact_what_is_left.at_zero_energy_the_size_grows_for_ever
    (no sorry) makes the largest distance pass every bound; if HIT(0) (a collision) there is
    no all-time solution. HIT(0)-or-noCOLL covers every start (not noCOLL means a gap reaches 0),
    and STAY is read as all-time-and-bounded."""
    return sorry(
        "hand join: fact_what_is_left.at_zero_energy_the_size_grows_for_ever (no sorry) gives"
        " an unbounded size under noCOLL; a collision (HIT(0)) has no all-time solution;"
        " HIT(0)-or-noCOLL covers every start and STAY is read as all-time and bounded"
    )


@theorem
def clearance_on_the_residual_branch_is_the_gap_comparison():
    """READ JOIN (F-b): at E = 0 a start with no collision and not ESC has ALLPART (F-b), so it is
    completely parabolic and, by the attainment, CLEAR(d) iff its minimum gap m(x) exceeds d.  With
    section 1 this makes the clearance verdict on every E = 0, not-ESC start the single comparison
    m(x) vs d."""
    return sorry(
        "hand join: fact_what_is_left.what_is_left_at_zero_energy (no sorry), E = 0 with no"
        " collision and not ESC gives ALLPART; with the attainment, CLEAR(d) iff m(x) > d for every"
        " such start"
    )


@theorem
def effective_clearance_on_the_residual_branch():
    """OPEN (residual f-foundations-r27).  Decide m(x) > d for every exact rational E = 0 start with
    no positive-speed escape.  This reduces to r38/O1 (decide whether a rational start is completely
    parabolic, i.e. m(x) > 0) together with the boundary tie r37 (decide m(x) vs d given m(x) > 0).
    Both open; no rational residual start is decided either way.  Carried, not closed."""
    return sorry(
        "open: decide m(x) > d for every exact rational E = 0 start with no positive-speed escape."
        " Reduces to r38/O1 (a rational completely parabolic start) plus the tie r37"
        " (m(x) = d). Not covered by what_is_left_is_open, which asks about the E < 0 kinds"
    )


# Prints:
#
#     parabolic clearance: verdict is the gap comparison; 5 named sorries
#
@main
def show_it():
    print("parabolic clearance: verdict is the gap comparison; 5 named sorries")
