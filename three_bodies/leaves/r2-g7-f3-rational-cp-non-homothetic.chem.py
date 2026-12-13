"""Leaf r2-g7-f3-rational-cp-non-homothetic: what can be decided on a rational E = 0 start.

See `r2-g7-f3-rational-cp-non-homothetic.md` of the same name. This file checks the exact
arithmetic and inequalities that the hand proof uses. Every other step is a named `sorry`.

JOINS BY READING (no program here checks them):
 J1. The tidal acceleration of a collinear pair (section 3 of the .md) is written by hand from
     Newton's law. Only the inequalities that bound it are checked here.
 J2. That the collinear flow has the isolated rest points and the saddle block of
     `f3-cp-structure` is read from that leaf (its sections 2, 5 and 6). The block check below
     repeats one step of it.
 J3. The dichotomy "no collision and not in HE' means completely parabolic" is read from
     `f3-cp-structure` section 7 (it rests on repo theorems read there as J1).
 J4. The conic of rational velocities (section 6) is checked here by exact arithmetic. That it
     is the whole set of rational velocities at those positions is hand algebra.
Sources: none read. Stable manifold theorem for a hyperbolic point, and the null-set fact for a
countable union of curves: textbook, NOT looked up, held as `sorry`s.
"""

from chemlean import *

# --- Part 1. The tidal bound on a collinear bound pair (BP lemma). ---------------------------

s, R = unknown("s", above=0), unknown("R", above=0)


@theorem
def tide_is_at_most_two_s_over_R_cubed():
    """1/R^2 - 1/(R+s)^2 = s (2R + s) / (R^2 (R+s)^2) is at most 2 s / R^3."""
    exact_form = show(1 / R**2 - 1 / (R + s) ** 2 == s * (2 * R + s) / (R**2 * (R + s) ** 2))
    bound = show(s * (2 * R + s) / (R**2 * (R + s) ** 2) <= 2 * s / R**3)
    return exact_form and bound


mu, m3, D = unknown("mu", above=0), unknown("m3", above=0), unknown("D", above=0)


@theorem
def a_bound_pair_with_a_far_third_body_is_pulled_in():
    """0 < s <= D and 4 m3 D^3 < mu R^3 give  -mu/s^2 + 2 m3 D / R^3 < -mu / (2 D^2).

    With mu = m1 + m2 this is the bound on the relative acceleration s'' of the pair: the pair
    pull is at most -mu/D^2 and the tide is under mu/(2 D^2). So s'' is below a fixed negative
    number once the third body is far, which cannot go on for ever with s > 0.
    """
    with given(s <= D, 4 * m3 * D**3 < mu * R**3):
        pull = show(-mu / s**2 <= -mu / D**2)
        tide = show(2 * m3 * D / R**3 < mu / (2 * D**2))
        return pull and tide


kappa, s0, v0, t = (unknown(n) for n in ("kappa", "s0", "v0", "t"))


@theorem
def constant_pull_in_ends_positivity():
    """kappa > 0, s0 >= 0, v0 >= 0, t >= 1 and kappa t >= 2 v0 + 2 s0 + 2 give s0 + v0 t - kappa t^2/2 < 0."""
    with given(kappa > 0, s0 >= 0, v0 >= 0, t >= 1, kappa * t >= 2 * v0 + 2 * s0 + 2):
        # v0 - kappa t / 2 <= -(s0 + 1), so the sum is at most s0 - t (s0 + 1) <= -1.
        step = show(v0 * t - kappa * t**2 / 2 <= -(s0 + 1) * t)
        return step and show(s0 - (s0 + 1) * t < 0)


# --- Part 2. The saddle block at an Euler rest point (collinear flow). ------------------------

nu, h, x = unknown("nu", above=0), unknown("h", above=0), unknown("x")


def block(z):
    return z**2 + nu / 2 * z - h


@theorem
def euler_rest_point_is_a_saddle_in_the_collinear_flow():
    """h > 0 (the line Hessian, checked in f3-cp-structure): one root above 0 and one below 0."""
    positive_root = show(block(0) < 0) and show(block(1 + h) > 0)
    # at z = -(nu/2 + 1 + h) the block is (nu/2 + 1 + h)(1 + h) - h > 0, and at 0 it is -h < 0.
    z = -(nu / 2 + 1 + h)
    negative_root = show(block(z) > 0)
    return positive_root and negative_root


# --- Part 3. The rational conic of velocities, and the expanding homothetic point on it. -------
# Equal masses 1, G = 1, bodies at -10, 0, 10, velocities (a, b, -a-b). E = 0 is
# a^2 + a b + b^2 = 1/4.  Parameter t: a = (t^2-1)/(2(t^2+t+1)), b = -t(t+2)/(2(t^2+t+1)).


def conic(tt):
    den = 2 * (tt**2 + tt + 1)
    return (tt**2 - 1) / den, -tt * (tt + 2) / den


