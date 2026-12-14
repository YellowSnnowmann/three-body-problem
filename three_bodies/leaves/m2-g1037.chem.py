"""Micro-obligation g1037 for consumer H61-03.

Consumer: H61 (note 185 section 2, "One exponentially accurate coordinate"),
under parent H6 (note 185 section 1).

The exact claim:

    H: 0 < p <= 1; 0 <= x <= X; X >= 0.
    C: p^9 * x^4 <= X * p^6 * x^3.
    Step: write p^9 x^4 = (p^6 x^3) (p^3 x); p^3 <= 1 and x <= X bound the
          factor p^3 x <= X, and p^6 x^3 >= 0 keeps the product ordered.

JOINS MADE BY READING: none.  The whole claim is real arithmetic over
non-negative quantities.  No flow, no join, no cited source, no integral (A06),
no trigonometry (A15), no wave composition, and no float is used.  No `sorry`.
"""

from chemlean import *

p = unknown("p")
x = unknown("x")
X = unknown("X")


@theorem
def g1037_the_factor_bound():
    """The micro-implication, from exactly its five antecedents.

    With 0 < p <= 1, 0 <= x <= X and X >= 0: p^9 x^4 <= X p^6 x^3.
    No desired conclusion is assumed; the only givens are the five hypotheses.
    """
    with given(p > 0, p <= 1, x >= 0, x <= X, X >= 0):
        return show(p**9 * x**4 <= X * p**6 * x**3)


@theorem
def g1037_the_step_written_out():
    """The same implication with the stated one step made explicit.

    p^9 x^4 = (p^6 x^3)(p^3 x); p^3 <= 1 and x <= X give p^3 x <= X; and
    p^6 x^3 >= 0, so multiplying keeps the order:
    (p^6 x^3)(p^3 x) <= (p^6 x^3) X.

    All four claims carry the same five antecedents.  None of them is assumed:
    each is a `show` in the body, so the factorization, the factor bound and the
    product comparison are proved, not given.
    """
    with given(p > 0, p <= 1, x >= 0, x <= X, X >= 0):
        return (
            show(p**9 * x**4 == (p**6 * x**3) * (p**3 * x))
            and show(p**3 <= 1)
            and show(p**3 * x <= X)
            and show((p**6 * x**3) * (p**3 * x) <= (p**6 * x**3) * X)
        )
