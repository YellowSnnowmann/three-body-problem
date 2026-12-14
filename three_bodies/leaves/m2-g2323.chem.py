"""Micro-obligation g2323 for consumers H4-56 and H43NF-16.

Canonical micro-obligation g2323, serving the child H4 (row H4-56 of
m1-extract-h4.md) and the child h43-herman-normal-form (row H43NF-16 of
m1-extract-h43-herman-normal-form.md).  Exact hypotheses: p > 0, p <= 1.
Exact conclusion: p^18 / p^15 = p^3 and p^3 <= 1.  Single step: exponent
subtraction; p <= 1.  Ledger: undefined.

What this program checks, exactly, under the stated assumptions:
  * `g2323_power_quotient`: under p > 0, p <= 1, the quotient p^18 / p^15 is
    p^3.  The exponent rule p^a / p^b = p^(a-b) is applied to the same base.
  * `g2323_power_bound`: under p > 0, p <= 1, the cube p^3 is at most 1.
    This is the order step for a number at most 1 raised to a positive power.
  * `g2323`: the two conclusions together, under the same two antecedents.

The arithmetic is chemlean's exact rational proof search over real unknowns,
not a float.  What this program does NOT claim:
  * It does not assert anything about the wider H43 normal-form argument, the
    derivative count, or its C^4 bounds.  It checks only the scalar step.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no
    trigonometry (A15), no wave-integral composition, no other leaf's theorem.
  * The two antecedents p > 0 and p <= 1 are the only assumptions.  The
    desired conclusion is not placed among the givens.

Joins by reading: none.  The program checks the whole implication.  Read the
conclusion as the row it serves: C26 of the normal form counts a pessimistic
p^-15 against a bound p^18, and the five r-derivatives each cost p^-3; what is
left is p^3, which is at most 1 for 0 < p <= 1.  That reading is context, not
an assumption of this file.
"""

from chemlean import *


@theorem
def g2323_power_quotient():
    """Under p > 0 and p <= 1:  p^18 / p^15 == p^3.

    A quotient of powers of the one base subtracts the exponents.  The
    hypothesis p > 0 keeps the denominator p^15 away from zero, so the
    quotient is defined for every admissible p.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**18 / p**15 == p**3)


@theorem
def g2323_power_bound():
    """Under p > 0 and p <= 1:  p^3 <= 1.

    A positive power of a number at most 1 stays at most 1.  The hypothesis
    p > 0 is carried because it is one of the exact antecedents of g2323.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**3 <= 1)


@theorem
def g2323():
    """Under p > 0 and p <= 1:  p^18 / p^15 == p^3 and p^3 <= 1.

    This is the exact conclusion of micro-obligation g2323 (rows H4-56 and
    H43NF-16), with exactly its antecedents.  The first conjunct is exponent
    subtraction; the second is the order step for p <= 1.
    """
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**18 / p**15 == p**3) and show(p**3 <= 1)
