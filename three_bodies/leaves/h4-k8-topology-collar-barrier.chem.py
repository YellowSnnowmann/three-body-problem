"""Scalar checks for h4-k8-topology-collar-barrier.

The topology is words in the .md file: chemlean cannot state continuity,
connectedness, openness or homeomorphism. Checked here is the real-number
algebra the argument uses, and the two counterexample inequalities.

The .md proves, from connectedness alone (no Jordan, no Schoenflies, no
invariance of domain):

  * a continuous injective band map F on B = [a,b] x S^1 with F(C) = C for a
    graph C satisfies "F(B+) in U+ and F(B-) in U-" exactly when the two edge
    latitudes land on the two sides (the edge condition E');
  * an end-preserving homeomorphism F~ of the cylinder fixing a graph C fixes
    each side, F~(U+) = U+, F~(U-) = U-, and no integer orbit crosses C;
  * the edge condition follows from the step bound S of h5 (s <= 13/10, and
    in particular h5's s <= 1/8);
  * both the edge condition and the hypothesis F(C) = C are necessary (two
    counterexamples).

It also proves the same barrier when C is an essential Jordan curve that is
not a graph, using the Jordan curve theorem and the winding number, whose
proofs were read (Hatcher, Prop. 2B.1 and Thm. 1.7) and are named in the .md;
and it builds the classical collar F~ from Jordan, Schoenflies and invariance
of domain (invariance of domain is itself a consequence of Jordan: Hatcher
Thm. 2B.3, proof read). The collar is a separate input and is shown in the .md
to be equivalent to a Schoenflies statement, so it cannot be made elementary.

No `sorry`. "Resting on assumptions" counts the scalar hypotheses of a
theorem and nothing else.
"""

from chemlean import *

# ---- the graph separation, and the shift that proves it (elementary) ----


@theorem
def the_shift_by_c_is_inverted_by_the_shift_back():
    """Psi(j, c) = j - c and its inverse j' + c compose to the identity."""
    j, c = unknown("j"), unknown("c")
    return show((j - c) + c == j) and show((j + c) - c == j)


@theorem
def the_side_test_is_the_sign_of_the_shift():
    """j > c iff j - c > 0, j < c iff j - c < 0, j = c iff j - c = 0, so the
    three sets {j > c}, {j < c}, {j = c} are the two open halflines and their
    common boundary 0 under the shift Psi."""
    j, c = unknown("j"), unknown("c")
    with given(j > c):
        top = show(j - c > 0)
    with given(j < c):
        bottom = show(j - c < 0)
    with given(j == c):
        mid = show(j - c == 0)
    return top and bottom and mid


# ---- the edge condition (E') from a step bound S ----


@theorem
def one_threshold_serves_the_end_and_the_graph():
    """The criterion at a high level: one J'' = max(J', c_max) both lies below
    the end test point (j > J'' gives j > J') and lies in U+ (J'' >= c_max).
    Used to select the side by end preservation alone, with no step bound."""
    j, j1, j2, m = (unknown(n) for n in ("j", "J1", "J2", "M"))
    with given(j2 >= j1, j2 >= m, j > j2):
        return show(j > j1) and show(j > m)


@theorem
def the_edge_condition_survives_to_thirteen_tenths():
    """S with s <= 13/10 is enough: 5 - s >= 37/10 > c and 2 + s <= 33/10 < c
    for every c in (33/10, 37/10)."""
    s, c = unknown("s", above=0), unknown("c")
    with given(s <= 13 / 10, c < 37 / 10):
        top = show(5 - s > c)
    with given(s <= 13 / 10, c > 33 / 10):
        bottom = show(2 + s < c)
    return top and bottom


@theorem
def the_edge_images_land_on_the_two_sides_at_the_h5_step():
    """h5's step s <= 1/8 places both edge circles strictly inside the sides:
    the high edge 5 goes to j >= 5 - 1/8 = 39/8 > 37/10 > c, the low edge 2 to
    j <= 2 + 1/8 = 17/8 < 33/10 < c."""
    s = unknown("s", above=0)
    with given(s <= 1 / 8):
        return show(5 - s > 37 / 10) and show(2 + s < 33 / 10)


