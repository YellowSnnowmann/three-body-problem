"""Leaf m2-g2388: a positive stiffness and lam > 1 give the polar slope s > 0.

Canonical micro-obligation g2388, consumer {"child": "O1", "id": "O1-05"}.
Ledger: undefined (the task gives the row inline; nothing is drawn from a ledger file).

Exact hypotheses: S1 > 0; lam > 1; s = (3/2)*S1*(lam - 1).
Exact conclusion: s > 0.
Single step: lam - 1 > 0; a product of positive factors times 3/2 > 0 is positive.

Joins made by reading (no program checks them): none.  Every step is exact rational
arithmetic over the real unknowns S1, lam and s.  The order facts S1 > 0 and lam > 1 are
given; lam - 1 > 0 is their difference form; 3/2 is an exact positive rational constant;
and s is the stated product.  There is no flow, no join, no cited source, no integral
(A06), no trigonometry (A15) and no wave composition.  No float is used.  The antecedents
are exactly those of the micro-implication: S1 > 0, lam > 1, and the defining equation
for s, with no `given` added and no case dropped.  The desired conclusion s > 0 is not
among the givens: the third given is the product equation s = (3/2)*S1*(lam - 1), not the
sign of s.
"""

from chemlean import *

S1 = unknown("S1")
lam = unknown("lam")
s = unknown("s")


@theorem
def g2388():
    """S1 > 0, lam > 1 and s = (3/2)*S1*(lam - 1) give s > 0, for real S1, lam, s.

    With lam > 1, lam - 1 > 0.  With S1 > 0 and 3/2 > 0, the product
    (3/2)*S1*(lam - 1) of three positive factors is positive; s equals that product.
    """
    with given(S1 > 0, lam > 1, s == (3 / 2) * S1 * (lam - 1)):
        return show(s > 0)
