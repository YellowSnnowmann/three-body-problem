"""Lemma m1o-equal-mass-octupole-vanishing: equal inner masses kill the R^-4 and R^-6 torque terms.

Joined by reading (no program checks these; see the .md file, section 0):
- (2026-12-17) the brackets of section 5 are the ones the averaged rates use: `kepler_bracket` is
  the canonical bracket in q and u (u is the momentum of a unit reduced mass), written with
  totum's `change` for each partial derivative, and the semi-axis a of the orbit through a state
  is the one the vis-viva law m |q| = a (2 m - |q| |u|^2) gives. That the averaged rates are
  -{s, g} and -{A, g} (Hamilton's equations for H = H_Kepler - W, and the chain rule of brackets)
  is read; it is checked only at the exact samples;
- the tide on the relative vector is the difference of the outer field at the two offsets from the
  inner centre of mass, and s' = q x (tide) because the pair's own force is central;
- the expansion of 1/|R N - x| in Legendre polynomials (here only the coefficients c_l are checked);
- the Kepler time mean is the mean over the mean anomaly, written with the eccentric anomaly
  (dM = (1 - e cos E) dE) and u dt = dq; the circle averages of cos^i sin^j are Wallis numbers
  (this file uses the closed form);
- Bernstein's inequality for the remainder constant (the .md, section 5), not checked here.

What is shown: exact polynomial identities in e (the mean tensors up to degree 4), the closed
contraction for the hexadecapole torque, exact sample checks of three routes that must agree, and
the Poisson brackets of s and A at every Kepler state (section 5; before 2026-12-17 a join checked
only at the samples). Any step not shown is a named sorry at the end.
"""

from fractions import Fraction as Q
from itertools import permutations, product

from totum import *


