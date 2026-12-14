"""Micro-obligation g1447 for consumer H773-15 of child
`h773-fifth-pole-determinant-independence` (see m2-g1447.md).

Exact hypotheses:

    s = w^2;
    Gw = A*(1 - s) + 2*J*w;
    Gmw = A*(1 - s) - 2*J*w.

Exact conclusion:

    Gw*Gmw = A^2*(1 - s)^2 - 4*J^2*s.

Single step (as supplied): (U + V)*(U - V) = U^2 - V^2 with U = A*(1 - s) and V = 2*J*w;
and w^2 = s.

WHAT THIS FILE PROVES
  * `difference_of_squares`: for arbitrary reals U and V, (U + V)*(U - V) = U^2 - V^2.  This
    is the rule of the single step, stated with no assumption.
  * `product_of_the_conjugate_factors`: under `s = w^2`, with Gw and Gmw written as the
    conjugate pair A*(1-s) + 2*J*w and A*(1-s) - 2*J*w, their product is
    A^2*(1-s)^2 - 4*J^2*s.  This is the exact conclusion of g1447.  Writing U = A*(1-s) and
    V = 2*J*w, the difference-of-squares rule gives U^2 - V^2 = A^2*(1-s)^2 - 4*J^2*w^2, and
    `w^2 = s` replaces the last term by -4*J^2*s.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational instance, so the
    antecedent set is not empty and the implication is not vacuous.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer H773-15, the child
    `h773-fifth-pole-determinant-independence`, or anything above it.  It proves only the
    polynomial identity Gw*Gmw = A^2*(1-s)^2 - 4*J^2*s under the three stated hypotheses.
  * It says nothing about the pole machinery, the determinant, zero sets, or whether Gw or Gmw
    can vanish; no division is done and no factor is required to be nonzero.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

ON THE ANTECEDENTS
  A, J, w and s are free real unknowns (the real-domain antecedents).  The definitions of Gw
  and Gmw are carried as local bindings, so they are part of the statement rather than hidden
  givens.  The relation `s = w^2`, which the conclusion uses, is the one explicit antecedent
  in a `given`, exactly as the micro-implication states it.

Joins made by reading: none.  Every step is exact real algebra checked by chemlean.
"""

from chemlean import *

A = unknown("A")
J = unknown("J")
w = unknown("w")
s = unknown("s")

# The two conjugate factors of the obligation, as local bindings in the unknowns.
Gw = A * (1 - s) + 2 * J * w
Gmw = A * (1 - s) - 2 * J * w


@theorem
def difference_of_squares():
    """For arbitrary reals U and V: (U + V)*(U - V) = U^2 - V^2, the rule of the single step."""
    U, V = unknown("U"), unknown("V")
    return show((U + V) * (U - V) == U**2 - V**2)


@theorem
def product_of_the_conjugate_factors():
    """s = w^2  ==>  Gw*Gmw = A^2*(1 - s)^2 - 4*J^2*s, with Gw and Gmw the conjugate pair.

    Writing U = A*(1-s) and V = 2*J*w, the difference-of-squares rule
    `difference_of_squares` gives Gw*Gmw = U^2 - V^2 = A^2*(1-s)^2 - 4*J^2*w^2.  The
    antecedent `s = w^2` then replaces w^2 by s, giving the exact conclusion of g1447.
    """
    with given(s == w**2):
        return show(Gw * Gmw == A**2 * (1 - s) ** 2 - 4 * J**2 * s)


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# A = 2, J = 3, w = 1, s = 1.  Then s = w^2 = 1, Gw = 2*0 + 6 = 6, Gmw = 2*0 - 6 = -6,
# and Gw*Gmw = -36 = 4*0 - 4*9*1 = A^2*(1-s)^2 - 4*J^2*s.  So the antecedents hold together
# and the conclusion holds there; the implication is not vacuous.
A0, J0, W0, S0 = 2, 3, 1, 1
G0 = A0 * (1 - S0) + 2 * J0 * W0  # 6
GM0 = A0 * (1 - S0) - 2 * J0 * W0  # -6


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact rational instance A = 2, J = 3, w = 1, s = 1 satisfies all three hypotheses
    and the conclusion Gw*Gmw = A^2*(1-s)^2 - 4*J^2*s."""
    return (
        S0 == W0**2
        and G0 == A0 * (1 - S0) + 2 * J0 * W0
        and GM0 == A0 * (1 - S0) - 2 * J0 * W0
        and G0 * GM0 == A0**2 * (1 - S0) ** 2 - 4 * J0**2 * S0
    )
