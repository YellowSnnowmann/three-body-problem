"""Micro-obligation g3594 for consumer S2C-13 (child s2-switch-certificate-carry).

Canonical micro-obligation g3594, serving child "s2-switch-certificate-carry" (under parent S2)
through ledger row S2C-13 of three_bodies/leaves/m1-extract-s2-switch-certificate-carry.md.
Exact hypotheses: V > 0, h > 1, d > 0.  Exact conclusion: (h - 1)*d/(2*V) > 0.
Single step: h-1 > 0, d > 0, V > 0; product and quotient of positives.

Row S2C-13 of m1-extract-s2-switch-certificate-carry.md is "dwell time positive": with the
dwell time written tau = (h - 1)*d/(2*V), the three signs V > 0, h > 1, d > 0 make tau > 0.
The row is pure order algebra checked by `show`.  This file checks only that algebra.  It does
not prove that h, d, V are the gate ratio, the band width and the speed of child S2, that the
dwell time has this formula, or any dynamical fact of child S2; those are the child's reading
and are not assumed here.

What this program checks, exactly, under the stated assumptions:
  * `g3594`: V > 0, h > 1 and d > 0 imply (h - 1)*d/(2*V) > 0.
  * `the_numerator_is_positive`: h > 1 and d > 0 give (h - 1)*d > 0.
  * `the_denominator_is_positive`: V > 0 gives 2*V > 0.
  * `the_dwell_time_is_positive_by_the_named_step`: the same implication, exposing the named
    step (numerator positive, denominator positive, quotient of positives).
  * `h_at_one_gives_a_zero_dwell_time` and `a_negative_speed_flips_the_sign`: the hypotheses
    h > 1 and V > 0 are load bearing.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown.  What this program does NOT claim:
  * It does not prove that h, d, V are the gate ratio, band width and speed, that the dwell
    time has this formula, or any conclusion about child S2.  It proves only the algebra of
    row S2C-13.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly V > 0, h > 1, d > 0; --evidence lists those three and no others.
"""

from chemlean import *

V = unknown("V")
h = unknown("h")
d = unknown("d")


def the_dwell_time():
    """tau = (h - 1)*d/(2*V), the expression the row calls the dwell time."""
    return (h - 1) * d / (2 * V)


@theorem
def g3594():
    """Under V > 0, h > 1 and d > 0: (h - 1)*d/(2*V) > 0.

    h > 1 gives h - 1 > 0.  Then h - 1 > 0 and d > 0 give the numerator (h - 1)*d > 0, and
    V > 0 gives the denominator 2*V > 0.  A quotient of two positives is positive, so the
    dwell time is positive.  These are exactly the three antecedents of row S2C-13.
    """
    with given(V > 0, h > 1, d > 0):
        return show(the_dwell_time() > 0)


@theorem
def the_numerator_is_positive():
    """h > 1 and d > 0 give (h - 1)*d > 0.

    The factor h - 1 is positive because h > 1, and d is positive by hypothesis, so their
    product is positive.  This is the first half of the named step.
    """
    with given(h > 1, d > 0):
        return show((h - 1) * d > 0)


@theorem
def the_denominator_is_positive():
    """V > 0 gives 2*V > 0.

    Twice a positive number is positive.  This is the denominator sign in the named step.
    """
    with given(V > 0):
        return show(2 * V > 0)


@theorem
def the_dwell_time_is_positive_by_the_named_step():
    """The same implication, through the two signs the named step names.

    Show (h - 1)*d > 0, then 2*V > 0, then the quotient > 0.  The conclusion is the same as
    `g3594`; the extra shown forms expose the step the ledger names.  The antecedents are the
    same three inequalities.
    """
    with given(V > 0, h > 1, d > 0):
        return show((h - 1) * d > 0) and show(2 * V > 0) and show(the_dwell_time() > 0)


@theorem
def h_at_one_gives_a_zero_dwell_time():
    """If h == 1 then (h - 1)*d/(2*V) == 0, so h > 1 is load bearing for strict positivity.

    With V > 0 and d > 0 but h = 1, the numerator (h - 1)*d is zero and the dwell time is
    zero, not positive.  The strict hypothesis h > 1 cannot be weakened to h >= 1.
    """
    with given(V > 0, d > 0, h == 1, example=[V == 1, d == 1, h == 1]):
        return show(the_dwell_time() == 0)


@theorem
def a_negative_speed_flips_the_sign():
    """If V < 0 then (h - 1)*d/(2*V) < 0, so V > 0 is load bearing for positive sign.

    With h > 1 and d > 0 the numerator is positive and 2*V is negative, so the quotient is
    negative.  The hypothesis V > 0 cannot be dropped.
    """
    with given(V < 0, h > 1, d > 0):
        return show(the_dwell_time() < 0)


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: V = 1, h = 2, d = 1 meet every antecedent and give dwell time 1/2 > 0.

    These values satisfy V > 0, h > 1 and d > 0, so the implication is not true only because
    nothing meets its hypotheses.
    """
    V0 = exact("1")
    h0 = exact("2")
    d0 = exact("1")
    return (
        V0 > 0
        and h0 > 1
        and d0 > 0
        and (h0 - 1) * d0 / (2 * V0) == exact("1/2")
        and (h0 - 1) * d0 / (2 * V0) > 0
    )