class Poly:
    """Exact multivariate polynomial with Fraction coefficients."""

    def __init__(self, d, nv):
        self.nv = nv
        self.d = {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c, nv):
        return Poly({(0,) * nv: Q(c)}, nv)

    @staticmethod
    def var(i, nv):
        k = [0] * nv
        k[i] = 1
        return Poly({tuple(k): Q(1)}, nv)

    def _co(self, o):
        return o if isinstance(o, Poly) else Poly.const(o, self.nv)

    def __add__(self, o):
        o = self._co(o)
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r, self.nv)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()}, self.nv)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        o = self._co(o)
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return Poly(r, self.nv)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = Poly.const(1, self.nv)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return (self - self._co(o)).d == {}

    __hash__ = None

    def diff(self, i):
        r = {}
        for k, v in self.d.items():
            if k[i]:
                kk = list(k)
                kk[i] -= 1
                r[tuple(kk)] = r.get(tuple(kk), 0) + v * k[i]
        return Poly(r, self.nv)

    def at(self, vals):
        tot = Q(0)
        for k, v in self.d.items():
            t = v
            for x, p in zip(vals, k):
                t *= Q(x) ** p
            tot += t
        return tot


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def circle_mean(i, j):
    """(1/2pi) integral of cos^i sin^j: Wallis closed form."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


def avg_cs(p):
    """Average a polynomial in (C, S, ...) over the circle; variables 0 and 1 are C and S."""
    r = {}
    for k, v in p.d.items():
        m = circle_mean(k[0], k[1])
        if m:
            kk = (0, 0) + k[2:]
            r[kk] = r.get(kk, 0) + v * m
    return Poly(r, p.nv)


def vsub(u, v):
    return [a - b for a, b in zip(u, v)]


def vadd(u, v):
    return [a + b for a, b in zip(u, v)]


def vscale(c, u):
    return [c * a for a in u]


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), 0 * u[0])


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def matvec(M, v):
    return [sum((M[i][j] * v[j] for j in range(3)), 0 * v[0]) for i in range(3)]


def trace(M):
    return M[0][0] + M[1][1] + M[2][2]


# --- Section 1. The Legendre coefficients and the torque factors --------------------------

U, W, T = (Poly.var(i, 3) for i in range(3))  # u = q.N, w = |q|^2, t = the series variable


def series_coeff(poly, k):
    """Coefficient of t^k of a polynomial in (u, w, t)."""
    r = {}
    for key, v in poly.d.items():
        if key[2] == k:
            r[(key[0], key[1], 0)] = v
    return Poly(r, 3)


C = {
    0: Poly.const(1, 3),
    1: U,
    2: Q(1, 2) * (3 * U * U - W),
    3: Q(1, 2) * (5 * U * U * U - 3 * U * W),
    4: Q(1, 8) * (35 * U * U * U * U - 30 * U * U * W + 3 * W * W),
}


@theorem
def the_coefficients_c_l_are_those_of_the_generating_function():
    """F = sum c_l t^l satisfies (1 - 2 u t + w t^2) F^2 = 1 through t^4; this fixes c_l from c_0 = 1."""
    F = sum((C[l] * (T**l) for l in range(5)), Poly.const(0, 3))
    G = (1 - 2 * U * T + W * T * T) * F * F - 1
    return all(series_coeff(G, k) == 0 for k in range(5))


@theorem
def the_torque_factors_are_the_u_derivatives():
    """q x grad c_l = (d c_l / d u) q x N, because grad c_l = c_u N + 2 c_w q. Tabulate d/du."""
    d2 = C[2].diff(0) == 3 * U
    d3 = C[3].diff(0) == Q(1, 2) * (15 * U * U - 3 * W)
    d4 = C[4].diff(0) == Q(5, 2) * U * (7 * U * U - 3 * W)
    return d2 and d3 and d4


@theorem
def the_offset_weights_for_equal_masses_vanish_for_even_field_degree():
    """kappa_l = beta^(l-1) - (-alpha)^(l-1) at alpha = beta = 1/2: zero for l odd, else 2^(2-l)."""
    h = Q(1, 2)
    kap = {l: h ** (l - 1) - (-h) ** (l - 1) for l in range(2, 14)}
    zero_odd = all(kap[l] == 0 for l in range(3, 14, 2))
    even = all(kap[l] == Q(4, 2**l) for l in range(2, 14, 2))
    return zero_odd and even and kap[2] == 1 and kap[4] == Q(1, 4)


@theorem
def the_general_offset_weights_are_lambda_and_one_minus_three_nu():
    """With beta = 1 - alpha: kappa_2 = 1, kappa_3 = -lambda, kappa_4 = 1 - 3 nu (nu = alpha beta)."""
    a = unknown("alpha")
    b = 1 - a
    lam = a - b
    nu = a * b
    return (
        show(b - (-a) == 1)
        and show(b**2 - a**2 == -lam)
        and show(b**3 + a**3 == 1 - 3 * nu)
    )


# --- Section 2. Kepler mean tensors up to degree four (a = 1) ------------------------------

Cv, Ev = Poly.var(0, 2), Poly.var(1, 2)  # cos E and e


def mean_moment(i, j):
    """Time mean of x^i y^j over an orbit of semi-axis 1: x = cos E - e, y = eta sin E.

    For even j, y^j = (1 - e^2)^(j/2) (1 - cos^2 E)^(j/2). The time weight is 1 - e cos E.
    For odd j the integrand is odd in E, so the mean is zero.
    """
    if j % 2:
        return Poly.const(0, 2)
    f = Poly.const(1, 2)
    for _ in range(i):
        f = f * (Cv - Ev)
    for _ in range(j // 2):
        f = f * (1 - Ev * Ev) * (1 - Cv * Cv)
    f = f * (1 - Ev * Cv)
    r = {}
    for (kc, ke), v in f.d.items():
        m = circle_mean(kc, 0)
        if m:
            r[(0, ke)] = r.get((0, ke), 0) + v * m
    return Poly(r, 2)


e = Ev
Mx = mean_moment(2, 0)
My = mean_moment(0, 2)
M2_closed = {"x": Q(1, 2) * (1 + 4 * e * e), "y": Q(1, 2) * (1 - e * e)}


@theorem
def the_mean_of_q_and_of_the_second_tensor_are_as_in_note_105():
    """<x> = -3e/2 and <q q> = diag((1 + 4 e^2)/2, (1 - e^2)/2), i.e. 2 M2 = a^2(1-e^2)(Id - s^s^)+5bb."""
    return (
        mean_moment(1, 0) == -Q(3, 2) * e
        and Mx == M2_closed["x"]
        and My == M2_closed["y"]
        and mean_moment(1, 1) == 0
        and Mx == Q(1, 2) * (1 - e * e) + Q(5, 2) * e * e
    )


@theorem
def the_third_tensor_is_five_b_cubed_minus_fifteen_quarters_b_M2():
    """M3 = 5 b^3 - (15/4) b M2 (symmetrised, weight one) in the orbit frame."""
    xxx = mean_moment(3, 0)
    xyy = mean_moment(1, 2)
    f_xxx = 5 * e * e * e - Q(15, 4) * e * Mx
    f_xyy = -Q(15, 4) * Q(1, 3) * e * My
    return xxx == f_xxx and xyy == f_xyy and xxx == -Q(5, 8) * e * (3 + 4 * e * e)


@theorem
def the_fourth_tensor_is_minus_nine_b4_plus_three_bbM2_plus_three_halves_M2M2():
    """M4 = -9 b^4 + 3 sym(bb M2) + (3/2) sym(M2 M2); the three planar components, exact in e.

    sym(bb M2) has xxxx = e^2 Mx, xxyy = e^2 My / 6; sym(M2 M2) has xxxx = Mx^2, xxyy = Mx My / 3,
    yyyy = My^2. The odd components xxxy, xyyy vanish on both sides.
    """
    xxxx = mean_moment(4, 0)
    xxyy = mean_moment(2, 2)
    yyyy = mean_moment(0, 4)
    f_xxxx = -9 * e**4 + 3 * e * e * Mx + Q(3, 2) * Mx * Mx
    f_xxyy = 3 * Q(1, 6) * e * e * My + Q(3, 2) * Q(1, 3) * Mx * My
    f_yyyy = Q(3, 2) * My * My
    odd = mean_moment(3, 1) == 0 and mean_moment(1, 3) == 0
    return xxxx == f_xxxx and xxyy == f_xxyy and yyyy == f_yyyy and odd


# Rational orthonormal orbit frames (p towards pericentre, y, s-hat = p x y) and unit vectors N.
FRAMES = [
    ([Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)]),
    ([Q(2, 3), Q(2, 3), Q(1, 3)], [Q(-2, 3), Q(1, 3), Q(2, 3)]),
    ([Q(1, 3), Q(2, 3), Q(2, 3)], [Q(2, 3), Q(1, 3), Q(-2, 3)]),
]
ELLIPSES = [(Q(0), Q(1)), (Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(4, 5), Q(3, 5)), (Q(8, 17), Q(15, 17))]
NS = [[Q(2, 3), Q(1, 3), Q(2, 3)], [Q(1, 3), Q(2, 3), Q(-2, 3)], [Q(6, 7), Q(3, 7), Q(2, 7)]]


def sym4(T4):
    out = {}
    for idx in product(range(3), repeat=4):
        tot = Q(0)
        for pm in permutations(range(4)):
            tot += T4[tuple(idx[k] for k in pm)]
        out[idx] = Q(1, 24) * tot
    return out


def outer(*vs):
    return {idx: _prod(vs[k][idx[k]] for k in range(len(vs))) for idx in product(range(3), repeat=len(vs))}


def _prod(it):
    r = Q(1)
    for x in it:
        r *= x
    return r


def M2_formula(a, b, s_over_m_ss, ):
    """2 M2 = a^2 (1-e^2) Id - (a/m) s s + 5 b b, with (a/m) s s passed as a matrix."""
    e2 = dot(b, b) / (a * a)
    return [
        [Q(1, 2) * ((a * a * (1 - e2) if i == j else 0) - s_over_m_ss[i][j] + 5 * b[i] * b[j]) for j in range(3)]
        for i in range(3)
    ]


def M4_formula(b, M2):
    bbbb = outer(b, b, b, b)
    bb_M = {idx: b[idx[0]] * b[idx[1]] * M2[idx[2]][idx[3]] for idx in product(range(3), repeat=4)}
    MM = {idx: M2[idx[0]][idx[1]] * M2[idx[2]][idx[3]] for idx in product(range(3), repeat=4)}
    sb, sbm, smm = sym4(bbbb), sym4(bb_M), sym4(MM)
    return {k: -9 * sb[k] + 3 * sbm[k] + Q(3, 2) * smm[k] for k in sb}


def M4_orbit(p, y, e_val):
    """The orbit's own M4 built from its planar moments (a = 1)."""
    mxxxx = mean_moment(4, 0).at([0, e_val])
    mxxyy = mean_moment(2, 2).at([0, e_val])
    myyyy = mean_moment(0, 4).at([0, e_val])
    out = {}
    for idx in product(range(3), repeat=4):
        v = mxxxx * _prod(p[i] for i in idx) + myyyy * _prod(y[i] for i in idx)
        for pair in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
            rest = [i for i in range(4) if i not in pair]
            v += mxxyy * _prod(p[idx[i]] for i in pair) * _prod(y[idx[i]] for i in rest)
        out[idx] = v
    return out


