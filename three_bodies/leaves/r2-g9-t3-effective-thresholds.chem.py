"""Lemma r2-g9-t3-effective-thresholds (serves g9-t3): which thresholds a verifier can read.

What this program does.

  1. The arithmetic that turns a threshold of the form `S >= D^(2/3)` or `S >= (4 C / j)^(2/3)`
     into a rational test with no cube root (sections 1 and 2).
  2. The arithmetic that turns a threshold with square roots into a rational test that is sound:
     replace each root in a numerator by a rational above it, and each root in a denominator by a
     rational below it (section 3). Then the threshold formula of
     `r2-g1-drift-bootstrap-nohit.md` section 1 is run in exact fractions at two precisions
     (section 4). The formula is copied from that leaf. Its proof was not audited here.
  3. A finite model of the "no free lunch" statement (section 5). It is not the proof.
  4. Round 3 (sections 6 and 7). The Kepler primitive W of the averaging leaves in closed form,
     as a trigonometric polynomial of degree 3 in the eccentric anomaly, with coefficients in
     Q[e, beta], beta^2 = 1 - e^2. Exact algebra, for every e: the time means, the zero mean of
     the integrand, the derivative of the primitive. Then an explicit rational C_W. Then a
     decidable box-cover certificate (Theorem 5 of the markdown) that checks sharper bounds on
     each entry of the primitive, in exact rational interval arithmetic.

Hand joins (no program checks them):
  - J1. `computable_majorant_iff_covering_recogniser`: the dovetail argument of the markdown,
    Theorem 2. Named sorry, textbook recursion theory.
  - J2. `bootstrap_nohit_S_star_is_a_threshold`: that the copied formula really is a threshold
    for the drift lemma. It is the claim of another leaf. Named sorry.
  - J3. The table of the markdown (which threshold sits where) is by reading.
  - J5. W = (P / 2 pi) (G(l0) - mean G), G a primitive in the mean anomaly l of g = q q^T - Mbar.
    Integration by parts, markdown section 6. Not checked here.
  - J6. Kepler's orbit in the eccentric anomaly, q = a (cos E - e, beta sin E) in the perifocal
    frame, and dl = (1 - e cos E) dE. Textbook, not checked here.
  - J7. The two rational charts of the circle, t = tan(E/2) and u = cot(E/2), each on [-1, 1],
    cover every E. Hand.
  - J8. The completeness half of Theorem 5 (every bound above the supremum has a finite cover)
    is a compactness argument in the markdown. Only the soundness half is a program here, and
    a sound check is all a verifier needs.
  - No float is compared anywhere. A float printed in `main` is a guess, not a result.
  - No source was read for this file.
"""

import math
from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# =====================================================================================
# 1. Cube-root thresholds as rational tests
# =====================================================================================


@theorem
def cube_test_forward():
    # T = S^(3/2) is the nonnegative number with T^2 = S^3.  S^3 >= D^2 gives T >= D.
    S, D, T = [unknown(n) for n in ("S", "D", "T")]
    with given(S >= 0, D >= 0, T >= 0, T * T == S**3, S**3 >= D**2):
        return show(T >= D)


@theorem
def cube_test_backward():
    S, D, T = [unknown(n) for n in ("S", "D", "T")]
    with given(S >= 0, D >= 0, T >= 0, T * T == S**3, T >= D):
        return show(S**3 >= D**2)


@theorem
def margin_threshold_without_root():
    # `S >= (4 CL / j)^(2/3)` is `T >= 4 CL / j` for T = S^(3/2), and that is a rational test:
    # S^3 j^2 >= 16 CL^2.   (r2-g1-drift-uniform-S-star, S_0.)
    S, CL, j, T = [unknown(n) for n in ("S", "CL", "j", "T")]
    with given(S >= 0, CL >= 0, j > 0, T >= 0, T * T == S**3, S**3 * j**2 >= 16 * CL**2):
        return show(T * j >= 4 * CL)


