"""Leaf m2-g3429: the imaginary parts of the two fifth-order pole coefficients add.

Canonical micro-obligation g3429, consumer H773-05 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: none.

Exact conclusion:

    (x*a2 + y*a1 + x*c2 - y*c1) + (x*a2 - y*a1 + x*c2 + y*c1) = 2*x*(a2 + c2).

Single step: add the two forms; the terms `y*a1` and `-y*a1` cancel, and the terms
`-y*c1` and `y*c1` cancel; collect the remaining `2*x*a2 + 2*x*c2` as `2*x*(a2 + c2)`.

This is the imaginary part of `Q_i + Q_-i` in H773 (the extraction ledger
`m1-extract-h773-fifth-pole-determinant-independence.md`, row H773-05), written out in
the four real parts `L2 = x*a2 + y*a1 + x*c2 - y*c1` and
`L4 = x*a2 - y*a1 + x*c2 + y*c1`, with `(n + i*l)^2 = x + i*y`.

Joins made by reading (no program checks them): none.  Every step is exact polynomial
algebra over the real unknowns below.  There is no flow, no hand join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float is used:
the unknowns are symbolic and every coefficient is an exact integer.  The claim has no
antecedents, so no `given` carries any fact at all; the conclusion is a universal
identity and therefore holds in every case with nothing assumed.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


@theorem
def the_cross_terms_cancel_to_twice_x_a2_plus_twice_x_c2():
    """The sum of the two forms collects to `2*x*a2 + 2*x*c2`.

    This is the single step's halfway house: adding cancels `y*a1` against `-y*a1`
    and `-y*c1` against `y*c1`, leaving `x*a2 + x*a2 + x*c2 + x*c2`, that is
    `2*x*a2 + 2*x*c2`.
    """
    return show(
        (x * a2 + y * a1 + x * c2 - y * c1) + (x * a2 - y * a1 + x * c2 + y * c1)
        == 2 * x * a2 + 2 * x * c2
    )


@theorem
def g3429():
    """The exact conclusion, with nothing assumed.

        (x*a2 + y*a1 + x*c2 - y*c1) + (x*a2 - y*a1 + x*c2 + y*c1) = 2*x*(a2 + c2).

    The two cancelled cross terms give `2*x*a2 + 2*x*c2`, and the common factor `2*x`
    collects that as `2*x*(a2 + c2)`.  The claim is universal: every real value of the
    six unknowns satisfies it, so there is no case to split off and none is dropped.
    """
    return show(
        (x * a2 + y * a1 + x * c2 - y * c1) + (x * a2 - y * a1 + x * c2 + y * c1)
        == 2 * x * (a2 + c2),
        using=[
            the_cross_terms_cancel_to_twice_x_a2_plus_twice_x_c2,
            2 * x * a2 + 2 * x * c2 == 2 * x * (a2 + c2),
        ],
    )