@theorem
def the_tensor_formula_for_M4_holds_in_every_sampled_frame():
    """In 3D, with b = e p, (a/m) s s = (1-e^2) s^ s^, the formula equals the orbit's own tensor."""
    ok = True
    for p, y in FRAMES:
        sh = cross(p, y)
        for ev, _eta in ELLIPSES:
            b = vscale(ev, p)
            ss = [[(1 - ev * ev) * sh[i] * sh[j] for j in range(3)] for i in range(3)]
            M2 = M2_formula(Q(1), b, ss)
            ok = ok and M4_formula(b, M2) == M4_orbit(p, y, ev)
    return ok


@theorem
def the_w_derivatives_of_c_l_are_tabulated_correctly():
    """grad c_l = c_u N + 2 c_w q needs c_w too: c_2w = -1/2, c_4w = (3 w - 15 u^2)/4."""
    return C[2].diff(1) == -Q(1, 2) and C[4].diff(1) == Q(1, 4) * (3 * W - 15 * U * U)


# --- Section 3. The hexadecapole contraction for a generic symmetric M2 --------------------

# variables: b1 b2 b3, M11 M12 M13 M22 M23 M33, N1 N2 N3
NV = 12
bv = [Poly.var(i, NV) for i in range(3)]
Mv = {}
for (i, j), k in (((0, 0), 3), ((0, 1), 4), ((0, 2), 5), ((1, 1), 6), ((1, 2), 7), ((2, 2), 8)):
    Mv[(i, j)] = Mv[(j, i)] = Poly.var(k, NV)
