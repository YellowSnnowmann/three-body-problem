"""Leaf b6-focus-f-f3-a3: the F3 clearance child, an independent third pass.

Node F3 of LEAF_B.md, child of F: on exact rational energy-zero starts that the parent's
finite tracking has not resolved as a hit or as a positive-speed escape, decide clearance.
The statement, the hand proofs, the corrections and the precise blocker are in the .md of
the same name.

This program is exact (no float). It checks, with no sorry of its own:

1.  The two verdict-layer residuals, `conditional_report_is_sound` and
    `no_bounded_orbit_at_zero_energy`, have their *mathematical* content machine-checked
    here by calling F-a, F-b, F-c of `fact_what_is_left.chem.py` (which have no sorry).
    What stays a join by reading is only the model-to-code step: that the report carries
    these hypotheses. Section 1.
2.  The corrected boundedness split. The node's `no_bounded_orbit_at_zero_energy` joined
    HIT / NOHIT; a HIT(d) with d > 0 is not a collision and does not kill the all-time
    solution. The counterexample is an exact rational expanding homothetic start that HITs
    d = 10 at t = 0 and exists for all time. The correct split is collision / no collision.
    Sections 2 and 3.
3.  The homothetic slice is decided exactly, and the tie m(x) = d is nonempty at rational
    data: masses 2, 1, 2 at -3, 0, 3 with velocities -1, 0, 1 have E = 0 and minimum gap
    3 exactly, so d = 3 is a tie (a HIT at t = 0) and every rational d < 3 clears. Section 4.
4.  Clearance and a hit are exact complements, so deciding clearance is deciding the
    reachability predicate "some gap is at most d at some finite time". Section 5.
5.  The checkable algebra of the spin-floor residual: the gate-free clearance inequality
    (sign of the pair energy irrelevant) and the strict pair-energy ceiling at E = 0
    escape. On the child's class (not ESC) the floor is vacuous; it belongs to F2.
    Sections 6 and 7.

The one `sorry` is the precise blocker of the child itself:

- the_per_start_clearance_decision: decide m(x) > d, equivalently "some gap <= d", for
  every exact rational E = 0 start on the not-ESC branch. It is a reachability predicate
  (Sigma^0_1) on the null closed parabolic set, with no open certificate at a parabolic
  state and the boundary m = d attained by rational data. Section 8.
"""

from chemlean import *

_left = use("../fact_what_is_left")


# ============================================================ 1. The verdict-layer facts


@theorem
def the_zero_energy_facts_are_checked():
    """The mathematical content of `conditional_report_is_sound`: F-b (E = 0, no hit, not ESC
    => all three part) and F-c (the speeds tend to 0), plus F-a (the size grows for ever under
    no hit), called from fact_what_is_left. That file has no sorry, so neither does this call.

    The only part not machine-checked is the model-to-code reading: that the report prints
    CP with exactly these hypotheses, including not ESC. Chemlean has no theory of Python
    programs, so that join cannot be a theorem (see the .md, and
    b4-f-foundations-three-kinds-and-search-joins section 6).
    """
    return (
        _left.at_zero_energy_the_size_grows_for_ever()
        and _left.what_is_left_at_zero_energy()
        and _left.at_zero_energy_all_three_part_and_the_speeds_tend_to_0()
    )


# ============================================================ 2. The corrected split


@theorem
def the_corrected_boundedness_split_covers_every_start():
    """STAY is "the motion exists for all time and is bounded". The two facts are:

      a collision leaves no all-time solution;    (collision => not all-time)
      with no collision, F-a makes the size unbounded;   (no collision => not bounded)

    Over every truth value of (collision, all-time, bounded) that meets both facts, NOT STAY
    holds, and at least one such value is met. So the split is collision / no collision, not
    HIT(d) / NOHIT(d): a plain pass within d is not a collision.
    """
    seen = []
    for collision in (True, False):
        for all_time in (True, False):
            for bounded in (True, False):
                facts = (not collision or not all_time) and (collision or not bounded)
                if facts:
                    seen.append(int(not (all_time and bounded)))
    return len(seen) > 0 and all(x == 1 for x in seen)


# ============================================================ 3. HIT is not a collision


