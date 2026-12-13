"""Exact audit of J4 (rule B) of m1o-equal-mass-circular-launch: a Lie-series normal form.

What this program does. It builds the equal-mass, planar, hierarchical Hamiltonian
H = Hi + f B + U of notes 74 and 129 near the exact circle (xi = 0), normalises it by the
zero-mean Lie series of note 74 section 1, forms J = P^-1 (f B + Z) / f, and reads the p-adic
size of the coefficients of J on the circle, order by order in s, with exact rationals.

Joins that no program checks (listed again, with reasons, in the md file):
  J-a  Planar slice. The spatial series J, restricted to planar data, is the planar series. Hand:
       the reflection x3 -> -x3 is a symmetry of H, and the zero-mean primitive is unique.
  J-b  Chart. The zero-mean primitive is the average over the Kepler flow, so it does not depend on
       the chart. Poincare variables are used here, note 74 uses another chart. Hand.
  J-c  Truncation. A term of order o with x, y degree d can reach the circle only at order >= o + 6 d.
       Hand proof in the md file; checked below by the same answer with weight 3 instead of 6.
  J-d  The base point has independent complex values for Y and conj(Y), and for the two momentum
       combinations. This is a point of the complexified phase space. A polynomial identity checked
       there is an identity; a nonzero value there is a nonzero polynomial. Hand.
  J-e  Only p = 7 and p = 11 are run here (p = 13 was run once outside, see the md file). Nothing
       here is shown for all p.
Notes read: 74 (sections 1 and 2 and the head of 3), 124 (all), 129 (all), and the leaf
m1o-equal-mass-circular-launch.md (all). Not read: note 130, note 181, note 127, note 128.
No outside source. No float anywhere: every number is a Fraction.
"""

from fractions import Fraction as Q
from math import comb, factorial
import time

from chemlean import *

_W = [6]  # weight of one x or y degree in the truncation order + _W * (a + b) <= N

# ------------------------------------------------------------------------------------------
# Inner series: key (k, a, b, m2): w^k x^a y^b Lambda^(m2/2), coefficient exact.
# ------------------------------------------------------------------------------------------


def _imul(F, G, D):
    out = {}
    for (k1, a1, b1, m1), u in F.items():
        for (k2, a2, b2, m2), v in G.items():
            if a1 + a2 + b1 + b2 > D:
                continue
            key = (k1 + k2, a1 + a2, b1 + b2, m1 + m2)
            out[key] = out.get(key, 0) + u * v
    return {k: v for k, v in out.items() if v != 0}


def _iadd(F, G, s=1):
    out = dict(F)
    for k, v in G.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}


def _iscale(F, s):
    return {k: v * s for k, v in F.items()}


def _ione():
    return {(0, 0, 0, 0): Q(1)}


def _iexp(S, D):
    res, term = _ione(), _ione()
    for n in range(1, D + 1):
        term = _iscale(_imul(term, S, D), Q(1, n))
        res = _iadd(res, term)
    return res


def _ipow(F, n, D):
    r = _ione()
    for _ in range(n):
        r = _imul(r, F, D)
    return r


def _binom(alpha, t):
    r = Q(1)
    for s in range(t):
        r = r * (alpha - s) / (s + 1)
    return r


