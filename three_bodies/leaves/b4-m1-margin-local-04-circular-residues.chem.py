"""b4-m1-margin-local-04-circular-residues: the pole law of J for the equal-mass circular launch.

Companion to the md file of the same name. Serves node M1 outside H (the equal inner-mass case of
core c2), leaf b4-m1-margin-local-04.

What this program does. It builds the equal-mass, planar, near-circle Hamiltonian
H = Hi + f B + U of notes 74 and 129, normalises it by the zero-mean Lie series, forms
J = P^-1 (f B + Z) / f, and reads the p-adic size of the coefficients of J on the circle, order
by order, in exact rationals. It then

  * locates the first pole of J on the circle for p = 7, 11, 13 (order 2p + 9 + 3j, outside the
    modes +-2p), its provenance (the quadrupole tide l = 2 together with the tide l = p - 1),
  * computes the mode-summed residue at that order as an exact polynomial in (Y, A, B),
  * shows the residue carries the free factor (Z1 + Z2) = B + Y^2 A = 2 Y (e x z)_3, and that the
    cofactor is nonzero,
  * shows the modes do not separate at w = 1 (several k values share the first pole).

Joins that no program checks, listed again with reasons in the md file:
  J-a  Planar slice. The spatial series J restricted to planar data is the planar series. Hand:
       reflection x3 -> -x3 is a symmetry of H and the zero-mean primitive is unique. md section 3.
  J-b  Chart. The zero-mean primitive is the mean over the Kepler flow; it does not depend on the
       chart. Poincare variables are used here, note 74 uses another chart. Hand. md section 3.
  J-c  Truncation. A term of order o and x, y degree d can reach the circle only at order >= o + 6d.
       Hand. md section 2.
  J-d  The four base points give independent complex values of Y and conj(Y), and of A and B, so a
       polynomial identity checked there is an identity, and a nonzero value there is a nonzero
       polynomial. Hand. md section 2.
  J-e  Only p = 7, 11, 13 are run. Nothing here is shown for all p; the all-p statement is the
       named sorry `the_2p_9_3j_pole_law_for_every_prime`. md sections 6 and 7.
  The tilt conditions (1) of note 129 do not bound (e x z)_3 below; this is a reading, from
  note 129 line 27 ((1) bounds |e x z|^2, e1^2 + e2^2, and |e x z|^2 - (e x z)_3^2 only).
Sources read for this file: notes 124 and 129 (all), and the leaves
m1o-equal-mass-circular-launch.md, r2-g2-m1-circular-launch-j4-order-audit.md,
r2-g2-m1-circular-launch-j5-j6-joins.md. No outside source. No float anywhere; every number is a
Fraction.
"""

from fractions import Fraction as Q
from math import comb, factorial

from chemlean import *

_W = [6]  # truncation weight: order + _W * (x, y degree) <= N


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
    """q, qbar and r of the planar Kepler motion in Poincare variables; see note 74 section 2."""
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
    rr = _iadd(
        _ione(),
        _iscale(_imul(g, _iadd(_imul(xt, zeta, D), _imul(yt, zetai, D)), D), Q(1, 2)),
        -1,
    )
    return _imul(L2, Qs, D), _imul(L2, Qb, D), _imul(L2, rr, D)


# ------------------------------------------------------------------------------------------
# Full series. Key (o, k, a, b, m2, c, n, i, j): s^o, w^k x^a y^b Lambda^(m2/2),
# Y^c r^n A^i B^j, with r = 1/R, Y = Y1 + i Y2, A = i conj(V), B = -i V. Bracket {F,G}' = -i {F,G}.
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
    """U_l = -c M_l |q|^l P_l(cos psi) R^(-l-1), equal masses (M_l = 2^-l for l even)."""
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
    """{F,G}': inner (lambda,Lambda) with 1/nu, inner (x,y) with 2/nu, outer with 2/f and one order."""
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
        S1 = _pscale(D1, -1)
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


