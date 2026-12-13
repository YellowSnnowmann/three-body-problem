"""Integrals over a turn, for the clock lemma (see r3-k7-clock-turn-integrals.md).

Joins by reading, not checked here:
  J1  pi < 3.1416 (and pi < 22/7, Archimedes) is classical, quoted, not proved.
  J2  The calculus (antiderivatives, periodicity, monotonicity of an integral of a
      non-negative function) is textbook and by hand in the .md. chemlean has no integral,
      so each calculus claim is a named sorry. Only the arithmetic is checked.
No float is used. Every number is an exact rational.
"""

from chemlean import *

LAM = exact("1/1000")
PI_HI = exact("31416/10000")  # J1
PI_HI_ARCH = exact("22/7")  # J1


@theorem
def sorry_integral_of_cos_sin_over_a_period():
    """int_0^{2pi} (1 + a cos u + b sin u) du = 2 pi for real a, b."""
    return sorry("calculus by hand, md section 2: antiderivative u + a sin u - b cos u, periodic")


@theorem
def sorry_integral_of_abs_sin_over_a_turn():
    """int_0^{2pi} |sin u| du = 4, and int_0^tau |sin u| du <= 4 for tau in [0, 2pi]."""
    return sorry("calculus by hand, md section 3: 2 int_0^pi sin = 4, non-negative integrand")


@theorem
def sorry_integral_of_one_minus_cos():
    """int_0^tau (1 - cos u) du = tau - sin tau <= 2 pi for tau in [0, 2pi]."""
    return sorry("calculus by hand, md section 4: tau - sin tau is non-decreasing, equals 2 pi at 2 pi")


@theorem
def sorry_nonnegative_integrand_monotone_in_the_end_point():
    """k >= 0 on [0, 2pi] implies int_0^tau k <= int_0^{2pi} k for tau in [0, 2pi]."""
    return sorry("calculus by hand, md section 5: the tail integral is non-negative")


@theorem
def four_times_39_2_below_157():
    """4 * 39.2 = 156.8 < 157."""
    return 4 * exact("392/10") == exact("1568/10") and exact("1568/10") < 157


@theorem
def two_pi_clock_time_below_7_with_pi_3_1416():
    """2 * 3.1416 * (1 + 39.2 * .001) = 6.52950... < 6.53 < 7 (so 2 pi (1 + .0392) < 6.53)."""
    t = 2 * PI_HI * (1 + exact("392/10") * LAM)
    return show(t < exact("653/100")) and show(exact("653/100") < 7)


@theorem
def two_pi_clock_time_below_7_with_pi_22_over_7():
    """With 22/7 the product is 6.5322... < 7 (it is not below 6.53; 6.53 needs 3.1416)."""
    t = 2 * PI_HI_ARCH * (1 + exact("392/10") * LAM)
    return show(t < 7) and show(t > exact("653/100"))


@theorem
def two_pi_clock_time_below_7_for_all_lambda_up_to_001():
    """For 0 < lam <= .001: 2 * 3.1416 * (1 + 39.2 lam) < 7."""
    lam = unknown("lam")
    with given(lam > 0, lam <= LAM):
        return show(2 * PI_HI * (1 + exact("392/10") * lam) < 7)
