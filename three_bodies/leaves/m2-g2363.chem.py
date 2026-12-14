"""Micro-obligation g2363 for consumer H74 (row H74-A02 of m1-extract-h74.md).

Exact hypotheses: d = h_*; t > 2 d.
Exact conclusion: t > 2 h_*.
Single step: substitute d = h_*.

Reading the conclusion as the row it serves.  Row H74-A02 of
m1-extract-h74.md records: from `d = h_*` and `t > 2 d`, conclude `t > 2 h_*`,
by substituting `d = h_*`.  This file checks only that scalar implication.  It
does not prove the child H74, any all-time alternative, or any other row of the
H74 ledger; those stay open.

Joins made by reading: none.  The claim is order arithmetic on real unknowns
under the two stated hypotheses.  Substituting an equal into an inequality is
not a join: it is the congruence of the order on the reals.  There is no flow,
no pair geometry, no cited source, no integral (A06), no trigonometry (A15) and
no wave-integral composition.  No float run is used; every number is exact.  No
`sorry` is used, no case is dropped, and the conclusion is not among the givens.

The `example` lists an exact integer model meeting both antecedents; it shows
the hypotheses are consistent and is not evidence for the claim, which is
proved for every real `d`, `t` and `h_*` meeting them.
"""

from chemlean import *

d = unknown("d")
t = unknown("t")
h_star = unknown("h_star")


@theorem
def twice_d_equals_twice_h_star():
    """From d = h_*: 2 d = 2 h_*."""
    with given(d == h_star):
        return show(2 * d == 2 * h_star)


@theorem
def g2363():
    """From d = h_* and t > 2 d: t > 2 h_*."""
    with given(d == h_star, t > 2 * d, example=[d == 1, h_star == 1, t == 3]):
        return show(t > 2 * h_star, using=[2 * d == 2 * h_star])
