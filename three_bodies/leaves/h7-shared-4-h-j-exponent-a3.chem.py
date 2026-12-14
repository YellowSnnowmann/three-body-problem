"""Exact scalar checks for the shared join H-J-EXPONENT (attempt a3; see the .md beside it).

The join: for 0 < p < 1 and real M > 12, the comparison slack p^5 is larger than the tube
radius p^M.  The written proof reduces the real-exponent claim to the strict monotonicity of
x -> p^x on the reals (p^x := exp(x ln p)), and proves that from the power series of exp:

    p^M <= p^12 < p^5        for every real M > 12,

with sharp threshold M > 5.  The half that is pure algebra with whole-number exponents is
checked here in exact arithmetic:

  * p^12 = p^5 * p^7, and 0 < p^7 < 1, hence p^12 < p^5 (exponent gap 12 - 5 = 7);
  * p^13 = p^12 * p < p^12 < p^5: the M = 13 instance, and the consumer's own theorem;
  * p^14 = p^13 * p < p^13 < p^5: the first integer above 13;
  * the whole-number witnesses of the sharp threshold M > 5: p^6, p^7, p^12, p^13, p^14
    are each below p^5;
  * the shifted-exponent arithmetic 5 - M < 0 for M > 12, which is the scalar content of
    writing p^M = p^5 * p^(M-5) and needing M - 5 > 0.

It does NOT machine-check the real-exponent step p^M <= p^12 itself: chemlean takes only
whole-number powers of an unknown and has no exp/log.  That step is the standard analysis
base proved in the .md, not a read join, and no `sorry` stands for it here.  There is no
sorry anywhere in this file and no open reduction.

Floats are not used.  This program checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_exponent_gap_between_five_and_twelve_is_seven():
    """p^12 = p^5 * p^7.  For 0 < p < 1, 0 < p^7 < 1, so p^12 < p^5.  The gap in the
    exponents is 12 - 5 = 7, a positive whole number, and the factor p^7 it contributes lies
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
def the_p12_radius_lies_below_the_p5_slack():
    """The M = 12 endpoint: p^12 < p^5 for 0 < p < 1, and the ratio p^5 / p^12 = p^-7 > 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**12 < p**5) and show(p**5 / p**12 > 1)


@theorem
def the_p13_tube_lies_below_the_p12_radius():
    """The M = 13 instance: p^13 = p^12 * p < p^12 because 0 < p < 1.  So the M = 13 tube is
    under the p^12 radius, which is itself under the p^5 slack."""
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
def the_consumer_instance_holds():
    """The consumer's own theorem `the_p5_shift_exceeds_the_pM_tube_for_M_above_twelve` states,
    for 0 < p < 1, that p^5 > p^13 and p^5 / p^13 > 1.  This is exactly that conjunction."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return show(p**5 > p**13) and show(p**5 / p**13 > 1)


@theorem
def the_p14_tube_lies_below_the_p13_radius():
    """The first integer above 13: p^14 = p^13 * p < p^13 < p^5.  It shows the descent by one
    factor of p continues above 13, as the sharp threshold M > 5 predicts."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**14 == p**13 * p)
            and show(p**14 < p**13)
            and show(p**13 < p**5)
            and show(p**14 < p**5)
            and show(p**5 / p**14 > 1)
        )


@theorem
def the_sharp_threshold_is_five_at_integer_witnesses():
    """The inequality p^M < p^5 holds for every real M > 5, not merely M > 12; the consumer's
    parenthetical (section 10b) states the sharp threshold M > 5.  Its integer witnesses
    p^6, p^7, p^12, p^13, p^14 are each below p^5 for 0 < p < 1."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**6 < p**5)
            and show(p**7 < p**5)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**14 < p**5)
        )


@theorem
def the_shifted_exponent_is_negative_above_five():
    """The scalar content of the monotonicity step.  Write p^M = p^5 * p^(M-5); for p^M < p^5
    it is enough that M - 5 > 0, i.e. 5 - M < 0.  With M > 12 this holds a fortiori, because
    12 > 5.  Checked for the symbolic M and at the integer witnesses 12 and 13."""
    M = unknown("M")
    with given(M > 12):
        return (
            show(5 - M < 0)
            and show(12 > 5)
            and show(5 - 12 == -7)
            and show(5 - 12 < 0)
            and show(5 - 13 < 0)
        )


@theorem
def the_integer_instances_above_twelve_are_below_p5():
    """Collect the algebraic half of the reduction for the integer exponents the consumer
    actually instantiates: p^13 < p^12 < p^5 and p^14 < p^13 < p^5.  The general real-M step
    p^M <= p^12 is the analysis base in the .md, not re-checked here."""
    p = unknown("p")
    with given(p > 0, p < 1):
        return (
            show(p**13 < p**12)
            and show(p**12 < p**5)
            and show(p**13 < p**5)
            and show(p**14 < p**13)
            and show(p**14 < p**5)
        )


# Prints:
#
#     Shared join H-J-EXPONENT (a3): for 0 < p < 1, p^12 = p^5 p^7 < p^5 and
#     p^13 < p^12 < p^5, p^14 < p^13 < p^5, so a p^M tube with real M > 12 lies below the
#     p^5 comparison slack; the sharp threshold is M > 5.
#
@main
def report():
    print("Shared join H-J-EXPONENT (a3): for 0 < p < 1, p^12 = p^5 p^7 < p^5 and")
    print("p^13 < p^12 < p^5, p^14 < p^13 < p^5, so a p^M tube with real M > 12 lies below the")
    print("p^5 comparison slack; the sharp threshold is M > 5.")