@theorem
def margin_threshold_without_root_converse():
    S, CL, j, T = [unknown(n) for n in ("S", "CL", "j", "T")]
    with given(S >= 0, CL >= 0, j > 0, T >= 0, T * T == S**3, T * j >= 4 * CL):
        return show(S**3 * j**2 >= 16 * CL**2)


# =====================================================================================
# 2. A threshold that is only a majorant is enough
# =====================================================================================


@theorem
def majorant_threshold_is_sound():
    # The lemma holds for every S >= S_star.  A test with S >= S_up, S_up >= S_star, is sound.
    S, Sstar, Sup = [unknown(n) for n in ("S", "Sstar", "Sup")]
    with given(Sup <= S, Sup >= Sstar):
        return show(Sstar <= S)


@theorem
def numerator_root_above():
    # A root in a numerator is replaced by a rational u with u^2 >= x: then c u >= c sqrt(x).
    c, x, u, r = [unknown(n) for n in ("c", "x", "u", "r")]
    with given(c >= 0, x >= 0, u >= 0, r >= 0, r * r == x, u * u >= x):
        return show(c * u >= c * r)


@theorem
def denominator_root_below():
    # A root in a denominator is replaced by lo > 0 with lo^2 <= x: then A / lo >= A / sqrt(x).
    A, x, lo, r = [unknown(n) for n in ("A", "x", "lo", "r")]
    with given(
        A >= 0, lo > 0, r > 0, r * r == x, lo * lo <= x, example=[A == 1, lo == 1, r == 2, x == 4]
    ):
        return show(A / lo >= A / r)


# =====================================================================================
# 3. Rational roots and the threshold of r2-g1-drift-bootstrap-nohit
# =====================================================================================


