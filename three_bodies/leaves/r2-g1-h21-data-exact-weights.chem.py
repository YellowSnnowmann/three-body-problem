"""G1-H21 round 2: the interaction Psi of note 95 has weight 6 in scaled outer variables, shown in closed form.

What this program checks, in exact rational arithmetic (no floats):

  * the scaling identity p^4 |Y + c q|^2 = Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q  (t = p^2, Y = Y'/p^2),
    at rational points, and that it is a polynomial identity in the entries (the degree is two);
  * the scaling of the outer energy, rho B = rho p^2 J', and the two components of the field of
    rho B in the scaled variables (size p^3), at a point with rational norms (a Pythagorean point);
  * the cancellation. With f_c(t) = (1 + 2 c s t + c^2 m t^2)^(-1/2), s = Y'.q / Y'.Y', m = q.q / Y'.Y',
    the series of F = alpha f_beta + beta f_(-alpha) - 1 has t^0 and t^1 coefficients zero as POLYNOMIALS
    in (alpha, s, m) (with beta = 1 - alpha), and the t^2 coefficient is alpha beta (3 s^2 - m) / 2.

What it does not check, and names by sorry: the domain geometry and the principal branch on the complex
tube, the maximum principle (Schwarz) step that gives F = t^2 G with G bounded, the Cauchy estimates for
the derivatives, and the identification of the real Psi with p^2 (Y'.Y')^(-1/2) F. These are hand proofs in
r2-g1-h21-data-exact-weights.md. No outside source is used.

A polynomial is a dict {(i, j, k): Fraction} meaning coefficient * alpha^i s^j m^k. A series in t is a
list of polynomials, order 0 to N.
"""

from fractions import Fraction as Rat

from chemlean import *

N = 3  # keep t^0 .. t^3


def padd(*ps):
    out = {}
    for p in ps:
        for mon, c in p.items():
            out[mon] = out.get(mon, Rat(0)) + c
    return {mon: c for mon, c in out.items() if c != 0}


def pmul(p, q):
    out = {}
    for (a, b, c), u in p.items():
        for (d, e, f), v in q.items():
            key = (a + d, b + e, c + f)
            out[key] = out.get(key, Rat(0)) + u * v
    return {mon: c for mon, c in out.items() if c != 0}


def pscale(p, r):
    return {mon: c * Rat(r) for mon, c in p.items() if Rat(r) != 0}


ONE = {(0, 0, 0): Rat(1)}
ALPHA = {(1, 0, 0): Rat(1)}
S = {(0, 1, 0): Rat(1)}
M = {(0, 0, 1): Rat(1)}
BETA = padd(ONE, pscale(ALPHA, -1))  # 1 - alpha


def sadd(*xs):
    return [padd(*[x[k] for x in xs]) for k in range(N + 1)]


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


def f_series(c):
    """(1 + x)^(-1/2) with x = 2 c s t + c^2 m t^2, as a series in t, by the binomial series."""
    x = [{}, pscale(pmul(c, S), 2), pmul(pmul(c, c), M)] + [{} for _ in range(N - 2)]
    total = const(ONE)
    power = const(ONE)
    coef = Rat(1)
    for k in range(1, N + 1):
        coef = coef * (Rat(-1, 2) - (k - 1)) / k  # binomial(-1/2, k)
        power = smul(power, x)
        total = sadd(total, sscale(power, coef))
    return total


alpha_f = smul(const(ALPHA), f_series(BETA))
beta_f = smul(const(BETA), f_series(pscale(ALPHA, -1)))
F = sadd(alpha_f, beta_f, const(pscale(ONE, -1)))


@theorem
def constant_coefficient_cancels():
    return F[0] == {}


@theorem
def linear_coefficient_cancels():
    return F[1] == {}


@theorem
def quadratic_coefficient_is_the_quadrupole():
    target = pscale(pmul(pmul(ALPHA, BETA), padd(pscale(pmul(S, S), 3), pscale(M, -1))), Rat(1, 2))
    return F[2] == target


@theorem
def quadratic_coefficient_is_not_zero():
    return F[2] != {}


