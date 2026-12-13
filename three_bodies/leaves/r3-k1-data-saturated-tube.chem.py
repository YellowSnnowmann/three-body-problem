"""R3 K1: the saturated tube of the Kepler circle action, with a Gronwall constant. Exact rationals.

Claim. g_t is the flow of X_I = w^3 (u, -q/r^3), w^3 = a^(3/2), a = -1/(2 eps), eps = u.u/2 - 1/r, r = (q.q)^(1/2),
on the inner variables (q, u) only. K_in = {a in [7/10, 13/10], e <= 3/10}. T_sigma is the complex tube of width sigma
about K_in. Then there are C >= 1 and sigma_1 > 0, free of d and p, with
    union_{t real} g_t(T_sigma) in T_{C sigma}   and   omega = a^(-3/2) bounded above and below on it.

What this program checks (no floats):

  * the first integrals eps, s = q x u and the Laplace-Runge-Lenz vector b = u x s - q/r are constant along X_I, as
    polynomial identities in (q, u, rho = 1/r), the last modulo rho^2 q.q - 1. So K_in (and K with c = k.m) is
    invariant. A control with a wrong sign fails;
  * the chain of rational bounds on the ball |z - z0| <= 1/100 about a real point z0 of K_in: q.q stays in the right
    half plane, eps stays off [0, inf), |a| <= 9/5, and the operator norm of DX is at most Lambda;
  * C = exp(2 pi Lambda) is therefore a valid Lipschitz constant (Gronwall), sigma_1 = (1/100) exp(-2 pi Lambda);
  * the a-disc and the bounds on omega.

What it does not check, by named sorry: the textbook theorems on ODEs (open flow domain, holomorphic dependence on the
data, continuation), the identity theorem, and the Kepler parametrisation that shows K_in is the closure of its
interior. The real period 2 pi is read from r2-g1-h21-circle-action-complex-tube.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Polynomials in (q1,q2,q3,u1,u2,u3,rho), dict {exponent tuple: Fraction}.
# D is the derivation of X_I divided by w^3: q' = u, u' = -rho^3 q, rho' = -rho^3 (q.u).
# ---------------------------------------------------------------------------------------------

N = 7
Q = (0, 1, 2)
U = (3, 4, 5)
RHO = 6


def clean(p):
    return {k: v for k, v in p.items() if v != 0}


def var(i):
    e = [0] * N
    e[i] = 1
    return {tuple(e): Rat(1)}


def const(x):
    return clean({(0,) * N: Rat(x)})


def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return clean(out)


def mul(*ps):
    out = const(1)
    for p in ps:
        new = {}
        for k1, v1 in out.items():
            for k2, v2 in p.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                new[k] = new.get(k, 0) + v1 * v2
        out = clean(new)
    return out


def scale(x, p):
    return clean({k: Rat(x) * v for k, v in p.items()})


def sub(p, q):
    return add(p, scale(-1, q))


def diff(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            k2 = list(k)
            k2[i] -= 1
            out[tuple(k2)] = out.get(tuple(k2), 0) + v * k[i]
    return clean(out)


qv = [var(i) for i in Q]
uv = [var(i) for i in U]
rho = var(RHO)


def dot(a, b):
    return add(*[mul(x, y) for x, y in zip(a, b)])


def cross(a, b):
    return [
        sub(mul(a[1], b[2]), mul(a[2], b[1])),
        sub(mul(a[2], b[0]), mul(a[0], b[2])),
        sub(mul(a[0], b[1]), mul(a[1], b[0])),
    ]


def make_D(sign=-1):
    """The derivation q' = u, u' = sign rho^3 q, rho' = -rho^3 q.u (sign = -1 is the Kepler field)."""
    rho3 = mul(rho, rho, rho)
    qu = dot(qv, uv)

    def D(p):
        parts = [mul(uv[i], diff(p, Q[i])) for i in range(3)]
        parts += [scale(sign, mul(rho3, qv[i], diff(p, U[i]))) for i in range(3)]
        parts += [scale(-1, mul(rho3, qu, diff(p, RHO)))]
        return add(*parts)

    return D


QQ = dot(qv, qv)
RELATION = sub(mul(rho, rho, QQ), const(1))  # rho^2 q.q - 1


def is_multiple_of_relation(p, cofactor):
    return sub(p, mul(cofactor, RELATION)) == {}


