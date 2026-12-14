"""Leaf m2-g1732: the apsidal determinant's imaginary coefficient, by commutativity.

Canonical micro-obligation g1732 for consumers H77R-03 (`h77-degenerate-apsidal-cases`) and
H773-02 (`h773-fifth-pole-determinant-independence`).
Ledger entry: undefined (the exact text is carried below, not in a shard).

Exact hypotheses (all of them, and nothing else):

    n, l  real.

Exact conclusion:

    4*(n**2 - l**2)*(2*n*l) == 8*n*l*(n**2 - l**2).

Single step: commutativity and associativity of multiplication in the polynomial ring, with
4*2 == 8.

JOINS MADE BY READING: none.  Every step is exact ring algebra on the reals below.  No source
is used, no float is used, no other leaf is composed in, and no `sorry` is left.  The
antecedents are exactly those of the micro-implication: n and l are real, and nothing else.
There is no given equation, so nothing in the givens can hide the conclusion.

NO CASE IS DROPPED, and, unlike the neighbouring degeneration rows, no division is made.  The
identity holds also at n = 0, at l = 0, and at n**2 == l**2; it is not an implication under
nl != 0 or n**2 != l**2.  No definite integral (A06), no trigonometry (A15), no wave-integral
composition and no float appears here.
"""

from chemlean import *


@theorem
def g1732():
    """For all real n and l, 4*(n^2 - l^2)*(2*n*l) = 8*n*l*(n^2 - l^2).

    Move the factors: 4*(2*n*l) = (4*2)*(n*l) = 8*n*l by associativity, so the left factor
    4*(n^2 - l^2)*(2*n*l) is (n^2 - l^2)*(8*n*l).  Commutativity of multiplication over the
    reals gives (n^2 - l^2)*(8*n*l) = 8*n*l*(n^2 - l^2), which is the right-hand side.

    The identity is checked for every real n, l.  The symbol `l` of the obligation is written
    `ell` here so that ruff's ambiguous-name rule (E741) stays quiet; the chemlean unknown it
    binds is still named `l`.
    """
    n, ell = unknown("n"), unknown("l")
    return show(4 * (n**2 - ell**2) * (2 * n * ell) == 8 * n * ell * (n**2 - ell**2))
