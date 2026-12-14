"""Micro-obligation g2640 for consumer H77R-08 of `h77-degenerate-apsidal-cases`.

Canonical micro-obligation g2640, consumer H77R-08 (row H77R-08 of
`m1-extract-h77-degenerate-apsidal-cases.md`), a child of parent H77.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: z1, z2, z3, w are real; T = z1^2 + z2^2 + z3^2 - w^2; w = 0.
Exact conclusion: T = z1^2 + z2^2 + z3^2.
Single step: substitute w = 0 and add the three squares.

Joins made by reading (no program checks them): none.  Every step is exact polynomial
arithmetic over the four real unknowns below.  There is no flow, no join, no cited source,
no A06 integral, no A15 trigonometry, no wave composition and no composition dependency on
another leaf.  No float is used: the unknowns are symbolic and the exponents are whole
numbers.  The antecedents are exactly those of the micro-implication -- `z1, z2, z3, w`
are real, which is the domain of the four unknowns, `T` is a definition and not an
assumption, so the only `given` is `w = 0`.  Nothing assumes the conclusion.
"""

from chemlean import *

z1 = unknown("z1")
z2 = unknown("z2")
z3 = unknown("z3")
w = unknown("w")


@theorem
def the_square_of_w_vanishes_when_w_is_zero():
    """w = 0 gives w^2 = 0, so the subtracted square drops out.

    Substituting the given equality w = 0 into w^2 leaves 0^2 = 0.
    """
    with given(w == 0):
        return show(w**2 == 0)


@theorem
def the_remaining_squares_add_to_the_norm_square():
    """z1^2 + z2^2 + z3^2 is the sum of the three squares, unchanged by the substitution.

    This is the display that remains after w^2 drops out, and it is what `T` becomes.
    """
    return show(z1**2 + z2**2 + z3**2 - 0 == z1**2 + z2**2 + z3**2)


@theorem
def g2640_apsidal_temp_identity():
    """With T = z1^2 + z2^2 + z3^2 - w^2 and w = 0, T = z1^2 + z2^2 + z3^2.

    Substitute w = 0 in the defining expression for T; the w^2 term is 0, and the three
    squares z1^2 + z2^2 + z3^2 remain.  This is the exact conclusion of g2640.
    """
    T = z1**2 + z2**2 + z3**2 - w**2
    with given(w == 0):
        return show(T == z1**2 + z2**2 + z3**2)  # noqa: SIM300  (the conclusion as stated)
