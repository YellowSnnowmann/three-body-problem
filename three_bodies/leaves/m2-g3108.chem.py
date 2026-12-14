"""Micro-obligation g3108 for consumer MS-17 under child `m1o-no-summable-shortcut`.

Ledger: undefined.  The exact statement is row MS-17 of
m1-extract-m1o-no-summable-shortcut.md, read only to copy its words.

  Hypotheses:
    R > 0;   R^3 = n^2;   n >= 1.
  Conclusion:
    R^(-3) = 1/n^2.
  Single step:
    R^(-3) = 1/R^3 = 1/n^2.

The step is exact.  R > 0 makes R nonzero, so the negative power is the
reciprocal of the cube: R^(-3) = 1/R^3.  Then R^3 = n^2 puts n^2 in for R^3
under the reciprocal: 1/R^3 = 1/n^2.  Both denominators are nonzero, because
R^3 = n^2 > 0.  No case is dropped: the implication is unconditional over the
reals R and n, and it contains the integer n >= 1 case.

Joins made by reading: none.  No source is cited, no float is used, nothing is
composed with another leaf, and there is no sorry.  The desired conclusion is
not among the givens: `given` holds only the three antecedents above.
"""

from chemlean import *

r = unknown("R")
n = unknown("n")


@theorem
def g3108():
    """R^(-3) = 1/n^2 from R > 0, R^3 = n^2 and n >= 1.

    Two exact steps under the antecedents: R^(-3) = 1/R^3 because R > 0, and
    1/R^3 = 1/n^2 because R^3 = n^2.  Both denominators are positive, as
    R^3 = n^2 > 0, so the reciprocals are defined.
    """
    with given(r > 0, r**3 == n**2, n >= 1):
        reciprocal_of_cube = show(r**-3 == 1 / r**3)
        substituted_denominator = show(1 / r**3 == 1 / n**2)
        return reciprocal_of_cube and substituted_denominator
