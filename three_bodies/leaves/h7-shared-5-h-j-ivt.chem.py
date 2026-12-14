"""Scalar checks for the shared join H-J-IVT, synthesized from attempts a1, a2, a3.

The join: the circuit advance `e |-> A(e)` is continuous in the eccentricity `e`, and an
advance spread has length at least `c0/p^3 >= 2 pi > pi > 0`; then the spread contains a
value `pi/2 + k pi`, so `A mod pi` attains a quarter turn (the .md, sections 1 to 3).

The interval step is a hand proof from the completeness of the reals (the .md, section 2).
Chemlean cannot state continuity, an attained value or a supremum; the tree proves this in
b4-p-parabolic-a2 sections 5 and 8.  This program therefore checks only the ordered-field
arithmetic that the hand proof feeds to the intermediate value step:

  * a two-point spread `A_2 - A_1 >= L >= PI > 0` is positive and at least PI: the
    absolute-value hypothesis of the rule;
  * a spread `c0/p^3 >= 2 PI` follows from `p^3 (2 PI) <= c0`, and `2 PI > PI > 0`;
  * the least target at or above the lower value overshoots by less than one PI, and a
    target within one PI step of the lower value lies strictly inside the value interval:
    the placement the intermediate value theorem consumes;
  * consecutive targets are exactly PI apart, so every residue recurs once per PI;
  * at a quarter-turn advance `A = PI/2 + k PI` the exact amplitude `turn(A/PI)` is `-1`
    at rational turns, so `cos 2A = -1` spot-checks the consumer's non-degenerate case;
  * two advances each within `eps` of a lower model differ by at least `delta - 2 eps`,
    which stays positive when `2 eps <= delta/2`: the instance's error absorption;
  * the two Kepler endpoint bases are strictly ordered, `0 < d(2-d) < 1 - d^2`, the
    algebraic content of the positive endpoint spread `c(d)`.

No float, no sorry, no new read join, no open reduction.
"""

from chemlean import *


@theorem
def a_two_point_spread_has_the_absolute_value_form():
    """If A_2 - A_1 >= L, L >= PI and PI > 0, then A_2 - A_1 > 0 and A_2 - A_1 >= PI.

    The rule is stated for `|A(x_2) - A(x_1)| >= L`.  Ordering the two sampled points
    turns the absolute value into this one-sided difference; both signs are covered by the
    ordering, so no case is lost.
    """
    A_1, A_2, L, PI = unknown("A_1"), unknown("A_2"), unknown("L"), unknown("PI")
    with given(
        A_2 - A_1 >= L,
        L >= PI,
        PI > 0,
        example=[exact(0) == A_1, exact(7) == A_2, exact(4) == L, exact(3) == PI],
    ):
        return show(A_2 - A_1 > 0) and show(A_2 - A_1 >= PI)


@theorem
def the_advance_spread_is_at_least_two_pi():
    """From c0 > 0, p > 0, PI > 3 and p^3 (2 PI) <= c0, the spread c0/p^3 is at least
    2 PI, hence at least PI, hence positive; and 2 PI > PI > 0.

    This is the task's exponent count c0/p^3 >= 2 pi > pi > 0.  The factor two is slack:
    the intermediate value rule only needs a spread of at least PI.
    """
    c0, p, PI = unknown("c0"), unknown("p"), unknown("PI")
    with given(c0 > 0, p > 0, PI > 3, p**3 * (2 * PI) <= c0):
        return (
            show(c0 / p**3 >= 2 * PI)
            and show(c0 / p**3 >= PI)
            and show(c0 / p**3 > 0)
            and show(2 * PI > PI)
            and show(PI > 0)
        )


@theorem
def the_least_target_above_the_lower_value_is_within_one_pi_step():
    """With a <= t and t < a + PI one has 0 <= t - a < PI.

    This is the precise sense in which the chosen representative is the least one at or
    above the lower advance: it overshoots by less than one full turn.  The ceiling
    property of the integers (the .md, B1) produces such a t for every residue r.
    """
    a, t, PI = unknown("a"), unknown("t"), unknown("PI")
    with given(PI > 0, a <= t, t < a + PI):
        return show(t - a >= 0) and show(t - a < PI)


@theorem
def a_target_within_one_pi_step_of_the_lower_value_lies_inside_the_value_interval():
    """If a <= t, t < a + PI and a + PI <= b, then a <= t < b.

    Here a and b are the two advance values and t = r + k PI is the chosen representative
    of the residue r.  Combined with the length L >= PI of the value interval this is the
    ordered-field placement that puts t strictly inside [a, b].
    """
    a, t, b, PI = unknown("a"), unknown("t"), unknown("b"), unknown("PI")
    with given(
        PI > 0,
        a <= t,
        t < a + PI,
        a + PI <= b,
        example=[a == exact(0), t == exact(1), b == exact(4), exact(3) == PI],
    ):
        return show(a <= t) and show(t < b)


