"""Micro-obligation g1728 for consumers H4-55 and H43NF-15.

Canonical micro-obligation g1728, serving the child H4 (`H4-55`) and the child
`h43-herman-normal-form` (`H43NF-15`).  Exact hypotheses: p > 0, p <= 1.
Exact conclusion: p^9/p^3 = p^6 and p^6 <= p.  Single step: exponent subtraction;
p <= 1.  Ledger entry: undefined.

Read the conclusion as the row it serves.  On the band 0 < p <= 1 the quotient p^9/p^3
reduces by exponent subtraction to p^6, and p^6 = p * p^5 <= p because p^5 <= 1.  This
file checks only that scalar exponent arithmetic.  It does not prove any dynamical,
geometric or normal-form fact of H4 or H43NF-15; those remain the hand analysis of the
consumers and no source is used here.

What this program checks, exactly, under the stated assumptions:
  * `g1728`: under p > 0 and p <= 1, the two claims together:
      - p^9/p^3 = p^6   (exponent subtraction; the denominator p^3 is nonzero since p > 0),
      - p^6 <= p        (p^6 = p * p^5 and p^5 <= 1 because 0 < p <= 1).

The arithmetic is chemlean's exact rule for real formulas, not a float.  The only unknown is
the real p.

What this program does NOT claim:
  * It does not prove that p plays any particular role in H4-55 or H43NF-15, nor any dynamical
    or normal-form statement.  Those are the read-only joins of the consumers; none is used
    here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly p > 0 and p <= 1; nothing else is assumed.
"""

from chemlean import *


@theorem
def g1728():
    """Under p > 0 and p <= 1: p^9/p^3 = p^6, and p^6 <= p.

    Exponent subtraction: p^9/p^3 = p^(9-3) = p^6, valid because p^3 is not zero (p > 0).
    Order: p^6 = p * p^5, and p^5 <= 1 because 0 < p <= 1, so p^6 <= p.  This is the exact
    conclusion of g1728, the exponent arithmetic consumed by H4-55 and H43NF-15.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**9 / p**3 == p**6) and show(p**6 <= p, using=[p * (1 - p**5)])