@theorem
def the_edge_condition_holds_exactly_below_thirteen_tenths():
    """On the strip (33/10, 37/10) the edge condition is exactly s <= 13/10:
    s <= 13/10 gives both halves (first two facts), and s > 13/10 fails the
    top test at c = 37/10 (third fact). Sharp."""
    s, c = unknown("s", above=0), unknown("c")
    with given(s <= 13 / 10, c < 37 / 10):
        top = show(5 - s > c)
    with given(s <= 13 / 10, c > 33 / 10):
        bottom = show(2 + s < c)
    with given(s > 13 / 10):
        fail = show(5 - s < 37 / 10)
    return top and bottom and fail


# ---- necessity of the two hypotheses (two counterexamples) ----


@theorem
def the_reversed_band_map_fails_the_edge_condition():
    """T(j) = 12 - 2j sends the low edge 2 to 8 > 4 (above the level-4 graph,
    so not in U-) and the high edge 5 to 2 < 4 (not in U+); it fixes 4, so
    C = {j = 4} is its own invariant graph. It extends to the homeomorphism
    T of A, which swaps the ends. So an invariant graph, degree +1 edges and a
    homeomorphism extension are together not enough: (E') is needed."""
    return show(12 - 2 * 2 > 4) and show(12 - 2 * 5 < 4) and show(12 - 2 * 4 == 4)


@theorem
def the_reversed_band_map_is_decreasing():
    """T(j) = 12 - 2j is strictly decreasing in j, so it swaps the two ends."""
    j1, j2 = unknown("j1"), unknown("j2")
    with given(j1 < j2):
        return show(12 - 2 * j1 > 12 - 2 * j2)


@theorem
def the_translation_shows_f_of_c_equal_c_is_needed():
    """F(j, lam) = (j + 1, lam) is an end-preserving homeomorphism of A of
    step 1. With C = {j = 4}, F(C) = {j = 5} is not C, and F(U-) = {j < 3} is
    a proper subset of U- = {j < 4}: so F(U-) = U- fails. Thus F(C) = C is a
    needed hypothesis; an end-preserving homeomorphism that misses it breaks
    the barrier."""
    j = unknown("j")
    with given(j < 3):
        image = show(j + 1 < 4)
    return image and show(4 + 1 > 4)


# ---- where the circle sits, and the h5 shadow ends ----


@theorem
def the_invariant_circle_lies_in_the_band():
    """33/10 < c < 37/10 places the circle inside B = [a, b] = [2, 5] x S^1."""
    c = unknown("c")
    with given(c > 33 / 10, c < 37 / 10):
        return show(c > 2) and show(c < 5)


@theorem
def the_end_test_places_a_high_point_on_the_high_side():
    """The end-preservation test point: j > J and J >= c_max >= c give j > c,
    i.e. a point of {j > J} lies in U+ with no step bound."""
    j, m, c = unknown("j"), unknown("m"), unknown("c")
    with given(j > m, m >= c):
        return show(j > c)


@theorem
def the_shadow_endpoints_are_on_opposite_sides():
    """g_0 has j >= 39/10 > 37/10 (in U+); g_n has j <= 31/10 < 33/10 (in U-)."""
    return show(4 - 1 / 10 > 37 / 10) and show(3 + 1 / 10 < 33 / 10)


@theorem
def the_shadow_error_is_below_the_side_margin():
    """A base error delta < 1/10 leaves g_0 above 3.7 and g_n below 3.3."""
    d = unknown("d", above=0)
    with given(d < 1 / 10):
        return show(4 - d > 37 / 10) and show(3 + d < 33 / 10)


# ---- the location of the circle by the centred twist ratio (T') ----


@theorem
def the_graph_location_constants_are_inside_the_strip():
    """|j - 7/2| <= 3/20 gives 3.3 < j < 3.7: 67/20 > 33/10 and 73/20 < 37/10."""
    return show(7 / 2 - 3 / 20 > 33 / 10) and show(7 / 2 + 3 / 20 < 37 / 10)


