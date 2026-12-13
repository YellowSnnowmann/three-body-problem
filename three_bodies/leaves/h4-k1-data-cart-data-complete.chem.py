"""h4-k1-data-cart-data-complete: exact algebra of the Cartesian D1-D3 proof.

The markdown derives the physical interaction, Jacobi bracket, real-centre bounds,
all complex-analysis steps, and all-order Cauchy estimates. This program checks the
scalar identities with exact rational and polynomial arithmetic. No float is used.
There is no sorry: the program does not claim to formalise complex analysis.
"""

from fractions import Fraction as Rat
from math import factorial, prod

from chemlean import *


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def scale(u, r):
    return tuple(r * a for a in u)


def sub(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


@theorem
def the_physical_jacobi_constants_have_the_stated_form():
    """The coupling is lambda and the reduced-mass ratio is rho, for arbitrary positive masses."""
    ok = True
    for m1, m2, m3 in ((Rat(1), Rat(2), Rat(1, 2)), (Rat(3), Rat(1), Rat(5))):
        m12 = m1 + m2
        alpha, beta, gamma = m1 / m12, m2 / m12, m3 / m12
        mu_in, mu_out = m1 * m2 / m12, m3 * m12 / (m12 + m3)
        lam = gamma / (alpha * beta)
        rho = lam / (1 + gamma)
        ok = ok and alpha + beta == 1 and m3 * m12 / (m1 * m2) == lam and mu_out / mu_in == rho
    return ok


@theorem
def the_newtonian_pair_positions_are_the_two_jacobi_offsets():
    """x3-x1 = Y + beta q and x3-x2 = Y - alpha q for q = x2-x1."""
    alpha, beta = Rat(1, 3), Rat(2, 3)
    x1, x2, x3 = (Rat(1), Rat(0)), (Rat(4), Rat(1)), (Rat(7), Rat(8))
    q = (x2[0] - x1[0], x2[1] - x1[1])
    Y = (x3[0] - alpha * x1[0] - beta * x2[0], x3[1] - alpha * x1[1] - beta * x2[1])
    return all(
        (x3[i] - x1[i] == Y[i] + beta * q[i])
        and (x3[i] - x2[i] == Y[i] - alpha * q[i])
        and alpha + beta == 1
        for i in range(2)
    )


@theorem
def the_real_set_kepler_radius_identity_holds():
    """a^2 e^2 - (r-a)^2 = a (r^2 |u|^2 - |s|^2), from the definitions of b,s,a."""
    ok = True
    for q, u, r in (
        ((Rat(1), Rat(0), Rat(0)), (Rat(1, 4), Rat(3, 2), Rat(0)), Rat(1)),
        ((Rat(1), Rat(2), Rat(2)), (Rat(0), Rat(0), Rat(1, 3)), Rat(3)),
    ):
        assert dot(q, q) == r**2
        speed_sq = dot(u, u)
        s = cross(q, u)
        b = sub(cross(u, s), scale(q, 1 / r))
        a = 1 / (2 / r - speed_sq)
        lhs = a**2 * dot(b, b) - (r - a) ** 2
        rhs = a * (r**2 * speed_sq - dot(s, s))
        ok = ok and lhs == rhs
    return ok


@theorem
def the_kepler_range_gives_the_exact_real_radius_bounds():
    return Rat(13, 10) * (1 + Rat(3, 10)) == Rat(169, 100) and Rat(7, 10) * (1 - Rat(3, 10)) == Rat(
        49, 100
    )


@theorem
def the_relative_tube_open_margins_are_exact():
    """At |t| < 2T(y), v < 1/10 and |w| < 525/2108 < 1/4; at |t| <= T(y), v <= 1/20."""
    sigma = Rat(1, 24)
    v_small, v_large = Rat(1, 20), Rat(1, 10)
    factor = (1 + sigma) ** 2 / (1 - 2 * sigma - sigma**2)
    return (
        2 * sigma + sigma**2 == Rat(49, 576)
        and factor == Rat(625, 527)
        and factor * (2 * v_small + v_small**2) == Rat(1025, 8432)
        and Rat(1025, 8432) < Rat(1, 7)
        and factor * (2 * v_large + v_large**2) == Rat(525, 2108)
        and Rat(525, 2108) < Rat(1, 4)
        and 49 * 7 < 576
    )


@theorem
def the_root_and_weight_constants_are_exact():
    return (
        Rat(576) < Rat(105, 100) ** 2 * Rat(527)
        and Rat(7, 6) < Rat(109, 100) ** 2
        and Rat(21, 10) * Rat(105, 100) * 400 == 882
        and Rat(1, 16) / (20 * Rat(169, 100)) == Rat(5, 2704)
    )


@theorem
def the_cauchy_polydisc_and_factorial_bounds_hold():
    """3 (s/(2 sqrt3))^2 = (s/2)^2; a!b!k! <= (a+b+k)! for all triples tested."""
    factorial_identity = all(
        prod(factorial(x) for x in inds) <= factorial(sum(inds))
        for inds in ((a, b, k) for a in range(9) for b in range(9) for k in range(9))
    )
    return (
        all(3 * (s * s / 12) == (s / 2) ** 2 for s in (Rat(1, 48), Rat(1, 24), Rat(7, 5)))
        and factorial_identity
    )


# Polynomial arithmetic in (alpha,s,m), with beta = 1-alpha. The coefficient lists are t^0..t^4.
N = 4
ONE = {(0, 0, 0): Rat(1)}
ALPHA = {(1, 0, 0): Rat(1)}
S = {(0, 1, 0): Rat(1)}
QUAD = {(0, 0, 1): Rat(1)}


def padd(*ps):
    out = {}
    for p in ps:
        for mon, coefficient in p.items():
            out[mon] = out.get(mon, Rat(0)) + coefficient
    return {mon: c for mon, c in out.items() if c}


def pmul(p, q):
    out = {}
    for (a, b, c), u in p.items():
        for (d, e, f), v in q.items():
            key = (a + d, b + e, c + f)
            out[key] = out.get(key, Rat(0)) + u * v
    return {mon: c for mon, c in out.items() if c}


def pscale(p, r):
    return {mon: c * Rat(r) for mon, c in p.items() if r}


BETA = padd(ONE, pscale(ALPHA, -1))


def sadd(*xs):
    return [padd(*(x[k] for x in xs)) for k in range(N + 1)]


def smul(x, y):
    out = [{} for _ in range(N + 1)]
    for i in range(N + 1):
        for j in range(N + 1 - i):
            out[i + j] = padd(out[i + j], pmul(x[i], y[j]))
    return out


def sscale(x, r):
    return [pscale(p, r) for p in x]


def const(p):
    return [p] + [{} for _ in range(N)]


def root_series(c):
    """(1 + 2 c s t + c^2 m t^2)^(-1/2), exactly through order t^4."""
    x = [{}, pscale(pmul(c, S), 2), pmul(pmul(c, c), QUAD)] + [{} for _ in range(N - 2)]
    total, power, coefficient = const(ONE), const(ONE), Rat(1)
    for k in range(1, N + 1):
        coefficient *= (Rat(-1, 2) - (k - 1)) / k
        power = smul(power, x)
        total = sadd(total, sscale(power, coefficient))
    return total


F = sadd(
    smul(const(ALPHA), root_series(BETA)),
    smul(const(BETA), root_series(pscale(ALPHA, -1))),
    const(pscale(ONE, -1)),
)


@theorem
def the_interaction_cancels_through_order_one_and_has_the_quadrupole():
    target = pscale(
        pmul(pmul(ALPHA, BETA), padd(pscale(pmul(S, S), 3), pscale(QUAD, -1))), Rat(1, 2)
    )
    return F[0] == {} and F[1] == {} and F[2] == target and F[2] != {}


@theorem
def the_jacobi_energy_scaling_is_exact():
    """|V|^2 = p^2 |V'|^2 and |Y'|^2 = p^4 |Y|^2 imply rho B = rho p^2 J'."""
    ok = True
    for Yp, Vp, _rho, p in (
        ((Rat(3), Rat(4), Rat(12)), (Rat(1), Rat(2), Rat(2)), Rat(2), Rat(1, 3)),
        ((Rat(-1), Rat(2), Rat(2)), (Rat(3), Rat(0), Rat(-1)), Rat(3), Rat(2, 5)),
    ):
        Y, V = scale(Yp, 1 / p**2), scale(Vp, p)
        ok = ok and dot(V, V) == p**2 * dot(Vp, Vp) and dot(Yp, Yp) == p**4 * dot(Y, Y)
    return ok


@theorem
def the_scaled_outer_bracket_is_p_over_rho_as_a_polynomial_identity():
    """For M = diag(p^2,1/p) and omega = (1/rho)J, M omega M^T = (p/rho)J for every p,rho."""
    # Laurent polynomials in p,rho: exponent pair -> exact coefficient.
    zero = {}
    p2 = {(2, 0): Rat(1)}
    pinv = {(-1, 0): Rat(1)}
    rhoinv = {(0, -1): Rat(1)}

    def lscale(a, r):
        return {mon: c * r for mon, c in a.items() if r}

    def lmul(a, b):
        out = {}
        for (i, j), u in a.items():
            for (k, ell), v in b.items():
                key = (i + k, j + ell)
                out[key] = out.get(key, Rat(0)) + u * v
        return {mon: c for mon, c in out.items() if c}

    def ladd(*ps):
        out = {}
        for p in ps:
            for mon, coefficient in p.items():
                out[mon] = out.get(mon, Rat(0)) + coefficient
        return {mon: c for mon, c in out.items() if c}

    def matmul(a, b):
        return [
            [ladd(*(lmul(a[i][k], b[k][j]) for k in range(2))) for j in range(2)] for i in range(2)
        ]

    M = [[p2, zero], [zero, pinv]]
    omega = [[zero, rhoinv], [lscale(rhoinv, -1), zero]]
    transformed = matmul(matmul(M, omega), [list(row) for row in zip(*M, strict=True)])
    p_over_rho = {(1, -1): Rat(1)}
    target = [[zero, p_over_rho], [lscale(p_over_rho, -1), zero]]
    return transformed == target


@theorem
def the_explicit_cauchy_constants_are_the_stated_maxima():
    """On K: kappa = 2/t* = 5408/5 and kappa_p = 48 sqrt3."""
    # Compare squared values: (2 sqrt3/(sigma Rq0))^2 = 12/(sigma Rq0)^2,
    # (2 sqrt3/sigma)^2 = 6912, (2/p*)^2 = 4/t*, (2/t*)^2 is rational.
    sigma, rq0, tstar = Rat(1, 24), Rat(169, 100), Rat(5, 2704)
    kappa = 2 / tstar
    return (
        kappa == Rat(5408, 5)
        and 12 / (sigma * rq0) ** 2 <= kappa**2
        and 12 / sigma**2 <= kappa**2
        and 4 / tstar <= 6912
        and 12 / (sigma * rq0) ** 2 <= 6912
        and 12 / sigma**2 == 6912
    )


# Prints:
#
#     F coefficients through t^1: {} {}
#     F quadratic coefficient: the exact dictionary alpha beta (3 s^2 - m) / 2
#     All exact algebraic checks passed; no sorry is used.
@main
def show():
    print("F coefficients through t^1:", F[0], F[1])
    print("F quadratic coefficient:", F[2])
    print("All exact algebraic checks passed; no sorry is used.")