def kepler(D):
    """q, qbar and r (all series in w, x, y, Lambda) of the planar Kepler motion in Poincare variables.

    q = Lambda^2 [ (1-u) zeta + (y~^2/4) zeta^-1 - y~ g ],  u = x y / (4 Lambda),  g = sqrt(1-u),
    x~ = x / sqrt(Lambda), zeta = w exp(S), S = (x~ g zeta - y~ g zeta^-1) / 2.  r = |q|.
    """
    w, wi = {(1, 0, 0, 0): Q(1)}, {(-1, 0, 0, 0): Q(1)}
    xt, yt = {(0, 1, 0, -1): Q(1)}, {(0, 0, 1, -1): Q(1)}
    u = {(0, 1, 1, -2): Q(1, 4)}
    g = {}
    for t in range(D // 2 + 1):
        g = _iadd(g, _ipow(u, t, D), _binom(Q(1, 2), t) * (-1) ** t)
    S = {}
    for _ in range(D + 2):
        zeta = _imul(w, _iexp(S, D), D)
        zetai = _imul(wi, _iexp(_iscale(S, -1), D), D)
        S = _iscale(_iadd(_imul(_imul(xt, g, D), zeta, D), _imul(_imul(yt, g, D), zetai, D), -1), Q(1, 2))
    zeta = _imul(w, _iexp(S, D), D)
    zetai = _imul(wi, _iexp(_iscale(S, -1), D), D)
    omu = _iadd(_ione(), u, -1)
    Qs = _iadd(
        _iadd(_imul(omu, zeta, D), _iscale(_imul(_imul(yt, yt, D), zetai, D), Q(1, 4))),
        _imul(yt, g, D),
        -1,
    )
    Qb = _iadd(
        _iadd(_imul(omu, zetai, D), _iscale(_imul(_imul(xt, xt, D), zeta, D), Q(1, 4))),
        _imul(xt, g, D),
        -1,
    )
    L2 = {(0, 0, 0, 4): Q(1)}
    # r / Lambda^2 = 1 - g (x~ zeta + y~ zeta^-1) / 2
    rr = _iadd(
        _ione(),
        _iscale(_imul(g, _iadd(_imul(xt, zeta, D), _imul(yt, zetai, D)), D), Q(1, 2)),
        -1,
    )
    return _imul(L2, Qs, D), _imul(L2, Qb, D), _imul(L2, rr, D)


# ------------------------------------------------------------------------------------------
# Full series. Key (o, k, a, b, m2, c, n, i, j):  order s^o, w^k x^a y^b Lambda^(m2/2),
# Y^c r^n A^i B^j  with r = 1/R, Y = Y1 + i Y2, conj(Y) = Y^-1 r^-2, and A, B the two
# momentum combinations (i times conj(V), and -i times V, with V = V1 + i V2).
# Bracket: {F,G}' = -i {F,G}, which has only rational structure constants.
# ------------------------------------------------------------------------------------------


class Par:
    def __init__(self, c=Q(4)):
        self.c = Q(c)
        self.K = 1 + self.c
        self.f = self.c / self.K
        self.nu = Q(1, 4)


def _padd(F, G, s=1):
    out = dict(F)
    for k, v in G.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}


def _pscale(F, s):
    return {k: v * s for k, v in F.items()} if s != 0 else {}


