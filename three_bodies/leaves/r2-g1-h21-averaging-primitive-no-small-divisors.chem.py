"""G1-H21 averaging primitive: the algebra of A and chi on a toy in exact arithmetic.

What this program checks. A toy with the shape of note 183 section 1: an inner angle lam with action I,
H0 = -1/(2 I^2) (so omega = dH0/dI = I^-3 and 1/omega = I^3), outer variables y, eta, and the bracket
{f, g} = f_lam g_I - f_I g_lam + f_y g_eta - f_eta g_y (the convention of note 52 and of the h21 toy:
{lam, I} = 1, so the flow g_s of X_I shifts lam by s and d/ds (F o g_s) = {F, I} o g_s). A function is
a dict {(k, i, a, b): (re, im)} meaning c exp(i k lam) I^i y^a eta^b, i may be negative. On such a function

  A F      = the k = 0 part              (the circle mean, exact),
  chi(F)   = I^3 * sum_{k != 0} F_k / (i k)   (the Fourier form of (1/omega)(1/2pi) int (s - pi) F o g_s ds).

Checked in exact Gaussian rationals, on a family of test functions:
  * {H0, chi F} = -(F - A F)  (the homological equation; sign fixed by this convention);
  * the divisor of mode k is i k omega with |k| >= 1, nothing else appears;
  * A chi F = 0, A A F = A F, {I, A F} = 0, A F is invariant under the shift of lam;
  * {A F, rho B} = A {F, rho B} and A {rho B, G} = 0 when A G = 0 (B = eta^2/2 + y^2 here);
  * the integral formula: (1/2pi) int_0^{2pi} (s - pi) e^{iks} ds = 1/(ik), by the exact antiderivative.

What it does not check, and names by sorry: that the real Kepler flow has the properties used (the
previous lemma, not present as a file), the sup bounds, differentiation under the integral, rotation
invariance and parameter dependence. These are in the markdown.
"""

from fractions import Fraction as Rat

from chemlean import *

ZERO = (Rat(0), Rat(0))


def cadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def cmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def cscale(u, s):
    return (u[0] * s, u[1] * s)


def cdiv_ik(u, k):
    """u / (i k) = -i u / k."""
    return (u[1] / k, -u[0] / k)


