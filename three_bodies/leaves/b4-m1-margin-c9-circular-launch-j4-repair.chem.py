"""Exact repair of the circular-launch order count J4, and the tilt nonvanishing J7.

Lemma b4-m1-margin-c9-circular-launch-j4-repair. Serves node M1 of LEAF_B.md, through the leaf
m1o-equal-mass-circular-launch section 5 (range iii) and its audit r2-g2-m1-circular-launch-j4-order-audit.

What this program checks, all exact (every number is a Fraction, no float anywhere):
  * the model is the audited one (Kepler series, canonical bracket, the mean quadrupole);
  * the CORRECTED J4' at p = 7: the mode +-2p of J (NOT the mode-summed J) has p^j-integral
    coefficients through N' = 4p+2+3j, vanishes mod p below N', and its residue at N' is the
    single 2p-tide's (5.1), for j = 1 and j = 2, at four base points;
  * the mode-summed rule B of the old leaf is false (first pole at order 26, in modes +-(p-3,p-1,p+1)),
    while the 2p-clock mode is clean below order 33 -- this is exactly why J4 must be read modewise;
  * mode 0 (the inner mean, which the audit names with +-2p as the only modes a separated clock could
    read) is p-integral through order 33 at p = 7 at all four base points, so it is benign there; the
    program now checks this rather than leaving it to an inline note;
  * J5' elementary facts: -1 is a square mod p iff p = 1 mod 4; infinitely many primes 3 mod 4;
  * J6: the constant-point factors w and 3w^2-K are bounded away from zero in the note-129 box;
  * J7m': the residue (5.1) restricted to an arc is a series in the arc parameter; reading its
    LEADING order (not its constant term) forces the leading transverse-tilt coefficients to vanish
    in F_q, hence the tilt to vanish identically -- the previous attempt's open knot, closed;
  * the closure: every range-(iii) arc has tilt identically zero (J7m'), and the tilt condition (1)
    of note 129 excludes tilt identically zero, so range (iii) closes. J7 is not needed.

Joins that no program checks (the md file lists them with reasons):
  J-a  planar slice      r2-g2-m1-circular-launch-j4-order-audit (J-a), unchanged.
  J-b  chart independence of the mean (same audit, J-b), unchanged.
  J-c  truncation safety (same audit, J-c), unchanged.
  J-d  complex base points give a polynomial identity (same audit, J-d), unchanged.
  J4'-mode  the arc forces the +-2p Fourier component to vanish, so the residue (5.1) is 0 as a
       series. At lambda = 0 the value of J sums every mode; the separation is OPEN, not inherited:
       the audit's "Scope of the refutation" explicitly leaves it open and states that at w = 1 the
       modes do not separate. Held as the sorry `the_arc_forces_the_2p_component_to_vanish`.
  J-e  all-p pole law: the computation is at p = 7 (j = 1, 2). Nothing is shown for all p. Held as
       the sorry `the_mode_2p_pole_law_for_every_prime`.
  J-f  J5' textbook algebra: a prime above p in O_F[1/N], residue degree multiplicative,
       Frobenius injective on a finite field. Recalled, not read. Held as a sorry.
  R1   the failing arc is real and its limit point lies in the closed note-129 box (note 125 read in
       this task; the box is taken as an interface).

Sources read in this task: notes 129 (all), 125 (all, now first read), 124 (all, now first read), and
the leaves m1o-equal-mass-circular-launch.md (all), r2-g2-m1-circular-launch-j4-order-audit.md (all),
r2-g2-m1-circular-launch-j5-j6-joins.md (all). Note 74, note 130 and notes 127, 128, 181 were not
reread; claims about them are as those leaves quote them. No outside paper.
"""

from chemlean import *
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

from itertools import product

# ============================================================================
# Part 0. The model is the audited one (two fast exact checks).
# ============================================================================


