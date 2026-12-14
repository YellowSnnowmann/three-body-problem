"""Leaf m2-g1836: a product of two positive reals is positive.

Canonical micro-obligation g1836, consumer H72-21 under child `H72`.
Ledger entry: undefined.

Exact hypotheses: lambda > 0, S > 0.
Exact conclusion: lambda * S > 0.
Single step: a product of positive real numbers is positive.

Joins made by reading (no program checks them): none.  Every step is exact
order arithmetic over the two real unknowns `lambda` and `S`.  There is no
flow, no normal form, no remainder estimate, no cited source, no integral
(A06), no trigonometry (A15) and no wave-integral composition.  No float is
used: the symbols are exact reals.  The antecedents of the implication are
exactly the two comparisons `lambda > 0` and `S > 0`; nothing else is assumed,
and the conclusion is not placed among the givens.
"""

from chemlean import *

# One unknown for each symbol of the obligation.  `unknown(name)` with no unit
# is a real number, so the unknowns carry exactly the antecedent "real"; their
# positivity is the separate given.  The Python name `lam` avoids the reserved
# word `lambda`; the printed unknown is `lambda`.
lam = unknown("lambda")
S = unknown("S")


@theorem
def a_product_of_positives_is_positive():
    """If a > 0 and b > 0 then a * b > 0.

    This is the single step of the obligation, stated with its own two
    positivity antecedents and closed by exact order arithmetic.
    """
    with given(lam > 0, S > 0):
        return show(lam * S > 0)


@theorem
def g1836():
    """lambda > 0 and S > 0 imply lambda * S > 0.

    The antecedents are exactly the two positivity givens of the
    micro-implication.  The conclusion is the exact product inequality asked
    for; it is not assumed and no case is dropped, since the claim holds for
    every pair of positive reals.
    """
    with given(lam > 0, S > 0):
        return show(lam * S > 0)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """The hypotheses are satisfiable: lambda = 2, S = 3 gives 2 * 3 = 6 > 0."""
    return exact("2") > 0 and exact("3") > 0 and exact("2") * exact("3") > 0
