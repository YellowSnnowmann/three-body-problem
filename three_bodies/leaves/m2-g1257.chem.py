"""g1257: the Kepler radial identity  2 e r^2 + 2 mu r - c2 = r^2 rdot^2.

Canonical micro-obligation g1257, as extracted in
m1-extract-m2-frozen-reduces-to-m1.md (row M2FR-06).  It serves the child
m2-frozen-reduces-to-M1 (leaf under parent M2).  Exact hypotheses: r > 0 and
e = (rdot^2 + c2/r^2)/2 - mu/r.  Exact conclusion:
2 e r^2 + 2 mu r - c2 = r^2 rdot^2.

The single step is the substitution: put the definition of e into the left side,
distribute r^2 over the two terms, and cancel +c2 - c2 and -2 mu r + 2 mu r.
The positivity r > 0 keeps r^2 != 0, so the division by r^2 in e is legal.

Joins made by reading: none.  The whole claim is real-scalar algebra over the
four unknowns r, rdot, c2, mu.  There is no flow, no normal form, no remainder
bound, no cited source, no integral (A06), no trigonometry (A15) and no
wave-integral composition.  No float run is used; every expression is exact.
The definition of e is an antecedent of the micro-implication, not a hidden
desired conclusion.
"""

from chemlean import *


@theorem
def g1257():
    """r > 0, e = (rdot^2 + c2/r^2)/2 - mu/r  ==>  2 e r^2 + 2 mu r - c2 = r^2 rdot^2.

    Substitute e into the left side: 2 e r^2 = (rdot^2 + c2/r^2) r^2 - 2 mu r.
    Distribute r^2: (c2/r^2) r^2 = c2 because r > 0.  Then
    +c2 - c2 = 0 and -2 mu r + 2 mu r = 0, leaving r^2 rdot^2.
    """
    r, rdot, c2, mu = (unknown(name) for name in ("r", "rdot", "c2", "mu"))
    with given(r > 0):
        e = (rdot**2 + c2 / r**2) / 2 - mu / r
        return show(2 * e * r**2 + 2 * mu * r - c2 == r**2 * rdot**2)