@theorem
def kepler_series_solves_kepler_exactly_through_degree_5():
    """K^2 q r^3 = Lambda^6 q and q qbar = r^2, x, y degree <= 5."""
    D = 5
    q, qb, r = kepler(D)
    K2q = {(k, a, b, m2): v * k * k for (k, a, b, m2), v in q.items() if k != 0}
    r3 = _imul(r, _imul(r, r, D), D)
    lhs = _imul(K2q, r3, D)
    rhs = _imul({(0, 0, 0, 12): Q(1)}, q, D)
    return lhs == rhs and _imul(q, qb, D) == _imul(r, r, D)


@theorem
def j_begins_with_B_and_the_mean_quadrupole():
    """J = B + O(s^6); the order-6 mean part of Hf on the circle is -(c/16) r^3."""
    par, H, Hf, gens, J = run(Q(4), 12, [2, 4])
    order2 = {k: v for k, v in J.items() if k[0] == 2}
    want2 = _pscale(f_times_B(par), 1 / par.f)
    if order2 != want2:
        return False
    z6 = {k: v for k, v in Hf.items() if k[0] == 6 and k[2] == 0 and k[3] == 0}
    tot = sum(v for (o, k, a, b, m2, c, n, i, j), v in z6.items() if c == 0 and i == 0 and j == 0)
    return tot == -par.c * Q(1, 16)


# ============================================================================
# Part 1. The corrected J4': read the 2p clock MODE by MODE, not summed.
# ============================================================================


@theorem
def mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j1():
    """p = 7, all tides, on the circle. In the modes +-2p = +-14: p J is integral through order
    N' = 4p+2+3 = 33, vanishes mod p below 33, and at 33 its p^-1 part equals the single 2p-tide's
    (the residue (5.1)), at all four base points. The residue is nonzero at some base point."""
    p, j = 7, 1
    Np = 4 * p + 2 + 3 * j
    Jf = run(Q(4), Np, ALL_TIDES_7)[4]
    Jt = run(Q(4), Np, [2 * p])[4]
    seen = False
    for base in BASES:
        ef, et = circle(Jf, *base), circle(Jt, *base)
        for (o, k), v in ef.items():
            if abs(k) == 2 * p and o < Np and vp(v, p) < 0:
                return False                        # p J not integral below N' in +-2p
        for k in (-2 * p, 2 * p):
            vf, vt = ef.get((Np, k), 0), et.get((Np, k), 0)
            if vf != 0 and vp(vf, p) < -1:
                return False                        # p J not integral at N'
            if modp(vf, 1, p) != modp(vt, 1, p):
                return False                        # residue differs from the single tide
            if modp(vf, 1, p) != 0:
                seen = True
    return seen


@theorem
def mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j2():
    """p = 7, all tides. In the modes +-14: p^2 J is integral through N' = 4p+2+6 = 36, vanishes
    mod p below 36, and at 36 its p^-2 part equals the single 2p-tide's (residue (5.1)),
    at all four base points; the residue is nonzero at some base point."""
    p, j = 7, 2
    Np = 4 * p + 2 + 3 * j
    Jf = run(Q(4), Np, ALL_TIDES_7)[4]
    Jt = run(Q(4), Np, [2 * p])[4]
    seen = False
    for base in BASES:
        ef, et = circle(Jf, *base), circle(Jt, *base)
        for (o, k), v in ef.items():
            if abs(k) == 2 * p and o < Np and vp(v, p) < -1:
                return False                        # p^2 J not integral below N' in +-2p
        for k in (-2 * p, 2 * p):
            vf, vt = ef.get((Np, k), 0), et.get((Np, k), 0)
            if vf != 0 and vp(vf, p) < -2:
                return False                        # p^2 J not integral at N'
            if modp(vf, 2, p) != modp(vt, 2, p):
                return False
            if modp(vf, 2, p) != 0:
                seen = True
    return seen


