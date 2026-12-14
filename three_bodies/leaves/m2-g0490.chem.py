"""Leaf m2-g0490: negative energy is exactly the polynomial bound k^2 (x^2 + y^2) < 1.

Micro-obligation g0490, consumer A7E-14 under child `a7-section-propagation`.
Ledger entry: undefined.

Exact hypotheses of the micro-implication, and nothing else:

    x, y, u, w rational, with x^2 + y^2 > 0
    r = sqrt(x^2 + y^2)
    k = (u^2 + w^2) / 2
    E = k - 1/r

Exact conclusion:

    E < 0  if and only if  k^2 (x^2 + y^2) < 1

The single step:

    E < 0  iff  k < 1/r  iff  k r < 1   (multiply by r > 0);
    k >= 0, so k r >= 0;  squaring is order-preserving and injective on
    [0, infinity), so k r < 1  iff  (k r)^2 < 1;  and r^2 = x^2 + y^2.

The case k = 0 is included: then E = -1/r < 0 and k^2 (x^2 + y^2) = 0 < 1.  It is
covered by the general proof and shown on its own in
`the_zero_kinetic_case_is_included`.

The "if and only if" is carried by its two directions, one theorem each:
`energy_negative_gives_the_polynomial_bound` and
`the_polynomial_bound_gives_energy_negative`.  Each direction assumes its own
implication hypothesis and nothing else beyond the obligation's hypotheses.

How the rationals are carried.  Chemlean has no rational-number sort, so x, y, u
and w are symbolic real unknowns.  Every step below is an identity or an
inequality of exact real algebra, so it holds for every real quadruple with
x^2 + y^2 > 0, and therefore for every rational one.  No property of the
rationals is used and no rational case is lost.  The statement proved is
universal over a larger set that contains the rational quadruples, so this is
not a weakening.

`sqrt` here is chemlean's exact symbolic root, not a bounded quantity: r is a
new name with r^2 = x^2 + y^2 and r >= 0 in every case, so 1/r is defined
exactly when x^2 + y^2 > 0, which is the hypothesis, and r > 0 follows.

Joins made by reading (no program checks them): none.  Every step is exact real
algebra on the unknowns below, checked by chemlean's own proof search.  No
source is used, no float is used, nothing is composed with another leaf, and
there is no A06 integral, no A15 trigonometry and no wave composition.
"""

from chemlean import *

# The four quantities the claim names.  They are free reals; the rational ones
# are a part of them, and nothing below uses anything more than x^2 + y^2 > 0.
x = unknown("x")
y = unknown("y")
u = unknown("u")
w = unknown("w")

# r is chemlean's exact nonnegative root of x^2 + y^2: a name r with
# r^2 = x^2 + y^2 and r >= 0 in every case.  k is the kinetic term.
r = sqrt(x**2 + y**2)
k = (u**2 + w**2) / 2

# One more free real, for the general squaring rules stated below.
a = unknown("a")


@theorem
def the_square_of_r_is_the_radius_squared():
    """r^2 = x^2 + y^2, because r is the exact root of x^2 + y^2."""
    return show(r**2 == x**2 + y**2)


@theorem
def k_times_r_is_not_negative():
    """k >= 0 and r >= 0, so k r >= 0.

    k is half a sum of two squares, and r is the nonnegative root of a sum of
    two squares.  This is the "k r >= 0" of the single step.
    """
    return show(k * r >= 0)


@theorem
def a_nonnegative_number_with_square_below_one_is_below_one():
    """On [0, infinity), a square below 1 means the number is below 1.

    For every real a: a >= 0 and a^2 < 1 give a < 1.  Indeed a^2 - 1 < 0 is
    (a - 1)(a + 1) < 0, and a + 1 > 0, so a - 1 < 0.
    """
    with given(a >= 0, a**2 < 1):
        return show(a < 1)


