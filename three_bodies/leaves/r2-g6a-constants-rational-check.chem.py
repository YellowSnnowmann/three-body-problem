"""Exact rational check of the constants of note 89 sections 2-4 (see r2-g6a-constants-rational-check.md).

Joins by reading, not checked here:
  J1  The derivations of note 89 (|T| <= lambda r, rho' = -2 u.T, |s'| <= lambda r^2, the
      b' formula, the circle identity, the clock formulas) are NOT checked. Only the numbers
      that those derivations feed into constants are checked.
  J2  pi < 3.1416 (and pi < 22/7, Archimedes) is a classical fact, quoted, not proved here.
  J3  The step from these inequalities to the sentences of note 89 is by reading (see the .md).
No float is used. Every number is an exact rational.
"""

from chemlean import *

LAM = exact("1/1000")
RHO_LO = exact("985/1000")  # rho >= .985
RHO_HI = exact("1015/1000")  # rho <= 1.015


@theorem
def two_over_rho_below_2_04():
    """r <= 2/rho <= 2/.985 < 2.04, i.e. 2 < 2.04 * .985."""
    return exact("2") < exact("204/100") * RHO_LO


@theorem
def max_of_2r_minus_rho_r2():
    """rho (2r - rho r^2) = 1 - (1 - rho r)^2 <= 1, so r^2 |u|^2 = 2r - rho r^2 <= 1/rho."""
    r, rho = unknown("r"), unknown("rho")
    with given(r > 0, rho > 0):
        return show(rho * (2 * r - rho * r * r) == 1 - (1 - rho * r) ** 2) and show(
            rho * (2 * r - rho * r * r) <= 1
        )


@theorem
def one_over_sqrt_rho_below_1_008():
    """1/sqrt(rho) < 1.008 iff 1 < 1.008^2 rho; at rho = .985 this is 1 < 1.0008..."""
    return exact("1") < exact("1008/1000") ** 2 * RHO_LO


@theorem
def rho_prime_bound_2_016():
    """|rho'| = 2|u.T| <= 2 |u| lambda r = 2 (r|u|) lambda <= 2 * 1.008 lambda = 2.016 lambda."""
    return 2 * exact("1008/1000") == exact("2016/1000")


@theorem
def seven_times_2_016_below_15():
    """7 * 2.016 = 14.112 < 15, so |rho - 1| < 15 lambda is kept through time 7."""
    return 7 * exact("2016/1000") == exact("14112/1000") and exact("14112/1000") < 15


@theorem
def seven_r_squared_below_29():
    """7 (2/.985)^2 = 28.86... < 29 (written without division: 7*4 < 29 * .985^2)."""
    return 7 * 4 < 29 * RHO_LO**2


@theorem
def tide_constant_below_39_2():
    """15 * 2.04 + 2.04^3 = 39.089664 < 39.2 and < 157/4 = 39.25."""
    v = 15 * exact("204/100") + exact("204/100") ** 3
    return v == exact("39089664/1000000") and v < exact("392/10") and v < exact("157/4")


@theorem
def four_times_39_2_below_157():
    """4 * 39.2 = 156.8 < 157 (so 157/4 > 39.2, the two statements of note 89 agree)."""
    return 4 * exact("392/10") == exact("1568/10") and exact("1568/10") < 157


@theorem
def total_time_below_7_with_pi_3_1416():
    """2 pi (1 + 39.2 lambda) < 7 for pi < 3.1416, and also for pi < 22/7."""
    f = 1 + exact("392/10") * LAM
    return 2 * exact("31416/10000") * f < 7 and 2 * exact("22/7") * f < 7


@theorem
def one_turn_clock_below_7():
    """(2 pi + 4 * 29 lambda)/.94 < 7 (the .116 of note 89 section 3 is 4*29*lambda)."""
    return 4 * 29 * LAM == exact("116/1000") and (
        2 * exact("31416/10000") + exact("116/1000")
    ) < 7 * exact("94/100")


@theorem
def clock_denominator_at_least_0_94():
    """rho^(3/2) - 28 lambda >= .94 for rho >= .985: .985^3 >= (.968)^2, so rho^(3/2) >= .968;
    .968 - .028 = .94. (rho r <= 2 gives 14 lambda rho r <= 28 lambda.)"""
    return RHO_LO**3 >= exact("968/1000") ** 2 and exact("968/1000") - 28 * LAM == exact("94/100")


@theorem
def e_above_0_49():
    """e > 1 - rho d >= 1 - 1.015/2 = .4925 > .49 for d <= 1/2."""
    return 1 - RHO_HI * exact("1/2") == exact("4925/10000") and exact("4925/10000") > exact("49/100")


@theorem
def coefficients_5_24_and_4_12_and_14():
    """a = |l'| |y| + l |B|, b = |rho'| r, with l = sqrt(rho) <= 1.0075 (1.0075^2 >= 1.015),
    |l'| <= 2.016 lambda / (2 * .9924) (.9924^2 <= .985), |y| <= 1.008, |B| <= lambda r^2 <= 4.13 lambda.
    Then a <= 5.24 lambda, b <= 4.12 lambda, and sqrt(5.24^2 + 4.12^2) < 14 * .49."""
    lp = exact("2016/1000") / (2 * exact("9924/10000"))
    ok_l = exact("10075/10000") ** 2 >= RHO_HI and exact("9924/10000") ** 2 <= RHO_LO
    r2 = (2 / RHO_LO) ** 2  # r^2 bound
    a = lp * exact("1008/1000") + exact("10075/10000") * r2
    b = exact("2016/1000") * (2 / RHO_LO)
    return (
        ok_l
        and a < exact("524/100")
        and b < exact("412/100")
        and exact("524/100") ** 2 + exact("412/100") ** 2 < (14 * exact("49/100")) ** 2
    )


@theorem
def scaling_in_section_5():
    """lambda = 2 gamma / D^3 with D = R/(2a) is 16 gamma a^3/R^3; 157 * 16 = 2512; 2 * 2512 = 5024."""
    g, a, R = unknown("g"), unknown("a"), unknown("R")
    with given(a > 0, R > 0):
        D = R / (2 * a)
        return (
            show(2 * g / D**3 == 16 * g * a**3 / R**3)
            and 157 * 16 == 2512
            and 2 * 2512 == 5024
        )