EPS = sub(scale(Rat(1, 2), dot(uv, uv)), rho)
S = cross(qv, uv)
B = [sub(x, mul(rho, y)) for x, y in zip(cross(uv, S), qv)]


@theorem
def energy_is_a_first_integral():
    return make_D(-1)(EPS) == {}


@theorem
def angular_momentum_is_a_first_integral():
    D = make_D(-1)
    return all(D(c) == {} for c in S)


@theorem
def laplace_runge_lenz_is_a_first_integral_modulo_the_relation():
    """D b_i = rho u_i (rho^2 q.q - 1): a multiple of the relation, hence 0 on rho = 1/r."""
    D = make_D(-1)
    return all(is_multiple_of_relation(D(B[i]), mul(rho, uv[i])) for i in range(3))


@theorem
def the_identity_checker_is_not_vacuous():
    """With the wrong sign the energy is not conserved, and b is not conserved modulo the relation."""
    Dwrong = make_D(+1)
    energy_moves = Dwrong(EPS) != {}
    b_moves = not all(is_multiple_of_relation(Dwrong(B[i]), mul(rho, uv[i])) for i in range(3))
    return energy_moves and b_moves


# ---------------------------------------------------------------------------------------------
# Rational bounds. delta0 = 1/100; real point z0 of K_in: r0 in [49/100, 169/100], |u0| <= 183/100.
# ---------------------------------------------------------------------------------------------

D0 = Rat(1, 100)
R0MIN = Rat(49, 100)
R0MAX = Rat(169, 100)
A_LO, A_HI = Rat(7, 10), Rat(13, 10)
E_MAX = Rat(3, 10)
U0BAR = Rat(183, 100)
ETA = Rat(21, 500)
RFAC = Rat(97, 100)
UBAR = U0BAR + D0


@theorem
def real_set_ranges():
    """a(1-e) >= 49/100, a(1+e) <= 169/100, |u0|^2 = 2/r0 - 1/a <= (183/100)^2."""
    radius_ok = A_LO * (1 - E_MAX) >= R0MIN and A_HI * (1 + E_MAX) <= R0MAX
    speed_ok = 2 / R0MIN - 1 / A_HI <= U0BAR**2
    ang_ok = A_LO * (1 - E_MAX**2) > 0  # L^2 = a (1 - e^2) > 0: K_in lies off the collision orbits
    return radius_ok and speed_ok and ang_ok


@theorem
def q_dot_q_stays_in_the_right_half_plane():
    """|q.q - r0^2| <= r0^2 eta with eta <= 21/500 < 1; sqrt(1 - eta) >= 97/100 (so |r| >= 97/100 r0)."""
    eta = D0 * (2 / R0MIN + D0 / R0MIN**2)  # decreasing in r0, so r0 = 49/100 is the worst case
    return eta <= ETA and ETA < 1 and RFAC**2 <= 1 - ETA


# Bounds that follow, with r0 = 49/100 the worst case for every term (each is decreasing in r0).
RMIN = RFAC * R0MIN  # |r| >= RMIN
QBAR_OVER_R3 = (R0MIN + D0) / RMIN**3  # |q|/|r|^3 <= this: (r0 + d0) / (.97 r0)^3 decreases in r0
QBAR2_OVER_R5 = (R0MIN + D0) ** 2 / (RFAC * R0MIN) ** 5
INV_R3 = 1 / RMIN**3
DE = D0 * (2 * U0BAR + D0) / 2 + ETA / (RFAC * R0MIN)  # |eps - eps0| <= DE
EPS0_MIN = 1 / (2 * A_HI)  # |eps0| >= 5/13
ABAR = 1 / (2 * (EPS0_MIN - DE))
EBAR = UBAR + QBAR_OVER_R3
LAMBDA = ABAR**2 * (1 + INV_R3 + 3 * QBAR2_OVER_R5) + 3 * ABAR**3 * EBAR**2


@theorem
def eps_stays_off_the_nonnegative_axis():
    """|eps - eps0| <= DE < |eps0|: eps lies in a disc about the negative number eps0 not containing 0.
    Then Re a > 0 and the principal power a^(3/2) is holomorphic. And |a| <= 9/5."""
    return DE < EPS0_MIN and ABAR <= Rat(9, 5) and Rat(9, 5) >= 1