@theorem
def consecutive_targets_are_exactly_pi_apart():
    """(r + (k + 1) PI) - (r + k PI) = PI for every real r and k and every PI.

    So the residue class of a target recurs with period PI, and an interval of length at
    least PI contains at least one representative of every residue.  Exact field
    arithmetic; both r and k are free, so no integer is enumerated.
    """
    r, k, PI = unknown("r"), unknown("k"), unknown("PI")
    return show((r + (k + 1) * PI) - (r + k * PI) == PI)


@theorem
def a_quarter_turn_advance_has_double_cosine_minus_one():
    """At A = PI/2 + k PI the double cosine cos(2 A) is -1, spot-checked at exact turns.

    turn(s) is the exact amplitude exp(2 pi i s), so turn(A/PI).re = cos(2 A).  At
    A = PI/2 + k PI, A/PI = 1/2 + k and turn(1/2 + k) = exp(pi i + 2 pi i k) = -1 exactly.
    The five integers are exact spot checks; the identity for every real quarter turn is
    the addition formula for the exponential, a hand step of the .md section 3.
    """
    ok = True
    for k in (0, 1, 2, 3, 4):
        ok = ok and (turn(1 / 2 + k).re == -1)
    return ok


@theorem
def the_error_arithmetic_keeps_the_difference_of_two_lower_models():
    """If A_plus >= f_plus - eps and A_minus <= f_minus + eps, with eps >= 0, and the two
    models differ by at least delta, then the two advances differ by at least delta - 2 eps.

    This is the error absorption of the .md section 4.2: the Kepler lower models f_plus,
    f_minus differ by a fixed amount delta, each advance errs by at most eps, and the
    difference of the advances is what the intermediate value theorem consumes.
    """
    A_plus, A_minus, f_plus, f_minus, eps, delta = (
        unknown("A_plus"),
        unknown("A_minus"),
        unknown("f_plus"),
        unknown("f_minus"),
        unknown("eps"),
        unknown("delta"),
    )
    with given(
        A_plus >= f_plus - eps,
        A_minus <= f_minus + eps,
        f_plus - f_minus >= delta,
        eps >= 0,
        example=[
            A_plus == exact(10),
            A_minus == exact(0),
            f_plus == exact(9),
            f_minus == exact(1),
            eps == exact("1/2"),
            delta == exact(7),
        ],
    ):
        return show(A_plus - A_minus >= delta - 2 * eps)


@theorem
def half_the_spread_survives_an_error_at_most_a_quarter_of_it():
    """If delta > 0 and 0 <= eps <= delta/4, then delta - 2 eps >= delta/2 > 0.

    The .md chooses the mass-ratio threshold so that the error `2 eps` is at most half the
    Kepler spread; this records the exact consequence, with `eps <= delta/4` keeping both
    sides explicit.
    """
    delta, eps = unknown("delta"), unknown("eps")
    with given(
        delta > 0,
        eps >= 0,
        eps <= delta / 4,
        example=[delta == exact(7), eps == exact("1/2")],
    ):
        return (
            show(delta - 2 * eps >= delta / 2) and show(delta / 2 > 0) and show(delta - 2 * eps > 0)
        )


@theorem
def the_two_kepler_endpoint_bases_are_strictly_ordered():
    """For 0 < d < 1/2, 0 < d(2-d) < 1 - d^2 and both bases are below one.

    The Kepler factor is f(e) = (1 - e^2)^(-3/2).  At the lower window end e = d its base
    is 1 - d^2; at the upper end e = 1 - d its base is 1 - (1-d)^2 = d(2-d).  Their
    difference is (1 - d^2) - d(2-d) = 1 - 2d > 0, so the base at the upper end is the
    smaller one and f is larger there.  This is the algebraic content of the positive
    endpoint spread c(d) = f(1-d) - f(d); the monotonicity of f is hand analysis.
    """
    d = unknown("d")
    with given(d > 0, d < 1 / 2, example=[d == exact("1/4")]):
        return (
            show(d * (2 - d) > 0)
            and show(d * (2 - d) < 1 - d**2)
            and show(1 - d**2 > 0)
            and show(1 - d**2 < 1)
            and show((1 - d**2) - d * (2 - d) == 1 - 2 * d)
            and show(1 - 2 * d > 0)
        )


@theorem
def the_endpoint_bases_at_the_exact_sample_d_equals_a_quarter():
    """At d = 1/4: 1 - d^2 = 15/16, d(2-d) = 7/16, their difference is 1 - 2d = 1/2,
    and 7/16 < 15/16 < 1.  An exact evaluation of the window endpoint bases, so the
    ordering is not an artefact of free variables and the spread is not zero."""
    d = exact("1/4")
    return (
        show(d > 0)
        and show(d < 1 / 2)
        and show(1 - d**2 == exact("15/16"))
        and show(d * (2 - d) == exact("7/16"))
        and show((1 - d**2) - d * (2 - d) == exact("1/2"))
        and show(d * (2 - d) < 1 - d**2)
        and show(1 - 2 * d == exact("1/2"))
    )
