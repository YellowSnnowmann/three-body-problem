"""Micro-obligation g2500: the reduced return subtracts two pointwise vector identities.

Consumer H42R-11 of child `h42-exact-reduced-return` (leaf
three_bodies/leaves/m1-extract-h42-exact-reduced-return.md, row H42R-11).  The ledger text is
the entry `gid = g2500` in shard-1.json:

  hypotheses: B = P - l L; P - A = D (componentwise, one tangent vector)
  conclusion: B - A = D - l L
  step: substitute P = A + D; cancel A

`P, A, B, D, L` are one tangent vector and its partners, so each is a single vector, not a
family: `l` is a real scalar, and the hypotheses and conclusion hold component by component.
One component is an arbitrary real.  The first theorem below is that scalar identity for
arbitrary reals, which is exactly one component of the micro-implication; the second writes
three components of one tangent vector and checks all three at once.  A vector of any
dimension is covered because the scalar theorem quantifies over every real, and no component
is singled out.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra
on the unknowns below.  The hypothesis `P - A = D` is used in the form `P = A + D` only by
substitution; it is not restated as a conclusion and no case is dropped.  No source is used,
no float is used, there is no definite integral (A06), no trigonometry (A15), no wave-integral
composition, and no `sorry`.
"""

from fractions import Fraction as Q

from chemlean import *

# --- One component: the exact micro-implication ------------------------------------------------


@theorem
def g2500():
    """For all reals B, P, A, D, L, l: B = P - l L and P - A = D imply B - A = D - l L.

    Substitute P = A + D in the first hypothesis, or equivalently write

        B - A = (P - l L) - A = (P - A) - l L = D - l L.

    The two antecedents are exactly the hypotheses of the micro-implication.  Nothing is
    assumed about the six reals: they may be any component of the tangent vector and its
    partners, and `l` any scalar.
    """
    B, P, A, D, L = (unknown(n) for n in ("B", "P", "A", "D", "L"))
    ell = unknown("l")  # the scalar l; named `ell` because ruff reads `l` as ambiguous
    # The obligation states B = P - l L and B - A = D - l L, in that order.
    with given(B == P - ell * L, P - A == D):  # noqa: SIM300
        return show(B - A == D - ell * L)  # noqa: SIM300


# --- Three components of one tangent vector: every case at once ---------------------------------
#
# The micro-obligation says "componentwise, one tangent vector".  These are the three
# components x, y, z of one such vector.  The antecedents are the micro-implication written
# once per component and nothing else; the conclusion is the same identity in each component.
Bx, By, Bz = (unknown(n) for n in ("Bx", "By", "Bz"))
Px, Py, Pz = (unknown(n) for n in ("Px", "Py", "Pz"))
Ax, Ay, Az = (unknown(n) for n in ("Ax", "Ay", "Az"))
Dx, Dy, Dz = (unknown(n) for n in ("Dx", "Dy", "Dz"))
Lx, Ly, Lz = (unknown(n) for n in ("Lx", "Ly", "Lz"))
ell = unknown("l")


@theorem
def the_componentwise_vector_identity():
    """With the two vector hypotheses read componentwise, all three components of B-A = D-lL.

    For x, y and z separately, B_i = P_i - l L_i and P_i - A_i = D_i give
    B_i - A_i = D_i - l L_i.  This is three copies of the one scalar step, one per component,
    with no extra hypothesis; the third component is not a degenerate case and no component
    is dropped.
    """
    with given(
        Bx == Px - ell * Lx,
        By == Py - ell * Ly,
        Bz == Pz - ell * Lz,
        Px - Ax == Dx,
        Py - Ay == Dy,
        Pz - Az == Dz,
    ):
        return (
            show(Bx - Ax == Dx - ell * Lx)
            and show(By - Ay == Dy - ell * Ly)
            and show(Bz - Az == Dz - ell * Lz)
        )


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion -------------------

P0, A0, L0, l0 = Q(5), Q(2), Q(1), Q(2)
D0 = P0 - A0  # 3
B0 = P0 - l0 * L0  # 3


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """P = 5, A = 2, L = 1, l = 2, D = 3, B = 3: hypotheses hold and B - A = 1 = D - l L."""
    return (
        B0 == P0 - l0 * L0  # noqa: SIM300 (the obligation's direction)
        and P0 - A0 == D0
        and B0 - A0 == D0 - l0 * L0  # noqa: SIM300 (the obligation's direction)
    )


@main
def show_it():
    print("g2500 checked")
