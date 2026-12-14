"""Leaf m2-g1039: the exponent arithmetic behind the second-order mean (H61-11).

Micro-obligation g1039, consumed by H61-11 (child H61, note 185 section 2, "One
exponentially accurate coordinate", under parent H6, note 185 section 1). The ledger
entry for g1039 is in three_bodies/leaves/m1-extract-h61.md line 93.

Exact hypotheses: 0 < p <= 1, b = p^3, r = p^9, d = p^3.
Exact conclusion: b*r^2 = p^21, d^2 = p^6, p^21 = p^15*p^6, r^2 = p^18,
p^18 = p^15*d, p^15 <= p^12.
Single step: exponent counts 3 + 18 = 21 = 15 + 6 and 18 = 15 + 3; and
p^15 = p^12*p^3 <= p^12 because 0 < p <= 1.

Joins made by reading, which no program here checks:

- None.  Every equality below is exponent arithmetic on the given definitions
  b = p^3, r = p^9, d = p^3, checked by chemlean's exact expression arithmetic.
  The one inequality, p^15 <= p^12, is shown from p^3 <= 1 and p^12 >= 0; the
  nonnegative certificate p^12 * (1 - p^3) is written out, and it is a product of
  p^12 >= 0 and 1 - p^3 >= 0, the latter from p <= 1 and p > 0.
- This leaf uses no source as a step of proof, no float, no `sorry`, and no
  composition with another leaf (in particular no use of A06 or A15).  The
  statistical meaning of the exponents (that the quadratic part is of order
  p^12 or more) is not asserted here; only the scalar arithmetic is.
"""

from chemlean import *


@theorem
def the_second_order_mean_is_of_order_twelve_or_more():
    """The exact implication of g1039, with exactly its hypotheses.

    Assume 0 < p <= 1, b = p^3, r = p^9, d = p^3.  Then the six conclusions hold:
    b*r^2 = p^21 (3 + 18 = 21), d^2 = p^6, p^21 = p^15*p^6 (21 = 15 + 6),
    r^2 = p^18, p^18 = p^15*d (18 = 15 + 3), and p^15 <= p^12.
    """
    p, b, r, d = (unknown(n) for n in ("p", "b", "r", "d"))
    with given(p > 0, p <= 1, b == p**3, r == p**9, d == p**3):
        quad_b = show(b * r**2 == p**21) and show(d**2 == p**6) and show(p**21 == p**15 * p**6)
        quad_r = show(r**2 == p**18) and show(p**18 == p**15 * d)
        later = show(p**15 <= p**12, using=[p**12 * (1 - p**3)])
        return quad_b and quad_r and later
