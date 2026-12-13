from chemlean import *

# Lemma c5-s2tail-A5-consistency-check-against-subtree-H.
# See c5-s2tail-A5-consistency-check-against-subtree-H.md.
#
# Does the GMPS regime of A1 meet the family of subtree H (note 184)?
# Answer here: no, for every eta below a positive eta_pl. The separating
# hypothesis is the energy interval |E + 1/2| <= eta p^2 (with floor one).
#
# This file checks the algebra. The dynamics are joins by reading:
#  J-100. Note 100 section 1 (hand proof there, read): along a sequence with
#         P -> infinity, E + 1/2 = o(1/P), |A0| -> 1, recurrent future and weak floor,
#         |k x A0| -> 0.  Sorry `note_100_statement_holds`.
#  J-G.   The GMPS orbits used by A1 keep a positive floor for all time (A1's join).
#         Sorry `gmps_orbits_keep_a_positive_floor`.
#  J-cp.  The contrapositive of J-100 gives one eta_pl > 0 (a sequence argument, by hand
#         in the markdown, section 3).
#  J-U.   Units of notes 95 and 183: floor one, inner gravitational parameter one,
#         p^2 = 1/P up to a factor 1 + O(p).  By reading.
#  J-E.   At parabolic infinity the total energy is the pair's Kepler energy (A1's J-E).
# The quantitative value eta_pl = 5|delta|/8 (section 5) is a heuristic and a sorry.
# Nothing below is a float run.


# --- 1. Energy excess in floor units -------------------------------------------------


@theorem
def energy_excess_in_floor_units():
    """Floor d, pair axis a (same units), outer at parabolic infinity: in floor-one units
    the energy is -d/(2a), so E + 1/2 = (a - d)/(2a)."""
    a, d = unknown("a"), unknown("d")
    with given(a > 0, d > 0):
        E = -d / (2 * a)
        return show(E + exact("1/2") == (a - d) / (2 * a))


@theorem
def the_floor_window_of_A1_gives_an_excess_at_least_half_the_eccentricity():
    """A1 chooses d <= a(1 - e_max) - s with slack s >= 0. Then E + 1/2 >= e_max/2 + s/(2a)."""
    a, d, e, s = unknown("a"), unknown("d"), unknown("e"), unknown("s")
    with given(a > 0, d > 0, e >= 0, s >= 0, d <= a * (1 - e) - s):
        E = -d / (2 * a)
        return show(E + exact("1/2") >= e / 2 + s / (2 * a))


@theorem
def the_A1_instance_has_excess_three_twentieths():
    """A1's instance: a = 1, d = 7/10. Then E + 1/2 = 3/20, of order one."""
    a, d = exact("1"), exact("7/10")
    return -d / (2 * a) + exact("1/2") == exact("3/20")


@theorem
def an_order_one_excess_leaves_every_window():
    """If E + 1/2 = 3/20 and eta p^2 < 3/20 then |E + 1/2| > eta p^2."""
    eta, p = unknown("eta"), unknown("p")
    with given(eta > 0, p > 0, eta * p**2 < exact("3/20")):
        return show(exact("3/20") > eta * p**2)


# --- 2. The planar case of the note 100 bracket ----------------------------------------


@theorem
def planar_multiplier_is_minus_one():
    """F(c) = (1 - 5c^2)/4 is -1 whenever c^2 = 1."""
    c = unknown("c")
    with given(c**2 == 1):
        return show((1 - 5 * c**2) / 4 == -1)


@theorem
def planar_second_term_vanishes():
    """Planar: m = c k with c^2 = 1 and |k| = 1. Then k - c m = (1 - c^2) k = 0, per component."""
    c, k1 = unknown("c"), unknown("k1")
    with given(c**2 == 1):
        m1 = c * k1
        return show(k1 - c * m1 == 0)