def first_pole_order(ev, p, j, modes=None):
    best = None
    for (o, k), v in ev.items():
        if modes is not None and not modes(k):
            continue
        if vp(v, p) <= -j and (best is None or o < best):
            best = o
    return best


def residue_poly(J, o, p):
    """The p^-1 part of J at order o on the circle, summed over the modes (w = 1): dict (c, i, j) -> cofactor mod p."""
    tot = {}
    for (oo, k, a, b, m2, c, n, i, j), v in J.items():
        if a or b or oo != o:
            continue
        if vp(v, p) != -1:
            continue
        r = modp(v, 1, p)
        key = (c, i, j)
        tot[key] = (tot.get(key, 0) + r) % p
    return {k: v for k, v in tot.items() if v % p}


def residue_by_mode(J, o, p):
    per = {}
    for (oo, k, a, b, m2, c, n, i, j), v in J.items():
        if a or b or oo != o:
            continue
        if vp(v, p) != -1:
            continue
        r = modp(v, 1, p)
        d = per.setdefault(k, {})
        d[(c, i, j)] = (d.get((c, i, j), 0) + r) % p
    return {k: {kk: vv for kk, vv in d.items() if vv % p} for k, d in per.items()}


def div_by_Z1Z2(R, p):
    """Divide the polynomial R (dict (c, i, j)) by Z1 + Z2 = B + Y^2 A. Returns (quotient, exactly_divides)."""
    R = dict(R)
    q = {}
    while True:
        found = None
        for t in sorted(R, key=lambda t: -t[2]):
            if t[2] >= 1 and R[t] % p:
                found = t
                break
        if found is None:
            break
        c, i, j = found
        cf = R[found] % p
        R[found] = (R[found] - cf) % p
        R[(c + 2, i + 1, j - 1)] = (R.get((c + 2, i + 1, j - 1), 0) - cf) % p
        q[(c, i, j - 1)] = (q.get((c, i, j - 1), 0) + cf) % p
        R = {k: v for k, v in R.items() if v % p}
    return {k: v for k, v in q.items() if v % p}, all(v % p == 0 for v in R.values())


BASES = ((Q(2), Q(2), Q(1)), (Q(3), Q(1), Q(1)), (Q(5), Q(2), Q(3)), (Q(2), Q(3), Q(5)))
ALL_TIDES_7 = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]


# ------------------------------------------------------------------------------------------
# Part 1. Structural checks of the model (cheap).
# ------------------------------------------------------------------------------------------


@theorem
def kepler_series_solves_kepler_exactly_through_degree_5():
    """K^2 q r^3 = Lambda^6 q through x, y degree 5, and |q|^2 = r^2. The second derivative of q is -q/r^3."""
    D = 5
    q, qb, r = kepler(D)
    K2q = {(k, a, b, m2): v * k * k for (k, a, b, m2), v in q.items() if k != 0}
    r3 = _imul(r, _imul(r, r, D), D)
    lhs = _imul(K2q, r3, D)
    rhs = _imul({(0, 0, 0, 12): Q(1)}, q, D)
    return lhs == rhs and _imul(q, qb, D) == _imul(r, r, D)


@theorem
def legendre_coefficients_satisfy_the_generating_function():
    """(1 - 2 x t + t^2) (sum_l P_l(x) t^l)^2 = 1 up to t^12, P_l from _legendre."""
    L = 12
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
def round_trip_returns_the_hamiltonian():
    """At order <= 14, tides {2, 6}: after normalisation only k = 0 terms remain from order 3 up, and
    P^-1 (Hi + f B + Z) - Hi returns the original H exactly."""
    par, H, Hf, gens, J = run(Q(4), 14, [2, 6])
    if any(k[1] != 0 for k in Hf if k[0] >= 3):
        return False
    back = pull_back_with_Hi(Hf, gens, par, 14)
    return _padd(back, H, -1) == {}


