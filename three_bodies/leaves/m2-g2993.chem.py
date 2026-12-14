"""Micro-obligation g2993 for child r7-soft-exclusion-impossible (consumer R7-E18).

Canonical micro-obligation g2993, serving the child r7-soft-exclusion-impossible (a leaf under
parent R in LEAF_B.md).  Exact hypotheses: propositions P, B; P implies B; not B.  Exact
conclusion: not P.  Single step: the four-row truth table of modus tollens.

Read the conclusion as the row it serves.  Row R7-E18 of
m1-extract-r7-soft-exclusion-impossible.md is the Boolean kernel of the child's Theorem:
if a claim B is a consequence of P and B is false, then P is false.  This file checks only
that propositional step.  It does not prove the child's measure-theoretic or metamathematical
content; those are dropped in the extraction (D3, D4, D5).

What this program checks, exactly, over the two propositions P and B:
  * `the_four_rows_match_their_columns`: the truth table has four rows, they are exactly the
    four assignments to (P, B), and each row's columns are the computed values of P => B,
    not B, and not P.
  * `g2993`: on every row that meets the two antecedents P => B and not B, the conclusion
    not P holds; and the meeting rows are non-vacuous (exactly one of the four rows meets the
    antecedents).
  * `both_antecedents_are_load_bearing`: neither antecedent can be dropped.  With P => B
    alone, the row (P, B) = (true, true) satisfies it while not P fails.  With not B alone,
    the row (true, false) satisfies it while not P fails.  So the conclusion is not hidden
    in either premise, and the two antecedents are exactly the ones the micro-implication
    states.

The truth table is enumerated by the program on all four assignments; no row is trusted by
hand, no source is cited, and no float is used.  The antecedents are exactly P => B and
not B.  What this program does NOT claim:
  * It does not prove the child's Theorem, only the modus-tollens kernel R7-E18.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none.  A proposition is a truth value; the four rows of two propositions
are the four assignments enumerated below, and each column is recomputed from its row.
"""

from itertools import product

from chemlean import *

LETTERS = ("P", "B")

# The four-row truth table of modus tollens.  Columns: P, B, (P => B), (not B), (not P).
TRUTH_TABLE = (
    (False, False, True, True, True),
    (False, True, True, False, True),
    (True, False, False, True, False),
    (True, True, True, False, False),
)


def implies(a, b):
    """`a` implies `b`, as a truth value."""
    return (not a) or b


def meets_premises(p, b):
    """The two and only two antecedents of g2993: P => B and not B."""
    return implies(p, b) and not b


def conclusion(p):
    """The conclusion of g2993: not P."""
    return not p


@theorem
def the_four_rows_match_their_columns():
    """The table has four rows, exactly the four assignments to (P, B), with computed columns.

    This makes the "four-row truth table" a checked object rather than a hand statement: the
    first two columns enumerate every assignment once, and each of the last three columns is
    recomputed from its row as P => B, not B, and not P.
    """
    assignments = list(product((False, True), repeat=2))
    return (
        len(TRUTH_TABLE) == 4
        and [(row[0], row[1]) for row in TRUTH_TABLE] == assignments
        and all(
            row[2] == implies(row[0], row[1])
            and row[3] == (not row[1])
            and row[4] == conclusion(row[0])
            for row in TRUTH_TABLE
        )
    )


@theorem
def g2993():
    """Under P => B and not B, conclude not P, over all four rows of the truth table.

    The rows meeting both antecedents are collected; on every one of them not P holds.  The
    collection is non-vacuous: exactly one of the four rows, (P, B) = (false, false), meets
    the antecedents.  The other three rows fail an antecedent, so the check is not vacuous
    and no row is skipped.
    """
    assignments = list(product((False, True), repeat=2))
    meeting = [(p, b) for p, b in assignments if meets_premises(p, b)]
    return (
        len(assignments) == 4
        and meeting == [(False, False)]
        and all(conclusion(p) for p, _ in meeting)
    )


@theorem
def both_antecedents_are_load_bearing():
    """Neither antecedent can be dropped, so the antecedents are exactly P => B and not B.

    Control 1: with only P => B, the row (P, B) = (true, true) satisfies P => B but not P is
    false.  Control 2: with only not B, the row (true, false) satisfies not B but not P is
    false.  Control 3: with both antecedents together, every meeting row has not P (the
    sufficiency already checked in `g2993`).  No control assumes the conclusion.
    """
    p1, b1 = True, True
    without_not_b = implies(p1, b1) and not conclusion(p1)
    p2, b2 = True, False
    without_p_implies_b = (not b2) and not conclusion(p2)
    with_both = all(
        conclusion(p) for p, b in product((False, True), repeat=2) if meets_premises(p, b)
    )
    return without_not_b and without_p_implies_b and with_both
