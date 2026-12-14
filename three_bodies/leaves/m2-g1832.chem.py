"""Micro-obligation g1832 for consumer H71-E10 (child `H71` under parent `H7`).

Canonical micro-obligation g1832, serving consumer H71-E10 of the child `H71` under
parent `H7` (row H71-E10 of m1-extract-h71.md).  The ledger entry for this obligation
was supplied as `OMITTED-LEDGER`: the exact text lives in `shard-1.json` at `gid g1832`,
which is not present in this worktree, so the claim below is transcribed from the shard
task exactly, with no row drawn from memory.

Exact hypotheses:  0 < p <= 1.
Exact conclusion:  p**6 <= p**2.

Single step: p**6 = p**2 * p**4 and 0 < p**4 <= 1.

Read as the row it serves.  Row H71-E10 of m1-extract-h71.md is the scalar form of
`B_physical = O(p**6)` measured against the `p**2` scale: for a shrinking-band parameter
0 < p <= 1, the sixth power of p is at most its square.  This file checks only that scalar
power-and-order step.  It does not prove the `O(p**6)` size of `B_physical` itself, nor any
geometric or dynamical fact of H71; those are read joins and hand analysis in the extract,
and are not used here.

What this program checks, exactly, under the stated assumptions:
  * `g1832`: under 0 < p <= 1,  p**6 <= p**2.
    Write p**6 = p**2 * p**4; since p**4 <= 1 and p**2 > 0, multiplying p**2 by a factor
    at most one does not increase it.
  * `fourth_power_of_p_is_at_most_one`: under 0 < p <= 1,  p**4 <= 1.
    Raising p <= 1 to the fourth power keeps the order with zero.
  * `fourth_power_of_p_is_positive`: under p > 0,  p**4 > 0.
  * `square_of_p_is_positive`: under p > 0,  p**2 > 0.
  * `power_identities`: with no assumption,  p**6 = p**2 * p**4.
  * `g1832_under_the_stated_hypotheses`: a cross-check with positivity carried in the
    domain (`unknown("p_dom", above=0)`) and the upper bound p_dom <= 1 in `given`.

What this program does NOT claim:
  * It does not prove `B_physical = O(p**6)` or any other estimate of H71, and it does not
    close the child or the parent; no node is closed and no strict closure is claimed.
  * No `sorry`, no hand join, no cited source, no composition with another leaf, no definite
    integral (A06), no trigonometry (A15), and no float.  Every quantity is a real unknown
    and every exponent is a whole number.
  * No join is made by reading: the only antecedents are p > 0 and p <= 1.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *

p = unknown("p")


@theorem
def power_identities():
    """With no assumption: p**6 = p**2 * p**4, by the exponent law."""
    return show(p**6 == p**2 * p**4)


@theorem
def fourth_power_of_p_is_at_most_one():
    """From 0 < p <= 1: p**4 <= 1.

    Raising p <= 1 to the fourth power, with p >= 0, keeps the order with zero.
    """
    with given(p > 0, p <= 1):
        return show(p**4 <= 1)


@theorem
def fourth_power_of_p_is_positive():
    """From p > 0: p**4 > 0."""
    with given(p > 0):
        return show(p**4 > 0)


@theorem
def square_of_p_is_positive():
    """From p > 0: p**2 > 0."""
    with given(p > 0):
        return show(p**2 > 0)


@theorem
def g1832():
    """0 < p <= 1  ==>  p**6 <= p**2.

    Write p**6 = p**2 * p**4.  Since p**4 <= 1 and p**2 > 0, multiplying p**2 by a
    factor at most one does not increase it: p**2 * p**4 <= p**2 * 1 = p**2.  This is the
    exact conclusion of g1832, the scalar power-and-order step of row H71-E10.
    """
    with given(p > 0, p <= 1):
        return show(p**6 <= p**2, using=[p**6 == p**2 * p**4, p**4 <= 1, p**2 > 0])


p_dom = unknown("p_dom", above=0)


@theorem
def g1832_under_the_stated_hypotheses():
    """The same claim with positivity in the domain: p_dom > 0 and p_dom <= 1."""
    with given(p_dom <= 1):
        return show(p_dom**6 <= p_dom**2)
