"""Micro-obligation g0741, serving CB-05 (child m0-confinement-bound) and M0-E3 (child M0).

Exact hypotheses: for each pair ab, p_ab / r_ab <= p_ab / g (CB-04 with p_ab = m_a m_b);
U = p_12/r_12 + p_13/r_13 + p_23/r_23; P = p_12 + p_13 + p_23.
Exact conclusion: U <= P/g.

This is Group Q of the m0-confinement-bound ledger, row CB-05 of
m1-extract-m0-confinement-bound.md, and the same sum bound recorded as M0-E3. The per-pair bound
CB-04 is taken here as three separate antecedents; the single step is to add them, giving the
right side p_12/g + p_13/g + p_23/g = (p_12 + p_13 + p_23)/g = P/g.

Joins made by reading: none. The whole claim is order arithmetic and field algebra on real
numbers under the five stated hypotheses. There is no flow, no pair geometry, no cited source, no
integral (A06), no trigonometry (A15) and no wave-integral composition. No float run is used; no
`sorry` is used.
"""

from chemlean import *

_p12, _p13, _p23 = (unknown(n, "kg^2") for n in ("p_12", "p_13", "p_23"))
# The r_ab are distances and g is their minimum: strictly positive. This is the domain in which
# the quotient antecedent p_ab/r_ab <= p_ab/g is meaningful (CB-04 carries r_ab >= g > 0); it is
# a declaration of the quantities, not an extra antecedent of the sum, and the sum does not use
# the sign beyond making the quotients defined.
_r12, _r13, _r23 = (unknown(n, "m", above=0) for n in ("r_12", "r_13", "r_23"))
_g = unknown("g", "m", above=0)
_U = unknown("U", "kg^2 m^-1")
_P = unknown("P", "kg^2")


@theorem
def g0741_the_potential_is_at_most_P_over_g():
    """With p_ab/r_ab <= p_ab/g for each pair, U the sum of the three quotients and P their sum:
    U <= P/g.

    Adding the three per-pair inequalities gives
    p_12/r_12 + p_13/r_13 + p_23/r_23 <= p_12/g + p_13/g + p_23/g. The right side is
    (p_12 + p_13 + p_23)/g = P/g because the three fractions share the denominator g. Substituting
    U for the sum on the left and P for the sum on the right leaves U <= P/g.
    """
    with given(
        _p12 / _r12 <= _p12 / _g,
        _p13 / _r13 <= _p13 / _g,
        _p23 / _r23 <= _p23 / _g,
        _p12 / _r12 + _p13 / _r13 + _p23 / _r23 == _U,
        _p12 + _p13 + _p23 == _P,
    ):
        return show(_p12 / _r12 + _p13 / _r13 + _p23 / _r23 <= (_p12 + _p13 + _p23) / _g) and show(
            _P / _g >= _U
        )
