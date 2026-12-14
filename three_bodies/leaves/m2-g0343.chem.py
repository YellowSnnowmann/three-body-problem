"""Leaf m2-g0343: `(n^2 - l^2)^2 + (2 n l)^2 = (n^2 + l^2)^2` for real n, l.

Canonical micro-obligation g0343, consumer H77R-04 of
`h77-degenerate-apsidal-cases` (a child of parent H77).
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: n and l are real.
Exact conclusion: (n^2 - l^2)^2 + (2 n l)^2 = (n^2 + l^2)^2.
Single step: expand both squares and cancel the two cross terms.

Joins made by reading (no program checks them): none.  Every step is exact polynomial
arithmetic over the two real unknowns `n` and `l` below.  There is no flow, no join, no
cited source, no integral (A06), no trigonometry (A15) and no wave composition.  No
float is used: the unknowns are symbolic and the exponents are whole numbers.  The
antecedents are exactly those of the micro-implication -- `n` and `l` are real, which is
the domain of the two unknowns, so no `given` is carried.
"""

from chemlean import *

n = unknown("n")
ell = unknown("l")


@theorem
def expansion_of_the_difference_square():
    """(n^2 - l^2)^2 = n^4 - 2 n^2 l^2 + l^4."""
    return show((n**2 - ell**2) ** 2 == n**4 - 2 * n**2 * ell**2 + ell**4)


@theorem
def expansion_of_the_cross_square():
    """(2 n l)^2 = 4 n^2 l^2."""
    return show((2 * n * ell) ** 2 == 4 * n**2 * ell**2)


@theorem
def expansion_of_the_sum_square():
    """(n^2 + l^2)^2 = n^4 + 2 n^2 l^2 + l^4."""
    return show((n**2 + ell**2) ** 2 == n**4 + 2 * n**2 * ell**2 + ell**4)


@theorem
def g0343():
    """(n^2 - l^2)^2 + (2 n l)^2 = (n^2 + l^2)^2 for real n, l.

    Expand the two squares on the left and the one on the right, then cancel the cross
    terms: -2 n^2 l^2 + 4 n^2 l^2 = +2 n^2 l^2.  This is the exact conclusion of g0343.
    """
    return show(
        (n**2 - ell**2) ** 2 + (2 * n * ell) ** 2 == (n**2 + ell**2) ** 2,
        using=[
            expansion_of_the_difference_square,
            expansion_of_the_cross_square,
            expansion_of_the_sum_square,
        ],
    )
