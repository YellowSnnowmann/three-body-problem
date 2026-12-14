"""Micro-obligation g3162 for consumers H77R-05 and H77-21 (see m2-g3162.md).

Canonical micro-obligation g3162, serving rows H77R-05 of the child
`h77-degenerate-apsidal-cases` and H77-21 of node H77 (both under parent H7 in LEAF_B.md).
Exact hypotheses: A, C, J, D, u, nl real; s = 1 - u^2; G = A s + 2 J u; F = C s - 2 D u;
A D + J C = -nl/2.  Exact conclusion: A F - C G = nl u.
Single step: expand A F - C G = -2 u (A D + J C) and substitute A D + J C = -nl/2.

Read the conclusion as the row it serves.  Row H77R-05 (and its parent statement H77-21)
records that the two branch quadratics G and F differ by `nl u`:

    A F - C G = A (C s - 2 D u) - C (A s + 2 J u)
              = A C s - 2 A D u - C A s - 2 C J u
              = -2 u (A D + J C).

With the near-coincident quadratic relation A D + J C = -nl/2 this equals
-2 u (-nl/2) = nl u.  This file checks only that finite polynomial identity.  It does not
prove anything about the orbit, the pole machinery, the series analysis, or the apsis
statement it feeds.

The definitions s = 1 - u^2, G = A s + 2 J u and F = C s - 2 D u are carried as local
bindings, so they are part of the statement and not hidden givens.  The only explicit
antecedent in a `given` is A D + J C = -nl/2; the declarations of A, C, J, D, u, nl as real
unknowns are the real-domain antecedents.  No hypothesis is added, widened or dropped, and
the conclusion is not assumed.

What this program checks, exactly, under the stated assumptions:
  * `the_expansion_of_the_quadratic_difference`: with no assumption,
        A F - C G = -2 u (A D + J C)
    under the three definitions.  This pins the single expansion step: the s-terms cancel
    and only the cross term survives.
  * `g3162_outer_apsis_spin_combination`: under A D + J C = -nl/2, the exact obligation
    A F - C G = nl u.  Substitute the relation into the expansion.
  * `an_exact_instance_...`: a concrete rational instance, recording that the hypotheses
    hold together and the conclusion holds there.

What this program does NOT claim:
  * It does not prove any orbital, pole, series or symmetry fact of H77, nor equality of
    zero sets, nor anything that needs A != 0 or C != 0.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def the_expansion_of_the_quadratic_difference():
    """With no assumption: A*F - C*G = -2*u*(A*D + J*C), with s=1-u^2, G=A*s+2*J*u, F=C*s-2*D*u.

    The two s-terms cancel: A*(C*s) - C*(A*s) = 0, leaving only the cross term
    -2*u*(A*D + J*C).  This is the expansion of the single step.
    """
    A, C, J, D, u = (unknown(name) for name in ("A", "C", "J", "D", "u"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    return show(-2 * u * (A * D + J * C) == A * F - C * G)


@theorem
def g3162_outer_apsis_spin_combination():
    """A*D + J*C = -nl/2  ==>  A*F - C*G = nl*u, with s=1-u^2, G=A*s+2*J*u, F=C*s-2*D*u.

    Substituting A*D + J*C = -nl/2 in A*F - C*G = -2*u*(A*D + J*C) gives
    -2*u*(-nl/2) = nl*u, the exact conclusion of g3162 (rows H77R-05 and H77-21).
    """
    A, C, J, D, u, nl = (unknown(name) for name in ("A", "C", "J", "D", "u", "nl"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == -nl / 2):  # noqa: SIM300 (the obligation's direction)
        return show(A * F - C * G == nl * u)  # noqa: SIM300 (the obligation's direction)


A0, C0, J0, D0 = Q(1), Q(2), Q(3), Q(4)
u0 = Q(1)
s0 = 1 - u0**2  # 0
G0 = A0 * s0 + 2 * J0 * u0  # 6
F0 = C0 * s0 - 2 * D0 * u0  # -8
nl0 = -2 * (A0 * D0 + J0 * C0)  # -20


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """A=1, C=2, J=3, D=4, u=1, s=0, G=6, F=-8, nl=-20:
    all hypotheses hold and A F - C G = -20 = nl u."""
    return (
        s0 == 1 - u0**2
        and G0 == A0 * s0 + 2 * J0 * u0  # noqa: SIM300 (the obligation's direction)
        and F0 == C0 * s0 - 2 * D0 * u0  # noqa: SIM300 (the obligation's direction)
        and A0 * D0 + J0 * C0 == -nl0 / 2  # noqa: SIM300 (the obligation's direction)
        and A0 * F0 - C0 * G0 == nl0 * u0  # noqa: SIM300 (the obligation's direction)
    )
