"""Micro-obligation g0105: the z-rotation generator pairs to the z-angular-momentum.

Consumer H42R-01 of child `h42-exact-reduced-return` (leaf
three_bodies/leaves/m1-extract-h42-exact-reduced-return.md, row H42R-01).  The ledger text is
the entry `gid = g0105` in shard-1.json:

  reals q1,q2,u1,u2,Y1,Y2,V1,V2,rho; rotation about z sends q to (-q2,q1) and each vector to
  z cross itself.
  conclusion: u1(-q2)+u2 q1+rho(V1(-Y2)+V2 Y1) = (q1u2-q2u1)+rho(Y1V2-Y2V1)
  step: expand both sides; collect like terms

The rotation sentence fixes how the components are written.  Rotation about z sends the
planar point (q1, q2) to (-q2, q1), and the planar part (X1, X2) of any vector to
z x (X1, X2, 0) = (-X2, X1, 0).  The conclusion has those images already substituted: q is
(-q2, q1), Y is (-Y2, Y1), V is (-V2, V1).  This is a reading of notation, not an equation
that constrains the nine reals; no equation relating a rotated quantity to a fixed one is
used.  The identity is therefore universal in the nine reals, and they are the exact
antecedents of the micro-implication.  Nothing else is assumed.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra
on the unknowns below: two collections of like terms and their sum.  No source is used, no
float is used, there is no definite integral (A06), no trigonometry (A15), and no
wave-integral composition.  No `sorry`.
"""

from chemlean import *


@theorem
def the_q_terms_collect():
    """The q-side like terms: u1(-q2) + u2 q1 = q1 u2 - q2 u1.

    The first two summands of the left side, collected: the two products of a velocity
    component with the rotated point component, in the order the right side writes them.
    """
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    return show(u1 * (-q2) + u2 * q1 == q1 * u2 - q2 * u1)


@theorem
def the_vector_terms_collect():
    """The vector-side like terms: V1(-Y2) + V2 Y1 = Y1 V2 - Y2 V1.

    The inner bracket of the left side, collected: V dot (z x Y) in components equals the
    z-component of Y x V, which is Y1 V2 - Y2 V1.  The overall factor rho is carried in the
    full identity below.
    """
    Y1, Y2, V1, V2 = (unknown(n) for n in ("Y1", "Y2", "V1", "V2"))
    return show(V1 * (-Y2) + V2 * Y1 == Y1 * V2 - Y2 * V1)


@theorem
def rotation_generator_pairs_to_angular_momentum():
    """The micro-obligation g0105, exactly.

    For all reals q1, q2, u1, u2, Y1, Y2, V1, V2, rho:

        u1(-q2) + u2 q1 + rho(V1(-Y2) + V2 Y1) = (q1 u2 - q2 u1) + rho(Y1 V2 - Y2 V1).

    Expand both sides: the left side is -q2 u1 + q1 u2 + rho(-V1 Y2 + V2 Y1); the right side
    is q1 u2 - q2 u1 + rho(Y1 V2 - Y2 V1).  The q-terms agree by commutativity of the product,
    the vector terms agree by the same, and the two sides are the same sum.  This is the row
    H42R-01 of child h42-exact-reduced-return: the z-component of the rotation generator
    pairs to the z-component of the angular momentum q x u + rho Y x V.
    """
    q1, q2, u1, u2, Y1, Y2, V1, V2, rho = (
        unknown(n) for n in ("q1", "q2", "u1", "u2", "Y1", "Y2", "V1", "V2", "rho")
    )
    pair = u1 * (-q2) + u2 * q1 + rho * (V1 * (-Y2) + V2 * Y1)
    spin_z = (q1 * u2 - q2 * u1) + rho * (Y1 * V2 - Y2 * V1)
    return show(pair == spin_z)
