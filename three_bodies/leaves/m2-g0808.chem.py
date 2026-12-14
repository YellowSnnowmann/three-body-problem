"""Leaf m2-g0808: `L1 + L3 = 2 x (a1 + c1)`, the real part of `Q_i + Q_-i`.

Micro-obligation g0808, consumer row H773-04 of child
`h773-fifth-pole-determinant-independence`; see
`m1-extract-h773-fifth-pole-determinant-independence.md`. Ledger entry: undefined.

The task: for arbitrary reals `x, y, a1, a2, c1, c2`, with

    L1 = x*a1 - y*a2 + x*c1 + y*c2,
    L3 = x*a1 + y*a2 + x*c1 - y*c2,

show

    L1 + L3 = 2*x*(a1 + c1).

There are no antecedents. The single step is to add the two forms: the `y*a2` terms cancel,
the `y*c2` terms cancel, and the remaining terms collect to `2*x*a1 + 2*x*c1`, which is
`2*x*(a1 + c1)`.

This is the real part of `Q_i + Q_-i` in the child h773, where `x = n^2 - l^2`, `y = 2*n*l`,
and `A = a1 + i*a2`, `C = c1 + i*c2`. Only the real scalar identity is proved here; the
identification of `L1, L3` with the real parts of `Q_i, Q_-i` is a join of presentation.

Joins made by reading (no program checks them): none. The claim is exact polynomial algebra
over the reals, checked by chemlean's own prover with no givens. There is no flow, no hand
join, no cited source, no integral (A06), no trigonometry (A15), no composition with another
leaf, and no float; every step is exact.
"""

from chemlean import *

# The six unknowns.  They are arbitrary reals: the obligation has no antecedents and places no
# domain restriction on any of them.  Units do not enter an algebraic identity between reals.
x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


# ---------------------------------------------------------------------------------------------
# The two cancellations, named so the reader sees the step split as the ledger writes it.
# ---------------------------------------------------------------------------------------------


@theorem
def the_opposite_a2_terms_cancel():
    """-y*a2 + y*a2 = 0: the a2 terms of L1 and L3 are opposite and cancel."""
    return show(-y * a2 + y * a2 == 0)


@theorem
def the_opposite_c2_terms_cancel():
    """y*c2 - y*c2 = 0: the c2 terms of L1 and L3 are equal and cancel."""
    return show(y * c2 - y * c2 == 0)


# ---------------------------------------------------------------------------------------------
# The sum before and after collecting.
# ---------------------------------------------------------------------------------------------


@theorem
def the_sum_before_collecting():
    """L1 + L3 = 2*x*a1 + 2*x*c1, after cancelling the two y terms.

    Spelling both brackets out and adding term by term leaves `x*a1 + x*a1` and
    `x*c1 + x*c1`, that is `2*x*a1 + 2*x*c1`.
    """
    return show(
        (x * a1 - y * a2 + x * c1 + y * c2) + (x * a1 + y * a2 + x * c1 - y * c2)
        == 2 * x * a1 + 2 * x * c1
    )


@theorem
def the_collected_form():
    """2*x*a1 + 2*x*c1 = 2*x*(a1 + c1): the common factor 2*x is distributed."""
    return show(2 * x * a1 + 2 * x * c1 == 2 * x * (a1 + c1))


# ---------------------------------------------------------------------------------------------
# The micro-obligation, in the exact shape asked for.
# ---------------------------------------------------------------------------------------------


@theorem
def g0808_l1_plus_l3_is_twice_x_times_a1_plus_c1():
    """(x*a1 - y*a2 + x*c1 + y*c2) + (x*a1 + y*a2 + x*c1 - y*c2) = 2*x*(a1 + c1).

    The exact conclusion of micro-obligation g0808, over every real `x, y, a1, a2, c1, c2`.
    There are no antecedents, so no givens appear and no case is excluded.
    """
    return show(
        (x * a1 - y * a2 + x * c1 + y * c2) + (x * a1 + y * a2 + x * c1 - y * c2)
        == 2 * x * (a1 + c1),
        using=[
            the_sum_before_collecting(),
            the_collected_form(),
        ],
    )
