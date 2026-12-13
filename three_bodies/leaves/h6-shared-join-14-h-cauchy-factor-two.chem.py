"""Scalar checks for the shared join h6-shared-join-14-h-cauchy-factor-two (see the .md beside it).

The join is the factor-two Cauchy estimate on the displaced path.  On the delta-shrunk tube
T_delta = {z in T : dist(z, T^c) > delta}, the flow of X_chi moves a point by at most
||chi|| <= delta/2, so a displaced point Phi_s z is only guaranteed to be at distance > delta/2
from T^c.  Cauchy on the ball of radius delta/2 therefore gives
|DX_chi(Phi_s z)| <= 2 ||chi|| / delta, not ||chi|| / delta.  Since K ||chi|| <= delta and
K >= 2, the exponent in the variational (Gronwall) bound is at most 1, so the reciprocal-Jacobian
bound |(DPhi_s)^-1| <= e survives unchanged.

This program checks only the finite exact scalar algebra:
  * the collar arithmetic: distance > delta, displacement <= delta/2, remaining distance delta/2;
  * the Cauchy factor 1/(delta/2) = 2/delta and the sample value 2||chi||/delta = 1;
  * the symbolic implication q <= 1/K and K >= 2 imply 2q <= 1 (q = ||chi||/delta);
  * the Gronwall exponent a|s| <= 1 and e^{1/2} <= e;
  * the shear group law (DPhi_s)^-1 = DPhi_{-s}(Phi_s .).

It proves no complex-analysis or ODE statement: Cauchy's derivative estimate, the holomorphic flow
and Gronwall are the hand proof in the .md.  No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_collar_radius_is_delta_over_two():
    """z in T_delta has dist(z, T^c) > delta.  The displacement is at most
    ||chi|| <= delta/K <= delta/2, so the remaining distance is delta - delta/2 = delta/2.
    Sample delta = 1/2, K = 2, ||chi|| = 1/4: K||chi|| = delta, displacement = 1/4 = delta/2,
    remaining = 1/4 = delta/2 > 0, and a disc of radius delta/2 is smaller than one of radius
    delta."""
    delta = Fraction(1, 2)
    K = Fraction(2)
    chi = Fraction(1, 4)
    displacement = chi
    remaining = delta - displacement
    return (
        show(K * chi == delta)
        and show(displacement <= delta / 2)
        and show(remaining == delta / 2)
        and show(remaining > 0)
        and show(delta / 2 < delta)
    )


@theorem
def the_honest_cauchy_bound_has_the_factor_two():
    """Cauchy on B(w, delta/2) with |X_chi| <= ||chi|| gives |DX_chi(w)| <= M/(delta/2)
    = 2M/delta.  Sample delta = 1/2, ||chi|| = 1/4: 1/radius = 2/delta, and
    2||chi||/delta = 1 while the factor-free line ||chi||/delta = 1/2."""
    delta = Fraction(1, 2)
    chi = Fraction(1, 4)
    radius = delta / 2
    return (
        show(1 / radius == 2 / delta)
        and show(2 * chi / delta == 1)
        and show(chi / delta == Fraction(1, 2))
        and show(2 * chi / delta == 2 * (chi / delta))
    )


@theorem
def the_factor_two_is_absorbed_by_k_at_least_two():
    """K ||chi|| <= delta gives q := ||chi||/delta <= 1/K.  With K >= 2 this gives
    1/K <= 1/2, hence 2q <= 1.  This is the constant check that keeps the Gronwall exponent at
    most 1 after the factor 2 is inserted."""
    q = unknown("q", above=0)
    K = unknown("K", above=0)
    with given(q <= 1 / K, K >= 2):
        return show(2 * q <= 1) and show(Fraction(1, 2) >= 1 / K)


@theorem
def the_exponential_bound_survives_the_factor_two():
    """With a = 2||chi||/delta <= 1 and |s| <= 1, the Gronwall exponent a|s| is at most 1, so
    e^{a|s|} <= e.  Sample a = 1, s = 1 gives exponent 1; e^{1/2} is below e."""
    a = Fraction(1)
    s = Fraction(1)
    return show(a * s == 1) and show(exp(Fraction(1, 2)) <= exp(Fraction(1)))


@theorem
def the_inverse_jacobian_is_the_reverse_flow_derivative():
    """The flow group law gives (DPhi_s)^-1 = DPhi_{-s}(Phi_s .).  Checked on the planar shear
    Phi_s(x, y) = (x + s y, y): DPhi_s = [[1, s], [0, 1]] and DPhi_{-s} = [[1, -s], [0, 1]],
    whose product is the identity."""
    s = unknown("s")
    a = (1, s, 0, 1)
    b = (1, -s, 0, 1)
    return (
        show(a[0] * b[0] + a[1] * b[2] == 1)
        and show(a[0] * b[1] + a[1] * b[3] == 0)
        and show(a[2] * b[0] + a[3] * b[2] == 0)
        and show(a[2] * b[1] + a[3] * b[3] == 1)
    )


@theorem
def the_old_factor_free_radius_does_not_fit():
    """The direct bound on T_delta uses a disc of radius delta, but at the displaced point only
    delta/2 is guaranteed.  Sample delta = 1/2, remaining distance = 1/4: the radius delta exceeds
    the remaining distance, so no disc of radius delta is guaranteed to stay in T."""
    delta = Fraction(1, 2)
    remaining = Fraction(1, 4)
    return show(remaining < delta) and show(delta - remaining == delta / 2)
