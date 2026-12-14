"""Micro-obligation g0696 for child h77-degenerate-apsidal-cases (consumer H77R-06).

Canonical micro-obligation g0696, serving the child h77-degenerate-apsidal-cases (a leaf
under parent H7, node H77, in LEAF_B.md; ledger row H77R-06).  Exact hypotheses:
A, C, J, D, u real; s = 1 - u^2; G = A s + 2 J u; F = C s - 2 D u; A D + J C = 0.
Exact conclusion: A F - C G = 0.
Single step: the same expansion as H77R-05, A F - C G = -2 u (A D + J C); with
A D + J C = 0 the cross term vanishes.

Read the conclusion as the row it serves.  Row H77R-06 of
m1-extract-h77-degenerate-apsidal-cases.md is the exact nl = 0 reflection of the branch
quadratics: when A D + J C = 0 the two quadratics G and F satisfy A F = C G, so (for
A != 0) they have the same zero set.  This file checks only that finite polynomial
identity.  It does not prove anything about the orbit, the pole machinery, or the
near-coincident quadratic statement A'.

What this program checks, exactly, under the stated assumptions:
  * `the_expansion_of_the_quadratic_difference`: with no assumption,
        A F - C G = -2 u (A D + J C)
    under the definitions s = 1 - u^2, G = A s + 2 J u, F = C s - 2 D u.  This pins the
    single expansion step: the s-terms cancel and only the cross term survives.
  * `g0696`: under A D + J C = 0, the exact obligation A F - C G = 0.
    Substitute A D + J C = 0 in the expansion; the cross term vanishes.

What this program does NOT claim:
  * It does not prove that the branch quadratics have the same zeros (that needs A != 0),
    nor any pole, series, symmetry or dynamical fact of H77.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.
  * No join is made by reading: the only antecedent is A D + J C = 0.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *


@theorem
def the_expansion_of_the_quadratic_difference():
    """With no assumption: A*F - C*G = -2*u*(A*D + J*C), with s=1-u^2, G=A*s+2*J*u, F=C*s-2*D*u.

    The two s-terms cancel: A*(C*s) - C*(A*s) = 0, leaving only the cross term
    -2*u*(A*D + J*C).  This is the same expansion as H77R-05.
    """
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    return show(-2 * u * (A * D + J * C) == A * F - C * G)


@theorem
def g0696():
    """A*D + J*C = 0  ==>  A*F - C*G = 0, with s=1-u^2, G=A*s+2*J*u, F=C*s-2*D*u.

    The cross term -2*u*(A*D + J*C) vanishes by the hypothesis, so A*F - C*G = 0.
    This is the exact conclusion of g0696, row H77R-06.
    """
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == 0):
        return show(A * F - C * G == 0)
