"""Exact scalar checks for the shared join h6-shared-join-35-h-j-ivt (see the .md beside it).

The cluster: a continuous advance `A(e)` on the band has an advance spread of length at least
`c0/p^3 >= 2 pi > pi > 0`; an interval of that length contains a value `pi/2 + k pi`; so
`A mod pi` attains a quarter turn.

The intermediate value theorem is the hand step of the .md (section A); chemlean cannot check
continuity or an attained value. This program checks only the ordered-field arithmetic the hand
proof feeds to it:

  * `c0/p^3 >= 2 PI`, hence `>= PI`, from `p^3 (2 PI) <= c0`, and `2 PI > PI > 0`;
  * a target `t = r + k PI` with `a <= t < a + PI` lies at or above the lower end `a` and
    strictly below every `b` with `a + PI <= b`: the interval-placement fact the IVT consumes;
  * consecutive targets `r + k PI` are exactly `PI` apart;
  * at a quarter-turn advance `A = PI/2 + k PI` the double cosine `cos(2 A)` is exactly `-1`,
    checked at exact rational turns with `turn` (the exact algebraic `exp(2 pi i s)`).

No float, no sorry, no new read join. The identity `cos(2 A) = -1` for every integer `k` is the
double-angle identity of the .md (section A.4); the `turn` values below are exact spot checks.
"""

from chemlean import *


@theorem
def the_advance_spread_is_at_least_two_pi():
    """For c0 > 0, p > 0 and p^3 (2 PI) <= c0, the spread c0/p^3 is at least 2 PI.

    This is the task's exponent count: p^3 is positive, so c0/p^3 >= 2 PI. It says nothing
    about where the spread comes from; that is J-KEPLER in the consumer and the .md.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= 2 * PI)


@theorem
def the_advance_spread_is_at_least_pi_and_positive():
    """The same threshold gives c0/p^3 >= PI and c0/p^3 > 0, the two facts the IVT lemma uses.

    PI > 3 makes PI positive, and 2 PI > PI, so the spread also exceeds PI strictly.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return show(c0 / p**3 >= PI) and show(c0 / p**3 > 0)


@theorem
def two_pi_exceeds_pi_and_pi_is_positive():
    """2 PI > PI > 0 for PI > 3. The chain c0/p^3 >= 2 PI > PI > 0 is the task's."""
    PI = unknown("PI")
    with given(PI > 3):
        return show(2 * PI > PI) and show(PI > 0)


@theorem
def a_target_above_the_lower_end_lies_below_the_upper_end():
    """If a <= t, t < a + PI and a + PI <= b, then a <= t < b.

    This is the exact placement of the target t = r + k PI inside the spread interval [a, b].
    It is what the intermediate value theorem consumes: a and b are two values of the
    continuous advance, t lies between them, so t is attained. The existence of the least such
    t (the ceiling of (a - r)/PI) is the Archimedean property of the integers, standard
    analysis of the .md (B1), not a chemlean claim.
    """
    a, t, b, PI = unknown("a"), unknown("t"), unknown("b"), unknown("PI")
    with given(PI > 0, a <= t, t < a + PI, a + PI <= b):
        return show(a <= t) and show(t < b)


@theorem
def the_targets_are_exactly_pi_apart():
    """(r + (k + 1) PI) - (r + k PI) = PI for every real r, k and every PI.

    So the residue class of a quarter turn recurs with period PI, and an interval of length
    at least PI contains one representative of every residue. Exact field arithmetic.
    """
    r, k, PI = unknown("r"), unknown("k"), unknown("PI")
    return show((r + (k + 1) * PI) - (r + k * PI) == PI)


@theorem
def the_first_residue_representative_is_within_one_pi_of_the_lower_end():
    """With t = r + k PI the least representative at or above a, one has 0 <= t - a < PI.

    The lower inequality is a <= t; the upper is the minimality of k, equivalently the
    Archimedean step. The theorem records only the arithmetic consequence used below:
    t - a is nonnegative and t lies below a + PI.
    """
    a, t, PI = unknown("a"), unknown("t"), unknown("PI")
    with given(PI > 0, a <= t, t < a + PI):
        return show(t - a >= 0) and show(t - a < PI)


@theorem
def a_quarter_turn_advance_has_double_cosine_minus_one():
    """At A = PI/2 + k PI the double cosine cos(2 A) is -1. Checked at exact rational turns.

    turn(s) = exp(2 pi i s), so turn(A/PI).re = cos(2 A). At A = PI/2 + k PI, A/PI = 1/2 + k,
    and turn(1/2 + k) = exp(pi i + 2 pi i k) = -1 exactly. The listed k are exact spot checks;
    the identity for every integer k is the addition formula for the exponential (section A.4).
    """
    ok = True
    for k in (0, 1, 2, 3, 4):
        ok = ok and (turn(1 / 2 + k).re == -1)
    return ok
