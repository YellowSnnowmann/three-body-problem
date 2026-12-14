"""Micro-obligation g3065 for consumer Q-M10 (see m2-g3065.md).

Statement. The pair (S, C) ranges over {true, false}^2, and a row accepts exactly when S and C
both hold. Prove: exactly one of the four rows accepts, and the pair (S true, C false) is a
non-accepting pair.

Proof. The single step is a four-row truth-table enumeration. The rows are the four values of the
pair (S, C); acceptance is the conjunction S and C, as the hypothesis states. The program lists
all four rows -- (false, false), (false, true), (true, false), (true, true) -- and checks
acceptance on each. Only (true, true) accepts, so there is exactly one accepting row, and
(true, false) is checked to be non-accepting.

Joins made by reading: none. This is a closed finite boolean claim. The program enumerates the
four rows of the hypothesis's range and checks each; every step is exact. There is no flow, no
join, no cited source, no integral (A06), no trigonometry (A15), no wave composition, and no
float. No `sorry` is used, and no other leaf is called.
"""

from itertools import product

from chemlean import *

VALUES = (False, True)


def row(s, c):
    """One truth-table row: the two boolean entries S and C."""
    return {"S": s, "C": c}


def rows():
    """Every pair (S, C) in {true, false}^2, exactly the range in the hypothesis."""
    return [row(s, c) for s, c in product(VALUES, repeat=2)]


def accepts(r):
    """The acceptance rule of the hypothesis: a row accepts exactly when S and C."""
    return r["S"] and r["C"]


# --- 1. The finite field of rows ---------------------------------------------------------------


@theorem
def the_range_is_exactly_four_rows():
    """The hypothesis's range {true, false}^2 gives four distinct rows."""
    table = rows()
    seen = {(r["S"], r["C"]) for r in table}
    return len(table) == 4 and len(seen) == 4


@theorem
def acceptance_is_S_and_C_on_every_row():
    """The acceptance rule is the conjunction S and C, as the hypothesis states."""
    return all(accepts(r) == (r["S"] and r["C"]) for r in rows())


# --- 2. The four-row enumeration, case by case -----------------------------------------------


@theorem
def the_four_rows_are_as_enumerated():
    """Every row, with its acceptance bit: only (true, true) accepts.

    The enumeration is exhaustive because it is the whole of rows(), and rows() is the whole of
    {true, false}^2 by the range hypothesis. Each of the four cases is listed, so none is dropped.
    """
    return [(r["S"], r["C"], accepts(r)) for r in rows()] == [
        (False, False, False),
        (False, True, False),
        (True, False, False),
        (True, True, True),
    ]


@theorem
def exactly_one_row_accepts():
    """Exactly one of the four rows accepts: the count of accepting rows is one.

    There is a model (the row (true, true)), and no second accepting row, as the enumeration of
    all four rows shows.
    """
    accepted = [r for r in rows() if accepts(r)]
    return len(accepted) == 1 and accepted[0]["S"] and accepted[0]["C"]


@theorem
def true_false_is_a_non_accepting_pair():
    """(S true, C false) is a non-accepting pair."""
    return not accepts(row(True, False))


# --- 3. The obligation ------------------------------------------------------------------------


@theorem
def g3065_exactly_one_row_accepts_and_true_false_does_not():
    """The exact conclusion: exactly one accepting row, and (true, false) non-accepting.

    Both halves are the finite truth-table enumeration over the four rows, with acceptance the
    conjunction S and C. This is the whole micro-implication; nothing else is assumed.
    """
    accepted = [r for r in rows() if accepts(r)]
    return len(accepted) == 1 and not accepts(row(True, False))
