"""Scalar part of lemma h311 (small binary eccentricity from the distance floor).

Joins by reading, none checked here: (J1) note 89 (3), the periapsis bound
a(1-e) >= 1 - 2512 gamma a^4/R^3 on a window of the safe prefix; (J2) the
inner energy is -1/2 + (outer binding) + tide, with tide O(p^6) by a Taylor
expansion; (J3) R >= 1/(3 p^2). Their named sorries stand at the end. The
theorems below check only the arithmetic that turns J1 and J2 into e = O(d p^2).
"""

from chemlean import *


@theorem
def periapsis_inequality_bounds_a_times_e():
    """a(1-e) >= 1-th with th >= 0 gives a e <= a - 1 + th."""
    a, e, th = unknown("a"), unknown("e"), unknown("th")
    with given(a > 0, e >= 0, th >= 0, a * (1 - e) >= 1 - th):
        return show(a * e <= a - 1 + th)


@theorem
def inner_axis_is_one_plus_order_x():
    """a(1-2x) = 1, -1/4 <= x <= y <= 1/4 give 2/3 <= a <= 2 and a-1 <= 4y."""
    a, x, y = unknown("a"), unknown("x"), unknown("y")
    with given(x <= y, y <= exact("1/4"), x >= -exact("1/4"), y >= 0, a * (1 - 2 * x) == 1):
        return show(a <= 2) and show(a >= exact("2/3")) and show(a - 1 <= 4 * y)


@theorem
def eccentricity_is_order_d_p_squared():
    """x <= 7 d P, th <= 2 d P, a(1-2x)=1, a e <= a-1+th give e <= 60 d P (P = p^2)."""
    a, e, x, th, d, P = (unknown(n) for n in ("a", "e", "x", "th", "d", "P"))
    with given(
        d > 0,
        P > 0,
        e >= 0,
        x >= -exact("1/4"),
        x <= 7 * d * P,
        7 * d * P <= exact("1/4"),
        th >= 0,
        th <= 2 * d * P,
        a * (1 - 2 * x) == 1,
        a * e <= a - 1 + th,
    ):
        return show(e <= 60 * d * P)


@theorem
def the_note_89_constants_fit():
    """15*2.04 + 2.04^3 < 157/4 and 16*157 = 2512."""
    c = exact("2.04")
    return show(15 * c + c**3 < exact("157/4")) and show(16 * 157 == 2512)


@theorem
def outer_distance_from_spin_and_nonpositive_binding():
    """V^2 R^2 >= H^2 and V^2 R <= 2K give 2 K R >= H^2."""
    R, H, K, V2 = (unknown(n) for n in ("R", "H", "K", "V2"))
    with given(R > 0, H >= 0, K > 0, V2 * R * R >= H * H, V2 * R <= 2 * K):
        return show(H * H <= R * 2 * K)


@theorem
def note_89_condition_1_holds_for_large_R():
    """With D = R'/2 (R' = R/a): if R'/2 > 2.04 + 7 v + 2C/R'^2... checked as a scalar form.

    Put D = R'/2 and C = 49(1+g)/2. Condition (1) needs
    R' - 2.04 - 7v > D + C/D^2. Given C/D^2 <= 1/2 D this reduces to R'/4 > 2.04 + 7v.
    """
    Rp, v, D, CD2 = (unknown(n) for n in ("Rp", "v", "D", "CD2"))
    with given(D == Rp / 2, CD2 >= 0, CD2 <= D / 2, v >= 0, Rp / 4 > exact("2.04") + 7 * v):
        return show(Rp - exact("2.04") - 7 * v > D + CD2)


@theorem
def j1_periapsis_against_actual_distance():
    """note 89 (3), contrapositive, on a window of 7 inner units inside the safe prefix."""
    return sorry(
        "J1: note 89 (3) is read, not re-derived: an actual pair distance >= floor on a "
        "window of 7 inner units (forward or backward) forces osculating periapsis >= "
        "1 - 2512 gamma a^4/R^3 given condition (1)"
    )


@theorem
def j2_tide_is_order_p6_and_binding_changes_slowly():
    """Taylor remainder of the quadrupole and the speed of change of B."""
    return sorry(
        "J2: |Psi| <= C r^2/R^3 and |B'| <= C |V| r^2/R^4 for r <= R/2, by Taylor "
        "expansion of 1/|x| to second order (dipole terms cancel); used by hand in the note"
    )


@theorem
def j3_traverse_has_a_seven_unit_window():
    """Each traverse point has a window of 7 inner units in the prefix on one side."""
    return sorry(
        "J3: the traverse of [d,6d] takes time >= c d p^-7 > 14, from |B'| = O(p^9)"
    )


@theorem
def j4_a_priori_bounds_on_pair_size_and_spin():
    """r and |s| are bounded by a constant at every point of a safe prefix."""
    return sorry(
        "J4: note 184 section 1 (read): weak floor bounds speeds, energy bounds the nearest "
        "gap, so r <= C0 and |s| <= C0 on the safe prefix; needed first to avoid circularity "
        "between R >= 1/(2p^2), the O(p^6) tide and a <= 2"
    )
