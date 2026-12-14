"""Exact scalar checks for the shared join H-J-IVT (see the .md beside it).

The join. Let `A` be continuous on a closed interval of the band's eccentricity `e`, and let its
advance spread on that interval be at least `c0/p^3`, with `p^3 (2 pi) <= c0`. Then some point of
the interval has advance `pi/2 + k pi`: `A mod pi` attains a quarter turn.

The intermediate value theorem and the existence of the target `r + k pi` are hand steps of the
.md (sections A and B); chemlean cannot check continuity, completeness, or the Archimedean
property. This program checks only the ordered-field arithmetic those hand steps feed on:

  * `c0/p^3 >= 2 PI >= PI > 0` from `c0 > 0`, `p > 0`, `PI > 3`, `p^3 (2 PI) <= c0`;
  * the ceiling placement: if `k - 1 < (a - r)/PI <= k` and `PI > 0`, then
    `a <= r + k PI < a + PI` (the target sits above the lower end and inside one window);
  * the interval placement: if `a <= t`, `t < a + PI`, `a + PI <= b`, then `a <= t < b`
    (the target the IVT consumes lies between the two values of `A`);
  * consecutive residue targets `r + k PI` are exactly `PI` apart;
  * a quarter-turn advance `A = PI/2 + k PI` has double cosine `cos(2 A) = -1`, checked at exact
    rational turns with `turn` (the exact algebraic `exp(2 pi i s)`).

No float, no sorry, no new read join. The analysis base (completeness, the ceiling of a real, and
continuity of the flow along a transverse section) is stated in section F of the .md; this
program does not and cannot check it.
"""

from chemlean import *


@theorem
def the_spread_exceeds_two_pi_and_pi():
    """For c0 > 0, p > 0, PI > 3 and p^3 (2 PI) <= c0, the spread c0/p^3 is at least 2 PI and PI.

    This is the arithmetic of the task's `c0/p^3 >= 2 pi > pi > 0`. It says nothing about where
    the spread comes from; that is the consumer's J-KEPLER and J-ATTAIN, recorded in the .md.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= 2 * PI) and show(c0 / p**3 >= PI) and show(c0 / p**3 > 0)


@theorem
def two_pi_exceeds_pi_and_pi_is_positive():
    """2 PI > PI > 0 for PI > 3. The chain c0/p^3 >= 2 PI > PI > 0 is the task's."""
    PI = unknown("PI")
    with given(PI > 3):
        return show(2 * PI > PI) and show(PI > 0)


@theorem
def the_ceiling_choice_places_the_target():
    """If (k - 1) PI < a - r <= k PI and PI > 0, then a <= r + k PI < a + PI.

    This is the ceiling step of the .md (B1): the least integer k with a - r <= k PI. It says
    the first residue target `r + k PI` at or above `a` lies strictly below the next window
    boundary `a + PI`. The form is multiplication by PI > 0, avoiding a division.
    """
    a, r, k, PI = unknown("a"), unknown("r"), unknown("k"), unknown("PI")
    with given(PI > 0, (k - 1) * PI < a - r, a - r <= k * PI):
        return show(a <= r + k * PI) and show(r + k * PI < a + PI)


@theorem
def the_target_lies_inside_the_spread():
    """If a <= t, t < a + PI and a + PI <= b, then a <= t < b.

    With a and b two values of the continuous advance and t the residue target of the ceiling
    step, this places t between them, which is what the intermediate value theorem consumes.
    """
    a, t, b, PI = unknown("a"), unknown("t"), unknown("b"), unknown("PI")
    with given(PI > 0, a <= t, t < a + PI, a + PI <= b):
        return show(a <= t) and show(t < b)


@theorem
def consecutive_residue_targets_are_pi_apart():
    """(r + (k + 1) PI) - (r + k PI) = PI for every real r, k and every PI.

    So an interval longer than PI contains a representative of every residue class, and the
    quarter-turn residue recurs once per window. Exact field arithmetic.
    """
    r, k, PI = unknown("r"), unknown("k"), unknown("PI")
    return show((r + (k + 1) * PI) - (r + k * PI) == PI)


@theorem
def a_quarter_turn_advance_has_double_cosine_minus_one():
    """At A = PI/2 + k PI the double cosine cos(2 A) is -1. Checked at exact rational turns.

    turn(s) = exp(2 pi i s), so turn(A/PI).re = cos(2 A). At A = PI/2 + k PI, A/PI = 1/2 + k,
    and turn(1/2 + k) = exp(pi i + 2 pi i k) = -1 exactly. The listed k are exact spot checks;
    the identity for every integer k is the addition formula of the .md (section A.4).
    """
    ok = True
    for k in (0, 1, 2, 3, 4):
        ok = ok and (turn(1 / 2 + k).re == -1)
    return ok


@theorem
def a_concrete_interval_of_length_two_pi_contains_the_quarter_turn():
    """For PI > 3 the quarter-turn value PI/2 lies inside the interval [0, 2 PI].

    This is the exact instance the IVT rule is applied to on the band: the value interval has
    length at least 2 PI > PI, so it contains the target r = PI/2 at k = 0.
    """
    PI = unknown("PI")
    with given(PI > 3):
        return show(PI / 2 > 0) and show(PI / 2 < 2 * PI)