def _legendre(l):
    return [
        ((-1) ** j * Q(factorial(2 * l - 2 * j), 2**l * factorial(j) * factorial(l - j) * factorial(l - 2 * j)), j)
        for j in range(l // 2 + 1)
    ]


def tides(par, N, ls):
    """U_l = -c M_l |q|^l P_l(cos psi) R^(-l-1), equal masses (M_l = 2^-l for l even), jets cut by order."""
    H = {}
    for l in ls:
        o = 2 * l + 2
        D = (N - o) // _W[0]
        if D < 0:
            continue
        q, qb, _ = kepler(D)
        M = Q(1, 2) * Q(1, 2) ** l * ((-1) ** l + 1)
        if M == 0:
            continue
        qqb = _imul(q, qb, D)
        for coef, j in _legendre(l):
            nn = l - 2 * j
            base = _ipow(qqb, j, D)
            for t in range(nn + 1):
                inner = _imul(base, _imul(_ipow(q, t, D), _ipow(qb, nn - t, D), D), D)
                cc, n = nn - 2 * t, (2 * l - 2 * j + 1) - 2 * t
                pref = -par.c * M * coef * Q(comb(nn, t), 2**nn)
                for (k, a, b, m2), v in inner.items():
                    if o + _W[0] * (a + b) > N:
                        continue
                    key = (o, k, a, b, m2, cc, n, 0, 0)
                    H[key] = H.get(key, 0) + pref * v
    return {k: v for k, v in H.items() if v != 0}


def f_times_B(par):
    """f B = f (A B / 2 - K r), order 2."""
    return {(2, 0, 0, 0, 0, 0, 0, 1, 1): par.f / 2, (2, 0, 0, 0, 0, 0, 1, 0, 0): -par.f * par.K}


def bracket(F, G, par, N):
    """{F,G}': inner (lambda,Lambda) with 1/nu, inner (x,y) with 2/nu, outer with 2/f and one more order."""
    out = {}
    cnu, c2nu, c2f = 1 / par.nu, 2 / par.nu, 2 / par.f
    W = _W[0]
    Gl = list(G.items())
    for (o1, k1, a1, b1, m1, c1, n1, i1, j1), u in F.items():
        for (o2, k2, a2, b2, m2, c2, n2, i2, j2), v in Gl:
            uv = u * v
            oo = o1 + o2
            if oo <= N:
                cf = cnu * (k1 * Q(m2, 2) - Q(m1, 2) * k2)
                if cf != 0 and oo + W * (a1 + a2 + b1 + b2) <= N:
                    key = (oo, k1 + k2, a1 + a2, b1 + b2, m1 + m2 - 2, c1 + c2, n1 + n2, i1 + i2, j1 + j2)
                    out[key] = out.get(key, 0) + uv * cf
                cf = c2nu * (a1 * b2 - b1 * a2)
                if cf != 0 and a1 + a2 >= 1 and b1 + b2 >= 1 and oo + W * (a1 + a2 + b1 + b2 - 2) <= N:
                    key = (oo, k1 + k2, a1 + a2 - 1, b1 + b2 - 1, m1 + m2, c1 + c2, n1 + n2, i1 + i2, j1 + j2)
                    out[key] = out.get(key, 0) + uv * cf
            oo = o1 + o2 + 1
            if oo <= N and oo + W * (a1 + a2 + b1 + b2) <= N:
                base = (oo, k1 + k2, a1 + a2, b1 + b2, m1 + m2)
                cf = (Q(c1) - Q(n1, 2)) * i2 - i1 * (Q(c2) - Q(n2, 2))
                if cf != 0:
                    key = base + (c1 + c2 - 1, n1 + n2, i1 + i2 - 1, j1 + j2)
                    out[key] = out.get(key, 0) + uv * c2f * cf
                cf = Q(n1, 2) * j2 - Q(n2, 2) * j1
                if cf != 0:
                    key = base + (c1 + c2 + 1, n1 + n2 + 2, i1 + i2, j1 + j2 - 1)
                    out[key] = out.get(key, 0) + uv * c2f * cf
    return {k: v for k, v in out.items() if v != 0}


def lie_exp(X, chi, par, N, sign=1):
    """exp(sign * ad_chi) X, with ad_chi(Y) = {Y, chi}'."""
    ch = chi if sign == 1 else _pscale(chi, -1)
    out, cur, n = dict(X), X, 0
    while True:
        n += 1
        cur = bracket(cur, ch, par, N)
        if not cur:
            return out
        out = _padd(out, _pscale(cur, Q(1, factorial(n))))


def normalise(par, N, H):
    """Zero-mean Lie normalisation of note 74 section 1. Returns (f B + Z, generators by order)."""
    H, gens = dict(H), {}
    for m in range(3, N + 1):
        D1 = {k: v for k, v in H.items() if k[0] == m and k[1] != 0}
        if not D1:
            continue
        chi = {(o, k, a, b, m2 + 6, c, n, i, j): v / k for (o, k, a, b, m2, c, n, i, j), v in D1.items()}
        gens[m] = chi
        Hn = lie_exp(H, chi, par, N, 1)
        S1 = _pscale(D1, -1)  # {Hi, chi}' = -D1
        extra, cur, n = dict(S1), S1, 1
        while True:
            n += 1
            cur = bracket(cur, chi, par, N)
            if not cur:
                break
            extra = _padd(extra, _pscale(cur, Q(1, factorial(n))))
        H = _padd(Hn, extra)
    return H, gens


def pull_back(F, gens, par, N, only=None):
    for m in sorted(gens, reverse=True):
        if only is None or m in only:
            F = lie_exp(F, gens[m], par, N, -1)
    return F


def hi_bracket(X):
    return {(o, k, a, b, m2 - 6, c, n, i, j): v * k for (o, k, a, b, m2, c, n, i, j), v in X.items() if k != 0}


def pull_back_with_Hi(F, gens, par, N):
    extra = {}
    for m in sorted(gens, reverse=True):
        chi = gens[m]
        F = lie_exp(F, chi, par, N, -1)
        extra = lie_exp(extra, chi, par, N, -1)
        S = _pscale(hi_bracket(chi), -1)
        acc, cur, n = _pscale(S, -1), S, 1
        while True:
            n += 1
            cur = bracket(cur, chi, par, N)
            if not cur:
                break
            acc = _padd(acc, _pscale(cur, Q((-1) ** n, factorial(n))))
        extra = _padd(extra, acc)
    return _padd(F, extra)


# ------------------------------------------------------------------------------------------
# Reading J on the circle.
# ------------------------------------------------------------------------------------------

_CACHE = {}


def run(c, N, ls, weight=6, only=None):
    """J (as a series, divided by f) for the tide list ls, and the pieces behind it."""
    key = (c, N, tuple(ls), weight, None if only is None else tuple(sorted(only)))
    if key in _CACHE:
        return _CACHE[key]
    _W[0] = weight
    par = Par(c)
    H = _padd(f_times_B(par), tides(par, N, ls))
    Hf, gens = normalise(par, N, H)
    J = _pscale(pull_back(Hf, gens, par, N, only), 1 / par.f)
    _W[0] = 6
    _CACHE[key] = (par, H, Hf, gens, J)
    return _CACHE[key]


def circle(J, Y0, A0, B0):
    """J at x = y = 0, Lambda = 1, r = 1, Y = Y0, A = A0, B = B0: dict (order, k) -> value."""
    out = {}
    for (o, k, a, b, m2, c, n, i, j), v in J.items():
        if a or b:
            continue
        out[(o, k)] = out.get((o, k), 0) + v * Q(Y0) ** c * Q(A0) ** i * Q(B0) ** j
    return {k: v for k, v in out.items() if v != 0}


def vp(x, p):
    if x == 0:
        return None
    x = Q(x)
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def modp(v, e, p):
    x = Q(v) * Q(p) ** e
    return (x.numerator * pow(x.denominator, -1, p)) % p


def poles(ev, p):
    return {ok: vp(v, p) for ok, v in ev.items() if vp(v, p) < 0}


def first_pole_order(ev, p, j, modes=None):
    """First order at which some mode (in the set `modes`, or any) has valuation <= -j, else None."""
    best = None
    for (o, k), v in ev.items():
        if modes is not None and not modes(k):
            continue
        if vp(v, p) <= -j and (best is None or o < best):
            best = o
    return best


BASES = ((Q(2), Q(2), Q(1)), (Q(3), Q(1), Q(1)), (Q(5), Q(2), Q(3)), (Q(2), Q(3), Q(5)))
ALL_TIDES_7 = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32]