@theorem
def a_hit_with_d_positive_keeps_the_all_time_solution():
    """Masses 2, 1, 2 at -3, 0, 3, velocities -1, 0, 1: E = 0 (T = U = 2), exact rational data.
    The gaps at t = 0 are 3, 3, 6, all at most d = 10, so the start is HIT(10) at t = 0.

    The outward homothetic orbit has s(t) = (1 + (3/2)(1/3) t)^(2/3) >= 1 for every t >= 0
    (hand: s(0) = 1 and s' = lambda / s^(1/2) > 0), so this start has an all-time solution.
    Hence "HIT => no all-time solution" is false for the repository's HIT(d), on rational data.
    It is true only for a collision. This is the correction of `no_bounded_orbit_at_zero_energy`.
    """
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


# ============================================================ 4. The homothetic slice, and the tie


@theorem
def the_rational_homothetic_start_is_a_tie_at_gap_three():
    """Masses 2, 1, 2 at -3, 0, 3, velocities -1, 0, 1: E = 0 (T = U = 2).

    The outward homothetic orbit has s(t) = (1 + (3/2)(1/3) t)^(2/3) >= 1 (hand: s(0) = 1 and
    s' > 0), so the gaps are s*3, s*6, s*3 and the minimum gap is 3, attained at t = 0. Thus
    at d = 3 the start is HIT (gap 3 <= 3), and for every rational d < 3 it clears: the
    homothetic slice is decided by the single rational comparison m(x) > d. The tie
    m(x) = d is attained at t = 0 for exact rational data, so a "decide m(x) > d" rule must
    carry the equality case.
    """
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
    d_tie = three
    d_below = exact("5/2")
    return (
        kinetic == two
        and u == two
        and kinetic - u == 0
        and gap_left == three
        and gap_mid == three
        and gap_full == six
        and gap_left <= d_tie  # HIT at d = 3, attained at t = 0
        and gap_left > d_below  # CLEAR for a representative rational d < 3
    )


# ============================================================ 5. Clearance is the negation of a hit


@theorem
def a_gap_is_hit_or_clear_and_never_both():
    """For a gap value g and a threshold d, "g <= d" (a hit at that time) and "g > d" (clear at
    that time) are exact complements. Over exact samples that include the tie g = d, exactly
    one holds. Taking this over all times, CLEAR(d) = NOT HIT(d), so deciding clearance is
    deciding the reachability predicate "some gap is at most d at some finite time".
    """
    d = exact("3")
    gaps = [exact("0"), exact("1"), exact("3"), exact("6")]
    return all((g <= d) != (g > d) for g in gaps) and all((g <= d) or (g > d) for g in gaps)


# ============================================================ 6. The gate-free clearance inequality


dd = unknown("dd", "m", above=0)
g_pull = unknown("g_pull", "m^3 s^-2", above=0)
cc = unknown("cc", "m^2 s^-1", above=0)
pp = unknown("pp", "m^2 s^-1", above=0)
hh = unknown("hh", "m^2 s^-2")
qq = unknown("qq", "m^2 s^-2")  # any sign
rp2 = unknown("rp2", "m^2 s^-2", above=0)  # r'^2 >= 0


@theorem
def the_clearance_threshold_holds_for_any_sign_of_the_pair_energy():
    """Near a pair: 2 h d^2 = d^2 r'^2 + c^2 - 2 g d, with c >= p and h <= q. If
    p^2 > 2 q d^2 + 2 g d then the distance stays above d. No sign of q is used, so the
    gate q < 0 is unnecessary (r24 / r26, part A). At E = 0 escape q = h_inf < 0 anyway
    (section 7), but the inequality does not need it.
    """
    with given(
        2 * hh * dd**2 == dd**2 * rp2 + cc**2 - 2 * g_pull * dd,
        cc >= pp,
        hh <= qq,
    ):
        c_sq = cc**2 - pp**2 >= 0
        h_gap = dd**2 * (qq - hh) >= 0
        r_term = dd**2 * rp2 >= 0
        return show(pp**2 <= 2 * qq * dd**2 + 2 * g_pull * dd, using=[c_sq, h_gap, r_term])


@theorem
def the_clearance_threshold_rules_out_the_boundary():
    """With p^2 > 2 q d^2 + 2 g d the boundary inequality of the previous theorem is false, so
    the distance cannot reach d: the pair clears d. The sign of q is still irrelevant."""
    with given(pp**2 > 2 * qq * dd**2 + 2 * g_pull * dd):
        return show(not (pp**2 <= 2 * qq * dd**2 + 2 * g_pull * dd))


# ============================================================ 7. The pair ceiling at E = 0 escape


mu_ab = unknown("mu_ab", "", above=0)
mu_R = unknown("mu_R", "", above=0)
m3 = unknown("m3", "", above=0)
Mtot = unknown("Mtot", "", above=0)
Lam = unknown("Lam", "", above=0)
ww = unknown("ww", "", above=0)
V2 = unknown("V2", "", above=0)
hpair = unknown("hpair", "")  # pair Kepler energy per unit reduced mass
Uc = unknown("Uc", "")