@theorem
def the_fixed_offset_location_is_still_inside_the_strip():
    """With gamma_0 fixed (the golden ratio), the half width is 61/400 < 0.2:
    7/2 - 61/400 > 33/10 and 7/2 + 61/400 < 37/10."""
    return show(7 / 2 - 61 / 400 > 33 / 10) and show(7 / 2 + 61 / 400 < 37 / 10)


@theorem
def the_scale_free_location_bound():
    """(T'): m >= 10, s <= m/400, |rho| <= 1, |r(7/2)| <= s, m h <= 1 + s give
    h <= 3/20, so the invariant circle is inside the strip."""
    m, s, h = unknown("m"), unknown("s"), unknown("h")
    with given(m >= 10, s <= m / 400, h >= 0, m * h <= 1 + s):
        return show(h <= 3 / 20)


@theorem
def the_fixed_offset_location_bound():
    """Gamma_0 fixed: s <= 1/2 + m/400, m >= 10, m h <= 1 + s give h <= 61/400."""
    m, s, h = unknown("m"), unknown("s"), unknown("h")
    with given(m >= 10, s <= 1 / 2 + m / 400, h >= 0, m * h <= 1 + s):
        return show(h <= 61 / 400)


@theorem
def the_scale_free_ends_are_outside_the_band():
    """(T'): m >= 10, s <= m/400, |r(7/2)| <= s place the two ends strictly
    outside the band on opposite sides in BOTH orientations of the twist.
    If r is increasing (r_j >= m): r(5) >= r(7/2) + 3m/2 >= 3m/2 - s > 1 and
    r(2) <= r(7/2) - 3m/2 <= s - 3m/2 < -1. If r is decreasing (r_j <= -m):
    r(5) <= r(7/2) - 3m/2 <= s - 3m/2 < -1 and r(2) >= r(7/2) + 3m/2
    >= 3m/2 - s > 1. Either way r(5) and r(2) straddle 0, so IVT gives the zero
    whether r_j is positive or negative (the earlier pass stated only r_j > 0)."""
    m, s, r0, r5, r2 = (unknown(n) for n in ("m", "s", "r0", "r5", "r2"))
    with given(m >= 10, s <= m / 400, r0 >= -s, r5 >= r0 + 3 * m / 2):
        up_top = show(r5 > 1)
    with given(m >= 10, s <= m / 400, r0 <= s, r2 <= r0 - 3 * m / 2):
        up_bottom = show(r2 < -1)
    with given(m >= 10, s <= m / 400, r0 <= s, r5 <= r0 - 3 * m / 2):
        down_top = show(r5 < -1)
    with given(m >= 10, s <= m / 400, r0 >= -s, r2 >= r0 + 3 * m / 2):
        down_bottom = show(r2 > 1)
    return up_top and up_bottom and down_top and down_bottom


@theorem
def the_lambda_to_j_ratio_is_scale_free_and_small():
    """a <= 4 q B, B <= 11 m, q <= 1/10000 give a <= m/200: the (T') ratio
    |r_lambda|/|r_j| is free of the band width d."""
    q, a, bb, m = (unknown(n) for n in ("q", "a", "B", "m"))
    with given(q >= 0, q <= 1 / 10000, m > 0, bb >= 0, bb <= 11 * m, a <= 4 * q * bb):
        return show(a <= m / 200)


# ---- the collar: the disc automorphism that normalises a side ----


@theorem
def inversion_swaps_the_two_ends():
    """w -> 1/w sends j -> -j: a point with j < -5 has -j > 5, so the two ends
    of the cylinder are exchanged; this is the high end from the low one."""
    j = unknown("j")
    with given(j < -5):
        return show(-j > 5)


@theorem
def the_disc_automorphism_keeps_the_unit_circle():
    """phi_q(w) = (w - q)/(1 - conj(q) w) has |w - q|^2 - |1 - conj(q) w|^2 =
    (|w|^2 - 1)(1 - |q|^2); so |w| = 1 gives |phi_q(w)| = 1. This is the side
    normalisation the low collar uses."""
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def the_disc_automorphism_sends_q_to_zero():
    """phi_q(q) = 0: for |q| < 1 the denominator 1 - |q|^2 is positive."""
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 < 1):
        return show(1 - a**2 - b**2 > 0)
