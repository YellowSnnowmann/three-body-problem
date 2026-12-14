"""g3889: the three exponent counts of the D term below the errors of (2).

Canonical micro-obligation g3889, as extracted by
m1-extract-h21-return-map-differentiated.md (row H21R-11).  It serves the child
h21-return-map-differentiated (leaf for H2).  Exact hypothesis: p > 0.
Exact conclusion:

    p^7 / (p^3 p)           = p^3
    p^7 / (p^3 p^4 p / p^2) = p
    p^9 / (p^3 p^3)         = p^3

Read the conclusion as the row it serves.  Each error of (2) per revolution is Delta =
p^3 times O(p) divided into its chart variable.  The u row gives p^7 / (p^3 p) = p^3;
the v row gives p^7 / (p^3 p^4 p / p^2) = p; the phi row gives p^9 / (p^3 p^3) = p^3.
The single step is exponent arithmetic: add the exponents in denominator, subtract them
from the numerator's, and cancel using p > 0 (so p != 0 and every power of p is nonzero).

What this program checks, exactly, under the stated assumption:
  * `g3889`: under p > 0, the three equalities above, exactly as stated in the row.
  * `the_exponents_of_these_rows_add_up`: the whole-number bookkeeping of the same three
    rows, with no assumption: 7 - (3 + 1) = 3, 7 - (3 + 4 + 1 - 2) = 1, 9 - (3 + 3) = 3.
    This records that the numbers are the ones in the statement and that no other case is
    being proved.

What this program does NOT claim:
  * It does not produce the return map, the flow, the normal form, the remainder bound,
    or the C^8 estimate.  Those are the read-only joins and the hand analysis of the
    child; none of them is used here.  This file checks only the three scalar exponent
    counts, exactly as extracted.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every number is an integer exponent.
  * No join is made by reading: the only antecedent is p > 0.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def g3889():
    """p > 0  ==>  p^7/(p^3 p) = p^3, p^7/(p^3 p^4 p/p^2) = p, p^9/(p^3 p^3) = p^3.

    Subtract the exponents of the denominator from the numerator's: 7 - 4 = 3,
    7 - 6 = 1, 9 - 6 = 3, using p > 0 so p != 0 and each power of p is cancelled.
    This is the exact conclusion of g3889: the three exponent counts of the D term
    below the stated errors of (2).
    """
    p = unknown("p")
    with given(p > 0):
        return (
            show(p**7 / (p**3 * p) == p**3)
            and show(p**7 / (p**3 * p**4 * p / p**2) == p)
            and show(p**9 / (p**3 * p**3) == p**3)
        )


@theorem
def the_exponents_of_these_rows_add_up():
    """7 - (3 + 1) = 3, 7 - (3 + 4 + 1 - 2) = 1, 9 - (3 + 3) = 3.

    Whole-number arithmetic only, no assumption.  It pins the particular instance and
    shows the three exponent counts of g3889 are p^3, p, p^3 and no other case.
    """
    return show(7 - (3 + 1) == 3) and show(7 - (3 + 4 + 1 - 2) == 1) and show(9 - (3 + 3) == 3)