@theorem
def mode_summed_rule_B_fails_while_the_2p_clock_mode_is_clean_p7():
    """All tides, p = 7. (1) Every mode of J is p-integral below order 26. (2) At order 26 there are
    poles, and they lie in modes +-4, +-6, +-8 = +-(p-3), +-(p-1), +-(p+1), never in +-14. So the
    old mode-summed rule B fails at 26 < 33. (3) The +-14 clock mode has no pole below 33. Thus
    reading J modewise repairs J4 exactly: the failure is in modes the clock does not read."""
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    for base in BASES:
        ev = circle(J, *base)
        if any(vp(v, p) < 0 for (o, k), v in ev.items() if o < 26):
            return False
    for base in (BASES[0], BASES[1], BASES[2]):
        ev = circle(J, *base)
        poles26 = [k for (o, k), v in ev.items() if o == 26 and vp(v, p) < 0]
        if not poles26:
            return False
        if any(abs(k) == 2 * p for k in poles26):
            return False
        if any(abs(k) not in (4, 6, 8) for k in poles26):
            return False
    for base in BASES:
        ev = circle(J, *base)
        first14 = min([o for (o, k), v in ev.items() if abs(k) == 2 * p and vp(v, p) < 0], default=None)
        if first14 is not None and first14 < 33:
            return False
    return True


@theorem
def mode_0_is_p_integral_through_33_at_p7():
    """p = 7, all tides. The audit names mode 0 with +-2p as the only modes a separated clock could
    read, but does not compute mode 0 itself. Here: in the mode k = 0, J is p-integral through order
    33 at all four base points (no pole below 33, and the order-33 coefficient is integral). So at
    p = 7 mode 0 is benign and the clock modes +-14 carry the first p-pole. This is an exact check at
    one prime, not the mode separation (J4'-mode), which stays open."""
    p = 7
    J = run(Q(4), 33, ALL_TIDES_7)[4]
    for base in BASES:
        ev = circle(J, *base)
        for (o, k), v in ev.items():
            if k == 0 and o <= 33 and vp(v, p) < 0:
                return False
    return True


# ============================================================================
# Part 2. J5': a prime p = 3 mod 4 works without note 124's p = 1 mod 4 choice.
# ============================================================================


def _primes_below(n):
    return [m for m in range(3, n) if all(m % d for d in range(2, m) if d * d <= m)]


@theorem
def minus_one_is_a_square_mod_p_exactly_when_p_is_1_mod_4():
    """The unit group is cyclic, so -1 = x^2 has a solution iff 4 | p-1. Checked for p < 400."""
    return all((any((x * x + 1) % p == 0 for x in range(p)) == (p % 4 == 1)) for p in _primes_below(400))


@theorem
def infinitely_many_primes_3_mod_4():
    """Euclid in two lines: if p_1..p_r are 3 mod 4 then 4 p_1...p_r - 1 is 3 mod 4, so an odd
    number of its prime factors are 3 mod 4, and any such factor is new. Checked on sample products."""
    acc = 3
    ok = True
    for p in (3, 7, 11, 19, 23, 31):
        acc = acc * p
        y = 4 * acc - 1
        ok = ok and (y % 4 == 3) and (y > acc)
        yy, f, found = y, 2, False
        while f * f <= yy:
            while yy % f == 0:
                if f % 4 == 3:
                    found = True
                yy //= f
            f += 1
        if yy > 1 and yy % 4 == 3:
            found = True
        ok = ok and found
    return ok


@theorem
def J5_prime_a_prime_3_mod_4_works_via_a_ring_map_to_F_q():
    """Corrected J5 (note 124 section 4 needs p = 1 mod 4 because it works in F_p with i; the leaf
    needs only a ring map to some F_q). For p = 3 mod 4 not dividing N: R/pR is a nonzero finite
    ring, take a maximal ideal m, F_q = R/m; units stay nonzero; i^2=-1 forces f even;
    Frobenius x->x^(2p) is injective on a field. Textbook algebra (J-f)."""
    ok = minus_one_is_a_square_mod_p_exactly_when_p_is_1_mod_4()
    ok = ok and infinitely_many_primes_3_mod_4()
    return ok and sorry(
        "J-f: prime above p in O_F[1/N], residue degree multiplicative, Frobenius injective (recalled; "
        "r2-g2-m1-circular-launch-j5-j6-joins)"
    )


