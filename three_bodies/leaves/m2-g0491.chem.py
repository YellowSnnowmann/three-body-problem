"""Leaf m2-g0491: zero energy is exactly the reciprocal balance k^2 (x^2 + y^2) = 1.

Micro-obligation g0491, consumer A7E-15 under child `a7-section-propagation`.
Ledger entry: undefined.

Exact hypotheses of the micro-implication, and nothing else:

    x, y, u, w rational, with x^2 + y^2 > 0
    r = sqrt(x^2 + y^2)
    k = (u^2 + w^2) / 2
    E = k - 1/r

Exact conclusion:

    E = 0  if and only if  k^2 (x^2 + y^2) = 1

The single step:

    E = 0 iff k r = 1;  k r >= 0;  squaring is injective on [0, infinity),
    so k r = 1 iff (k r)^2 = 1;  and r^2 = x^2 + y^2.

The "if and only if" is carried by the two directions, one theorem each:
`zero_energy_gives_the_polynomial_equality` and
`the_polynomial_equality_gives_zero_energy`.  The smaller theorems state the
steps of the chain that the two directions use.

How the rationals are carried.  Chemlean has no rational-number sort, so
x, y, u and w are symbolic real unknowns.  Every step below is an identity of
exact real algebra, so it holds for every real quadruple with x^2 + y^2 > 0,
and therefore for every rational one.  No property of the rationals is used
and no rational case is lost.  `sqrt` here is chemlean's exact symbolic root:
r is a new name whose square is x^2 + y^2 and which is never negative, so the
division 1/r is defined exactly when x^2 + y^2 > 0, which is the hypothesis.

Joins made by reading (no program checks them): none.  Every step is exact
real algebra on the unknowns below, checked by chemlean's own proof search.
No source is used, no float is used, nothing is composed with another leaf,
and there is no A06 integral, no A15 trigonometry and no wave composition.
"""

from chemlean import *

# The four quantities the claim names.  They are free reals; the rational ones
# are a part of them, and nothing below uses anything more than x^2+y^2 > 0.
x = unknown("x")
y = unknown("y")
u = unknown("u")
w = unknown("w")

# r is chemlean's exact nonnegative root of x^2 + y^2: a name r with
# r^2 = x^2 + y^2 and r >= 0 in every case.  k is the kinetic term.
r = sqrt(x**2 + y**2)
k = (u**2 + w**2) / 2

# One more free real, the name the general squaring rule is stated over.
a = unknown("a")


@theorem
def the_square_of_r_is_the_radius_squared():
    """r^2 = x^2 + y^2, because r is the root of x^2 + y^2.

    The root is exact here, not a bounded quantity: chemlean keeps it as a name
    whose square is the polynomial under the root.
    """
    return show(r**2 == x**2 + y**2)


@theorem
def k_times_r_is_not_negative():
    """k >= 0 and r >= 0, so k r >= 0.

    k is half a sum of two squares, and r is the nonnegative root of a sum of
    two squares.  This is the "k r >= 0" of the single step.
    """
    return show(k * r >= 0)


@theorem
def a_nonnegative_number_with_square_one_is_one():
    """Squaring is injective on [0, infinity): if a >= 0 and a^2 = 1 then a = 1.

    This is the general rule the single step uses.  It is shown for every real
    a: a^2 - 1 = (a - 1)(a + 1) = 0, while a + 1 > 0, so a - 1 = 0.
    """
    with given(a >= 0, a**2 == 1):
        return show(a == 1)


@theorem
def zero_energy_gives_k_times_r_equal_one():
    """With x^2 + y^2 > 0 and E = 0: k r = 1.

    E = k - 1/r = 0 says k = 1/r.  Here r > 0, so multiplying by r gives
    k r = 1.  This is the first half of "E = 0 iff k r = 1".
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(E == 0):
            return show(k * r == 1)


@theorem
def k_times_r_equal_one_gives_zero_energy():
    """With x^2 + y^2 > 0 and k r = 1: E = k - 1/r = 0.

    Because r > 0, multiplying k r = 1 by 1/r gives k = 1/r, so E = 0.  This is
    the second half of "E = 0 iff k r = 1".
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(k * r == 1):
            return show(E == 0)


@theorem
def k_times_r_equal_one_gives_its_square_equal_one():
    """If k r = 1 then (k r)^2 = 1.

    This is the forward direction of "k r = 1 iff (k r)^2 = 1".  The reverse
    direction is `a_nonnegative_number_with_square_one_is_one`, used at
    a = k r, where `k_times_r_is_not_negative` supplies k r >= 0.
    """
    with given(k * r == 1):
        return show((k * r) ** 2 == 1)


@theorem
def zero_energy_gives_the_polynomial_equality():
    """If E = 0 then k^2 (x^2 + y^2) = 1.

    E = 0 gives k r = 1, hence (k r)^2 = 1.  Since r^2 = x^2 + y^2, this is
    k^2 (x^2 + y^2) = 1.  The first direction of the micro-obligation.
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(E == 0):
            return show(k**2 * (x**2 + y**2) == 1)


@theorem
def the_polynomial_equality_gives_zero_energy():
    """If k^2 (x^2 + y^2) = 1 then E = 0.

    Since r^2 = x^2 + y^2, the hypothesis says (k r)^2 = 1.  And k r >= 0, so
    squaring being injective on [0, infinity) gives k r = 1.  Then E = k - 1/r
    = 0.  The second direction of the micro-obligation.
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(k**2 * (x**2 + y**2) == 1):
            return show(
                E == 0,
                using=[
                    k_times_r_is_not_negative,
                    a_nonnegative_number_with_square_one_is_one.where([(a, k * r)]),
                    k_times_r_equal_one_gives_zero_energy,
                ],
            )
