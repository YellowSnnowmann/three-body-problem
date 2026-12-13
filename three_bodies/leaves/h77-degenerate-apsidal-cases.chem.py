"""Scalar identities behind the degenerate apsidal cases of H77 (leaf h77).

Joins by reading (also listed in h77-degenerate-apsidal-cases.md):
(1) the order-six highest-pole coefficients at u = +i and u = -i are
    4*[(n+il)^2 A + (n-il)^2 C] and 4*[(n-il)^2 A + (n+il)^2 C], with C the
    complex conjugate of A on the real launch (note 187 sec 4, taken as read);
(2) the quadratics G = A(1-u^2)+2Ju and F = C(1-u^2)-2Du, with A D + J C =
    -nl/2 (note 187 sec 2);
(3) the binary-energy relation D(t) = rho*(K - z^2/2)*T/K + O(p^4 xi^3) for an
    apsidal launch, from (2) of note 185 and B = |V|^2/2 - K/R of note 95.
This file checks the real polynomial identities that follow from (1) to (3)
and nothing about the orbit.
"""

from chemlean import *


@theorem
def order_six_pole_pair_splits_into_two_real_products():
    """With A=a+ib: L1=(n^2-l^2)a-2nl*b, L2=(n^2-l^2)a+2nl*b (real parts of the two poles)."""
    n, l, a, b = (unknown(s) for s in ("n", "l", "a", "b"))
    L1 = (n**2 - l**2) * a - 2 * n * l * b
    L2 = (n**2 - l**2) * a + 2 * n * l * b
    return show(L1 + L2 == 2 * (n**2 - l**2) * a) and show(L2 - L1 == 4 * n * l * b)


@theorem
def both_order_six_poles_vanish_only_on_a_codimension_two_set():
    """L1=L2=0 forces (n^2-l^2)*a=0 and n*l*b=0."""
    n, l, a, b = (unknown(s) for s in ("n", "l", "a", "b"))
    L1 = (n**2 - l**2) * a - 2 * n * l * b
    L2 = (n**2 - l**2) * a + 2 * n * l * b
    with given(L1 == 0, L2 == 0):
        return show((n**2 - l**2) * a == 0) and show(n * l * b == 0)


@theorem
def the_two_degenerations_cannot_hold_together():
    """(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2, so n^2=l^2 and nl=0 force n=l=0."""
    n, l = unknown("n"), unknown("l")
    return show((n**2 - l**2) ** 2 + (2 * n * l) ** 2 == (n**2 + l**2) ** 2)


@theorem
def determinant_is_the_product_of_the_two_degenerations():
    """(n^2-l^2)*(2nl)*4 = 8 nl (n^2-l^2): the imaginary part of the 2x2 determinant."""
    n, l = unknown("n"), unknown("l")
    return show(4 * (n**2 - l**2) * (2 * n * l) == 8 * n * l * (n**2 - l**2))


@theorem
def quadratics_differ_by_a_multiple_of_u_times_nl():
    """If A D + J C = -nl/2, then A*F - C*G = nl*u with s = 1-u^2."""
    A, C, J, D, u, nl = (unknown(s) for s in ("A", "C", "J", "D", "u", "nl"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == -nl / 2):
        return show(A * F - C * G == nl * u)


@theorem
def quadratics_coincide_up_to_scale_when_nl_vanishes():
    """If nl=0 then A*F = C*G identically, so F and G have the same zeros when A,C are nonzero."""
    A, C, J, D, u = (unknown(s) for s in ("A", "C", "J", "D", "u"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(A * D + J * C == 0):
        return show(A * F - C * G == 0)


@theorem
def apsidal_binding_is_positive_when_transverse_speed_is_small():
    """K*Dt = rho*T*(K - T/2). For 0 < T <= K this is at least rho*K*T/2."""
    K, T, rho, Dt = (unknown(s) for s in ("K", "T", "rho", "Dt"))
    with given(
        K > 0,
        T > 0,
        T <= K,
        rho > 0,
        K * Dt == rho * T * (K - T / 2),
        example=[K == 2, T == 1, rho == 1, Dt == 3 / 4],
    ):
        return show(K * Dt >= rho * K * T / 2)


@theorem
def apsidal_binding_vanishes_only_at_zero_or_parabolic_speed():
    """rho*T*(K - T/2) = 0 with T > 0 gives T = 2K."""
    K, T, rho = (unknown(s) for s in ("K", "T", "rho"))
    with given(K > 0, T > 0, rho > 0, rho * T * (K - T / 2) == 0):
        return show(T == 2 * K)
