"""Scalar steps of the lemma h12-nearest-pair-trapped (see the markdown beside it).

Joins by reading, which no program here checks: (1) the Jacobi reduction of note 95, section 1, so
that E = eps + rho B - Psi and L = s + rho h are conserved, with E the total energy over G m1 m2 / d;
(2) the speed bound, the angular momentum bound |L| <= C_L * diameter, and the triangle inequality
for vectors; (3) that the safe prefix keeps all three gaps at least one; (4) continuity of the gaps.
Each theorem below checks only the real-number step that follows from such facts. The inner
energy floor, eps >= -1/2 - O(p^2), was a named sorry. Since 2026-12-17 it rests on note 89 (3)
as read in leaves h14 and h311 (h311's named sorry J1, which this program calls through h14's
`j1_note_89_3_is_read`), on the scalar steps below and on h14's window step. Joined by reading,
at each time t of a safe prefix of length T >= tau1 = 40 (the lemma's tau1 is a free constant):
(5) the window of 7 axis units
(at most 20 physical units, as a <= 2 by (ii)) lies on one side of t inside the prefix, where
every gap is at least 1 and eps < 0 (ii); (6) hypothesis (1) of note 89 holds at D = R'/2 >= Y,
R' = R/a >= c1/(4 p), Y = c1/(8 p) (R >= c1/p - 2 C1 >= c1/(2p) by (ii) for p <= c1/(4 C1)), with
c <= 1 and |w'| = sqrt(a) |Y.V|/R <= sqrt(2) |V| <= v = 2 sqrt(2) V0 (step 1: |V| <= |v3| +
alpha |v1| + beta |v2| <= 2 V0), once p is so small that Y meets
the three inequalities of `note_89_condition_1_holds_far_out`; (7) the contrapositive of (3)
then gives a (1 - e) >= 1 - th with th = 2512 gamma a^4/R^3, and th <= 1/2 and p <= 1 for p
small, which are the givens of the last two theorems. So C = 321536 gamma/c1^3.
"""

from totum import *

_h14 = use("h14-inner-eccentricity-band")


@theorem
def some_gap_is_small_when_the_energy_is_below_minus_a_quarter():
    """If all three terms mu/d are below 1/12, their sum is below 1/4.

    Energy E <= -1/4 and T >= 0 give sum mu_ij/d_ij >= 1/4, so one term is at least 1/12.
    """
    w1, w2, w3 = unknown("w1"), unknown("w2"), unknown("w3")
    with given(w1 < exact("1/12"), w2 < exact("1/12"), w3 < exact("1/12")):
        return show(w1 + w2 + w3 < exact("1/4"))


@theorem
def second_gap_is_large_when_the_diameter_is():
    """The triangle inequality d3 <= d1 + d2, with d1 <= C1 and d3 >= X, gives d2 >= X - C1."""
    d1, d2, d3, C1, X = (unknown(n) for n in ("d1", "d2", "d3", "C1", "X"))
    with given(d3 <= d1 + d2, d1 <= C1, d3 >= X):
        return show(d2 >= X - C1)


@theorem
def no_gap_value_between_the_two_bands():
    """With C1 < X - C1, a gap that is not at most C1 is at least X - C1.

    Both bands are closed, so each is the preimage of a closed set under a continuous gap. They are
    disjoint and cover the prefix, and the prefix is connected.
    """
    C1, X, v = unknown("C1"), unknown("X"), unknown("v")
    with given(X > 3 * C1, C1 > 0):
        return show(X - C1 > C1) and show(X - C1 - C1 > C1)


@theorem
def total_spin_fixes_the_outer_angular_momentum():
    """If | |rho h| - |L| | <= |s| and |s| <= C then rho|h| lies within C of |L|."""
    Lm, hm, sm, C = (unknown(n) for n in ("Lm", "hm", "sm", "C"))
    with given(hm >= Lm - sm, hm <= Lm + sm, sm <= C, sm >= 0):
        return show(hm >= Lm - C) and show(hm <= Lm + C)


@theorem
def outer_energy_is_at_least_minus_k_squared_over_two_h_squared():
    """B = V^2/2 - K/R >= -K^2/(2 H^2) when V^2 >= H^2/R^2.

    Multiplied by H^2 the claim is H^2 V2/2 - H^2 K y + K^2/2 >= 0 with y = 1/R.
    """
    V2, H, K, y = (unknown(n) for n in ("V2", "H", "K", "y"))
    with given(V2 >= H**2 * y**2, H > 0, K > 0, y > 0):
        return show(H**2 * V2 / 2 - H**2 * K * y + K**2 / 2 >= 0, using=[H**2 * y - K])


@theorem
def tidal_difference_is_second_order_in_the_pair_gap():
    """For R >= 2 r > 0: 1/(R-r) - 1/R <= 2 r / R^2, the bound used for |Psi|."""
    r, R = unknown("r"), unknown("R")
    with given(r > 0, R >= 2 * r):
        return show(r / (R * (R - r)) <= 2 * r / R**2)


@theorem
def a_is_at_most_one_plus_four_x():
    """If eps <= -1/2 + x with 0 <= x <= 1/4 and e = -eps, then a = 1/(2e) <= 1 + 4x."""
    e, x = unknown("e"), unknown("x")
    with given(e >= exact("1/2") - x, x >= 0, x <= exact("1/4")):
        return show(1 / (2 * e) <= 1 + 4 * x)