M2g = [[Mv[(i, j)] for j in range(3)] for i in range(3)]
Nv = [Poly.var(9 + i, NV) for i in range(3)]


def hexadecapole_vector_closed(b, M2, N):
    """w(N) = 7 M4(N,N,N,.) - 3 tr M4(N,.), written with b, M2, N only (derivation in the .md)."""
    bN = dot(b, N)
    NMN = dot(N, matvec(M2, N))
    MN = matvec(M2, N)
    Mb = matvec(M2, b)
    bb = dot(b, b)
    trM = trace(M2)
    bMN = dot(b, MN)
    M2N2 = matvec(M2, MN)
    m4nnn = vadd(
        vadd(vscale(-9 * bN**3, b), vscale(Q(3, 2) * (bN * NMN), b)),
        vadd(vscale(Q(3, 2) * bN * bN, MN), vscale(Q(3, 2) * NMN, MN)),
    )
    tr4n = vadd(
        vadd(vscale(-9 * bb * bN, b), vscale(Q(1, 2) * bb, MN)),
        vadd(
            vadd(vscale(Q(1, 2) * bN * trM, b), vscale(bN, Mb)),
            vadd(vscale(bMN, b), vadd(vscale(Q(1, 2) * trM, MN), M2N2)),
        ),
    )
    return vsub(vscale(7, m4nnn), vscale(3, tr4n))