def padd(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = cadd(out.get(m, ZERO), c)
    return {m: c for m, c in out.items() if c != ZERO}


def pscale(p, s):
    return {m: cscale(c, Rat(s)) for m, c in p.items() if Rat(s) != 0}


def d_lam(p):
    return {m: cmul((Rat(0), Rat(m[0])), c) for m, c in p.items() if m[0]}


def d_var(p, pos):
    out = {}
    for m, c in p.items():
        n = m[pos]
        if n:
            mm = list(m)
            mm[pos] -= 1
            out[tuple(mm)] = cadd(out.get(tuple(mm), ZERO), cscale(c, Rat(n)))
    return {m: c for m, c in out.items() if c != ZERO}


def pmul(p, q):
    out = {}
    for (k1, i1, a1, b1), c1 in p.items():
        for (k2, i2, a2, b2), c2 in q.items():
            m = (k1 + k2, i1 + i2, a1 + a2, b1 + b2)
            out[m] = cadd(out.get(m, ZERO), cmul(c1, c2))
    return {m: c for m, c in out.items() if c != ZERO}


def br(f, g):
    """{f, g} = f_lam g_I - f_I g_lam + f_y g_eta - f_eta g_y."""
    return padd(
        pmul(d_lam(f), d_var(g, 1)),
        pscale(pmul(d_var(f, 1), d_lam(g)), -1),
        pmul(d_var(f, 2), d_var(g, 3)),
        pscale(pmul(d_var(f, 3), d_var(g, 2)), -1),
    )


def avg(p):
    return {m: c for m, c in p.items() if m[0] == 0}


def chi(p):
    """(1/omega) * primitive of the oscillatory part: I^3 * sum F_k / (i k)."""
    return {
        (k, i + 3, a, b): cdiv_ik(c, k) for (k, i, a, b), c in p.items() if k != 0
    }


def one(k, i, a, b, re=1, im=0):
    return {(k, i, a, b): (Rat(re), Rat(im))}


H0 = {(0, -2, 0, 0): (Rat(-1, 2), Rat(0))}
OMEGA = {(0, -3, 0, 0): (Rat(1), Rat(0))}
INV_OMEGA = {(0, 3, 0, 0): (Rat(1), Rat(0))}
ACTION = {(0, 1, 0, 0): (Rat(1), Rat(0))}
RB = {(0, 0, 0, 2): (Rat(1, 2), Rat(0)), (0, 0, 2, 0): (Rat(1), Rat(0))}

TESTS = [
    padd(one(0, 0, 1, 0), one(1, -2, 0, 1, 2, 3), one(-1, 1, 2, 0, 1, -1)),
    padd(one(2, 0, 1, 1), one(-2, -1, 0, 0, 5, 0), one(0, 2, 1, 1, 7, 2), one(3, 4, 0, 2)),
    padd(one(1, 0, 0, 0), one(-3, -5, 3, 1, 1, 1), one(0, 0, 0, 0, 4, 0)),
    padd(one(-1, 2, 1, 2, 3, -2), one(1, 2, 1, 2, 3, 2)),
]
ZERO_MEAN = [chi(f) for f in TESTS]


@theorem
def omega_is_the_derivative_of_h0():
    """omega = dH0/dI = I^-3 and 1/omega = I^3, so 1/omega is a polynomial: no division by omega occurs."""
    return d_var(H0, 1) == OMEGA and pmul(OMEGA, INV_OMEGA) == {(0, 0, 0, 0): (Rat(1), Rat(0))}


@theorem
def the_homological_equation_holds_with_no_small_divisor():
    """{H0, chi F} = -(F - A F): the sign for the convention {lam, I} = 1."""
    return all(
        br(H0, chi(f)) == pscale(padd(f, pscale(avg(f), -1)), -1) for f in TESTS
    )


@theorem
def mode_k_is_divided_by_i_k_omega_with_k_nonzero():
    """On a single mode e^{ik lam} h, {H0, G} = -i k omega G, so chi divides by i k omega, |k| >= 1."""
    for k in [-5, -3, -2, -1, 1, 2, 3, 7]:
        f = one(k, 0, 1, 1, 3, -2)
        g = chi(f)
        if br(H0, g) != pscale(f, -1):
            return False
        # {H0, g} = -omega d_lam g = -i k omega g
        if br(H0, g) != pscale(pmul(OMEGA, d_lam(g)), -1):
            return False
    return True


@theorem
def the_primitive_has_no_mean_and_the_mean_is_invariant():
    """A chi F = 0, A A F = A F, {I, A F} = 0 (I is an exact first integral of any A F)."""
    return all(
        avg(chi(f)) == {}
        and avg(avg(f)) == avg(f)
        and br(ACTION, avg(f)) == {}
        and d_lam(avg(f)) == {}
        for f in TESTS
    )


@theorem
def averaging_commutes_with_the_outer_bracket_and_kills_the_bracket_of_a_zero_mean():
    """{A F, rho B} = A {F, rho B}; A {rho B, G} = 0 if A G = 0."""
    return all(br(avg(f), RB) == avg(br(f, RB)) for f in TESTS) and all(
        avg(br(RB, g)) == {} for g in ZERO_MEAN
    )


@theorem
def the_integral_form_of_chi_has_the_right_coefficient():
    """(1/2pi) int_0^{2pi} (s - pi) e^{iks} ds = 1/(ik), k != 0 integer.

    Antiderivative of (s - pi) e^{iks} is e^{iks} ((s - pi)/(ik) + 1/k^2). As a pair (coefficient of
    pi, constant) with e^{2 pi i k} = 1, the value at 2 pi minus the value at 0 is
    (pi/(ik) + 1/k^2) - (-pi/(ik) + 1/k^2) = 2 pi/(ik). Dividing by 2 pi gives 1/(ik).
    """
    for k in range(1, 9):
        for kk in (k, -k):
            upper = (cdiv_ik((Rat(1), Rat(0)), kk), (Rat(1, kk * kk), Rat(0)))  # pi-coef, const at s = 2 pi
            lower = (cdiv_ik((Rat(-1), Rat(0)), kk), (Rat(1, kk * kk), Rat(0)))  # at s = 0
            diff_pi = (upper[0][0] - lower[0][0], upper[0][1] - lower[0][1])
            diff_const = (upper[1][0] - lower[1][0], upper[1][1] - lower[1][1])
            # (diff_pi * pi + diff_const) / (2 pi) must equal 1/(i k): no constant, pi-coef / 2 = 1/(ik)
            if diff_const != ZERO:
                return False
            if (diff_pi[0] / 2, diff_pi[1] / 2) != cdiv_ik((Rat(1), Rat(0)), kk):
                return False
    return True


@theorem
def analytic_estimates_and_hypotheses():
    """The parts a program here does not show."""
    return (
        sorry(
            "hypotheses P1 to P6 on the Kepler circle action g_s on the tube (previous lemma, no file "
            "in leaves/): invariant tube, holomorphic and jointly continuous in (s, z), symplectic, "
            "2 pi periodic, preserves I, identity on outer variables, commutes with rotation, "
            "Dg_s and the generating field bounded"
        )
        and sorry(
            "holomorphy of the s-integral and differentiation under it (Morera, Fubini, Cauchy), the sup "
            "bounds (pi/(2 omega0)) and the Poincare bound sup|F| <= pi m sup|F|' for A F = 0, the "
            "derivative bounds, SO(3) invariance and holomorphic dependence on p"
        )
    )
