"""Exact scalar content of b4-p-parabolic-a1-hypothesis-a-from-h16 (second pass).

The lemma derives, for the P1 node, the admissibility of the last outward crossing
(the leaf `p1-zero-speed-iff-gap-zero`'s Hypothesis A / join J6) and the
equivalence  (R -> infinity and R' -> 0)  <=>  (the crossing gap g = 0).

Second pass.  The first attempt derived admissibility from an H16(a) that already
contains "r <= a at every outward crossing", so its "A is derived" step was a
restatement of the hypothesis.  This pass derives admissibility from the energy
(NO-HIT, E < 0, R -> infinity), derives H16(d) from the exterior upper bound, and
drops the monotone-convergence sorry.  What is left as input:

  * note 15 exterior bounds, `note15_exterior_bounds`: while the pair is nearest
    and R >= S, with r <= a at the start of the stretch,
        -2K/R^2 <= R'' <= -K/(2R^2),   |Y x V| <= H,   r <= a,
    and the inner state stays in a fixed compact family.  Hand proof; its scalar
    steps are in `b_excursion.totum.py` and `b_radial.totum.py`.  This one input
    also carries the uniform SPIN FLOOR |s| >= sigma > 0 of note 16 section 6,
    i.e. the compact family of note 16 section 1, which the critical speed needs.
    Note 15 alone gives only the upper bound s^2 < n A^2/W, not a floor, so the
    floor is attributed to note 16 section 6 here, not to note 15.
  * the critical speed, `the_critical_speed_exists_and_is_unique`: note 16
    sections 1 to 4, for section data in the compact family there is exactly one
    speed v*(d;S) with R -> infinity and R' -> 0.  Hand proof under review.
  * determinism, `determinism_of_the_shot`: the future orbit is the shot of the
    crossing data (uniqueness for the ODE).  Textbook.

Checked here, as exact identities and inequalities:
  - f = R'^2 - 4/R has f' = 2 R'(R'' + 2/R^2) >= 0 on an ascent (R' >= 0) under
    the note-15 lower bound R'' >= -2/R^2, so f is nondecreasing on an ascent;
  - a fast escape (f >= delta > 0) has R'^2 >= delta, so R' is bounded below and
    does not tend to 0 (a fast escape is not a zero-speed departure);
  - at R' = 0, f = -4/R < 0, so a fast escape can never be followed by a turn
    while f stays nondecreasing (the two open outcomes are disjoint);
  - the exterior upper bound is a strictly negative acceleration 1/(2R^2) > 0;
  - after a descent R' <= 0 the next step does not raise R (turn => R bounded);
  - on the section R = S an unresolved speed has R'^2 <= 4/S, so R' <= 3/sqrt(S)
    (the crossing speed lies in the section family range);
  - ADMISSIBILITY, from the energy (new): the inner Jacobi energy eps = T - m/r
    with T >= 0 and eps <= -W/(2 M_in) gives r <= 2 m M_in / W, a fixed radius,
    so for R large the crossing radial distance is inside the note-15 radius;
  - the FAR POTENTIAL at a large radius (new): with E = -W, R > 4B/W gives
    E + 2B/R < -W/2, the bound that turns R -> infinity into eps < -W/(2 M_in);
  - the EXTERIOR BOUNDS from the Kepler data (new): R'' = h2/R^3 - g with
    0 <= h2 <= H2, (7/8)K/R^2 <= g <= (16/9)K/R^2 and R >= 8 H2/(3K) gives
    -2K/R^2 <= R'' <= -K/(2R^2), the scalar core of note 15;
  - g = v - v* = 0 exactly when v = v*.

Not checked (named sorries): the three inputs above.  No float run.  No outside
source was read.
"""

from totum import *

# ------------------------------------------------------------------ the terminal ascent