# ------------------------------------------------------------------------------------------
# Part 1. The model is the right one: exact structural checks.
# ------------------------------------------------------------------------------------------


@theorem
def kepler_series_solves_kepler_exactly_through_degree_5():
    """K^2 q r^3 = Lambda^6 q: the second time derivative of q, with n = Lambda^-3, is -q / r^3.
    K multiplies the coefficient of w^k by k. Truncation: all terms of x, y degree <= 5."""
    D = 5
    q, qb, r = kepler(D)
    K2q = {(k, a, b, m2): v * k * k for (k, a, b, m2), v in q.items() if k != 0}
    r3 = _imul(r, _imul(r, r, D), D)
    lhs = _imul(K2q, r3, D)
    rhs = _imul({(0, 0, 0, 12): Q(1)}, q, D)
    if lhs != rhs:
        return False
    # and |q|^2 = r^2
    return _imul(q, qb, D) == _imul(r, r, D)


@theorem
def kepler_map_is_canonical_with_the_bracket_used():
    """{q,qbar}' = 0, {q,p}' = 0 and {q, p-bar}' = -2 (the constant), with p = nu Lambda^-3 K q.
    This fixes the sign and size of {x,y}' = 2/nu and {lambda,Lambda}' = 1/nu used by `bracket`."""
    par = Par(Q(4))
    D = 5
    q, qb, _ = kepler(D)

    def full(S):
        return {(0, k, a, b, m2, 0, 0, 0, 0): v for (k, a, b, m2), v in S.items()}

    def kk(S):
        return {(k, a, b, m2 - 6): v * k for (k, a, b, m2), v in S.items() if k != 0}

    def low(S):
        return {k: v for k, v in S.items() if k[2] + k[3] <= D - 1}

    Qf, Qbf = full(q), full(qb)
    P = _pscale(full(kk(q)), par.nu)
    Pb = _pscale(full(kk(qb)), par.nu)
    big = 1000
    return (
        low(bracket(Qf, Qbf, par, big)) == {}
        and low(bracket(Qf, P, par, big)) == {}
        and low(bracket(Qbf, Pb, par, big)) == {}
        and low(bracket(Qf, Pb, par, big)) == {(0, 0, 0, 0, 0, 0, 0, 0, 0): Q(-2)}
    )