def hexadecapole_vector_brute(b, M2, N):
    """The same vector from the full symmetric tensor, by summing components."""
    bbbb = outer(b, b, b, b)
    bb_M = {idx: b[idx[0]] * b[idx[1]] * M2[idx[2]][idx[3]] for idx in product(range(3), repeat=4)}
    MM = {idx: M2[idx[0]][idx[1]] * M2[idx[2]][idx[3]] for idx in product(range(3), repeat=4)}
    sb, sbm, smm = sym4(bbbb), sym4(bb_M), sym4(MM)
    M4 = {k: -9 * sb[k] + 3 * sbm[k] + Q(3, 2) * smm[k] for k in sb}
    out = []
    for v in range(3):
        a3 = sum((M4[(i, j, k, v)] * N[i] * N[j] * N[k] for i in range(3) for j in range(3) for k in range(3)), 0 * N[0])
        t2 = sum((M4[(i, i, k, v)] * N[k] for i in range(3) for k in range(3)), 0 * N[0])
        out.append(7 * a3 - 3 * t2)
    return out


@theorem
def the_closed_hexadecapole_vector_equals_the_tensor_contraction_for_any_b_and_M2():
    """Polynomial identity in b, M2 (symmetric, generic) and N (not assumed unit)."""
    closed = hexadecapole_vector_closed(bv, M2g, Nv)
    brute = hexadecapole_vector_brute(bv, M2g, Nv)
    return all(closed[i] == brute[i] for i in range(3))


# --- Section 4. Three routes at exact rational samples -------------------------------------
# a = m = 1, so n = 1. Orbit: q = (cos E - e) p + eta sin E y, u = dq/dE (n = 1 and u dt = dq).


def c_parts(l, u, w):
    """(c_l, c_u, c_w) as arithmetic in u, w."""
    if l == 2:
        return Q(1, 2) * (3 * u * u - w), 3 * u, -Q(1, 2) + 0 * u
    if l == 4:
        return (
            Q(1, 8) * (35 * u**4 - 30 * u * u * w + 3 * w * w),
            Q(5, 2) * u * (7 * u * u - 3 * w),
            Q(1, 4) * (3 * w - 15 * u * u),
        )
    raise ValueError(l)


def direct_orbit_means(ev, eta, p, y, N, l):
    """<q x f>, <dA/dt> by averaging exact polynomials over the eccentric anomaly."""
    Cc, Ss = Poly.var(0, 2), Poly.var(1, 2)
    q = [(Cc - ev) * p[i] + eta * Ss * y[i] for i in range(3)]
    qd = [-Ss * p[i] + eta * Cc * y[i] for i in range(3)]
    u = dot(q, N)
    w = dot(q, q)
    _c, cu, cw = c_parts(l, u, w)
    f = vadd(vscale(cu, N), vscale(2 * cw, q))
    wt = 1 - ev * Cc
    torque = [avg_cs(wt * x).at([0, 0]) for x in cross(q, f)]
    fbar = [avg_cs(wt * x).at([0, 0]) for x in f]
    sh = cross(p, y)
    s = vscale(eta, sh)
    t1 = cross(fbar, s)
    qdf = dot(qd, f)
    qdq = dot(qd, q)
    t2 = [avg_cs(q[i] * qdf - f[i] * qdq).at([0, 0]) for i in range(3)]
    return torque, vadd(t1, t2)


# averaged potential g(s, A) as a polynomial in s1 s2 s3 A1 A2 A3 (a = m = 1)
SV = [Poly.var(i, 6) for i in range(3)]
AV = [Poly.var(3 + i, 6) for i in range(3)]