@theorem
def planar_cross_product_is_the_whole_of_A():
    """k = (0, 0, sigma), sigma^2 = 1, A = (A1, A2, 0) in the plane: |k x A|^2 = |A|^2."""
    sg, A1, A2 = unknown("sigma"), unknown("A1"), unknown("A2")
    with given(sg**2 == 1):
        # k x A = (k2 A3 - k3 A2, k3 A1 - k1 A3, k1 A2 - k2 A1) with k = (0, 0, sg), A3 = 0
        x, y, z = -sg * A2, sg * A1, exact("0")
        return show(x**2 + y**2 + z**2 == A1**2 + A2**2)


# --- 3. The forced point of a linear passage map (section 5, heuristic model) ---------


@theorem
def a_step_with_forcing_is_a_rotation_about_the_forced_point():
    """e' = R e + (I - R) f.  Then e' - f = R (e - f), per component."""
    c, s, e1, e2, f1, g2 = (unknown(n) for n in ("c", "s", "e1", "e2", "f1", "f2"))
    Re1, Re2 = c * e1 - s * e2, s * e1 + c * e2
    Rf1, Rf2 = c * f1 - s * g2, s * f1 + c * g2
    n1, n2 = Re1 + f1 - Rf1, Re2 + g2 - Rf2
    v1, v2 = e1 - f1, e2 - g2
    return show(n1 - f1 == c * v1 - s * v2) and show(n2 - g2 == s * v1 + c * v2)


@theorem
def a_rotation_keeps_the_distance_to_the_forced_point():
    c, s, v1, v2 = (unknown(n) for n in ("c", "s", "v1", "v2"))
    with given(c**2 + s**2 == 1):
        return show((c * v1 - s * v2) ** 2 + (s * v1 + c * v2) ** 2 == v1**2 + v2**2)


@theorem
def on_the_far_half_plane_the_eccentricity_is_at_least_the_forced_one():
    """If f . v >= 0 then |f + v|^2 >= |f|^2."""
    f1, f2, v1, v2 = (unknown(n) for n in ("f1", "f2", "v1", "v2"))
    with given(f1 * v1 + f2 * v2 >= 0):
        return show((f1 + v1) ** 2 + (f2 + v2) ** 2 >= f1**2 + f2**2)


@theorem
def an_exact_instance_from_a_circle_reaches_the_forced_size():
    """R with cos 119/169, sin 120/169 (an angle below pi/2). Forced point (1, 0), start e = 0.
    Within 4 steps some |e_n|^2 >= 1 (in fact |e_n| = |f + R^n(-f)| and the far side is reached)."""
    c, s = exact("119/169"), exact("120/169")
    f = (exact("1"), exact("0"))
    e = (exact("0"), exact("0"))
    best = exact("0")
    for _ in range(4):
        e = (c * e[0] - s * e[1] + f[0] - (c * f[0] - s * f[1]), s * e[0] + c * e[1] + f[1] - (s * f[0] + c * f[1]))
        sq = e[0] ** 2 + e[1] ** 2
        if sq > best:
            best = sq
    return best >= 1


# Prints:
#
#     A5: algebra of the energy separation checked; dynamics rest on J-100 and J-G
#
@main
def run():
    print("A5: algebra of the energy separation checked; dynamics rest on J-100 and J-G")


# --- Not shown. Named sorries. -----------------------------------------------------------


@theorem
def note_100_statement_holds():
    """J-100: note 100 section 1, statement (2), for planar data. A hand proof in note 100,
    read, not checked by any program."""
    return sorry("note_100_statement_holds")


@theorem
def gmps_orbits_keep_a_positive_floor():
    """J-G of A1: every orbit of the GMPS set used by A1 has inf over all t of the three gaps > 0,
    and is oscillatory in at least one time direction. GMPS sections 4 to 6 (not read)."""
    return sorry("gmps_orbits_keep_a_positive_floor")


@theorem
def planar_passage_map_has_forced_point_of_size_w_p2():
    """Heuristic only, not used by the main claim: in note 183 units the planar passage map is
    e -> R_theta e + (I - R_theta) e_f + o(p^5), theta ~ p^3, |e_f| = (5|delta|/4)|A| p^2 (1 + o(1)),
    so eta_pl can be taken near 5|delta|/8. The coplanar octupole forced eccentricity formula
    is quoted from memory, not read."""
    return sorry("planar_passage_map_has_forced_point_of_size_w_p2")