@theorem
def legendre_coefficients_satisfy_the_generating_function():
    """(1 - 2 x t + t^2) (sum_l P_l(x) t^l)^2 = 1 up to t^12, as polynomials in x: P_l from `_legendre`."""
    L = 12
    # polynomial in x as dict power -> coeff
    P = []
    for l in range(L + 1):
        d = {}
        for coef, j in _legendre(l):
            d[l - 2 * j] = d.get(l - 2 * j, 0) + coef
        P.append(d)

    def mul(a, b):
        out = {}
        for i, u in a.items():
            for j, v in b.items():
                out[i + j] = out.get(i + j, 0) + u * v
        return out

    # S(t)^2 coefficients, then multiply by (1 - 2xt + t^2)
    sq = []
    for n in range(L + 1):
        acc = {}
        for i in range(n + 1):
            for key, val in mul(P[i], P[n - i]).items():
                acc[key] = acc.get(key, 0) + val
        sq.append(acc)
    for n in range(L + 1):
        tot = dict(sq[n])
        if n >= 1:
            for key, val in sq[n - 1].items():
                tot[key + 1] = tot.get(key + 1, 0) - 2 * val
        if n >= 2:
            for key, val in sq[n - 2].items():
                tot[key] = tot.get(key, 0) + val
        tot = {k: v for k, v in tot.items() if v != 0}
        if tot != ({0: Q(1)} if n == 0 else {}):
            return False
    return True


@theorem
def bracket_satisfies_jacobi_on_samples():
    """{{F,G},H} + {{G,H},F} + {{H,F},G} = 0 for three small series that use every variable."""
    par = Par(Q(4))
    big = 10**6
    F = {(6, 2, 1, 0, 1, 3, -1, 1, 0): Q(2), (6, -1, 0, 1, 0, -2, 2, 0, 1): Q(3, 5)}
    G = {(10, 1, 0, 2, -2, 1, 3, 0, 2): Q(-1, 3), (10, 0, 1, 1, 2, 0, 1, 1, 1): Q(7)}
    H = {(2, 0, 0, 0, 0, 0, 1, 0, 0): Q(1), (14, -3, 2, 0, 3, 2, 0, 2, 0): Q(4, 7)}
    t1 = bracket(bracket(F, G, par, big), H, par, big)
    t2 = bracket(bracket(G, H, par, big), F, par, big)
    t3 = bracket(bracket(H, F, par, big), G, par, big)
    return _padd(_padd(t1, t2), t3) == {}


@theorem
def j_begins_with_B_and_the_mean_quadrupole():
    """J = B + O(s^6), and the mean part of J at order 6 on the circle is -(c M_2 / 4)/f r^3 = -(c/16)/f r^3."""
    par, H, Hf, gens, J = run(Q(4), 12, [2, 4])
    order2 = {k: v for k, v in J.items() if k[0] == 2}
    want2 = _pscale(f_times_B(par), 1 / par.f)
    if order2 != want2:
        return False
    z6 = {k: v for k, v in Hf.items() if k[0] == 6 and k[2] == 0 and k[3] == 0}
    # Lambda = 1 and r = 1: sum of coefficients at c = 0
    tot = sum(v for (o, k, a, b, m2, c, n, i, j), v in z6.items() if c == 0 and i == 0 and j == 0)
    return tot == -par.c * Q(1, 16)