@theorem
def energy_negative_gives_k_times_r_below_one():
    """With x^2 + y^2 > 0 and E = k - 1/r < 0: k r < 1.

    E < 0 says k < 1/r.  Here r > 0, so multiplying by r gives k r < 1.
    This is the first half of "E < 0 iff k r < 1".
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(E < 0):
            return show(k * r < 1)


@theorem
def k_times_r_below_one_gives_energy_negative():
    """With x^2 + y^2 > 0 and k r < 1: E = k - 1/r < 0.

    Because r > 0, multiplying k r < 1 by 1/r gives k < 1/r, so E < 0.  This is
    the second half of "E < 0 iff k r < 1".
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(k * r < 1):
            return show(E < 0)


@theorem
def k_times_r_below_one_gives_its_square_below_one():
    """If k r < 1 then (k r)^2 < 1.

    This uses k r >= 0.  The converse on [0, infinity) is
    `a_nonnegative_number_with_square_below_one_is_below_one`.
    """
    with given(k * r < 1):
        return show((k * r) ** 2 < 1)


@theorem
def energy_negative_gives_the_polynomial_bound():
    """If E < 0 then k^2 (x^2 + y^2) < 1.  The first direction of the obligation.

    E < 0 gives k r < 1, hence (k r)^2 < 1.  Since r^2 = x^2 + y^2, this is
    k^2 (x^2 + y^2) < 1.
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(E < 0):
            return show(
                k**2 * (x**2 + y**2) < 1,
                using=[
                    k * r < 1,
                    (k * r) ** 2 < 1,
                    (k * r) ** 2 == k**2 * (x**2 + y**2),
                ],
            )


@theorem
def the_polynomial_bound_gives_energy_negative():
    """If k^2 (x^2 + y^2) < 1 then E < 0.  The second direction.

    Since r^2 = x^2 + y^2, the hypothesis says (k r)^2 < 1.  And k r >= 0, so
    squaring being order-preserving on [0, infinity) gives k r < 1.  Then
    E = k - 1/r < 0.
    """
    with given(x**2 + y**2 > 0):
        E = k - 1 / r
        with given(k**2 * (x**2 + y**2) < 1):
            return show(
                E < 0,
                using=[
                    (k * r) ** 2 < 1,
                    k_times_r_is_not_negative,
                    a_nonnegative_number_with_square_below_one_is_below_one.where([(a, k * r)]),
                    k_times_r_below_one_gives_energy_negative,
                ],
            )


@theorem
def the_zero_kinetic_case_is_included():
    """When u = w = 0, k = 0: E = -1/r < 0 and k^2 (x^2 + y^2) = 0 < 1.

    This is the case the single step names, and it is a case of the general
    proof, not an extra hypothesis.
    """
    with given(x**2 + y**2 > 0, u == 0, w == 0):
        E = k - 1 / r
        return show(E < 0) and show(k**2 * (x**2 + y**2) < 1)


@theorem
def a_case_below_the_bound_has_negative_energy():
    """x=1, y=0, u=1/2, w=0: k=1/8, k^2(x^2+y^2)=1/64<1 and E=-7/8<0.

    A concrete rational quadruple meeting both sides, so the direction is not
    true only because nothing meets its hypotheses.
    """
    with given(x == 1, y == 0, u == exact("1/2"), w == 0, x**2 + y**2 > 0):
        E = k - 1 / r
        return (
            show(k == exact("1/8"))
            and show(k**2 * (x**2 + y**2) == exact("1/64"))
            and show(k**2 * (x**2 + y**2) < 1)
            and show(exact("-7/8") == E)
            and show(E < 0)
        )


@theorem
def a_case_above_the_bound_has_nonnegative_energy():
    """x=1, y=0, u=2, w=0: k=2, k^2(x^2+y^2)=4>=1 and E=1>=0.

    A concrete rational quadruple on the other side, so the equivalence's other
    side is inhabited too.
    """
    with given(x == 1, y == 0, u == 2, w == 0, x**2 + y**2 > 0):
        E = k - 1 / r
        return (
            show(k == 2)
            and show(k**2 * (x**2 + y**2) == 4)
            and show(k**2 * (x**2 + y**2) >= 1)
            and show(E == 1)
            and show(E >= 0)
        )