# ---- scaling identities at rational points ----


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def vec(u, r):
    return tuple(r * a for a in u)


def vadd(u, v):
    return tuple(a + b for a, b in zip(u, v))


@theorem
def scaled_square_of_distance_is_the_quadratic():
    """p^4 |Y + c q|^2 = Y'.Y' + 2 c t Y'.q + c^2 t^2 q.q with Y = Y'/p^2, t = p^2."""
    ok = True
    pts = [
        ((Rat(3), Rat(4), Rat(12)), (Rat(1, 2), Rat(-1, 3), Rat(2)), Rat(1, 3), Rat(3, 10)),
        ((Rat(-2), Rat(5, 7), Rat(1)), (Rat(5), Rat(0), Rat(-1, 4)), Rat(2, 5), Rat(-7, 10)),
        ((Rat(1), Rat(1), Rat(1)), (Rat(1, 9), Rat(2), Rat(3)), Rat(1, 7), Rat(1, 1)),
    ]
    for yp, q, p, c in pts:
        t = p * p
        Y = vec(yp, 1 / t)
        lhs = p**4 * dot(vadd(Y, vec(q, c)), vadd(Y, vec(q, c)))
        rhs = dot(yp, yp) + 2 * c * t * dot(yp, q) + c * c * t * t * dot(q, q)
        ok = ok and lhs == rhs
    return ok


@theorem
def outer_energy_has_weight_two_and_field_weight_three():
    """At Y' = (3, 4, 12) (|Y'| = 13), V' = (1, 2, 2), rho = 2, K = 5, p = 1/3: rho B = rho p^2 J', and the
    components of the field {., rho B} with {Y, V} = 1/rho are p^3 dJ'/dV' and -p^3 dJ'/dY' in (Y', V')."""
    Yp = (Rat(3), Rat(4), Rat(12))
    Vp = (Rat(1), Rat(2), Rat(2))
    nY = Rat(13)
    rho, K, p = Rat(2), Rat(5), Rat(1, 3)
    Y = vec(Yp, 1 / p**2)
    V = vec(Vp, p)
    nYorig = nY / p**2  # |Y| = |Y'|/p^2, positive root
    B = dot(V, V) / 2 - K / nYorig
    Jp = dot(Vp, Vp) / 2 - K / nY
    energy = rho * B == rho * p**2 * Jp
    # field: Ydot = (1/rho) d(rho B)/dV = V ; Vdot = -(1/rho) d(rho B)/dY = -K Y / |Y|^3
    Ydot = V
    Vdot = vec(Y, -K / nYorig**3)
    Ypdot = vec(Ydot, p**2)  # Y' = p^2 Y
    Vpdot = vec(Vdot, 1 / p)  # V' = V / p
    dJ_dV = Vp
    dJ_dY = vec(Yp, K / nY**3)
    field = Ypdot == vec(dJ_dV, p**3) and Vpdot == vec(dJ_dY, -(p**3))
    return energy and field


@theorem
def the_analytic_estimates_on_the_complex_tube():
    return (
        sorry(
            "domain geometry: on the complex tube |Y'.Y' - |y|^2| <= |y|^2/8, so Re(Y'.Y') > 0 and the "
            "principal branch is holomorphic; |w_c| <= 1/7 for |t| <= t*"
        )
        and sorry(
            "maximum principle: F holomorphic on |t| <= t*, F(0) = F'(0) = 0, |F| <= 2.1, so F = t^2 G "
            "with |G| <= 2.1 / t*^2"
        )
        and sorry(
            "Cauchy estimates for the first derivatives of psi = lambda (Y'.Y')^(-1/2) G on the smaller tube"
        )
        and sorry(
            "for real p > 0 the holomorphic formula agrees with the real Psi of note 95 "
            "(the principal root is the positive root at real points)"
        )
    )


@main
def show():
    print("t^0 coefficient of F:", F[0])
    print("t^1 coefficient of F:", F[1])
    print("t^2 coefficient of F has", len(F[2]), "monomials: alpha beta (3 s^2 - m) / 2")