@theorem
def normal_form_is_a_mean_and_pull_back_returns_the_original_hamiltonian():
    """p = 7 family, order <= 26: after normalisation only k = 0 terms remain from order 3 up, and
    P^-1 (Hi + f B + Z) - Hi equals the original H exactly (Lie series round trip)."""
    par, H, Hf, gens, J = run(Q(4), 26, [2, 6])
    if any(k[1] != 0 for k in Hf if k[0] >= 3):
        return False
    back = pull_back_with_Hi(Hf, gens, par, 26)
    return _padd(back, H, -1) == {}


@theorem
def truncation_by_x_y_degree_is_safe_at_p_7():
    """Hand lemma J-c: terms with order + 6 (a + b) > N cannot matter. Test: weight 3 keeps many more
    terms and gives the same J on the circle, at order <= 26, for the tides 2, 6 and for all tides."""
    for ls in ([2, 6], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]):
        e6 = circle(run(Q(4), 26, ls, 6)[4], *BASES[0])
        e3 = circle(run(Q(4), 26, ls, 3)[4], *BASES[0])
        if e6 != e3:
            return False
    return True


# ------------------------------------------------------------------------------------------
# Part 2. p = 7: the order count of rule B for two exceptional strands is exact.
# ------------------------------------------------------------------------------------------


@theorem
def rule_B_is_exact_for_the_tides_p_minus_1_and_above_at_p_7():
    """Tides l = 6, 8, 10, 12, 14 only (every tide of multipole at least p - 1 = 6), orders <= 37.
    Outside the modes +-14 the first pole of valuation <= -j is at 4p + 3 + 3j for j = 1, 2 (34, 37),
    at four base points. So for pairs of exceptional strands the leaf's count is attained, not beaten."""
    p = 7
    J = run(Q(4), 37, [6, 8, 10, 12, 14])[4]
    for base in BASES:
        ev = circle(J, *base)
        for j in (1, 2):
            if first_pole_order(ev, p, j, lambda k: abs(k) != 14) != 4 * p + 3 + 3 * j:
                return False
    return True


@theorem
def single_2p_tide_pole_at_the_frequency_2p_modes_is_the_residue_5_1_at_p_7():
    """The l = 14 tide alone has no pole before order 33 and a p^-1 pole at order 33 in modes +-14.
    In the full series the modes +-14 have no term at all below order 33, and the p^-1 part at order 33
    is the same number mod p as for the single tide (base points (3,1,1) and (5,2,3))."""
    p = 7
    Jf = run(Q(4), 33, ALL_TIDES_7)[4]
    Jt = run(Q(4), 33, [14])[4]
    for base in (BASES[1], BASES[2]):
        ef, et = circle(Jf, *base), circle(Jt, *base)
        if any(o < 33 for (o, k) in ef if abs(k) == 14) or any(o < 33 for (o, k) in et if abs(k) == 14):
            return False
        for k in (-14, 14):
            vf, vt = ef.get((33, k), 0), et.get((33, k), 0)
            if vf == 0 or vt == 0 or vp(vf, p) != -1 or vp(vt, p) != -1:
                return False
            if modp(vf, 1, p) != modp(vt, 1, p):
                return False
    return True


# ------------------------------------------------------------------------------------------
# Part 3. The counterexample to J4: the quadrupole pairs with the tide l = p - 1.
# ------------------------------------------------------------------------------------------


@theorem
def full_series_has_poles_at_2p_plus_9_plus_3j_not_at_4p_plus_3_plus_3j_p_7():
    """All tides, p = 7, orders <= 33. J on the circle is p-integral below order 26. Outside the modes
    +-14 it has valuation <= -j first at 26, 29, 32 for j = 1, 2, 3 (= 2p + 9 + 3j) at the base points
    (2,2,1), (5,2,3); at (3,1,1) for j = 1, 2. Rule B says 4p + 3 + 3j = 34, 37, 40."""
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    for base in BASES:
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 26):
            return False
    for base, js in ((BASES[0], (1, 2, 3)), (BASES[1], (1, 2)), (BASES[2], (1, 2, 3))):
        ev = circle(J, *base)
        for j in js:
            if first_pole_order(ev, p, j, lambda k: abs(k) != 14) != 2 * p + 9 + 3 * j:
                return False
    # the leaf's claim fails at p = 7, j = 1: p J has a pole of valuation -3 at order 32 < 33 = 4p + 2 + 3
    ev = circle(J, *BASES[0])
    return any(o == 32 and vp(v, p) == -3 for (o, k), v in ev.items())