@theorem
def the_fast_quantity_is_nondecreasing_on_an_ascent():
    """f = R'^2 - 4/R.  df/dt = 2 R' R'' + 4 R'/R^2 = 2 R' (R'' + 2/R^2).
    With R' >= 0 and R'' >= -2/R^2 (note 15 lower bound) this is >= 0."""
    r, rd, rdd = unknown("R"), unknown("Rd"), unknown("Rdd")
    with given(r > 0, rd >= 0, rdd * r**2 + 2 >= 0):
        dfdt = 2 * rd * rdd + 4 * rd / r**2
        return show(dfdt == 2 * rd * (rdd + 2 / r**2)) and show(dfdt >= 0)


@theorem
def a_fast_escape_keeps_a_positive_radial_speed():
    """If f = R'^2 - 4/R >= delta > 0 at a time, then R'^2 >= delta > 0 there.
    With R' >= 0 this is R' >= sqrt(delta) > 0, so R' does not tend to 0: a fast
    escape is not a zero-speed departure."""
    r, rp2, delta = unknown("R", above=0), unknown("Rp2"), unknown("delta", above=0)
    with given(rp2 - 4 / r >= delta):
        return show(rp2 >= delta) and show(delta > 0)


@theorem
def at_a_turning_point_the_fast_quantity_is_negative():
    """At R' = 0, f = -4/R < 0.  Since f is nondecreasing on the ascent, a value
    f >= delta > 0 can never be followed by R' = 0: a fast escape never turns."""
    r = unknown("R", above=0)
    return show(0 - 4 / r < 0)


@theorem
def a_shot_that_ever_descends_stops_growing():
    """After a descent R' <= 0 the next step does not raise R: over a step dt >= 0,
    R(t+dt) <= R(t) + R'(t) dt <= R(t).  So a turning shot has bounded R and does
    not tend to infinity."""
    rd, dt = unknown("Rd"), unknown("dt")
    with given(rd <= 0, dt >= 0):
        return show(rd * dt <= 0)


@theorem
def the_exterior_upper_bound_is_a_negative_acceleration():
    """The note-15 upper bound R'' <= -1/(2R^2) is a strictly negative
    acceleration, so R' is strictly decreasing on the exterior."""
    r = unknown("R", above=0)
    return show(-1 / (2 * r**2) < 0)


@theorem
def an_unresolved_crossing_speed_lies_in_the_family_range():
    """On the section R = S an unresolved speed has R'^2 <= 4/S.  Writing
    x = R' sqrt(S) >= 0 gives x^2 <= 4, so x <= 2 <= 3 and R' <= 3/sqrt(S)."""
    x = unknown("x", above=0)
    with given(x**2 <= 4):
        return show(x <= 2) and show(x <= 3)


# ------------------------------------------------------------------ admissibility, from the energy


@theorem
def a_bound_pair_has_a_short_separation():
    """The inner Jacobi energy eps = T - m/r with T >= 0 and eps <= -W/(2 M_in)
    gives m/r >= W/(2 M_in), hence r <= 2 m M_in / W, a fixed radius.  This is the
    admissibility radius a of note 15 (a = 2 m1 m2 / |E| = 2 m M_in / W)."""
    m, r, kinetic, eps, W, Min = [unknown(n) for n in ("m", "r", "T", "eps", "W", "Min")]
    EX = [m == 2, r == 1, kinetic == 0, eps == -2, W == 2, Min == 1]
    with (
        given(m > 0, r > 0, kinetic >= 0, eps < 0, W > 0, Min > 0, example=EX),
        given(eps == kinetic - m / r, example=EX),
        given(eps <= -W / (2 * Min), example=EX),
    ):
        return show(r <= 2 * m * Min / W)


@theorem
def the_far_potential_leaves_the_inner_energy_negative():
    """E = -W, W > 0, B > 0, R > 4B/W: E + 2B/R < -W/2.  Since the inner energy is
    M_in eps <= E + (the far-potential magnitude 2B/R), a large radius forces
    eps < -W/(2 M_in) < 0, the hypothesis of the admissibility lemma above."""
    W, B, R = unknown("W", above=0), unknown("B", above=0), unknown("R", above=0)
    with given(R > 4 * B / W):
        return show(-W + 2 * B / R < -W / 2)


