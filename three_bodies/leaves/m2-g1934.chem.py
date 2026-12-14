"""Leaf m2-g1934: the product of two power bounds, |L delta| <= A B p^8.

Micro-obligation g1934, for consumer H23-E14
(`h23-outer-eccentricity-drift`, the leftover power count in step J5).

Hypotheses, exactly those of the micro-implication:
  p > 0;
  |delta| <= A p^5;
  |L| <= B p^3.

Conclusion:
  |L delta| <= A B p^8.

Single step: multiply the two absolute-value bounds. The first gives
0 <= |delta| <= A p^5 and the second gives 0 <= |L| <= B p^3, so
|L delta| = |L| |delta| <= (B p^3) (A p^5) = A B p^8, using p^3 * p^5 = p^8.

Joins made by reading (no program here checks them): none. The program proves the
whole implication with chemlean's exact arithmetic. There is no hand join, no cited
source, no float, no A06/A15/composition dependency, and no hidden desired conclusion:
the only antecedents are the three above. No constant is inexact, so no float enters.
"""

from chemlean import *

p, delta, L, A, B = unknown("p"), unknown("delta"), unknown("L"), unknown("A"), unknown("B")


@theorem
def the_product_of_the_two_power_bounds():
    """g1934 in full.

    From |delta| <= A p^5 and |L| <= B p^3, the products of the nonnegative sides give
    |L delta| = |L| |delta| <= (B p^3) (A p^5) = A B p^8, since p^3 * p^5 = p^8. This holds
    for every p, delta, L, A, B satisfying the three hypotheses.
    """
    with given(p > 0, abs(delta) <= A * p**5, abs(L) <= B * p**3):
        return show(abs(L * delta) <= A * B * p**8)
