"""Leaf p1-zero-speed-iff-gap-zero of LEAF_B.md: scalar checks and named sorries.

Joins by reading (no program checks them); the hand proof is in the .md file:
  1. Note 15 and note 16 sections 2, 4, 6 as hand proofs: R'' bounds, compact inner
     family, uniqueness of v* for every S >= S0 with the same constants.
  2. The shot at the crossing is the actual orbit (determinism of the ODE).
  3. Positive-speed escape means R' tends to a limit c > 0.
  4. Hypothesis A: the last outward crossing of R_p = S1 has r_p <= a (p is the bound pair).
Sources: note 16 (read in full up to section 6); note 15 read only through note 16.
Nothing here is a float run.
"""

from chemlean import *


@theorem
def the_fast_test_only_grows():
    """d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2) >= 0 when R' >= 0 and R'' >= -2/R^2.
    Here q stands for 1/R^2. So 'R'^2 > 4/R at one time' holds at all later times."""
    Rp, Rpp, q = unknown("Rp", above=0), unknown("Rpp"), unknown("q", above=0)
    with given(Rp >= 0, Rpp >= -2 * q):
        return show(2 * Rp * Rpp + 4 * Rp * q >= 0)


@theorem
def the_deadline_cube_bound():
    """Note 16 (1): w0 t <= z <= 2 (s + 3t)^(2/3) with s = S^(3/2) <= 3t gives w0^3 t <= 288.
    Cubed: (w0 t)^3 <= 8 (s+3t)^2 <= 8 (6t)^2 = 288 t^2."""
    w, t, s = unknown("w0", above=0), unknown("t", above=0), unknown("s", above=0)
    with given(s <= 3 * t):
        return show(8 * (s + 3 * t) ** 2 <= 288 * t**2)


@theorem
def a_fast_ascent_has_a_positive_limit_speed():
    """If R'^2 - 4/R >= delta > 0 at a time, it stays so; with 4/R -> 0 this gives R'^2 >= delta/2
    for large R. So the limit of R' is not 0. Check the step with q = 4/R <= delta/2."""
    Rp2, q, delta = unknown("Rp2"), unknown("q", above=0), unknown("delta", above=0)
    with given(Rp2 - q >= delta, q <= delta / 2):
        return show(Rp2 >= delta / 2)


@theorem
def the_gap_is_never_negative_under_no_fast_escape():
    """If the crossing has R'^2 <= 4/S then R' <= 2/sqrt(S) <= 3/sqrt(S), inside [0, 3/sqrt S].
    Written with x = R' sqrt(S): x^2 <= 4 and x >= 0 imply x <= 3.
    This only places the speed in the range [0, 3/sqrt S]. That g >= 0 needs 'above v* means
    fast escape' (note 16, read by hand); this scalar does not show it."""
    x = unknown("x", above=0)
    with given(x**2 <= 4):
        return show(x <= 3)


@theorem
def p1_zero_speed_iff_gap_zero():
    """(a) one crossing with g = 0, S >= S0, gives R -> inf, R' -> 0, no inward crossing of S0.
    (b') R -> inf, with hypothesis A (admissible last crossing, see .md), gives g = 0 at every outward crossing after the last time R <= S1, for each S >= S1.
    The statement (b) of the task, for every outward crossing, is NOT claimed. See the .md, section 4."""
    return sorry(
        "R'' <= -1/(2R^2) and the compact inner family along the whole later ascent (note 15), "
        "and uniqueness of v* at every S >= S0 with the same constants (note 16 sections 3, 4)"
    )