@theorem
def only_the_quadrupole_and_the_tide_p_minus_1_are_needed_p_7():
    """Tides {2, 6} alone give the same poles at order 26 as all tides: the same modes and the same
    polar part mod p. Dropping the quadrupole (tides {6, 8, ..}) kills them, see the rule B theorem.
    Dropping either generator chi_6 or chi_17 from the pull-back kills them; no other single one does."""
    p = 7
    base = BASES[1]
    full = circle(run(Q(4), 26, ALL_TIDES_7[:12])[4], *base)
    two = circle(run(Q(4), 26, [2, 6])[4], *base)
    pf = {ok: modp(v, 1, p) for ok, v in full.items() if vp(v, p) == -1}
    pt = {ok: modp(v, 1, p) for ok, v in two.items() if vp(v, p) == -1}
    if pf != pt or sorted(pf) != [(26, k) for k in (-8, -6, -4, 4, 6, 8)]:
        return False
    par, H, Hf, gens, J = run(Q(4), 26, [2, 6])
    need = set()
    for m in gens:
        keep = set(gens) - {m}
        e = circle(_pscale(pull_back(Hf, gens, par, 26, keep), 1 / par.f), *base)
        if not any(vp(v, p) == -1 for v in e.values()):
            need.add(m)
    return need == {6, 17}


@theorem
def the_pole_at_order_2p_plus_12_has_the_form_L_times_two_h_plus_or_minus_i_L_p_7_and_11():
    """The p^-1 part of J at order 2p+12, as a polynomial in (Y, A, B), is for k < 0 proportional to
    Y^c (Z1 + Z2)(3 Z1 - Z2) and for k > 0 to Y^c (Z1 + Z2)(Z1 - 3 Z2), with Z1 = B, Z2 = Y^2 A.
    With V = V1 + i V2: Z1 + Z2 = 2 Y L and 3 Z1 - Z2 = -2 i Y (2 h + i L), h = Y.V, L = Y x V.
    Checked at p = 7 (all tides, order 26) and p = 11 (tides 2, 10, order 34)."""
    for p, N, ls, ks in (
        (7, 26, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24], (-8, -6, -4, 4, 6, 8)),
        (11, 34, [2, 10], (-12, -10, -8, 8, 10, 12)),
    ):
        J = run(Q(4), N, ls)[4]
        by = {}
        for (o, k, a, b, m2, c, n, i, j), v in J.items():
            if a or b or o != N:
                continue
            by.setdefault(k, {})
            by[k][(c, i, j)] = by[k].get((c, i, j), 0) + v
        for k in ks:
            d = {kk: v for kk, v in by[k].items() if v != 0}
            if min(vp(v, p) for v in d.values()) != -1:
                return False
            part = {kk: modp(v, 1, p) for kk, v in d.items() if vp(v, p) == -1 or modp(v, 1, p) != 0}
            part = {kk: x for kk, x in part.items() if x != 0}
            cs = sorted(part)
            if len(cs) != 3:
                return False
            # (c, 0, 2), (c + 2, 1, 1), (c + 4, 2, 0) with ratios (3, 2, -1) or (1, -2, -3)
            c0 = cs[0][0] if k < 0 else cs[0][0]
            tri = [part.get((c0, 0, 2)), part.get((c0 + 2, 1, 1)), part.get((c0 + 4, 2, 0))]
            if None in tri:
                return False
            want = (3, 2, -1) if k < 0 else (1, -2, -3)
            lam = tri[0] * pow(want[0], -1, p) % p
            if [lam * w % p for w in want] != tri:
                return False
    return True


# ------------------------------------------------------------------------------------------
# Part 4. The same at p = 11, and the gaps.
# ------------------------------------------------------------------------------------------


