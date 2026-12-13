"""K7 lifted-hit I10: the sign-split primitive of cos^2 t |sin t|.

This is row K7-I10 of three_bodies/leaves/K7-MICRO-LEDGER.md, the last integral fact
behind the sharp averaging bound of the lifted branch:

    int_0^{2 pi} cos^2 t |sin t| dt = 2 int_0^pi cos^2 t sin t dt
                                   = 2 [-cos^3 t / 3]_0^pi
                                   = 4/3,
    hence the integral over any subinterval of [0, 2 pi] is at most 4/3.

What is checked here, exactly and with no float:

  * the sign-split antiderivative identities
        st >= 0:  d/dt(-ct^3/3) = ct^2 st = ct^2 |st|,
        st <= 0:  d/dt( ct^3/3) = ct^2 |st|,
    as `change` (the exact chain rule for a polynomial in unknowns) with the declared
    rates st' = ct, ct' = -st, and `show` as an exact algebraic identity;
  * that the two halves have the same derivative at the seam st = 0, from both sides;
  * that the integrand is not below zero;
  * the two exact endpoint values of cos: chemlean's `turn` gives an exact algebraic
    number, and `turn(1/2).re = -1` is cos pi while `turn(0).re = 1` is cos 0.  These
    are computed by chemlean as exact algebraics, not quoted as decimals;
  * the endpoint arithmetic as `show` prover steps over an unknown pinned to those exact
    values: the primitive -cos^3 t/3 takes -1/3 at 0 and +1/3 at pi, their difference is
    2/3, and twice that is 4/3;
  * that, when the whole period is a part plus a nonnegative remainder and the whole is
    4/3, the part is at most 4/3: the "hence <= 4/3 on a subinterval" step, once
    additivity and monotonicity of the integral are granted.

What is NOT checked, and is the missing certificate: chemlean has no term former for
an integral, so no theorem can speak of int_a^b f at all.  The two named `sorry`s
below quote the exact obligations that a definite-integral certificate would have to
discharge: FTC part 2, additivity, monotonicity for a nonnegative integrand, and the
substitution t -> 2 pi - t (the symmetry of cos^2 and |sin|).  No chemlean step here
connects the checked derivative and endpoint facts to those two sorry statements,
because the integral the connection would use cannot be written.  The correlation bound
that consumes I10 is checked separately in h5-k7-correlation-bound.chem.py.

Joins by reading (also in the .md):
  J1  st and ct are sin t and cos t, and the declared rates st' = ct, ct' = -st are
      the trig derivatives (K7-A15).  chemlean's sin and cos are error-bounded, not
      exact, so the link from the actual functions to these unknowns is by reading.
  J2  the sign split st >= 0 / st <= 0 covers every real t; at st = 0 both pieces
      give derivative 0 = ct^2 |st|.
  J3  turn(q).re is cos(2*pi*q) (the exact-amplitude reading of K7-A15): turn(1/2).re
      is cos pi and turn(0).re is cos 0.  The two values are computed exactly by
      chemlean; that they are the cosine is the reading.
  J4  the definite-integral certificate of MECHANICAL-PROGRESS.md section 6, item 1.
      It is missing from the prover, and is not hidden here.

Every number is exact.  No float appears.  Nothing is weakened.
"""

from chemlean import *

FOUR_THIRDS = exact("4/3")
TWO_THIRDS = exact("2/3")

# The exact endpoint values of cos, taken from chemlean's exact `turn`.  `turn(q).re`
# is an exact algebraic number (K7-A15): turn(1/2).re = cos pi and turn(0).re = cos 0.
COS_AT_PI = turn(exact("1/2")).re
COS_AT_ZERO = turn(0).re


# ------------------------------------ the sign-split primitive (checked)


@theorem
def positive_half_has_the_stated_primitive():
    """Where st >= 0, d/dt(-ct^3/3) = ct^2 st = ct^2 |st|.

    The rate of st is ct and the rate of ct is -st.  Then
    d/dt(-ct^3/3) = -ct^2 ct' = -ct^2 (-st) = ct^2 st, and |st| = st because st >= 0.
    No circle hypothesis is needed: the identity is algebraic in ct and st alone.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        st >= 0,
        example=[ct == 0, st == 0],
    ):
        return show(change(-ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))


@theorem
def negative_half_has_the_stated_primitive():
    """Where st <= 0, d/dt(ct^3/3) = ct^2 |st|.

    d/dt(ct^3/3) = ct^2 ct' = ct^2 (-st) = ct^2 |st|, and |st| = -st because st <= 0.
    No circle hypothesis is needed.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        st <= 0,
        example=[ct == 0, st == 0],
    ):
        return show(change(ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))


@theorem
def the_two_halves_meet_in_derivative_at_the_seam():
    """Where st = 0 both primitives have derivative ct^2 |st| = 0.

    Both halves are checked: change(-ct^3/3) and change(ct^3/3) each equal ct^2 |st|,
    which is 0 at st = 0.  The primitives differ in value (1/3 against -1/3 at pi), so
    this is only the derivative matching at the seam, which is all the sign split needs.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        st == 0,
        example=[ct == 1, st == 0],
    ):
        left = show(change(-ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))
        right = show(change(ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))
        return left and right


@theorem
def the_integrand_is_not_below_zero():
    """ct^2 |st| >= 0 for every ct and st.

    This is what makes the remainder of an integral nonnegative, so that a part is at
    most the whole, once additivity is available.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(example=[ct == 1, st == 0]):
        return show(ct * ct * abs(st) >= 0)