@theorem
def the_escape_forces_a_pair_energy_ceiling():
    """Jacobi split at E = 0: 0 = mu_ab h + mu_R V^2/2 + Uc, with V^2 >= w^2 and
    Uc >= -m3 Mtot/Lam => mu_ab h <= -mu_R w^2/2 + m3 Mtot/Lam.
    """
    with given(
        mu_ab * hpair == -mu_R * V2 / 2 - Uc,
        ww**2 <= V2,
        Uc >= -m3 * Mtot / Lam,
        mu_R > 0,
        m3 > 0,
        Mtot > 0,
        Lam > 0,
        mu_ab > 0,
    ):
        gain = mu_R * (V2 - ww**2) / 2 >= 0
        slack = Uc + m3 * Mtot / Lam >= 0
        return show(mu_ab * hpair <= -mu_R * ww**2 / 2 + m3 * Mtot / Lam, using=[gain, slack])


@theorem
def the_pair_ceiling_is_negative_beyond_the_threshold():
    """-mu_R w^2/2 + m3 Mtot/Lam < 0 exactly when Lam > 2 m3 Mtot / (mu_R w^2)."""
    with given(Lam > 2 * m3 * Mtot / (mu_R * ww**2), mu_R > 0, m3 > 0, Mtot > 0, ww > 0):
        return show(-mu_R * ww**2 / 2 + m3 * Mtot / Lam < 0)


@theorem
def the_pair_energy_is_negative_at_zero_energy_escape():
    """At E = 0 with a leaver of speed >= w beyond the threshold, h < 0: the pair is bound.

    This is the checkable half of the spin-floor residual (r26). The conclusion that matters
    for clearance, a positive limiting spin c_inf, is a scattering datum (section 8 of the
    .md), not a function of the conserved data. On the child's class (not ESC) it does not
    apply: there is no positive-speed escape.
    """
    cel = unknown("cel", "")
    with given(hpair * mu_ab <= cel, cel < 0, mu_ab > 0):
        bounded_pair = show(hpair < 0)
    return (
        the_escape_forces_a_pair_energy_ceiling()
        and the_pair_ceiling_is_negative_beyond_the_threshold()
        and bounded_pair
    )


# ============================================================ 8. The blocker


@theorem
def the_per_start_clearance_decision():
    """OPEN: the precise blocker of the child.

    For every exact rational E = 0 start on the not-ESC branch, decide whether m(x) > d,
    equivalently whether the trajectory ever has a gap at most d at a finite time.

    Why it is not done here:
    - At E = 0 the not-ESC, not-colliding starts are exactly the completely parabolic ones
      (F-b), on which m is attained; the colliding starts are HIT with m = 0. So the decision
      is exactly the reachability predicate "some gap <= d" on a null closed set.
    - At a parabolic state no relatively open set certifies CLEAR: scaled copies land on both
      sides of d (f3-no-open-clearance-near-euler-cp, Theorem T of the rational-cp leaf), so
      interval and validated-enclosure methods cannot prove the negative side.
    - The boundary m = d is attained and is realised by exact rational data (the homothetic
      tie of section 4), so an exact test must carry the equality.
    - The homothetic slice is decided (section 4); a rational start off it has no known finite
      certificate of CLEAR.
    This is a per-start predicate, not the upstream existence question r38/O1: that question
    asks whether some rational non-homothetic parabolic start exists, and it evaluates
    nothing at the given x. A per-start decision for every x would answer it; it does not
    answer the per-start question.
    """
    return sorry(
        "open: decide m(x) > d, i.e. whether some gap is at most d at a finite time, for every "
        "exact rational E = 0 start on the not-ESC branch. A reachability predicate on the null "
        "closed parabolic set; no open certificate at a parabolic state; the tie m = d is attained "
        "by rational data; the homothetic slice is decided, a start off it has no known finite "
        "CLEAR certificate. Not the upstream existence question r38/O1."
    )


# Prints:
#
#     zero-energy facts checked; corrected split checked; HIT is not a collision; homothetic tie;
#     clearance is the negation of a hit; gate-free threshold and pair ceiling checked; one open
#     per-start clearance decision
#
@main
def show_it():
    print(
        "zero-energy facts checked; corrected split checked; HIT is not a collision; "
        "homothetic tie; clearance is the negation of a hit; gate-free threshold and pair "
        "ceiling checked; one open per-start clearance decision"
    )