@theorem
def conic_points_have_energy_zero():
    """For t in 0, 1, 2, 3, -2, 1/2: a^2 + a b + b^2 = 1/4, so T = U = 1/4 at positions -10, 0, 10."""
    ok = True
    for tt in ("0", "1", "2", "3", "-2", "1/2"):
        a, b = conic(exact(tt))
        ok = ok and (a**2 + a * b + b**2 == exact("1/4"))
        kinetic = (a**2 + b**2 + (a + b) ** 2) / 2
        potential = exact("1") / 10 + exact("1") / 10 + exact("1") / 20
        ok = ok and (kinetic == potential)
    return ok


@theorem
def conic_contains_both_homothetic_starts():
    """t = 0 gives (-1/2, 0, 1/2) (expanding, no hit). t = -2 gives (1/2, 0, -1/2) (hits at 40/3)."""
    a0, b0 = conic(exact("0"))
    a1, b1 = conic(exact("-2"))
    return a0 == exact("-1/2") and b0 == 0 and a1 == exact("1/2") and b1 == 0


@theorem
def conic_has_rational_non_homothetic_points():
    """t = 1, 2, 3 give rational velocities that are not (+-1/2, 0, -+1/2): E = 0 and not homothetic."""
    ok = True
    for tt in ("1", "2", "3"):
        a, b = conic(exact(tt))
        ok = ok and not (b == 0)
    a2, b2 = conic(exact("2"))
    return ok and a2 == exact("3/14") and b2 == exact("-4/7")


# --- Hand joins and open statements, each a named sorry. -------------------------------------


@theorem
def stable_manifold_of_a_hyperbolic_rest_point():
    """The orbits that tend to a hyperbolic rest point lie in an immersed manifold of dimension = number of stable roots."""
    return sorry(
        "textbook, not looked up: stable manifold theorem for a hyperbolic equilibrium. Used for"
        " the collinear reduced flow, whose phase space X_C has dimension 2 and whose rest points"
        " are isolated saddles (one stable root), so the stable set is a union of curves"
    )


@theorem
def a_countable_union_of_curves_is_null_in_a_surface():
    """Standard measure theory (H3 of f3-cp-structure), used in X_C and then times (0, infinity)."""
    return sorry("textbook, not looked up: countable union of C^1 curves in a 2-manifold is null")


@theorem
def no_collision_and_not_completely_parabolic_means_he_prime():
    """f3-cp-structure section 7 items 1 to 3. Read from that leaf, which reads four repo files."""
    return sorry(
        "hand join: f3-cp-structure sec 7 (rests on fact_zero_push, fact_zero_all_part,"
        " fact_zero_one_leaves, fact_what_is_left, read there, not re-run here)"
    )


@theorem
def hit_is_found_in_finite_time():
    """general_theorem item 3: the method ends with no T if two ever come within d."""
    return sorry(
        "hand join: general_theorem.chem.py item 3 and a_hit_or_a_leaver_with_speed_to_spare_is_"
        "always_found, read, not re-run. Hit means within d, d > 0 (an open event)"
    )


@theorem
def rational_energy_zero_has_rational_distances():
    """E = 0 with rational data forces all three distances to be rational (rests on a1)."""
    return sorry(
        "hand join: a1 (sqrt independence, proved by hand in a1-sqrt-independence.md, held as a"
        " sorry there). Group U by square-free part; each non-trivial class is a sum of positive"
        " terms, so it cannot vanish"
    )


@theorem
def a_rational_start_on_the_stable_curve_other_than_the_homothetic_one():
    """OPEN (i). Is there a rational E = 0 start, completely parabolic, not exactly homothetic?"""
    return sorry(
        "open, new mathematics: a rational point on the stable set W^s of a central configuration"
        " other than the rest point itself. Not found and not excluded here"
    )


@theorem
def near_a_non_collinear_cp_state_some_state_comes_within_d():
    """OPEN (ii, general case). Needs the small-spin statement U2' of the .md."""
    return sorry(
        "open: f3-no-open-clearance-near-euler-cp U2 for non collinear starts. A bound pair is not"
        " a hit: its spin can be large and then it clears. Not shown, and the growth law of the"
        " pair spin suggests that it can fail"
    )


@theorem
def total_verdict_on_r0_is_equivalent_to_nohit_being_r_e():
    """A correct halting HIT-or-NOHIT decider on R0 exists iff the NOHIT starts in R0 are r.e."""
    return sorry(
        "hand proof in section 8 of the .md: dovetail the hit search with the NOHIT enumerator;"
        " conversely read NOHIT off the decider. Needs only that HIT is r.e. (hit_is_found_in_finite_time)"
    )


@main
def show_it():
    print("BP lemma bounds, saddle block, rational conic checked; eight hand joins named as sorries")
