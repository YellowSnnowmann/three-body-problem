from chemlean import *

# Lemma o8-long-gap-and-tangent-histories.  See o8-long-gap-and-tangent-histories.md.
#
# This file holds only the arithmetic that sorts a high visit into "finite" or "infinite" in a limit:
# the time a visit takes is finite exactly when its peak stays finite. The structure theorem of the
# .md (limits of blocks, rays on infinite gaps) is real analysis and is not encoded here.
#
# Notation: S is the visit radius, M the peak, x = sqrt(M), s = sqrt(S), so M = x^2, S = s^2.
# T_up is the time from the outward crossing of S to the peak.
#
# Joins by reading, not checked here:
#  J1. (note 41 section 1, eq. (1)) |R'| <= 2 / sqrt(R) on a returning visit, hence
#      sqrt(R) dR <= 2 dt and, integrated from S to M, (2/3)(M^(3/2) - S^(3/2)) <= 2 T_up.
#      Not shown here (a change of variable in a one-variable integral).
#  J2. (note 41 section 1) R' decreases at rate at least 1 / (2 R^2) >= 1 / (2 M^2), and the
#      speed at S is at most 2 / sqrt(S). So the speed 0 is reached within 2 M^2 * 2 / sqrt(S).
#      Not shown here.
# What is shown here: the two inequalities that follow from J1 and J2 with M >= 2 S.

x = unknown("x", above=0)
s = unknown("s", above=0)
T = unknown("T", above=0)


@theorem
def cube_of_small_root():
    """x^2 >= 2 s^2 gives 8 s^6 <= x^6, since b^3 - 8 a^3 = (b - 2 a)(b^2 + 2 a b + 4 a^2) with a = s^2, b = x^2."""
    with given(x * x >= 2 * s * s, example=[x == 2, s == 1]):
        a = s * s
        b = x * x
        # a^3 <= b^3 / 8 since 2a <= b.
        step = (b - 2 * a) * (b * b + 2 * a * b + 4 * a * a) >= 0
        sixth = show(8 * a * a * a <= b * b * b, using=[step])
        return sixth


@theorem
def a_visit_that_reaches_the_peak_takes_at_least_a_fifth_of_M_to_the_three_halves():
    """From 3 T >= x^3 - s^3 (J1) and x^2 >= 2 s^2: 5 T >= x^3, so T_up -> infinity with M."""
    with given(3 * T >= x**3 - s**3, x * x >= 2 * s * s, example=[x == 2, s == 1, T == 3]):
        a = s * s
        b = x * x
        step = (b - 2 * a) * (b * b + 2 * a * b + 4 * a * a) >= 0
        sixth = show(8 * a * a * a <= b * b * b, using=[step])
        # s^3 <= (2/5) x^3: if s^3 > (2/5) x^3 then s^6 > (4/25) x^6 > x^6 / 8, contradicting 8 s^6 <= x^6.
        cube = show(5 * s**3 <= 2 * x**3, using=[sixth])
        return show(5 * T >= x**3, using=[cube])


@theorem
def a_visit_with_a_bounded_peak_takes_bounded_time():
    """J2: the speed at S is at most 2 / s, so T_up <= 2 M^2 * (2 / s), that is s T_up <= 4 x^4."""
    with given(s * T <= 2 * x**4 * 2, example=[x == 2, s == 1, T == 1]):
        return show(s * T <= 4 * x**4)


@theorem
def both_directions():
    return (
        cube_of_small_root()
        and a_visit_that_reaches_the_peak_takes_at_least_a_fifth_of_M_to_the_three_halves()
        and a_visit_with_a_bounded_peak_takes_bounded_time()
    )