@theorem
def note_89_condition_1_holds_far_out():
    """Hypothesis (1) of note 89 at D = R'/2, in axis units: D >= Y > 0, Y/2 > 2.04 + 7 v,
    49 (1 + g) <= Y^3, 2000 g <= Y^3, 0 < c <= 1 and v >= 0 give, with R' = 2 D,
    R' - 7 v - 2.04 c > D + 49 (1 + g)/(2 D^2) and lambda = 2 g/D^3 <= 1/1000."""
    dd, low, v, c, g = (unknown(n) for n in ("D", "Y", "v", "c", "g"))
    with given(
        low > 0,
        dd >= low,
        v >= 0,
        c > 0,
        c <= 1,
        g > 0,
        low / 2 > exact("2.04") + 7 * v,
        49 * (1 + g) <= low**3,
        2000 * g <= low**3,
        example=[dd == 50, low == 50, v == 1, c == 1, g == 1],
    ):
        cube = show(dd**3 >= low**3, using=[(dd - low) * (dd**2 + dd * low + low**2) >= 0])
        big = show(49 * (1 + g) <= dd**3, using=[dd**3 >= low**3])
        top = show(2000 * g <= dd**3, using=[dd**3 >= low**3])
        gap = dd - 7 * v - exact("2.04") * c
        half = show(gap > dd / 2)
        poly = show(gap * 2 * dd**2 > 49 * (1 + g), using=[gap > dd / 2, 49 * (1 + g) <= dd**3])
        far = show(
            2 * dd - 7 * v - exact("2.04") * c > dd + 49 * (1 + g) / (2 * dd**2),
            using=[gap * 2 * dd**2 > 49 * (1 + g)],
        )
        weak = show(2 * g / dd**3 <= exact("1/1000"), using=[2000 * g <= dd**3])
        return cube and big and top and half and poly and far and weak


@theorem
def the_tidal_term_is_order_p_cubed():
    """th R^3 = 2512 g a^4 with 0 < a <= 2, g > 0 and 2 p R >= c1 > 0 (R >= c1/(2p)) give
    th c1^3 <= 321536 g p^3 (8 * 2512 * 16)."""
    th, big, g, a, p, c1 = (unknown(n) for n in ("th", "R", "g", "a", "p", "c1"))
    with given(
        big > 0,
        g > 0,
        a > 0,
        a <= 2,
        p > 0,
        c1 > 0,
        2 * p * big >= c1,
        th * big**3 == 2512 * g * a**4,
        example=[big == 10, g == 1, a == 1, p == 1, c1 == 1, th == exact("2512/1000")],
    ):
        return show(a**4 <= 16) and show(
            th * c1**3 <= 321536 * g * p**3,
            using=[a**4 <= 16, c1**3 <= 8 * p**3 * big**3],
        )


@theorem
def the_periapsis_floor_gives_the_energy_floor():
    """a (1 - e) >= 1 - th with a > 0, e >= 0 and 0 <= th <= 1/2, and eps = -1/(2a), give
    a >= 1 - th and eps >= -1/2 - th."""
    a, e, th, eps = (unknown(n) for n in ("a", "e", "th", "eps"))
    with given(
        a > 0,
        e >= 0,
        th >= 0,
        th <= exact("1/2"),
        a * (1 - e) >= 1 - th,
        2 * a * eps == -1,
        example=[a == 1, e == 0, th == 0, eps == -exact("1/2")],
    ):
        return show(a >= 1 - th) and show(eps >= -exact("1/2") - th)


@theorem
def inner_energy_floor_from_the_safe_prefix():
    """eps >= -1/2 - C p^2 at every time of a safe prefix of length at least tau1.

    Note 89 (3), contrapositive (h311's J1, read): a (1 - |b|) >= 1 - 2512 gamma a^4/R^3 while
    the floor holds over a window of 7 inner units, given hypothesis (1). The scalar steps above
    check hypothesis (1) far out, the window, th = O(p^3) and the floor on eps; the instantiation
    is read (top of the program). An instantaneous argument gives only eps >= -1/(2 s^2).
    """
    return (
        _h14.j1_note_89_3_is_read()
        and note_89_condition_1_holds_far_out()
        and _h14.the_window_of_seven_axis_units_fits_on_one_side()
        and the_tidal_term_is_order_p_cubed()
        and the_periapsis_floor_gives_the_energy_floor()
    )


@theorem
def the_nearest_pair_is_trapped():
    """The shown steps and part (b) give the lemma of the markdown, parts (i), (ii) and (b)."""
    return (
        some_gap_is_small_when_the_energy_is_below_minus_a_quarter()
        and second_gap_is_large_when_the_diameter_is()
        and no_gap_value_between_the_two_bands()
        and total_spin_fixes_the_outer_angular_momentum()
        and outer_energy_is_at_least_minus_k_squared_over_two_h_squared()
        and tidal_difference_is_second_order_in_the_pair_gap()
        and a_is_at_most_one_plus_four_x()
        and inner_energy_floor_from_the_safe_prefix()
    )
