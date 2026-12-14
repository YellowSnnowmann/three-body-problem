"""Micro-obligation g0742, serving CB-21 (child m0-confinement-bound under parent M0).

Exact hypotheses: U <= P/d (the potential bound at the floor d, i.e. CB-04/CB-05 with
g := d); U = T + e; e > 0.
Exact conclusion: T <= P/d.

This is the scalar part of the velocity remark in the m0-confinement-bound ledger, row CB-21.
With the total energy split as U = T + e (T the kinetic part, e = -E > 0 the positive energy
gap), the single step is T = U - e < U <= P/d. The conclusion is the kinetic bound used by the
velocity remark.

Joins made by reading: none. The whole claim is order arithmetic on real numbers under the
three stated hypotheses. There is no flow, no pair geometry, no cited source, no integral
(A06), no trigonometry (A15) and no wave-integral composition. No float run is used; no
`sorry` is used.
"""

from chemlean import *


@theorem
def g0742_kinetic_bound_from_potential_bound():
    """With U <= P/d, U = T + e and e > 0: T = U - e, T < U and T <= P/d.

    U = T + e rearranges to T = U - e. With e > 0 that gives T < U. The potential bound
    U <= P/d then gives the chain T < U <= P/d, hence T <= P/d.
    """
    U = unknown("U")
    T = unknown("T")
    P = unknown("P")
    d = unknown("d", above=0)  # the floor is a positive distance; not an added `given`
    e = unknown("e")
    with given(P / d >= U, T + e == U, e > 0):
        return show(U - e == T) and show(T < U) and show(P / d >= T)