# ------------------------------------------------------------------------------------------
# Part 2. The pole law at p = 7, 11, 13: location 2p + 9 + 3j, outside the modes +-2p.
# ------------------------------------------------------------------------------------------


@theorem
def pole_law_p_7_j_1_2_3():
    """p = 7, all tides, orders <= 33. J on the circle is p-integral below order 26; outside the modes
    +-14 the first pole of valuation <= -j is at 2p + 9 + 3j = 26, 29, 32 for j = 1, 2, 3, at the base
    points where the coefficient is nonzero. (The leaf's rule B said 4p + 3 + 3j = 34, 37, 40.)"""
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    for base in BASES:
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 2 * p + 12):
            return False
    for base, js in ((BASES[0], (1, 2, 3)), (BASES[2], (1, 2, 3))):
        ev = circle(J, *base)
        for j in js:
            if first_pole_order(ev, p, j, lambda k: abs(k) != 2 * p) != 2 * p + 9 + 3 * j:
                return False
    return True


@theorem
def pole_law_p_11_j_1_2():
    """p = 11, tides {2, 10}, orders <= 37. J on the circle is p-integral below order 34; outside the
    modes +-22 the first pole of valuation <= -j is at 2p + 9 + 3j = 34, 37 for j = 1, 2."""
    p = 11
    J = run(Q(4), 37, [2, 10])[4]
    for base in BASES:
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 2 * p + 12):
            return False
        for j in (1, 2):
            if first_pole_order(ev, p, j, lambda k: abs(k) != 2 * p) != 2 * p + 9 + 3 * j:
                return False
    return True


@theorem
def pole_law_p_13_j_1():
    """p = 13, tides {2, 12}, orders <= 38. J on the circle is p-integral below order 38; outside the
    modes +-26 the first pole of valuation <= -1 is at 2p + 9 + 3 = 38."""
    p = 13
    J = run(Q(4), 38, [2, 12])[4]
    for base in BASES:
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 2 * p + 12):
            return False
        if first_pole_order(ev, p, 1, lambda k: abs(k) != 2 * p) != 2 * p + 12:
            return False
    return True


@theorem
def provenance_is_the_quadrupole_tide_l_2_together_with_the_tide_l_p_minus_1():
    """p = 7. (a) Tides {2, 6} alone reproduce the first pole: the same modes +-4, +-6, +-8 and the same
    polar part mod p as all tides at order 26. (b) The tide l = p - 1 = 6 alone (no quadrupole) has no
    pole through order 26. (c) The quadrupole l = 2 alone (order 6, no tide p - 1) has no pole through
    order 26. So both the quadrupole and the tide p - 1 are needed."""
    p = 7
    base = BASES[1]
    full = circle(run(Q(4), 26, ALL_TIDES_7)[4], *base)
    two = circle(run(Q(4), 26, [2, 6])[4], *base)
    pf = {ok: modp(v, 1, p) for ok, v in full.items() if vp(v, p) == -1}
    pt = {ok: modp(v, 1, p) for ok, v in two.items() if vp(v, p) == -1}
    if pf != pt or sorted(pf) != [(26, k) for k in (-8, -6, -4, 4, 6, 8)]:
        return False
    # (b) tide p - 1 = 6 alone
    e6 = circle(run(Q(4), 26, [6])[4], *base)
    if any(vp(v, p) < 0 for v in e6.values()):
        return False
    # (c) quadrupole l = 2 alone
    e2 = circle(run(Q(4), 26, [2])[4], *base)
    if any(vp(v, p) < 0 for v in e2.values()):
        return False
    return True


# ------------------------------------------------------------------------------------------
# Part 3. The mode-summed residue at the first pole and its free factor.
# ------------------------------------------------------------------------------------------


