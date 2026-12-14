"""Exact checks for the shared join h7-shared-4-h-j-exponent-a1 (see the .md beside it).

The cluster: for 0 < p < 1 and real M > 12, the comparison slack p^5 is larger than the tube
radius p^M.  The written proof reduces this to the monotonicity of x -> p^x for 0 < p < 1:

    p^M < p^12 < p^5      for every real M > 12,

and the sharp threshold is M > 5.  This program checks, in exact arithmetic:

  * p^12 = p^5 * p^7 and 0 < p^7 < 1, hence p^12 < p^5: the exponent gap 12 - 5 is seven;
  * p^13 < p^12 < p^5: the M = 13 instance the consumer's program checks;
  * p^6 < p^5 and p^13 < p^5: the sharp threshold M > 5 at its first whole-number cases;
  * by induction (`repeats`), every integer exponent 13 + k with k >= 0 keeps the running power
    below p^5: q_0 = p^13 and q_{k+1} = p * q_k = p^(13+k), so q_k < p^5 for every k.  This is
    the exact half that covers every INTEGER M >= 13, not merely M = 13.

It does NOT check the real-exponent step p^M < p^12 itself: chemlean takes only whole-number
powers of an unknown (`p**M` is refused, "the power of an unknown has to be a whole number"),
and exp/log of an unknown are not in its language (docs/specs/language.md,
docs/specs/every-case.md).  That step is the standard analysis base proved in the .md, the
strict monotonicity of the real exponential.  It is not a read join and no `sorry` stands for
it.  There is no sorry anywhere in this file and no open reduction.

Floats are not used.  This program checks scalar algebra and induction only and proves no
dynamics.
"""

from chemlean import *


@theorem
def the_exponent_gap_between_five_and_twelve_is_seven():
    """p^12 = p^5 * p^7.  For 0 < p < 1, 0 < p^7 < 1, so p^12 < p^5.  The gap in the
    exponents is 12 - 5 = 7, a positive whole number, and the factor p^7 it contributes is
    strictly between 0 and 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**12 == p**5 * p**7)
            and show(p**7 > 0)
            and show(p**7 < 1)
            and show(p**5 * p**7 < p**5)
            and show(p**12 < p**5)
        )


@theorem
def the_p13_tube_lies_below_the_p12_radius():
    """The M = 13 instance of the consumer: p^13 = p^12 * p < p^12, because 0 < p < 1.  So
    the M = 13 tube is under the p^12 radius, which is itself under the p^5 slack."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 == p**12 * p)
            and show(p**13 < p**12)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**5 / p**13 > 1)
        )


@theorem
def the_sharp_threshold_at_its_first_whole_number_cases():
    """The inequality p^M < p^5 holds for every real M > 5, not merely M > 12; the consumer's
    parenthetical (section 10b) states the sharp threshold M > 5.  Its first whole-number
    cases are checked here: p^6 and p^13 are each below p^5 for 0 < p < 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**6 < p**5) and show(p**13 < p**5)


@theorem
def every_integer_exponent_above_thirteen_stays_below_the_p5_slack():
    """The integer half of the reduction, for every M >= 13 at once, by induction.

    Put q_0 = p^13 and q_{k+1} = p * q_k; then q_k = p^(13+k).  The companion factor t_k = p^k
    satisfies t_0 = 1, t_{k+1} = p * t_k, and q_k = p^13 * t_k.  The invariant kept by one
    step is 0 < t <= 1 and q = p^13 * t and 0 < q < p^5: it holds at the start, and one step
    keeps it because 0 < p < 1.  `repeats` then gives it after any number of steps, so every
    integer exponent 13 + k has its power below p^5.  This covers all integer M >= 13, not
    only the M = 13 instance; it does not cover real M, which the .md proves by monotonicity."""
    p, q, t = unknown("p"), unknown("q"), unknown("t")
    with given(p > 0, p < 1):
        return repeats(
            [(q, p * q), (t, p * t)],
            start=[(q, p**13), (t, 1)],
            keeps=[q == p**13 * t, t > 0, t <= 1, q < p**5, q > 0],
        )


@theorem
def the_shifted_exponent_is_negative_above_twelve():
    """The scalar content of the real-exponent monotonicity step.  Write p^M = p^12 *
    p^(M-12).  For p^M < p^12 it is enough that the shifted exponent is negative,
    M - 12 > 0, i.e. 12 - M < 0.  With M > 12 this holds; checked for the symbolic M and at
    the integer witnesses 12 and 13."""
    M = unknown("M")
    with given(M > 12):
        return show(12 - M < 0) and show(M - 12 > 0) and show(12 - 12 == 0) and show(12 - 13 < 0)


@theorem
def the_pm_tube_is_below_the_p5_slack_for_m_above_twelve():
    """Collect the checked integer facts.  For 0 < p < 1 and real M > 12:

        p^M < p^12 < p^5.

    The first inequality is the real-exponent monotonicity proved in the .md; the second is
    checked exactly here.  The M = 13 instance, which the consumer's program checks directly,
    is `the_p13_tube_lies_below_the_p12_radius`; the whole integer family is
    `every_integer_exponent_above_thirteen_stays_below_the_p5_slack`.  This theorem records
    the conjunction of the checked facts and does not re-check the real-exponent step."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**13 < p**12) and show(p**12 < p**5) and show(p**13 < p**5)


# Prints:
#
#     Shared join 4 (exponent): for 0 < p < 1, p^12 < p^5 and every p^M with M >= 13 integer
#     lies below p^5; the real-M step p^M < p^12 is monotonicity of x -> p^x. The sharp
#     threshold is M > 5.
@main
def report():
    print("Shared join 4 (exponent): for 0 < p < 1, p^12 < p^5 and every p^M with M >= 13 integer")
    print("lies below p^5; the real-M step p^M < p^12 is monotonicity of x -> p^x.")
    print("The sharp threshold is M > 5.")
