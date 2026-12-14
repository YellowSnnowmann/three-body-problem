"""Leaf F1-08: the solver error is at most one over p to the sixth.

The one step supplied by the extraction ledger (`m1-extract-f.md`, row F1-08) is checked here:
from `p >= c^2`, `C G <= c`, and `c >= 1`, show `C c p G / p^8 <= 1 / p^6`. The step is
`C G <= c` and `p >= c^2 >= 1`, so `C c p G / p^8 <= c^2 p / p^8 <= 1 / p^6`. Its first half
is row F1-07, `C G c p <= p^2`; it is shown here as the first line of the same theorem, not
as a theorem of its own.

Joins made by reading, none checked by a program here:
- This is the scalar arithmetic that `three_bodies/settled_by_proof.chem.py` states and proves
  as `the_error_is_small_for_c_times_p` and `the_error_is_at_most_one_over_p_to_the_sixth`
  (statements read, not their proofs). Nothing is imported from that file: both inequalities
  are shown again below from their givens.
- The variables are the plain numbers of that file: C and G bound a step's error (C times the
  length), c is the bit count divided by 8, and p = 2^c. Their being positive, and p being
  above 1, follow from `c >= 1` and `p >= c^2`; no numerical value is used.
Sources: `m1-extract-f.md` row F1-08 and the two named theorems of `settled_by_proof.chem.py`,
read. No paper is used, and no float is used.
"""

from chemlean import *

_C = unknown("C")
_G = unknown("G")
_c = unknown("c")
_p = unknown("p")


@theorem
def the_error_is_at_most_one_over_p_to_the_sixth():
    """C c p / p^8 G <= 1 / p^6, if p >= c^2, C G <= c, and c >= 1."""
    with given(_p >= _c**2, _c >= _C * _G, _c >= 1):
        # F1-07: C G c p <= p^2.
        small = show(
            _C * _G * _c * _p <= _p**2,
            using=[_C * _G * _c <= _c**2, _C * _G * _c <= _p],
        )
        return show(
            _C * _c * _p / _p**8 * _G <= 1 / _p**6,
            using=[small, _p >= 1],
        )
