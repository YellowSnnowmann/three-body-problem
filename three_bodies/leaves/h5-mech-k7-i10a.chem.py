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
  * that the two halves have the same derivative at the seam st = 0;
  * that the integrand is not below zero;
  * the endpoint arithmetic: with cos 0 = 1 and cos pi = -1, the primitive takes the
    values -1/3 at 0 and +1/3 at pi, whose difference is 2/3, and twice that is 4/3;
  * that a nonnegative part of a whole not above 4/3 is itself not above 4/3 (the
    "hence <= 4/3 on a subinterval" step, once the integral inequalities are granted).

What is NOT checked, and is the missing certificate: chemlean has no term former for
an integral, so no theorem can speak of int_a^b f at all.  The two named `sorry`s
below quote the exact obligations that a definite-integral certificate would have to
discharge: FTC part 2, additivity, monotonicity for a nonnegative integrand, and the
substitution t -> 2 pi - t (the symmetry of cos^2 and |sin|).  The correlation bound
that consumes I10 is checked separately in h5-k7-correlation-bound.chem.py.

Joins by reading (also in the .md):
  J1  st and ct are sin t and cos t, and the declared rates st' = ct, ct' = -st are
      the trig derivatives (K7-A15).  chemlean's sin and cos are error-bounded, not
      exact, so the link from the actual functions to these unknowns is by reading.
  J2  the sign split st >= 0 / st <= 0 covers every real t; at st = 0 both pieces
      give derivative 0 = ct^2 |st|.
  J3  the definite-integral certificate of MECHANICAL-PROGRESS.md section 6, item 1.
      It is missing from the prover, and is not hidden here.

Every number is exact.  No float appears.  Nothing is weakened.
"""

from chemlean import *

FOUR_THIRDS = exact("4/3")
TWO_THIRDS = exact("2/3")
COS_AT_ZERO = exact("1")  # cos 0 = 1 (K7-A15, quoted)
COS_AT_PI = exact("-1")  # cos pi = -1 (K7-A15, quoted)


# ------------------------------------ the sign-split primitive (checked)


@theorem
def positive_half_has_the_stated_primitive():
    """Where st >= 0, d/dt(-ct^3/3) = ct^2 st = ct^2 |st|.

    The rate of st is ct and the rate of ct is -st.  Then
    d/dt(-ct^3/3) = -ct^2 ct' = -ct^2 (-st) = ct^2 st, and |st| = st because st >= 0.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        ct * ct + st * st == 1,
        st >= 0,
        example=[ct == 1, st == 0],
    ):
        return show(change(-ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))


@theorem
def negative_half_has_the_stated_primitive():
    """Where st <= 0, d/dt(ct^3/3) = ct^2 |st|.

    d/dt(ct^3/3) = ct^2 ct' = ct^2 (-st) = ct^2 |st|, and |st| = -st because st <= 0.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        ct * ct + st * st == 1,
        st <= 0,
        example=[ct == 1, st == 0],
    ):
        return show(change(ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))


@theorem
def the_two_halves_meet_in_derivative_at_the_seam():
    """Where st = 0 both primitives have derivative ct^2 |st| = 0.

    The primitives differ in value (1/3 against -1/3 at pi), so this is only the
    derivative matching at the seam, which is all the sign split needs.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(
        ct * ct + st * st == 1,
        st == 0,
        example=[ct == 1, st == 0],
    ):
        return show(change(-ct * ct * ct / 3, [(st, ct), (ct, -st)]) == ct * ct * abs(st))


@theorem
def the_integrand_is_not_below_zero():
    """ct^2 |st| >= 0 for every ct and st.

    This is what makes an integral over a subinterval no larger than the whole
    period's, once additivity is available.
    """
    ct, st = unknown("ct"), unknown("st")
    with given(example=[ct == 1, st == 0]):
        return show(ct * ct * abs(st) >= 0)


# ------------------------------------ the endpoint arithmetic (checked)


@theorem
def the_primitive_takes_the_endpoint_values():
    """At the ends the primitive -cos^3 t/3 is 1/3 at pi and -1/3 at 0."""
    at_pi = -(COS_AT_PI**3) / 3
    at_zero = -(COS_AT_ZERO**3) / 3
    return at_pi == exact("1/3") and at_zero == exact("-1/3")


@theorem
def the_endpoint_difference_is_two_thirds():
    """[-cos^3 t/3]_0^pi = 1/3 - (-1/3) = 2/3."""
    at_pi = -(COS_AT_PI**3) / 3
    at_zero = -(COS_AT_ZERO**3) / 3
    return at_pi - at_zero == TWO_THIRDS


@theorem
def twice_the_half_period_is_four_thirds():
    """2 * 2/3 = 4/3."""
    return 2 * TWO_THIRDS == FOUR_THIRDS


# ---------------------------- the subinterval consequence (checked, given the integral)


@theorem
def a_nonnegative_part_is_at_most_the_whole():
    """If 0 <= part <= whole and whole = 4/3 then part <= 4/3.

    For part = int_a^b cos^2 t |sin t| dt and whole = int_0^{2 pi} cos^2 t |sin t| dt,
    the first inequality is the nonnegativity checked above, and part <= whole is
    additivity and monotonicity of the integral, named as a sorry below.
    """
    part, whole = unknown("part"), unknown("whole")
    with given(
        part >= 0,
        part <= whole,
        whole == FOUR_THIRDS,
        example=[part == 0, whole == FOUR_THIRDS],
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
    (MECHANICAL-PROGRESS.md section 6, item 1).
    """
    return sorry(
        "int_0^{2 pi} cos^2 t |sin t| dt = 4/3 "
        "(definite-integral certificate: substitution t -> 2 pi - t and FTC2)"
    )


@theorem
def sorry_subinterval_integral_is_at_most_four_thirds():
    """int_a^b cos^2 t |sin t| dt <= 4/3 for 0 <= a <= b <= 2 pi.  Named sorry.

    Additivity writes the whole period as the part plus the rest, and the rest is
    not below zero, so the part is at most the whole.  Same missing certificate.
    """
    return sorry(
        "int_a^b cos^2 t |sin t| dt <= 4/3 on any subinterval of [0, 2 pi] "
        "(additivity and monotonicity for a nonnegative integrand)"
    )