def M2_of(s, A):
    A2 = dot(A, A)
    return [
        [Q(1, 2) * ((1 - A2 if i == j else 0) - s[i] * s[j] + 5 * A[i] * A[j]) for j in range(3)]
        for i in range(3)
    ]


def mean_c(l, s, A, N):
    """<c_l(q.N, |q|^2)> over the orbit, from M2 and b = A, using the closed contractions."""
    M2 = M2_of(s, A)
    b = A
    bN = dot(b, N)
    NMN = dot(N, matvec(M2, N))
    MN = matvec(M2, N)
    Mb = matvec(M2, b)
    bb = dot(b, b)
    trM = trace(M2)
    if l == 2:
        return Q(1, 2) * (3 * NMN - trM)
    # l == 4: (35 M4(N^4) - 30 trM4(N,N) + 3 trtrM4) / 8
    a4 = -9 * bN**4 + 3 * bN * bN * NMN + Q(3, 2) * NMN * NMN
    a2 = (
        -9 * bb * bN * bN
        + Q(1, 2) * (bb * NMN + bN * bN * trM + 4 * bN * dot(b, MN))
        + Q(1, 2) * (trM * NMN + 2 * dot(MN, MN))
    )
    a0 = (
        -9 * bb * bb
        + Q(1, 2) * (2 * bb * trM + 4 * dot(b, Mb))
        + Q(1, 2) * (trM * trM + 2 * sum((M2[i][j] * M2[j][i] for i in range(3) for j in range(3)), 0 * trM))
    )
    return Q(1, 8) * (35 * a4 - 30 * a2 + 3 * a0)


def bracket_rates(ev, eta, p, y, N, l, sigma):
    """ds/dt, dA/dt from the averaged potential: -{s,g} and -{A,g}, {A_i,A_j} = sigma e_ijk s_k."""
    g = mean_c(l, SV, AV, N)
    sh = cross(p, y)
    pt = [eta * x for x in sh] + [ev * x for x in p]
    gs = [g.diff(i).at(pt) for i in range(3)]
    gA = [g.diff(3 + i).at(pt) for i in range(3)]
    s = pt[:3]
    A = pt[3:]
    ds = vscale(-1, vadd(cross(gs, s), cross(gA, A)))
    dA = vscale(-1, vadd(cross(gs, A), vscale(sigma, cross(gA, s))))
    return ds, dA


def hexadecapole_torque_closed(ev, eta, p, y, N):
    """(5/2) w(N) x N, w from the closed contraction, with exact b = e p and M2 of the orbit."""
    sh = cross(p, y)
    b = vscale(ev, p)
    ss = [[(1 - ev * ev) * sh[i] * sh[j] for j in range(3)] for i in range(3)]
    M2 = M2_formula(Q(1), b, ss)
    wv = hexadecapole_vector_closed(b, M2, N)
    return vscale(Q(5, 2), cross(wv, N))


def quadrupole_torque_closed(ev, eta, p, y, N):
    """3 (M2 N) x N, the l = 2 torque of q x grad c_2."""
    sh = cross(p, y)
    b = vscale(ev, p)
    ss = [[(1 - ev * ev) * sh[i] * sh[j] for j in range(3)] for i in range(3)]
    return vscale(3, cross(matvec(M2_formula(Q(1), b, ss), N), N))


def samples():
    for p, y in FRAMES:
        for ev, eta in ELLIPSES:
            for N in NS:
                yield ev, eta, p, y, N


@theorem
def the_direct_orbit_torque_equals_the_closed_mean_torques():
    """Exact orbit average of q x grad c_l equals the closed forms, l = 2 and l = 4, at all samples."""
    ok = True
    for ev, eta, p, y, N in samples():
        t2, _ = direct_orbit_means(ev, eta, p, y, N, 2)
        t4, _ = direct_orbit_means(ev, eta, p, y, N, 4)
        ok = ok and t2 == quadrupole_torque_closed(ev, eta, p, y, N)
        ok = ok and t4 == hexadecapole_torque_closed(ev, eta, p, y, N)
    return ok