@theorem
def per_mode_residue_has_the_form_Z1_plus_Z2_times_3Z1_minus_Z2_or_Z1_minus_3Z2():
    """At the first pole order N = 2p + 12, the p^-1 part of each mode k is proportional to
    Y^c (Z1 + Z2)(3 Z1 - Z2) for k < 0, and to Y^c (Z1 + Z2)(Z1 - 3 Z2) for k > 0,
    with Z1 = B, Z2 = Y^2 A, at p = 7 (all tides, N = 26) and p = 11, 13 (tides {2, p - 1})."""
    for p, N, ls in ((7, 26, ALL_TIDES_7), (11, 34, [2, 10]), (13, 38, [2, 12])):
        J = run(Q(4), N, ls)[4]
        per = residue_by_mode(J, N, p)
        for k, d in per.items():
            c0 = min(c for (c, i, j) in d)
            tri = [d.get((c0, 0, 2)), d.get((c0 + 2, 1, 1)), d.get((c0 + 4, 2, 0))]
            if None in tri:
                return False
            want = (3, 2, -1) if k < 0 else (1, -2, -3)
            lam = tri[0] * pow(want[0], -1, p) % p
            if [lam * w % p for w in want] != tri:
                return False
    return True


@theorem
def mode_summed_residue_has_the_free_factor_Z1_plus_Z2():
    """At the first pole order N = 2p + 12, the residue R (summed over modes, w = 1) is a nonzero
    polynomial in (Y, A, B) divisible by Z1 + Z2 = B + Y^2 A; the cofactor G = R/(Z1 + Z2) is nonzero
    and is not again divisible by Z1 + Z2. At p = 7, 11, 13."""
    for p, N, ls in ((7, 26, ALL_TIDES_7), (11, 34, [2, 10]), (13, 38, [2, 12])):
        J = run(Q(4), N, ls)[4]
        R = residue_poly(J, N, p)
        if not R:
            return False
        G, divides = div_by_Z1Z2(R, p)
        if not divides or not G:
            return False
        _, divides_again = div_by_Z1Z2(G, p)
        if divides_again:
            return False
    return True


@theorem
def modes_do_not_separate_at_w_1():
    """At the first pole order 2p + 12 the p^-1 part sits in several distinct modes k, namely
    +-(p - 3), +-(p - 1), +-(p + 1). So at w = 1 (the launch, lambda = 0) the residue is their sum,
    not one mode. The clock does not separate them."""
    for p, N, ls in ((7, 26, ALL_TIDES_7), (11, 34, [2, 10]), (13, 38, [2, 12])):
        J = run(Q(4), N, ls)[4]
        per = residue_by_mode(J, N, p)
        modes = sorted(per)
        want = sorted([-(p + 1), -(p - 1), -(p - 3), p - 3, p - 1, p + 1])
        if modes != want:
            return False
    return True


@theorem
def free_factor_Z1_plus_Z2_is_two_Y_times_the_normal_cross_product():
    """The identity Z1 + Z2 = 2 Y (e x z)_3 on the planar slice e = (Y1, Y2, 0)/R, z = V, R = 1, with
    A = V2 + i V1, B = V2 - i V1, Y = Y1 + i Y2. Checked on three exact complex points. Hand identity."""
    for (Y1, Y2, V1, V2) in ((Q(1), Q(0), Q(3), Q(5)), (Q(0), Q(1), Q(2), Q(7)), (Q(3, 5), Q(4, 5), Q(1), Q(2, 3))):
        A_re, A_im = V2, V1
        B_re, B_im = V2, -V1
        # (Z1 + Z2) = B + Y^2 A
        Y2_re, Y2_im = Y1 * Y1 - Y2 * Y2, 2 * Y1 * Y2
        prod_re = Y2_re * A_re - Y2_im * A_im
        prod_im = Y2_re * A_im + Y2_im * A_re
        lhs_re, lhs_im = B_re + prod_re, B_im + prod_im
        # 2 Y (e x z)_3 = 2 (Y1 + i Y2)(Y1 V2 - Y2 V1)
        L3 = Y1 * V2 - Y2 * V1
        rhs_re, rhs_im = 2 * (Y1 * L3), 2 * (Y2 * L3)
        if (lhs_re, lhs_im) != (rhs_re, rhs_im):
            return False
    return True


