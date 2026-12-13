"""Checks for r2-g6c-h62-perturbation-rates-xi3.

Joins by reading (nothing here checks them): the canonical structure of
note 52 section 1 (momentum rho V conjugate to Y, constants absorbed); the
bounds R >= c p^-2, |V| = O(p), |h| ~ 1/(p xi), q0 bounded away from 0; that
the coefficient of the perturbation is smooth with bounded derivatives in
(N, zeta, xi, inner variables, p). This file checks only
 (a) that the Kepler flow leaves A = V x h/K - N unchanged (polynomial
     identity, after clearing R^3), and
 (b) the power counting of p and xi in each rate, as exact integer
     exponents, and the division by dchi/dtime.
It proves no analysis.
"""

from chemlean import *

Y = [unknown(n) for n in ("y1", "y2", "y3")]
V = [unknown(n) for n in ("v1", "v2", "v3")]
K = unknown("K")


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


R2 = dot(Y, Y)  # R^2
YV = dot(Y, V)
h = cross(Y, V)


@theorem
def kepler_flow_has_zero_rate_of_h():
    """dh = V x V + Y x dV, with dV = -K Y / R^3: R^3 dh = -K Y x Y = 0."""
    dV_times_R3 = [-K * Y[i] for i in range(3)]
    dh_times_R3 = cross(Y, dV_times_R3)
    return all(show(c == 0) for c in dh_times_R3)


@theorem
def kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed():
    """R^3 K dA = K (dV x h) - R^3 K dN, with dN = (V - N (N.V))/R.

    R^3 K dV x h = -K^2 Y x h and  R^3 K dN = K (R^2 V - (Y.V) Y).
    Y x h = Y (Y.V) - V R^2.  Hence the sum is
    K [ -K(Y (Y.V) - V R^2) ... ] / K : we check the version with the
    Kepler constant already divided out, A = V x h/K - N, so that
    R^3 dA = -(Y (Y.V) - V R^2) - (R^2 V - (Y.V) Y).
    """
    Yxh = cross(Y, h)
    ok = all(show(Yxh[i] == Y[i] * YV - V[i] * R2) for i in range(3))
    dA = [-(Yxh[i]) - (R2 * V[i] - YV * Y[i]) for i in range(3)]
    return ok and all(show(c == 0) for c in dA)


# ---- power counting.  A monomial is (e_p, e_xi), standing for p^e_p xi^e_xi.
# M is carried as a separate common factor and is not tracked.


def mul(a, b):
    return (a[0] + b[0], a[1] + b[1])


def inv(a):
    return (-a[0], -a[1])


R = (-2, -1)  # R = 1/(p^2 xi)
Vsize = (1, 0)  # |V| = p |zeta|
Hsize = (-1, 0)  # |h| = sqrt(K q0)/p ; also |h| = R |V| sin = 1/(p xi) * ...
hsize = (-1, -1)  # |Y x V| <= R |V|
G = (0, 3)  # size of the perturbation, xi^3
dxi_dY = (2, 2)  # |d xi / dY| = 1/(p^2 R^2) = p^2 xi^2
dN_dY = inv(R)  # (1/R) = p^2 xi
dY_dG_V = (-1, 0)  # G depends on V through zeta = V/p: d/dV = 1/p
dxi_G_factor = (0, 2)  # d(xi^3 g)/d xi = xi^2 smooth


@theorem
def physical_time_rates_have_the_stated_powers():
    """Each rate is a monomial p^a xi^b; compare with the claim."""
    # inner elements: d/d(angle or inner momentum) of G, all O(1) scale.
    inner = G
    # dY' = (1/rho) dG/dV
    dY = mul(G, dY_dG_V)  # xi^3 / p
    # dV' = -(1/rho) dG/dY : two parts, both p^2 xi^4
    dV_a = mul(dxi_G_factor, dxi_dY)
    dV_b = mul(G, dN_dY)
    # dh' = Y x dV' + dY' x V
    dh_a = mul(R, dV_a)
    dh_b = mul(dY, Vsize)
    # dA' = V x dh'/K + dV' x h/K - dN',  dN' = dY'_perp / R
    dA_a = mul(Vsize, dh_a)
    dA_b = mul(dV_a, hsize)
    dA_c = mul(dV_b, hsize)
    dN = mul(dY, inv(R))
    return all(
        [
            show(dY == (-1, 3)),
            show(dV_a == (2, 4)),
            show(dV_b == (2, 4)),
            show(dh_a == (0, 3)),
            show(dh_b == (0, 3)),
            show(inner == (0, 3)),
            show(dA_a == (1, 3)),
            show(dA_b == (1, 3)),
            show(dA_c == (1, 3)),
            show(dN == (1, 4)),
        ]
    )


chi_rate = (3, 2)  # dchi/dtime = sqrt(K q0) p^3 xi^2


@theorem
def hamiltonian_rate_of_chi_is_p3_xi2():
    """dchi/dtime = |h|/R^2 with |h| = sqrt(K q0)/p, R^-2 = p^4 xi^2."""
    return show(mul(Hsize, (4, 2)) == chi_rate)


@theorem
def dividing_by_chi_rate_leaves_a_factor_xi():
    """Per unit chi: inner and h  xi / p^3 ; A  xi / p^2 ; N  xi^2 / p^2."""
    q = lambda a: mul(a, inv(chi_rate))
    return all(
        [
            show(q((0, 3)) == (-3, 1)),
            show(q((1, 3)) == (-2, 1)),
            show(q((1, 4)) == (-2, 2)),
        ]
    )


@theorem
def clock_rate_of_t_per_chi_is_p_minus_5_xi():
    """t = (I - Iinf)/p^2, dI/dtime = O(xi^3): dt/dchi = xi / p^5."""
    t_rate = mul((0, 3), (-2, 0))
    return show(mul(t_rate, inv(chi_rate)) == (-5, 1))


@theorem
def exterior_derivative_of_xi_cubed_keeps_smoothness():
    """d/dxi (xi^3 g) = xi^2 (3 g + xi g'): the loss of one power of xi is
    repaid by dxi/dY = p^2 xi^2 (one more xi than G itself needs)."""
    return show(mul((0, 2), dxi_dY) == mul((0, 3), dN_dY))