@theorem
def the_averaged_potential_gives_the_spin_and_eccentricity_rates_with_sigma_plus_one():
    """-{s,g} and -{A,g} equal the direct orbit averages of q x f and of the LRL rate, l = 2, 4.

    The brackets are {s_i,s_j} = e_ijk s_k, {s_i,A_j} = e_ijk A_k, {A_i,A_j} = + e_ijk s_k / (m a).
    Checked at exact rational samples only; the sign of the last bracket is fixed by this check.
    """
    ok = True
    for ev, eta, p, y, N in samples():
        for l in (2, 4):
            t, da = direct_orbit_means(ev, eta, p, y, N, l)
            ds_b, da_b = bracket_rates(ev, eta, p, y, N, l, 1)
            ok = ok and t == ds_b and da == da_b
    return ok


@theorem
def the_other_sign_of_the_last_bracket_is_rejected():
    """With {A_i,A_j} = - e_ijk s_k / (m a) the eccentricity rate fails at some sample (e > 0)."""
    bad = False
    for ev, eta, p, y, N in samples():
        if ev == 0:
            continue
        _t, da = direct_orbit_means(ev, eta, p, y, N, 2)
        _ds, da_b = bracket_rates(ev, eta, p, y, N, 2, -1)
        bad = bad or da != da_b
    return bad


# --- Section 5. The brackets of s and A at every Kepler state -------------------------------
# q and u are the relative place and velocity, and u is the momentum of a unit reduced mass.

KEPLER_PAIRS = [(i, j) for i in range(3) for j in range(3)]


def _rate(f, x):
    """df/dx: how fast f changes when x moves at the rate 1 and nothing else moves."""
    return change(f, [(x, 1)])


def kepler_bracket(f, g, qs, us):
    """{f, g} = sum_i (df/dq_i dg/du_i - df/du_i dg/dq_i), the bracket of the Kepler problem."""
    terms = [
        _rate(f, qs[i]) * _rate(g, us[i]) - _rate(f, us[i]) * _rate(g, qs[i]) for i in range(3)
    ]
    return terms[0] + terms[1] + terms[2]


def levi_civita(i, j, v):
    """sum_k e_ijk v_k."""
    if i == j:
        return 0 * v[0]
    k = 3 - i - j
    return v[k] if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -v[k]


@theorem
def the_poisson_brackets_hold_for_every_kepler_state_not_only_at_the_samples():
    """{s_i,s_j} = e_ijk s_k, {s_i,A_j} = e_ijk A_k, {A_i,A_j} = e_ijk s_k / (m a), A = u x s / m - q / |q|.

    Shown for every state and all nine (i, j): every q != 0, every u, every m > 0, s = q x u, with
    the bracket written out in q and u (`kepler_bracket`). At every such state
    {A_i,A_j} = -(2 E / m^2) e_ijk s_k, E = |u|^2/2 - m/|q|. On the orbit of semi-axis a through
    the state, which the vis-viva law m |q| = a (2 m - |q| |u|^2) fixes, that is e_ijk s_k / (m a):
    shown for an ellipse (a > 0) and for a hyperbola (a < 0). The samples above agree with it.
    """
    q1, q2, q3, u1, u2, u3, m, a = (
        unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3", "m", "a")
    )
    q, u = [q1, q2, q3], [u1, u2, u3]
    with given(m > 0, q1**2 + q2**2 + q3**2 > 0):
        r = sqrt(dot(q, q))
        s = cross(q, u)
        A = [w / m - x / r for w, x in zip(cross(u, s), q, strict=True)]
        energy = dot(u, u) / 2 - m / r
        spin = all(
            show(kepler_bracket(s[i], s[j], q, u) == levi_civita(i, j, s)) for i, j in KEPLER_PAIRS
        )
        mixed = all(
            show(kepler_bracket(s[i], A[j], q, u) == levi_civita(i, j, A)) for i, j in KEPLER_PAIRS
        )
        eccentric = all(
            show(kepler_bracket(A[i], A[j], q, u) == -2 * energy / m**2 * levi_civita(i, j, s))
            for i, j in KEPLER_PAIRS
        )
        on_orbit = True
        # An ellipse (q = (1, 0, 0), u = (0, 1, 0), m = 1 gives a = 1) and a hyperbola
        # (u = (0, 2, 0) gives a = -1/2) show that each case is met.
        for sign, speed, axis in ((1, 1, 1), (-1, 2, Q(-1, 2))):
            with given(
                sign * a > 0,
                m * r == a * (2 * m - r * dot(u, u)),
                example=[
                    q1 == 1,
                    q2 == 0,
                    q3 == 0,
                    u1 == 0,
                    u2 == speed,
                    u3 == 0,
                    m == 1,
                    a == axis,
                ],
            ):
                on_orbit = on_orbit and all(
                    show(kepler_bracket(A[i], A[j], q, u) == levi_civita(i, j, s) / (m * a))
                    for i, j in KEPLER_PAIRS
                )
    return spin and mixed and eccentric and on_orbit