@theorem
def the_kepler_data_give_the_exterior_acceleration_bounds():
    """R'' = h2/R^3 - g, 0 <= h2 <= H2, (7/8) K/R^2 <= g <= (16/9) K/R^2, K > 0,
    R >= 8 H2/(3 K):  -2K/R^2 <= R'' <= -K/(2R^2).  This is the scalar core of the
    note-15 exterior bounds (g is the radial pull, in [7/8, 16/9] K/R^2)."""
    r, h2, H2, g, K = [unknown(n) for n in ("R", "h2", "H2", "g", "K")]
    EX = [r == 1, h2 == 0, H2 == 0, g == 1, K == 1]
    with (
        given(r > 0, K > 0, h2 >= 0, g > 0, example=EX),
        given(h2 <= H2, example=EX),
        given(8 * g * r**2 >= 7 * K, 9 * g * r**2 <= 16 * K, example=EX),
        given(3 * r * K >= 8 * H2, example=EX),
    ):
        rdd = h2 / r**3 - g
        return show(rdd >= -2 * K / r**2) and show(rdd <= -K / (2 * r**2))


@theorem
def the_gap_is_zero_exactly_at_the_critical_speed():
    """g = v - v*.  If v = v* then g = 0, and conversely g = 0 gives v = v*.  So
    'the crossing has gap zero' is exactly 'the crossing speed is the critical speed
    v*(d; S)'.  This theorem checks the direction v = v* => g = 0; the converse is the
    same trivial algebra (from v - v* = 0 conclude v = v*)."""
    v, vstar = unknown("v"), unknown("vstar")
    with given(v == vstar):
        return show(v - vstar == 0)


# ---------------- the three inputs that are not shown


@theorem
def note15_exterior_bounds():
    """Note 15: while the pair is nearest and R >= S, with r <= a at the start of
    the stretch, the outer radius keeps -2K/R^2 <= R'' <= -K/(2R^2), |Y x V| <= H,
    r <= a, and the inner state stays in a fixed compact family.  Hand proof; its
    scalar steps (the two R'' bounds above) are in b_excursion.totum.py and
    b_radial.totum.py.  The geometric inputs (|Y x V| <= H, the radial pull g in
    [7/8, 16/9] K/R^2, and the persistence of r <= a) are hand.

    This input ALSO carries the uniform spin floor |s| >= sigma > 0 of note 16
    section 6 (the compact family of note 16 section 1), which the critical speed
    needs for its section data.  Note 15 gives only the spin upper bound
    s^2 < n A^2/W, so the floor is attributed to note 16 section 6, not note 15."""
    return sorry(
        "note 15 exterior bounds: -2K/R^2 <= R'' <= -K/(2R^2), |Y x V| <= H, "
        "r <= a while nearest; plus note 16 sec 6 spin floor |s| >= sigma"
    )


@theorem
def the_critical_speed_exists_and_is_unique():
    """Note 16 sections 1 to 4: for section data in the compact family and S >= S0
    there is exactly one speed v*(d;S) in [0, 3/sqrt(S)] whose shot has
    R -> infinity and R' -> 0; below v* the shot turns, above it escapes fast, and
    the critical shot is unresolved forever (R' >= 0, R'^2 <= 4/R).  A hand proof
    under review.  Uniqueness is the global comparison argument of note 16 sections
    3 to 4; it is not a consequence of the scalar bounds checked in this file."""
    return sorry("critical speed: note 16 sections 1-4, one speed with R -> infinity and R' -> 0")


@theorem
def determinism_of_the_shot():
    """The orbit after a crossing is the shot of its own crossing data (uniqueness
    for the ODE).  Textbook; used to identify the terminal tail with a section
    shot."""
    return sorry("determinism: the future orbit is the shot of the crossing data")