@theorem
def p_11_first_pole_is_at_order_2p_plus_12_from_the_quadrupole_and_tide_p_minus_1():
    """p = 11 (3 mod 4). Tides {2, 10}: J is p-integral below order 34 = 2p + 12 on the circle and has
    a p^-1 pole at order 34 in modes +-8, +-10, +-12 (= +-(p-3), +-(p-1), +-(p+1)), at two base points.
    The leaf's rule B would put the first pole at 4p + 3 + 3 = 50."""
    p = 11
    J = run(Q(4), 34, [2, 10])[4]
    for base in (BASES[0], BASES[1]):
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 34):
            return False
        if sorted(ok for ok, v in ev.items() if vp(v, p) < 0) != [(34, k) for k in (-12, -10, -8, 8, 10, 12)]:
            return False
    return True


@theorem
def the_spatial_series_restricts_to_the_planar_one():
    """J-a. The reflection x3 -> -x3 is a symmetry of H. The zero-mean primitive is unique, so every
    generator is even. A bracket of two even series restricted to the fixed set is the bracket of the
    restrictions. Hence the spatial J on planar data is the planar J computed here. Hand."""
    return sorry("J-a: restriction to the invariant planar slice (hand, md section 3)")


@theorem
def the_zero_mean_primitive_does_not_depend_on_the_chart():
    """J-b. The mean is the average over the Hi-flow orbit; Poincare variables and note 74's chart
    differ by a change of the slow variables only. Hand."""
    return sorry("J-b: chart independence of the zero-mean primitive (hand, md section 3)")


@theorem
def the_pole_law_for_every_prime():
    """For every prime p >= 7 and j >= 1 (equal masses, planar slice): J on the circle is p-integral below
    2p + 12, has the p^-j part at order 2p + 9 + 3j from the quadrupole and the tide p - 1 with
    the form (Z1 + Z2)(3 Z1 - Z2) in modes -(p-3..p+1), and no earlier pole. Checked at p = 7 (j <= 3),
    p = 11 (j = 1) here and p = 13 (j = 1) once outside. No proof for all p."""
    ok = full_series_has_poles_at_2p_plus_9_plus_3j_not_at_4p_plus_3_plus_3j_p_7()
    ok = ok and p_11_first_pole_is_at_order_2p_plus_12_from_the_quadrupole_and_tide_p_minus_1()
    return ok and sorry("all-prime derivation of the order 2p+9+3j pole and its coefficients (hand)")


@theorem
def tilted_launch_residue_is_nonzero_and_closes_range_iii():
    """The corrected closure of range (iii): in 3D with tilt, the residue of the first pole is a nonzero
    polynomial in the launch data (its planar restriction is nonzero by the pole law), and it cannot
    vanish along a failing arc at infinitely many primes. Not computed in 3D."""
    ok = the_pole_law_for_every_prime() and the_spatial_series_restricts_to_the_planar_one()
    return ok and sorry("3D residue, and the clock with the sum over modes at w = 1 (open)")


@theorem
def J4_rule_B_as_stated_is_false_and_the_pair_family_is_exact():
    """The audit result. At p = 7 and 11 the leaf's rule B fails for J: the pair (quadrupole, tide p - 1)
    gives a p^-j pole at 2p + 9 + 3j, below 4p + 3 + 3j. Rule B holds, with equality, for pairs of
    exceptional strands (tides >= p - 1). The residue (5.1) at modes +-2p is right at j = 1."""
    ok = full_series_has_poles_at_2p_plus_9_plus_3j_not_at_4p_plus_3_plus_3j_p_7()
    ok = ok and rule_B_is_exact_for_the_tides_p_minus_1_and_above_at_p_7()
    ok = ok and single_2p_tide_pole_at_the_frequency_2p_modes_is_the_residue_5_1_at_p_7()
    ok = ok and only_the_quadrupole_and_the_tide_p_minus_1_are_needed_p_7()
    return ok and the_pole_at_order_2p_plus_12_has_the_form_L_times_two_h_plus_or_minus_i_L_p_7_and_11()


@main
def show():
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    print("p = 7, planar slice, equal masses. First order where J has valuation <= -j (outside modes +-14):")
    for base in BASES:
        ev = circle(J, *base)
        row = [first_pole_order(ev, p, j, lambda k: abs(k) != 14) for j in (1, 2, 3)]
        print("  base", [str(x) for x in base], "->", row, "(rule B says 34, 37, 40)")