# --- Section 6. Steps that are not shown ----------------------------------------------------


@theorem
def the_tail_after_the_hexadecapole_is_of_order_r_to_the_sixth_over_R_to_the_seventh():
    """For alpha = beta, r <= r_+ < R: |s'/(3c) - T2/R^3 - (5/24) T4/R^5| <= (7/24) r_+^6 / R^7.

    The numbers are checked: the l-th term is at most (4 l / (3 R)) (r / 2R)^l, only l = 6, 8, ...
    survive, and the sum over l >= 6 with rho <= 1/2 is at most 14 rho^6.
    """
    arithmetic = Q(4, 3) * 14 * Q(1, 64) == Q(7, 24) and sum(Q(6 + j, 2**j) for j in range(0, 60)) < 14
    return arithmetic and sorry(
        "Bernstein: |d/dg P_l(cos g)| <= l, so |q x grad(|q|^l P_l)| <= l |q|^l; term-by-term gradient of the Legendre series"
    )


@theorem
def the_orbit_average_replaces_the_instantaneous_degree_four_torque_with_a_boundary_error():
    """Integrating T4(q, N)/R^5 along the trip equals the integral of the mean at the instantaneous
    elements, up to endpoint and kernel-variation terms, as for T2 in note 105 section 2.

    Needs the degree-four primitives N4 of the oscillating part of the Kepler tensor, their norm
    bounds, and bounds on the errors of their time derivatives (the analogue of 6.3 a^2 tau,
    810 a^2 tau delta). Not computed here.
    """
    return sorry("norm bounds for the primitive of the oscillating degree-4 tensor of q, and the time-derivative error")


@theorem
def the_net_change_over_one_trip_has_no_r_to_the_minus_four_term_and_is_fixed_at_r_to_the_minus_five():
    """Delta s = 3c int [ (M2 N) x N / R^3 + (5/24) (w x N) / R^5 ] dt, and Delta A from -{A, g}.

    The R^-4 coefficient of the integrand is zero (kappa_3 = 0). The two sorries above give the
    error. A statement per power of R for the integral itself is not made: the integral runs over
    the actual trip, and the feedback of the quadrupole on R(t), N(t) is not expanded.
    """
    return (
        the_averaged_potential_gives_the_spin_and_eccentricity_rates_with_sigma_plus_one()
        and the_offset_weights_for_equal_masses_vanish_for_even_field_degree()
        and the_tail_after_the_hexadecapole_is_of_order_r_to_the_sixth_over_R_to_the_seventh()
        and the_orbit_average_replaces_the_instantaneous_degree_four_torque_with_a_boundary_error()
        and the_poisson_brackets_hold_for_every_kepler_state_not_only_at_the_samples()
    )