# ------------------------------------ the endpoint values and arithmetic (checked)


@theorem
def the_endpoint_values_of_cos_are_exact():
    """cos pi = -1 and cos 0 = 1, from chemlean's exact `turn`.

    turn(1/2).re and turn(0).re are exact algebraic numbers, and they equal -1 and 1
    exactly.  This is an exact algebraic comparison, not a float and not a quoted
    decimal; that the real part of a turn is the cosine is join J3.
    """
    return exact("-1") == COS_AT_PI and exact("1") == COS_AT_ZERO


@theorem
def the_primitive_takes_the_endpoint_values():
    """At the ends the primitive -cos^3 t/3 is 1/3 at pi and -1/3 at 0.

    `cpi` and `czero` are the exact values -1 and 1 of cos pi and cos 0; the two claims
    are `show` steps of the prover, not comparisons of Python floats.
    """
    cpi, czero = unknown("cpi"), unknown("czero")
    with given(
        cpi == exact("-1"),
        czero == exact("1"),
        example=[cpi == exact("-1"), czero == exact("1")],
    ):
        at_pi = show((-(cpi**3)) / 3 == exact("1/3"))
        at_zero = show((-(czero**3)) / 3 == exact("-1/3"))
        return at_pi and at_zero


@theorem
def the_endpoint_difference_is_two_thirds():
    """[-cos^3 t/3]_0^pi = 1/3 - (-1/3) = 2/3, as a `show` step."""
    cpi, czero = unknown("cpi"), unknown("czero")
    with given(
        cpi == exact("-1"),
        czero == exact("1"),
        example=[cpi == exact("-1"), czero == exact("1")],
    ):
        return show((-(cpi**3)) / 3 - (-(czero**3)) / 3 == TWO_THIRDS)


@theorem
def twice_the_half_period_is_four_thirds():
    """2 * 2/3 = 4/3, as a `show` step."""
    two_thirds = unknown("two_thirds")
    with given(
        two_thirds == TWO_THIRDS,
        example=[two_thirds == TWO_THIRDS],
    ):
        return show(2 * two_thirds == FOUR_THIRDS)


# ---------------------------- the subinterval consequence (checked, given the integral)


@theorem
def a_nonnegative_remainder_leaves_the_part_at_most_the_whole():
    """If whole = part + rest, rest >= 0 and whole = 4/3, then part <= 4/3.

    For part = int_a^b cos^2 t |sin t| dt and whole = int_0^{2 pi} cos^2 t |sin t| dt,
    additivity writes whole as part plus the rest, the integrand's nonnegativity checked
    above gives rest >= 0, and the whole-period value is 4/3.  Additivity and the
    monotonicity of an integral of a nonnegative integrand are the missing certificate,
    named as a sorry below; the arithmetic step is checked here.
    """
    part, rest, whole = unknown("part"), unknown("rest"), unknown("whole")
    with given(
        rest >= 0,
        whole == part + rest,
        whole == FOUR_THIRDS,
        example=[part == 0, rest == FOUR_THIRDS, whole == FOUR_THIRDS],
    ):
        return show(part <= FOUR_THIRDS)


# ------------------------------------ the missing certificate (named sorries)


@theorem
def sorry_full_period_integral_of_cos_squared_times_abs_sin():
    """int_0^{2 pi} cos^2 t |sin t| dt = 4/3.  Named sorry.

    The chain is the substitution t -> 2 pi - t, which gives
    int_0^{2 pi} = 2 int_0^pi, then FTC part 2 for the primitive on [0, pi]:
    2 [-cos^3 t/3]_0^pi = 2 (2/3) = 4/3.  chemlean has no term former for an
    integral, so this cannot be written as a formula; the smallest missing
    certificate is a definite-integral rule with substitution and FTC2
    (MECHANICAL-PROGRESS.md section 6, item 1).  This sorry is the whole integral
    statement, not a weakening of it; nothing above derives it.
    """
    return sorry(
        "int_0^{2 pi} cos^2 t |sin t| dt = 4/3 "
        "(definite-integral certificate: substitution t -> 2 pi - t and FTC2)"
    )


@theorem
def sorry_subinterval_integral_is_at_most_four_thirds():
    """int_a^b cos^2 t |sin t| dt <= 4/3 for 0 <= a <= b <= 2 pi.  Named sorry.

    Additivity writes the whole period as the part plus the rest, and the rest is
    not below zero, so the part is at most the whole.  Same missing certificate, and
    again the whole statement: the `show` step above is only its arithmetic tail.
    """
    return sorry(
        "int_a^b cos^2 t |sin t| dt <= 4/3 on any subinterval of [0, 2 pi] "
        "(additivity and monotonicity for a nonnegative integrand)"
    )
