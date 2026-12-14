"""Micro-obligation g0555 for consumers H4-60 (child H4) and H43H-04
(child h43-herman-hypotheses-and-separation) (see m2-g0555.md).

Canonical micro-obligation g0555, exact hypotheses none (exact rationals), exact conclusion
14 (1/4)^2 = 7/8, single step exact rational arithmetic.  This is row H4-60 of the mechanical
micro-ledger for child H4 (m1-extract-h4.md) and row H43H-04 of the ledger for
h43-herman-hypotheses-and-separation (m1-extract-h43-herman-hypotheses-and-separation.md).
Both ledgers route the row as CHECKED to the theorem
`the_closeness_threshold_for_gamma_one_quarter` of
h43-herman-hypotheses-and-separation.chem.py; this file restates exactly that rational identity
as the standalone micro-obligation.

The single step, in words: (1/4)^2 = 1/16, and 14/16 = 7/8.  There is no antecedent, no case
split, no unknown, and no approximation.  Every number is an exact rational.  The identity is
the smallness threshold c1 Gamma^2 with c1 = 14 and Gamma = 1/4, read as a rational check only.

Joins made by reading: none.  No flow, no normal form, no integral (A06), no trigonometry (A15),
no wave-integral composition, no cited paper and no float is used.  No `sorry`.
"""

from chemlean import *


@theorem
def g0555():
    """14 * (1/4)^2 = 7/8, with no hypotheses; every number is an exact rational.

    The conclusion of the micro-obligation exactly.  The prover checks the rational identity
    14 * (1/4)^2 = 14/16 = 7/8.  No desired conclusion appears in any given, because there is
    no given: the antecedent list of this micro-implication is empty.
    """
    return show(14 * exact("1/4") ** 2 == exact("7/8"))


@theorem
def the_single_step_in_two_exact_halves():
    """The one step, split: (1/4)^2 = 1/16 and 14 * (1/16) = 7/8.

    No hypothesis.  This is the exact rational arithmetic named by the ledger row: square
    one quarter, then divide fourteen by sixteen.  It pins the two halves of `g0555` so that
    the single step is visible, not merely its result.
    """
    return show(exact("1/4") ** 2 == exact("1/16")) and show(14 * exact("1/16") == exact("7/8"))