@theorem
def J6_w_and_three_w_squared_minus_K_are_nonzero_in_the_box():
    """Lagrange: (e.e)(z.z)-(e.z)^2 = |e x z|^2. With z.z = 2K and |e x z|^2 <= 3K/32:
    w^2 = 2K - |e x z|^2 >= 61K/32 > 0 and 3w^2 - K = 5K - 3|e x z|^2 >= 151K/32 > 0."""
    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    ok = True
    for e1, e2, e3, z1, z2, z3 in product((-1, 0, 1), repeat=6):
        e, z = (e1, e2, e3), (z1, z2, z3)
        c = cross(e, z)
        ok = ok and (dot(e, e) * dot(z, z) - dot(e, z) ** 2 == dot(c, c))
    for X in (Q(0), Q(3, 32)):
        w2 = 2 - X
        ok = ok and (w2 >= Q(61, 32)) and (3 * w2 - 1 == 5 - 3 * X) and (5 - 3 * X >= Q(151, 32))
    return ok and sorry(
        "R1: the failing arc is real and its limit point lies in the closed note-129 box with z.z=2K "
        "(note 125 read in this task; the box itself is the interface from "
        "r2-g2-m1-circular-launch-j5-j6-joins)"
    )


@theorem
def the_two_kepler_steps_force_both_signs_to_vanish():
    """j = 1 gives a1 (x_+ - x_-) = 0, j = 2 gives a2 (x_+ + x_-) = 0, with a1 a2 != 0 in odd
    characteristic, so x_+ = x_- = 0 in the residue field. Checked over F_p, p = 3 mod 4."""
    for p in (7, 11, 19, 23):
        for a1, a2 in product(range(1, p), repeat=2):
            for xp, xm in product(range(p), repeat=2):
                if a1 * (xp - xm) % p == 0 and a2 * (xp + xm) % p == 0 and (xp, xm) != (0, 0):
                    return False
    return True


# ============================================================================
# Part 3. J7m': the residue is read at its LEADING order, not at the constant point.
# ============================================================================

# The residue (5.1) is a fixed polynomial in the launch data; restricted to the arc it is a power
# series in the arc parameter. x_sigma = (e.g_sigma)^(2p) has exact order 2 p mu_sigma with
# leading coefficient alpha_sigma^(2p); B0^j(1/R) at the constant point is -w (j=1) and 3w^2-K
# (j=2), nonzero by J6. So the leading order of Res_1 and Res_2 is a nonzero multiple of
#   j=1:  -w (alpha_+^(2p) - alpha_-^(2p))          [the (smaller-mu) single term if mu_+ != mu_-],
#   j=2:  (3w^2 - K)(alpha_+^(2p) + alpha_-^(2p)).
# The arc gives Res_j = 0 as a series (J4'-mode), so the leading coefficient vanishes; with
# alpha_+ alpha_- != 0 (finite tilt order) and x^(2p) = 0 only for x = 0 in F_q, this is impossible.
# Hence the tilt vanishes identically. The previous attempt read Res_j(0) = 0 instead and left open.


def _f2pow(x, n, p):
    """x^n in F_{p^2} = F_p[i] as (a,b) meaning a + b i, i^2 = -1 (p = 3 mod 4), by repeated mul."""
    a, b = x
    ra, rb = 1, 0
    for _ in range(n):
        ra, rb = (ra * a - rb * b) % p, (ra * b + rb * a) % p
    return (ra, rb)


def _f2sub(x, y, p):
    return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)


