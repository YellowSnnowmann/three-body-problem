"""Leaf m2-g0597: the GB/RET disjunction reduces to RET where GB fails.

Micro-obligation g0597, consumer R-E14 under child R of parent B ("Safe and bounded"),
step C11 (return versus no return) in `three_bodies/leaves/m1-extract-r.md`
(R-E14, lines 188-196).

Exact hypotheses: GB is the proposition "a global radius bound holds"; RET is "the launch
returns at a finite time"; R's claim is `GB or RET`.

Exact conclusion: `(R's claim and not GB) implies RET`; proving RET under not GB covers both
disjuncts.

Single step: case analysis on GB.  Where GB holds the disjunction holds; where not GB the
disjunction reduces to RET.  A four-row truth table over (GB, RET), the pattern checked as
`the_equivalence_holds_on_the_four_patterns`.  This is a structural boolean step, not a
mathematical join.

Joins made by reading (no program checks them): none.  The four assignments of the two
propositions are enumerated exhaustively below, and every row is decided by evaluating the
boolean connectives.  GB and RET are not proved here; they are the two propositions of the
obligation, and the leaf proves only the boolean relation between them.  No source, no float,
no A06, no A15, no wave-integral composition, no other leaf, and no sorry.
"""

from chemlean import *

# The four rows of the truth table over the two propositions, in both ways each can fall.
ROWS = tuple((gb, ret) for gb in (False, True) for ret in (False, True))


def the_claim(gb, ret):
    """R's claim: a global radius bound holds (GB), or the launch returns (RET)."""
    return gb or ret


@theorem
def the_equivalence_holds_on_the_four_patterns():
    """The disjunction "GB or RET" has this truth table over the four rows.

    Written in the same form as the equivalence pattern of
    `b4-r-return-bounded-diameter-equivalence.chem.py`: enumerate every assignment and check
    that the connectives give what the disjunction says.  The four rows are exactly the field of
    the two propositions, so no case is left out.
    """
    expected = {
        (False, False): False,
        (False, True): True,
        (True, False): True,
        (True, True): True,
    }
    return all(the_claim(gb, ret) == expected[(gb, ret)] for gb, ret in ROWS)


@theorem
def the_disjunction_holds_where_the_global_bound_holds():
    """On the two rows with GB true, R's claim holds whichever way RET falls.

    This is the first case of the split: if GB, the disjunction `GB or RET` is true, and RET is
    not needed.
    """
    rows_with_gb = [(gb, ret) for gb, ret in ROWS if gb]
    return len(rows_with_gb) == 2 and all(the_claim(gb, ret) for gb, ret in rows_with_gb)


@theorem
def the_disjunction_reduces_to_return_where_the_global_bound_fails():
    """On the two rows with GB false, R's claim is exactly RET.

    Claim that the obligation states as `(R's claim and not GB) implies RET`: over all four
    rows, the left side `(GB or RET) and not GB` equals `RET and not GB`, so on the rows where
    the left side holds, RET holds.
    """

    def reduces(gb, ret):
        return ((gb or ret) and not gb) == (ret and not gb)

    return all(reduces(gb, ret) for gb, ret in ROWS)


@theorem
def return_under_no_global_bound_implies_return_on_every_row():
    """The stated implication, checked row by row: `(GB or RET) and not GB` implies RET.

    Equivalently, no row makes the antecedent true and RET false.  The four rows are every
    possible case, so this holds wherever the two propositions fall.
    """

    def the_antecedent(gb, ret):
        return (gb or ret) and not gb

    def the_implication(gb, ret):
        return (not the_antecedent(gb, ret)) or ret

    return all(the_implication(gb, ret) for gb, ret in ROWS)


@theorem
def proving_return_under_no_global_bound_covers_both_disjuncts():
    """`GB or RET` is `GB or (not GB and RET)`: the second case covers the first.

    So proving RET under not GB, together with the first case GB, gives the whole disjunction.
    The two sides agree on all four rows.
    """

    def the_two_case_form(gb, ret):
        return gb or ((not gb) and ret)

    return all(the_claim(gb, ret) == the_two_case_form(gb, ret) for gb, ret in ROWS)


@theorem
def the_case_analysis_on_the_global_bound_is_exhaustive():
    """The two cases of the split: where GB holds the disjunction holds; where it fails it is RET.

    This is the single step of the obligation, assembled: case analysis on GB.  Both sides of
    the split are checked and they cover the four rows between them.
    """
    rows_with_gb = [(gb, ret) for gb, ret in ROWS if gb]
    rows_without_gb = [(gb, ret) for gb, ret in ROWS if not gb]
    return (
        len(rows_with_gb) == 2
        and len(rows_without_gb) == 2
        and all(the_claim(gb, ret) for gb, ret in rows_with_gb)
        and all(the_claim(gb, ret) == ret for gb, ret in rows_without_gb)
    )


# Prints:
#
#     g0597 checked
#
@main
def show_it():
    print("g0597 checked")
