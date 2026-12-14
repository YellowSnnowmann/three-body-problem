"""Micro-obligation g3227 for consumer S2CT-02 (see m2-g3227.md).

The task: for arbitrary reals qx, qy, vx, vy, show

    (qx*vx + qy*vy)^2 + (qx*vy - qy*vx)^2 = (qx^2 + qy^2) * (vx^2 + vy^2).

There are no antecedents. The single step is to expand both sides: the squared dot product
contributes qx^2 vx^2 + 2 qx qy vx vy + qy^2 vy^2, the squared cross product contributes
qx^2 vy^2 - 2 qx qy vx vy + qy^2 vx^2, the mixed terms cancel, and what remains is the
product of the two squared lengths.

This is the planar Lagrange identity used by the consumer leaf
`s2-compact-tail-omega-limit` (node S2, consumer S2CT-02), where it is the scalar step of
Sundman's inequality. This file proves the identity again on its own: it does not import,
cite, or stack on the consumer or on any other leaf.

Joins made by reading: none. The whole claim is an exact polynomial identity over the reals,
checked by chemlean's own prover from its ring rules and exact rational arithmetic. There is
no flow, no hand join, no cited source, no integral (A06), no trigonometry (A15) and no
wave-integral composition. No float run is used; every step is exact.
"""

from chemlean import *

qx, qy, vx, vy = (unknown(name) for name in ("qx", "qy", "vx", "vy"))


@theorem
def g3227_lagrange_identity_in_the_plane():
    """For arbitrary reals qx, qy, vx, vy:
    (q.v)^2 + (q x v)^2 = |q|^2 |v|^2.

    Expanding both sides gives, on the left,
    qx^2 vx^2 + qy^2 vy^2 + qx^2 vy^2 + qy^2 vx^2 plus the mixed terms
    2 qx qy vx vy and -2 qx qy vx vy, which cancel; the right side is the same four
    squares. No hypothesis is used, so no case is excluded.
    """
    dot = qx * vx + qy * vy
    cross = qx * vy - qy * vx
    return show(dot**2 + cross**2 == (qx**2 + qy**2) * (vx**2 + vy**2))