# ------------------------------------------------------------------------------------------
# Part 4. The joins and the remaining range.
# ------------------------------------------------------------------------------------------


@theorem
def the_spatial_series_restricts_to_the_planar_one():
    """J-a. Reflection x3 -> -x3 is a symmetry of H; the zero-mean primitive is unique, so every
    generator is even; a bracket of two even series restricts to the bracket of the restrictions.
    Hand, md section 3."""
    return sorry("J-a: restriction to the invariant planar slice (hand, md section 3)")


@theorem
def the_zero_mean_primitive_does_not_depend_on_the_chart():
    """J-b. The mean is the average over the Kepler flow and does not depend on the chart; Poincare
    variables and note 74's chart differ by a change of the slow variables only. Hand, md section 3."""
    return sorry("J-b: chart independence of the zero-mean primitive (hand, md section 3)")


@theorem
def the_2p_9_3j_pole_law_for_every_prime():
    """For every prime p >= 7 and j >= 1 (equal masses, planar slice): J on the circle is p-integral
    below 2p + 12, its p^-1 part at 2p + 12 is the mode sum of section 3 (free factor Z1 + Z2), and its
    p^-j part sits at 2p + 9 + 3j. Checked here at p = 7 (j <= 3), p = 11 (j <= 2), p = 13 (j = 1);
    no proof for all p. The provenance argument is a hand sketch (md section 5)."""
    ok = pole_law_p_7_j_1_2_3() and pole_law_p_11_j_1_2() and pole_law_p_13_j_1()
    ok = ok and provenance_is_the_quadrupole_tide_l_2_together_with_the_tide_l_p_minus_1()
    return ok and sorry("all-prime derivation of the order 2p + 9 + 3j pole (hand sketch, md section 5)")


@theorem
def the_circular_clock_is_vacuous_on_arcs_with_normal_cross_product_zero():
    """The corrected closure of range (iii) is obstructed. The first-pole residue carries the free
    factor Z1 + Z2 = 2 Y (e x z)_3. The tilt conditions (1) of note 129 do not bound (e x z)_3 below
    (they bound |e x z|^2, e1^2 + e2^2, and |e x z|^2 - (e x z)_3^2). So on an admissible arc with
    (e x z)_3 = 0 identically the residue vanishes at every prime and the clock gives no contradiction.
    Such arcs exist (example in md section 6). Hence the circular-launch mechanism does not close
    range (iii); the remaining range is the arcs with (e x z)_3 = 0, and whether the higher residues
    (orders 2p + 9 + 3j, j >= 2, and beyond) obstruct them."""
    ok = mode_summed_residue_has_the_free_factor_Z1_plus_Z2()
    ok = ok and modes_do_not_separate_at_w_1()
    ok = ok and free_factor_Z1_plus_Z2_is_two_Y_times_the_normal_cross_product()
    return ok and sorry("no algebraic arc in range (iii) kills all the mode-summed residues (open)")


@main
def show():
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    print("p = 7, planar slice, equal masses. First order where J has valuation <= -j (outside +-14):")
    for base in BASES:
        ev = circle(J, *base)
        row = [first_pole_order(ev, p, j, lambda k: abs(k) != 2 * p) for j in (1, 2, 3)]
        print("  base", [str(x) for x in base], "->", row, "(2p + 9 + 3j = 26, 29, 32)")
    R = residue_poly(J, 26, p)
    G, divides = div_by_Z1Z2(R, p)
    print("first-pole residue R: nonzero,", "#monomials =", len(R), "; R/(Z1+Z2) nonzero,", divides)
    print("modes at the first pole:", sorted(residue_by_mode(J, 26, p)))