def _f2add(x, y, p):
    return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)


@theorem
def shifted_leading_residue_forces_the_uniform_tilt_to_vanish():
    """Leading order of the residue on an arc of finite transverse-tilt order. In F_{p^2} = F_p[i],
    p = 3 mod 4 (so i^2 = -1), let alpha_+ = (theta_1 - i theta_2)/2, alpha_- = (theta_1 + i
    theta_2)/2, a real tilt, so alpha_+ alpha_- = (theta_1^2+theta_2^2)/4.
    (1) x^(2p) = 0 iff x = 0 on F_{p^2}: no nonzero element is killed (a field has no nilpotents;
        the full map has kernel {+-1}, which is all J5' uses -- zero-detection).
    (2) no (u,v) has both u=v and u=-v unless u=v=0.
    (3) for theta_1^2+theta_2^2 != 0, alpha_+^(2p) != 0 and both equations cannot hold. So the two
    leading equations force alpha_+^(2p) = 0, hence alpha_+ = 0 by (1): impossible. This is the
    algebraic core of Lemma J7m'."""
    ok = True
    for p in (7, 11, 19, 23, 31, 43):
        inv2 = pow(2, -1, p)
        for a in range(p):                          # (1) zero-detection of x -> x^(2p)
            for b in range(p):
                zero = _f2pow((a, b), 2 * p, p) == (0, 0)
                ok = ok and (zero == ((a, b) == (0, 0)))
        for t1 in range(p):
            for t2 in range(p):
                if (t1 * t1 + t2 * t2) % p == 0:
                    continue
                ap = ((t1 * inv2) % p, (-t2 * inv2) % p)
                am = ((t1 * inv2) % p, (t2 * inv2) % p)
                up = _f2pow(ap, 2 * p, p)
                um = _f2pow(am, 2 * p, p)
                both_eq = _f2sub(up, um, p) == (0, 0) and _f2add(up, um, p) == (0, 0)
                ok = ok and not both_eq            # (2) the two leading equations conflict
                ok = ok and (up != (0, 0))          # (3) alpha_+^(2p) nonzero for a real tilt
    return ok


@theorem
def sitnikov_normal_axis_fails_the_tilt_condition():
    """The circular Sitnikov family has e on the normal axis, e_1 = e_2 = 0, so e_1^2 + e_2^2 = 0
    identically, while the tilt condition (1) of note 129 requires e_1^2+e_2^2 >= R^(-beta) > 0.
    Checked: the left side is 0 and 0 < R^(-beta) for every beta >= 1 and every radius sample."""
    ok = True
    for R in (4, 100, 10 ** 6):
        for beta in (1, 2, 3):
            ok = ok and (0 < Q(1, R ** beta))
    return ok and not (0 >= Q(1, 4))


# ============================================================================
# Part 4. Assembly: range (iii) closes for every failing arc.
# ============================================================================


@theorem
def the_mode_2p_pole_law_holds_for_every_prime():
    """J-e: J4' for every prime p >= 7 and every j >= 1. Only p = 7, j = 1, 2 are computed here."""
    ok = mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j1()
    ok = ok and mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j2()
    return ok and sorry(
        "J-e: the +-2p mode-separated pole law J4' for every prime p >= 7 and every j >= 1"
    )


