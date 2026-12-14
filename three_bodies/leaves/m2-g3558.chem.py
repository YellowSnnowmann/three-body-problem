"""Micro-obligation g3558 for consumer H773-03 (child h773-fifth-pole-determinant-independence).

Canonical micro-obligation g3558, serving row H773-03 of the child
`h773-fifth-pole-determinant-independence` (parent H7, note 187 section 4).  Ledger entry:
undefined.  The exact hypotheses and conclusion below are transcribed from the task and agree
with row H773-03 of `m1-extract-h773-fifth-pole-determinant-independence.md`:

Exact hypotheses:

    none.

Exact conclusion:

    (x**2 - y**2) - (x**2 - y**2) == 0.

Single step: identical terms cancel.  The row adds that this difference is the real part of
`(x+iy)**2 - (x-iy)**2`; that is the consumer's identification of its complex display, not an
extra hypothesis or an extra step of this micro-implication.

How the claim is carried.  The obligation is one ring identity over the reals.  There is no
given equation: `x` and `y` are arbitrary real unknowns, and the program shows the identity for
every real pair at once.  The single step is written as its own theorem
(`a_difference_of_equal_terms_is_zero`: for every real `p`, `p - p == 0`) and then instantiated
at `p = x**2 - y**2` in `g3558`.  The prover checks both directly; neither result rests on a
`sorry`, a measurement, an assumption, or any other program.

Complex numbers are not a chemlean type, so no attempt is made to encode `i`.  The claim that
the obligation is the real part of `(x+iy)**2 - (x-iy)**2` is therefore not needed here: the
exact conclusion of the micro-implication is the real identity above, and it is proved as such.
Nothing is hidden in a given, because there is no given.

JOINS MADE BY READING: none.  Every step is exact real ring algebra.  No `sorry`, no hand join,
no cited source, no A06 (definite integral), no A15 (trigonometry), no wave-integral
composition, and no other leaf is called or composed in.  No float is used; all numbers are
exact.  No case is dropped: the identity holds at `x = 0`, at `y = 0`, at `x**2 == y**2`, and at
every other real pair, and no division is made.
"""

from chemlean import *


@theorem
def a_difference_of_equal_terms_is_zero():
    """For every real p: p - p == 0.

    This is the single cancellation step in the abstract: a real number subtracted from itself
    gives zero, with no side condition on p and no case split.
    """
    p = unknown("p")
    return show(p - p == 0)


@theorem
def g3558():
    """For all real x and y: (x**2 - y**2) - (x**2 - y**2) == 0.

    The exact micro-obligation under its exact antecedents, which are none.  The two terms
    `x**2 - y**2` are identical, so they cancel by
    `a_difference_of_equal_terms_is_zero`, instantiated at `p = x**2 - y**2`.

    The theorem holds for every real x and y, including the boundary cases x = 0, y = 0 and
    x**2 == y**2; nothing is divided by an unknown and no case is split off.
    """
    x, y = unknown("x"), unknown("y")
    return show(
        (x**2 - y**2) - (x**2 - y**2) == 0,
        using=[a_difference_of_equal_terms_is_zero()],
    )
