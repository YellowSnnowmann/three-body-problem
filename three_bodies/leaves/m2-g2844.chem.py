"""Leaf m2-g2844: p in (Z union Q) intersected with Q iff p in Q.

Micro-obligation g2844, serving consumer R7-E15 (the row recorded in
m1-extract-r7-soft-exclusion-impossible.md; child r7-soft-exclusion-impossible of parent R).

Exact hypotheses: sets Z, Q; point p.

Exact conclusion: p in (Z union Q) intersected with Q iff p in Q.

Single step: the finite Boolean truth table ((z or q) and q) iff q, with z naming "p in Z" and
q naming "p in Q". The four assignments of (z, q) are enumerated and every row is checked.

Joins made by reading (no program checks them): none beyond the definitions of union and
intersection. By definition p in Z union Q exactly when (p in Z) or (p in Q), and p in A
intersected with B exactly when (p in A) and (p in B). Reading those two definitions turns the
set statement into the Boolean schema, which is the whole content of the obligation; nothing
else is assumed. There is no sorry, no hand join, no cited source, no integral (A06), no
trigonometry (A15), no wave-integral composition, no float, and no hidden desired conclusion.
There are no antecedents, so these theorems carry no given.
"""

from chemlean import *

ROWS = ((False, False), (False, True), (True, False), (True, True))
"""All four assignments of the two propositions z and q."""


@theorem
def g2844_the_truth_table_gives_the_second_proposition():
    """For every truth assignment (z, q): ((z or q) and q) iff q.

    The four rows are the whole finite Boolean truth table:

        z=False q=False: ((F or F) and F) = F = q
        z=False q=True : ((F or T) and T) = T = q
        z=True  q=False: ((T or F) and F) = F = q
        z=True  q=True : ((T or T) and T) = T = q

    The equality is checked on each row, the rows being enumerated in full.
    """
    return all((((z or q) and q) == q) for z, q in ROWS)


@theorem
def g2844_the_table_has_all_four_cases():
    """The table holds every case of two propositions: four distinct rows, each a truth value pair.

    Two propositions have two choices each, 2 * 2 = 4 assignments, and ROWS lists four distinct
    pairs each drawn from (True, False). So no truth assignment is left out and no case is
    dropped by the truth-table theorem above.
    """
    every_pair_is_boolean = all(z in (True, False) and q in (True, False) for z, q in ROWS)
    all_four_present = set(ROWS) == {(True, True), (True, False), (False, True), (False, False)}
    return len(ROWS) == 4 and len(set(ROWS)) == 4 and every_pair_is_boolean and all_four_present