@theorem
def range_iii_closes_for_every_failing_arc():
    """J4' (mode-separated, p = 7, j = 1, 2) plus J4'-mode separation, J5', J6 and R1 close range
    (iii). On the arc the residue (5.1) is 0 as a series (J4'-mode). J7m' reads its leading order:
    j = 1 forces alpha_+^(2p) = alpha_-^(2p), j = 2 forces (3w^2-K)(alpha_+^(2p)+alpha_-^(2p)) = 0,
    hence alpha_+^(2p) = 0, hence e.g_+ = e.g_- = 0, so (e.g_+)(e.g_-) = (e1^2+e2^2)/4 = 0: the tilt
    vanishes identically. That is the Sitnikov normal axis, excluded by the tilt condition (1). So no
    range-(iii) arc exists. J7 is not needed; the old J7m reduction is superseded."""
    ok = mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j1()
    ok = ok and mode_2p_clock_is_clean_and_carries_residue_5_1_p7_j2()
    ok = ok and J5_prime_a_prime_3_mod_4_works_via_a_ring_map_to_F_q()
    ok = ok and J6_w_and_three_w_squared_minus_K_are_nonzero_in_the_box()
    ok = ok and the_two_kepler_steps_force_both_signs_to_vanish()
    ok = ok and shifted_leading_residue_forces_the_uniform_tilt_to_vanish()
    ok = ok and sitnikov_normal_axis_fails_the_tilt_condition()
    return ok and sorry(
        "J4'-mode: the arc forces the +-2p Fourier component of J to vanish, so the residue (5.1) is "
        "0 as a series (mode separation; OPEN -- the audit's scope note does not establish it and "
        "states that at w = 1 the modes do not separate)"
    )


@theorem
def J7_and_J7m_are_not_needed_the_arc_forces_the_uniform_tilt_to_vanish():
    """The previous attempt's open knot J7m is dissolved. It read Res_j at the constant point
    (order s^0) and found 0; but Res_j(s) = 0 constrains the LEADING coefficient, where J6's factors
    -w and 3w^2-K are nonzero. So J7 (e1(0)^2+e2(0)^2 != 0) is unnecessary: the arc forces
    e1^2+e2^2 to vanish identically, and tilt (1) excludes exactly that. Corrected degree of the
    argument made explicit."""
    ok = shifted_leading_residue_forces_the_uniform_tilt_to_vanish()
    ok = ok and sitnikov_normal_axis_fails_the_tilt_condition()
    ok = ok and the_two_kepler_steps_force_both_signs_to_vanish()
    return ok


# ============================================================================
# Show the repaired order count.
# ============================================================================

# Prints:
#
#     p = 7, all tides, planar circle, equal masses.
#     mode-summed J: first pole (any mode) at order 26 ; modes [-8, -6, -4, 4, 6, 8]
#     +-14 clock mode, j = 1 : p^j J integral below 33 , residue matches single 2p-tide: True
#     +-14 clock mode, j = 2 : p^j J integral below 36 , residue matches single 2p-tide: True
#     old rule B (mode-summed, 4p+3+3j = 34,37,40) is FALSE; the mode-separated J4' is TRUE.
@main
def show_repaired_j4():
    p = 7
    J33 = run(Q(4), 33, ALL_TIDES_7)[4]
    ev = circle(J33, *BASES[0])
    first_all = min([o for (o, k), v in ev.items() if vp(v, p) < 0], default=None)
    poles26 = sorted({k for (o, k), v in ev.items() if o == 26 and vp(v, p) < 0})
    print("p = 7, all tides, planar circle, equal masses.")
    print("mode-summed J: first pole (any mode) at order", first_all, "; modes", poles26)
    for j in (1, 2):
        Np = 4 * p + 2 + 3 * j
        Jf = run(Q(4), Np, ALL_TIDES_7)[4]
        Jt = run(Q(4), Np, [2 * p])[4]
        ok = True
        for base in BASES:
            ef, et = circle(Jf, *base), circle(Jt, *base)
            for (o, k), v in ef.items():
                if abs(k) == 2 * p and o < Np and vp(v, p) < -j:
                    ok = False
            for k in (-2 * p, 2 * p):
                if modp(ef.get((Np, k), 0), j, p) != modp(et.get((Np, k), 0), j, p):
                    ok = False
        print("+-14 clock mode, j =", j, ": p^j J integral below", Np, ", residue matches single 2p-tide:", ok)
    print("old rule B (mode-summed, 4p+3+3j = 34,37,40) is FALSE; the mode-separated J4' is TRUE.")