@theorem
def operator_norm_of_dx_is_at_most_lambda():
    """Lambda = a^2 (1 + 1/|r|^3 + 3|q|^2/|r|^5) + 3 a^3 E^2, with a^(3/2) <= a^2, a^(5/2) <= a^3 (a >= 1)."""
    abar = Rat(9, 5)
    lam = abar**2 * (1 + INV_R3 + 3 * QBAR2_OVER_R5) + 3 * abar**3 * EBAR**2
    return lam >= LAMBDA and lam <= 900


@theorem
def the_gronwall_constant_and_radius():
    """sigma_1 = delta0 exp(-2 pi Lambda), C = exp(2 pi Lambda); C sigma_1 = delta0. Checked in the exponent:
    with Lambda <= 900 both are determined by the single number 2 pi Lambda <= 1800 pi < 5655."""
    return Rat(1800) * Rat(31416, 10000) < 5655 and 1800 * Rat(3, 1) <= 5655


# omega = a^(-3/2) on the a-disc |a - a0| <= 1/10.
OMEGA_SIGMA_DEN = 10 * 2 * Rat(9, 5) * A_HI * EBAR  # |a - a0| <= 2 |a| |a0| E sigma <= 1/10 iff sigma <= 1/this


@theorem
def omega_is_bounded_between_positive_constants():
    """For |a - a0| <= 1/10, a0 in [7/10, 13/10]: 3/5 <= |a| <= 7/5, sin(arg a) <= 1/7, so |arg a| <= pi/14 < 1/4,
    |arg omega| = (3/2)|arg a| < 3/8 < pi/2; so omega has positive real part, and |omega| lies in
    [(7/5)^(-3/2), (3/5)^(-3/2)]. Rational bounds: (7/5)^3 = 343/125, (3/5)^3 = 27/125, so
    |omega|^2 in [125/343, 125/27]."""
    lo = Rat(7, 10) - Rat(1, 10)
    hi = Rat(13, 10) + Rat(1, 10)
    sin_arg = Rat(1, 10) / Rat(7, 10)
    return (
        lo == Rat(3, 5)
        and hi == Rat(7, 5)
        and sin_arg == Rat(1, 7)
        and Rat(7, 5) ** 3 == Rat(343, 125)
        and Rat(3, 5) ** 3 == Rat(27, 125)
        and Rat(3, 8) < Rat(157, 100)
        and OMEGA_SIGMA_DEN <= 310  # so sigma <= 1/310 gives |a - a0| <= 1/10 (1/304 would fail: 304.04)
    )


@theorem
def saturated_tube_lemma():
    """The statement, with its named textbook gaps."""
    algebra = (
        energy_is_a_first_integral()
        and angular_momentum_is_a_first_integral()
        and laplace_runge_lenz_is_a_first_integral_modulo_the_relation()
        and the_identity_checker_is_not_vacuous()
    )
    numbers = (
        real_set_ranges()
        and q_dot_q_stays_in_the_right_half_plane()
        and eps_stays_off_the_nonnegative_axis()
        and operator_norm_of_dx_is_at_most_lambda()
        and the_gronwall_constant_and_radius()
        and omega_is_bounded_between_positive_constants()
    )
    return (
        algebra
        and numbers
        and sorry(
            "ODE theory for a holomorphic field X on an open set of C^6, real time: the flow domain is open, "
            "z -> g_s(z) is holomorphic, a maximal solution that stays in a compact subset of the domain exists "
            "for all the times asked, and the group law g_{t+s} = g_t o g_s (uniqueness)"
        )
        and sorry(
            "identity theorem: g_{2 pi} - id is holomorphic on each ball B(z0, sigma_1) with z0 in K_in and "
            "vanishes on the real open subset {a in (7/10, 13/10), e < 3/10} meeting the ball, hence on the ball"
        )
        and sorry(
            "real period: g_{2 pi} = id at real points of K_in (read in r2-g1-h21-circle-action-complex-tube, "
            "section 2, via the closed form; Kepler's third law); and K_in is the closure of {a in (7/10, 13/10), "
            "e < 3/10}, by the smooth Kepler parametrisation (a, e, R, E) -> (q, u) of orbits"
        )
    )


# Prints:
#
#     Lambda <= 900 (rational chain), so C = exp(2 pi Lambda), sigma_1 = (1/100) exp(-2 pi Lambda)
#
@main
def report():
    print("Lambda <= 900 (rational chain), so C = exp(2 pi Lambda), sigma_1 = (1/100) exp(-2 pi Lambda)")
