"""Scalar steps of the lemma h12-nearest-pair-trapped (see the markdown beside it).

Joins by reading, which no program here checks: (1) the Jacobi reduction of note 95, section 1, so
that E = eps + rho B - Psi and L = s + rho h are conserved, with E the total energy over G m1 m2 / d;
(2) the speed bound, the angular momentum bound |L| <= C_L * diameter, and the triangle inequality
for vectors; (3) that the safe prefix keeps all three gaps at least one; (4) continuity of the gaps.
Each theorem below checks only the real-number step that follows from such facts. The inner
energy floor, eps >= -1/2 - O(p^2), is a named sorry: it is note 89 (3), quoted by note 95
section 2 and not shown here.
"""

from chemlean import *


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
def inner_energy_floor_from_the_safe_prefix():
    """eps >= -1/2 - C p^2 at every time of a safe prefix of length at least tau1.

    Not shown. Note 89 (3), quoted in note 95 section 2: a (1 - |b|) >= 1 - O(R^-3) while the floor
    holds over a full inner revolution. An instantaneous argument gives only eps >= -1/(2 s^2).
    """
    return sorry(
        "eps >= -1/2 - C p^2 on a safe prefix (note 89 (3)), by a floor on the periapsis over a"
        " full inner revolution, with the tidal force at most C p^3"
    )


@theorem
def the_nearest_pair_is_trapped():
    """The shown steps and the one sorry together give the lemma of the markdown, parts (i) and (ii)."""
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