def sqrt_up(x, k):
    """A rational u >= sqrt(x), at granularity 10^-k (x a nonnegative Fraction)."""
    s = 10**k
    n = x.numerator * s * s
    d = x.denominator
    r = isqrt(n // d)
    while Q(r * r, s * s) < x:
        r += 1
    return Q(r, s)


def sqrt_dn(x, k):
    """A rational l with 0 < l <= sqrt(x), at granularity 10^-k (x > 0, and 10^-k small enough)."""
    s = 10**k
    n = x.numerator * s * s
    d = x.denominator
    r = isqrt(n // d)
    while r > 0 and Q(r * r, s * s) > x:
        r -= 1
    return Q(r, s)


def bootstrap_thresholds(m1, m2, m3, a_lo, a_hi, da, eta, h_max, k):
    """S_geo and D_up of r2-g1-drift-bootstrap-nohit section 1, with roots rounded the safe way.

    The leaf's formula: kappa = m1 + m2 and mt = m1 + m2 + m3 here (units G = 1, as in the leaf).
    D_up >= D*.  The test `S >= S_geo and S^3 >= D_up^2` is then sound for the leaf's lemma.
    """
    kappa = m1 + m2
    mt = m1 + m2 + m3
    r_min = eta * a_lo / 4
    c3_up = 18 / sqrt_dn(mt, k)
    K_eps_up = 32 * m3 * a_hi * sqrt_up(2 * kappa / r_min, k)
    K_s = 64 * m3 * a_hi**2
    K_h = 48 * mt * a_hi**2
    S_geo = max(14 * a_hi, 16 * h_max**2 / mt)
    t1 = (2 * a_hi**2 / kappa) * K_eps_up * max(2 / da, 9 / a_lo)
    t2 = 20 * K_s / sqrt_dn(kappa * a_lo * eta, k)
    t3 = 2 * K_h / h_max
    D_up = c3_up * max(t1, t2, t3)
    return S_geo, D_up


def bootstrap_test(S, params, k):
    """A decidable predicate of (S, parameters), sound for S >= S* of the leaf; rational only."""
    S_geo, D_up = bootstrap_thresholds(*params, k)
    return S_geo <= S and D_up**2 <= S**3


SAMPLE = (
    Q(1),
    Q(1),
    Q(1, 2),
    Q(1),
    Q(2),
    Q(1, 4),
    Q(1, 2),
    Q(1),
)  # m1 m2 m3 a_lo a_hi da eta h_max


@theorem
def bootstrap_threshold_is_finite_rational_and_stable():
    g6, d6 = bootstrap_thresholds(*SAMPLE, 6)
    g12, d12 = bootstrap_thresholds(*SAMPLE, 12)
    finer_is_not_larger = d12 <= d6 and g12 == g6
    # the two precisions agree to 1 part in 10^4 on D (a check of the rounding, not a result)
    close = d6 - d12 <= d12 / 10**4
    # decision at a level far above and far below the threshold does not depend on precision
    S_hi = Q(10) ** 12
    return (
        finer_is_not_larger
        and close
        and bootstrap_test(S_hi, SAMPLE, 6)
        and bootstrap_test(S_hi, SAMPLE, 12)
        and not bootstrap_test(Q(14), SAMPLE, 6)
        and not bootstrap_test(Q(14), SAMPLE, 12)
    )


@theorem
def bootstrap_S_star_is_a_threshold():
    """The formula of r2-g1-drift-bootstrap-nohit is a threshold for DR (not shown here)."""
    return sorry(
        "the proof of the lemma of r2-g1-drift-bootstrap-nohit.md section 1 (bootstrap), with the "
        "constants as printed there. That leaf was read for its statement only."
    )


@theorem
def sound_and_decidable_test():
    # Assembly (by reading): the rational test in this file accepts only S that satisfy the leaf's
    # hypothesis S >= S*, because the rounded constants are on the safe side (sections 1, 2 above).
    return (
        majorant_threshold_is_sound()
        and numerator_root_above()
        and denominator_root_below()
        and cube_test_forward()
        and cube_test_backward()
        and bootstrap_threshold_is_finite_rational_and_stable()
        and bootstrap_S_star_is_a_threshold()
    )


# =====================================================================================
# 4. No free lunch: a covering recogniser is a computable majorant (finite model)
# =====================================================================================


def toy_threshold(d):
    """A made-up threshold, a stand-in for the least delta that works for data d."""
    return d * d + 3


def toy_works(d, delta):
    """Monotone in delta, as the soundness lemmas are."""
    return delta >= toy_threshold(d)


def derived_majorant(d, recogniser, bound=10**6):
    """Search delta = 0, 1, 2, ... for the first that the recogniser accepts."""
    for delta in range(bound):
        if recogniser(d, delta):
            return delta
    return None


@theorem
def finite_model_of_the_equivalence():
    domain = range(1, 41)
    # a sound recogniser that covers every d: accepts delta only if it works
    covering = lambda d, delta: toy_works(d, delta)  # noqa: E731
    # one that covers only d <= 20, with a sound test
    partial = lambda d, delta: toy_works(d, delta) and d <= 20  # noqa: E731
    sound = all(not covering(d, x) or toy_works(d, x) for d in domain for x in range(0, 2000, 7))
    derived = [derived_majorant(d, covering) for d in domain]
    is_majorant = all(
        m is not None and m >= toy_threshold(d) for d, m in zip(domain, derived, strict=True)
    )
    least = all(m == toy_threshold(d) for d, m in zip(domain, derived, strict=True))
    gaps = [d for d in domain if derived_majorant(d, partial, 2000) is None]
    return sound and is_majorant and least and gaps == list(range(21, 41))


@theorem
def computable_majorant_iff_covering_recogniser():
    """Theorem 2 of the markdown: a covering recogniser exists iff a computable majorant does."""
    return sorry(
        "dovetail argument over a computable enumeration of the accepted (d, delta, w); and "
        "conversely w = a halting run of the majorant. Textbook, written out in the markdown."
    )


# =====================================================================================
# 6. The Kepler primitive W in closed form (round 3)
# =====================================================================================
#
# A polynomial in e and beta is a dict {(i, j): coefficient} for e^i beta^j, kept with j <= 1
# by beta^2 = 1 - e^2. A trigonometric polynomial in E is a dict {("c", k) or ("s", k): poly}
# for poly * cos(kE) or poly * sin(kE); ("c", 0) is the constant term.


def _p_add(p, q, sign=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + sign * v
    return {k: v for k, v in out.items() if v != 0}


def _p_reduce(p):
    """Use beta^2 = 1 - e^2 until every power of beta is 0 or 1."""
    out = {}
    work = list(p.items())
    while work:
        (i, j), v = work.pop()
        if j >= 2:
            work.append(((i, j - 2), v))
            work.append(((i + 2, j - 2), -v))
        else:
            out[(i, j)] = out.get((i, j), 0) + v
    return {k: v for k, v in out.items() if v != 0}


def _p_mul(p, q):
    out = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            out[(a + c, b + d)] = out.get((a + c, b + d), 0) + v * w
    return _p_reduce(out)


def _p_scale(p, c):
    return {k: v * c for k, v in p.items() if v * c != 0}


def _t_clean(t):
    return {k: v for k, v in t.items() if v}


def _t_add(t, u, sign=1):
    out = dict(t)
    for k, v in u.items():
        out[k] = _p_add(out.get(k, {}), v, sign)
    return _t_clean(out)


def _term(kind, k, c):
    """c * cos(kE) or c * sin(kE) with k of any sign, as a list of normal terms."""
    if k < 0:
        k = -k
        if kind == "s":
            c = -c
    if kind == "s" and k == 0:
        return []
    return [(kind, k, c)]


def _t_mul(t, u):
    out = {}
    h = Q(1, 2)
    for (f, j), p in t.items():
        for (g, k), q in u.items():
            pq = _p_mul(p, q)
            if f == "c" and g == "c":
                terms = _term("c", j - k, h) + _term("c", j + k, h)
            elif f == "s" and g == "s":
                terms = _term("c", j - k, h) + _term("c", j + k, -h)
            elif f == "s":
                terms = _term("s", j + k, h) + _term("s", j - k, h)
            else:
                terms = _term("s", k + j, h) + _term("s", k - j, h)
            for kind, m, c in terms:
                out[(kind, m)] = _p_add(out.get((kind, m), {}), _p_scale(pq, c))
    return _t_clean(out)


def _t_const(p):
    return {("c", 0): p} if p else {}


def _t_primitive(t):
    """A primitive in E of a trigonometric polynomial with no constant term."""
    out = {}
    for (f, k), p in t.items():
        if f == "c":
            out[("s", k)] = _p_scale(p, Q(1, k))
        else:
            out[("c", k)] = _p_scale(p, Q(-1, k))
    return out


def _t_derivative(t):
    out = {}
    for (f, k), p in t.items():
        if k == 0:
            continue
        if f == "c":
            out = _t_add(out, {("s", k): _p_scale(p, -k)})
        else:
            out = _t_add(out, {("c", k): _p_scale(p, k)})
    return out


ONE, E_, BETA = {(0, 0): Q(1)}, {(1, 0): Q(1)}, {(0, 1): Q(1)}
# Kepler's orbit with a = 1, perifocal frame (J6): x = cos E - e, y = beta sin E.
KX = _t_add({("c", 1): ONE}, _t_const(E_), -1)
KY = {("s", 1): BETA}
DL_DE = _t_add(_t_const(ONE), {("c", 1): E_}, -1)  # dl/dE = 1 - e cos E
# Time means of x^2, x y, y^2 (note 87 section 3, as read in the averaging leaves).
MBAR = {
    "xx": {(0, 0): Q(1, 2), (2, 0): Q(2)},
    "xy": {},
    "yy": {(0, 0): Q(1, 2), (2, 0): Q(-1, 2)},
}
ENTRY = {"xx": (KX, KX), "xy": (KX, KY), "yy": (KY, KY)}


def kepler_integrand(name):
    """h = g dl/dE for one entry of g = q q^T - Mbar (a = 1)."""
    f, g = ENTRY[name]
    qq = _t_mul(_t_mul(f, g), DL_DE)
    return _t_add(qq, _t_mul(_t_const(MBAR[name]), DL_DE), -1)


def kepler_primitive(name):
    """G~ : the primitive in E of h with no constant term (J5: constants cancel in W)."""
    return _t_primitive(kepler_integrand(name))


@theorem
def time_means_of_the_kepler_orbit():
    # For every e (polynomial identity in Q[e, beta], beta^2 = 1 - e^2): the mean over the
    # mean anomaly is the constant term of q_i q_j (1 - e cos E). This checks MBAR.
    ok = True
    for name, (f, g) in ENTRY.items():
        qq = _t_mul(_t_mul(f, g), DL_DE)
        ok = ok and qq.get(("c", 0), {}) == MBAR[name]
    return ok


@theorem
def integrand_has_zero_mean_and_primitive_is_exact():
    ok = True
    for name in ENTRY:
        h = kepler_integrand(name)
        ok = ok and ("c", 0) not in h
        ok = ok and _t_derivative(kepler_primitive(name)) == h
        ok = ok and max(k for _, k in h) == 3
    return ok


@theorem
def mean_of_the_primitive():
    # mean over l of G~ = constant term of G~ (1 - e cos E). Only the xy entry has one:
    # -(5/8) e^2 beta. So W = (P / 2 pi) a^2 (G~ - mean) in the frame (J5), with
    # W_xy = G~_xy + (5/8) e^2 beta. Exact, for every e.
    means = {name: _t_mul(kepler_primitive(name), DL_DE).get(("c", 0), {}) for name in ENTRY}
    return means == {"xx": {}, "xy": {(2, 1): Q(-5, 8)}, "yy": {}}


E_MAX = Q(19, 20)


def coefficient_bound(t):
    """sum |coefficient| e_max^i beta^j over all terms: a bound for |t| when 0 <= e <= e_max.

    Valid because |cos kE|, |sin kE| <= 1 and 0 <= beta <= 1 (beta = sqrt(1 - e^2)).
    """
    return sum(abs(v) * E_MAX**i for p in t.values() for (i, _j), v in p.items())


C_W_EXPLICIT = 6 * 4 * 2 * (Q(90607, 24000) + 2 * Q(8363, 4800) + Q(12937, 12000))


@theorem
def explicit_C_W():
    # |W| <= (P / 2 pi) * 2 sup |G~|, entrywise, with a^2 in front of q q^T (J5).
    # P / 2 pi = sqrt(a^3 / kappa) <= sqrt(32) <= 6 on a <= 2, kappa >= 1/4; a^2 <= 4.
    # Frobenius norm of the 2 x 2 block <= |Wxx| + 2 |Wxy| + |Wyy|, and it bounds the operator norm.
    b = {name: coefficient_bound(kepler_primitive(name)) for name in ENTRY}
    C_W = 6 * 4 * 2 * (b["xx"] + 2 * b["xy"] + b["yy"])
    return Q(2) ** 3 / Q(1, 4) <= 36 and C_W == C_W_EXPLICIT and C_W <= 401


# =====================================================================================
# 7. A decidable certificate for a supremum on a box (Theorem 5 of the markdown)
# =====================================================================================
#
# Intervals are pairs of Fractions. Each operation below returns an interval that contains
# every value of the operation on points of its argument intervals (the inclusion property,
# proved for products and reciprocals in the two theorems after the code).


def _i_add(X, Y):
    return (X[0] + Y[0], X[1] + Y[1])


def _i_mul(X, Y):
    p = [X[0] * Y[0], X[0] * Y[1], X[1] * Y[0], X[1] * Y[1]]
    return (min(p), max(p))


def _i_scale(X, c):
    return (X[0] * c, X[1] * c) if c >= 0 else (X[1] * c, X[0] * c)


def _i_square(X):
    lo, hi = X
    if lo >= 0:
        return (lo * lo, hi * hi)
    if hi <= 0:
        return (hi * hi, lo * lo)
    return (Q(0), max(lo * lo, hi * hi))


def _i_reciprocal(Y):
    if not (Y[0] > 0 or Y[1] < 0):
        return None
    return (1 / Y[1], 1 / Y[0])


def _i_poly(p, e_iv, b_iv):
    acc = (Q(0), Q(0))
    for (i, j), v in p.items():
        m = (Q(1), Q(1))
        for _ in range(i):
            m = _i_mul(m, e_iv)
        for _ in range(j):
            m = _i_mul(m, b_iv)
        acc = _i_add(acc, _i_scale(m, v))
    return acc


def _i_chart(T, which):
    """cos E and sin E on a t-interval. which = 0: t = tan(E/2); which = 1: t = cot(E/2)."""
    T2 = _i_square(T)
    den = _i_reciprocal(_i_add(T2, (Q(1), Q(1))))
    S = _i_scale(_i_mul(T, den), 2)
    if which == 0:
        C = _i_mul(_i_add(_i_scale(T2, -1), (Q(1), Q(1))), den)
    else:
        C = _i_mul(_i_add(T2, (Q(-1), Q(-1))), den)
    return C, S


def _i_trig(t, e_iv, b_iv, C, S):
    n = max(k for _, k in t)
    powers = [((Q(1), Q(1)), (Q(0), Q(0))), (C, S)]
    for _ in range(2, n + 1):
        ck, sk = powers[-1]
        cos_next = _i_add(_i_mul(ck, C), _i_scale(_i_mul(sk, S), -1))
        sin_next = _i_add(_i_mul(sk, C), _i_mul(ck, S))
        powers.append((cos_next, sin_next))
    acc = (Q(0), Q(0))
    for (f, k), p in t.items():
        trig = powers[k][0] if f == "c" else powers[k][1]
        acc = _i_add(acc, _i_mul(_i_poly(p, e_iv, b_iv), trig))
    return acc


def _beta_interval(e_iv):
    """Rational lo <= sqrt(1 - e^2) <= hi on the e-interval, at granularity 10^-6."""
    s = 10**6
    lo2, hi2 = 1 - e_iv[1] ** 2, 1 - e_iv[0] ** 2
    lo = Q(isqrt(lo2.numerator * s * s // lo2.denominator), s)
    hi = Q(isqrt(hi2.numerator * s * s // hi2.denominator) + 1, s)
    return (lo, min(hi, Q(1)))


def box_cover_check(t, c, plan):
    """The verifier of Theorem 5 for sup |t| <= c on e in [1/20, 19/20], all E.

    `plan` is the witness: for each chart, a string of split choices in preorder ('l' = leaf,
    'e' = split e, 't' = split t). The boxes are recomputed from the plan, so they cover the
    domain by construction; the check is that every leaf box has an enclosure inside [-c, c].
    Returns the number of leaf boxes, or None if the witness is refused. Decidable: finitely
    many rational operations.
    """
    count = 0
    for which, word in enumerate(plan):
        pos = 0
        stack = [((Q(1, 20), E_MAX), (Q(-1), Q(1)))]
        while stack:
            if pos >= len(word):
                return None
            e_iv, T = stack.pop()
            move = word[pos]
            pos += 1
            if move == "l":
                C, S = _i_chart(T, which)
                V = _i_trig(t, e_iv, _beta_interval(e_iv), C, S)
                if not (-c <= V[0] and V[1] <= c):
                    return None
                count += 1
            elif move == "e":
                m = (e_iv[0] + e_iv[1]) / 2
                stack += [((m, e_iv[1]), T), ((e_iv[0], m), T)]
            elif move == "t":
                m = (T[0] + T[1]) / 2
                stack += [(e_iv, (m, T[1])), (e_iv, (T[0], m))]
            else:
                return None
        if pos != len(word):
            return None
    return count


def find_plan(t, c, max_depth=20):
    """A prover, not a verifier: bisect until each box passes. Its output is checked above."""
    words = []
    for which in (0, 1):
        out = []

        def go(e_iv, T, depth, which=which, out=out):
            C, S = _i_chart(T, which)
            V = _i_trig(t, e_iv, _beta_interval(e_iv), C, S)
            if -c <= V[0] and V[1] <= c:
                out.append("l")
                return True
            if depth >= max_depth:
                return False
            if e_iv[1] - e_iv[0] > (T[1] - T[0]) / 2:
                m = (e_iv[0] + e_iv[1]) / 2
                out.append("e")
                return go((e_iv[0], m), T, depth + 1) and go((m, e_iv[1]), T, depth + 1)
            m = (T[0] + T[1]) / 2
            out.append("t")
            return go(e_iv, (T[0], m), depth + 1) and go(e_iv, (m, T[1]), depth + 1)

        if not go((Q(1, 20), E_MAX), (Q(-1), Q(1)), 0):
            return None
        words.append("".join(out))
    return words


@theorem
def interval_product_encloses():
    # x in [xl, xh], y in [yl, yh] and m below all four corner products give x y >= m.
    x, y, xl, xh, yl, yh, m = [unknown(n) for n in ("x", "y", "xl", "xh", "yl", "yh", "m")]
    with given(
        xl <= x,
        x <= xh,
        yl <= y,
        y <= yh,
        m <= xl * yl,
        m <= xl * yh,
        m <= xh * yl,
        m <= xh * yh,
    ):
        # x y is linear in x for fixed y, then linear in y: the least value is at a corner.
        if y >= 0:
            if xl >= 0:
                return show(x * y >= m, using=[x * y >= xl * y, xl * y >= xl * yl])
            return show(x * y >= m, using=[x * y >= xl * y, xl * y >= xl * yh])
        if xh >= 0:
            return show(x * y >= m, using=[x * y >= xh * y, xh * y >= xh * yl])
        return show(x * y >= m, using=[x * y >= xh * y, xh * y >= xh * yh])


@theorem
def interval_reciprocal_encloses():
    y, yl, yh = [unknown(n) for n in ("y", "yl", "yh")]
    with given(yl > 0, yl <= y, y <= yh):
        return show(1 / y <= 1 / yl)


SHARP = {"xx": Q(7, 4), "xy": Q(1), "yy": Q(1, 3)}


@theorem
def sharper_bounds_by_a_checked_cover():
    # Float guesses (grid, not a result) of sup |G~|: xx 1.7281, xy 0.9330, yy 0.2921.
    # The bounds below are checked by the decidable verifier; the plan is found by search.
    ok = True
    for name, c in SHARP.items():
        t = kepler_primitive(name)
        plan = find_plan(t, c)
        ok = ok and plan is not None and box_cover_check(t, c, plan) is not None
    return ok


@theorem
def sharper_C_W():
    return 6 * 4 * 2 * (SHARP["xx"] + 2 * SHARP["xy"] + SHARP["yy"]) == 196


@theorem
def a_bound_below_the_supremum_is_refused():
    # The verifier refuses the one-box plan for c = 3/2, and the search finds no plan of depth 8
    # (3/2 is below the float guess 1.7281). A check of the verifier, not a theorem.
    t = kepler_primitive("xx")
    return box_cover_check(t, Q(3, 2), ["l", "l"]) is None and find_plan(t, Q(3, 2), 8) is None


# Prints:
#
#     sample: S_geo = 28, D_up has 17 digits in its numerator
#     test at S = 10^12: True
#     C_W <= 401 (coefficient sums), C_W <= 196 (checked box cover)
#
@main
def run():
    g, d = bootstrap_thresholds(*SAMPLE, 12)
    print(f"sample: S_geo = {g}, D_up has {len(str(d.numerator))} digits in its numerator")
    print("test at S = 10^12:", bootstrap_test(Q(10) ** 12, SAMPLE, 12))
    print(f"C_W <= {math.ceil(C_W_EXPLICIT)} (coefficient sums), C_W <= 196 (checked box cover)")
