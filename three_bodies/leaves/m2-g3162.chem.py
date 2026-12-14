"""Micro-obligation g3162 for consumers H77R-05 and H77-21 (see m2-g3162.md).

The claim is the one algebraic step of the outer-apsis spin identity: with
s = 1 - u^2, G = A s + 2 J u, F = C s - 2 D u and A D + J C = -nl/2, the combination
A F - C G equals nl u.

The single step expands

    A F - C G = A (C s - 2 D u) - C (A s + 2 J u)
              = A C s - 2 A D u - A C s - 2 C J u
              = -2 u (A D + J C),

and substitutes A D + J C = -nl/2, giving -2 u (-nl/2) = nl u.

Joins made by reading: none. The whole claim is polynomial algebra over the real unknowns,
with the four stated definitions and the one stated linear combination. There is no flow,
no hand join, no cited source, no definite integral (A06), no trigonometry (A15), no
wave-integral composition and no float. The hypotheses are exactly those of the
micro-implication; the desired conclusion is not among the givens. In particular the
conclusion A F - C G = nl u is never assumed and the identity s = 1 - u^2 is carried as the
obligation states it, although the expansion uses only the definitions of F and G.
"""

from fractions import Fraction as Q

from chemlean import *

A = unknown("A")
C = unknown("C")
J = unknown("J")
D = unknown("D")
u = unknown("u")
s = unknown("s")
G = unknown("G")
F = unknown("F")
nl = unknown("nl")


@theorem
def g3162_outer_apsis_spin_combination():
    """A, C, J, D, u, nl real, s = 1 - u^2, G = A s + 2 J u, F = C s - 2 D u,
    A D + J C = -nl/2  ==>  A F - C G = nl u.

    Expand A F - C G with the two definitions of F and G: the A C s terms cancel and
    -2 A D u - 2 C J u = -2 u (A D + J C) remains. Substituting A D + J C = -nl/2 gives
    -2 u (-nl/2) = nl u. The hypotheses are exactly those of the micro-implication.
    """
    with given(
        s == 1 - u**2,
        G == A * s + 2 * J * u,
        F == C * s - 2 * D * u,
        A * D + J * C == -nl / 2,
    ):
        return show(A * F - C * G == nl * u)


@theorem
def the_expansion_before_substitution():
    """With no further assumption on the linear combination:
    A F - C G = -2 u (A D + J C) under G = A s + 2 J u and F = C s - 2 D u.

    This records the expansion step on its own: the A C s terms cancel and the two
    u-terms combine to -2 u (A D + J C). It is the shape the substitution then closes.
    """
    with given(
        G == A * s + 2 * J * u,
        F == C * s - 2 * D * u,
    ):
        return show(A * F - C * G == -2 * u * (A * D + J * C))


A0, C0, J0, D0 = Q(1), Q(2), Q(3), Q(4)
u0 = Q(1)
s0 = 1 - u0**2  # 0
G0 = A0 * s0 + 2 * J0 * u0  # 6
F0 = C0 * s0 - 2 * D0 * u0  # -8
nl0 = -2 * (A0 * D0 + J0 * C0)  # -20


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """A=1, C=2, J=3, D=4, u=1, s=0, G=6, F=-8, nl=-20:
    all four hypotheses hold and A F - C G = -20 = nl u."""
    return (
        s0 == 1 - u0**2
        and G0 == A0 * s0 + 2 * J0 * u0
        and F0 == C0 * s0 - 2 * D0 * u0
        and A0 * D0 + J0 * C0 == -nl0 / 2
        and A0 * F0 - C0 * G0 == nl0 * u0
    )
