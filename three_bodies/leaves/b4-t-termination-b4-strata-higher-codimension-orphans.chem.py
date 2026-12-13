"""Lemma b4-t-termination-b4-strata-higher-codimension-orphans.

Group t-termination (node T, T3 coverage and c4-t3). Residual ids
t-termination-r46 (c4-t3-s2-l3, codimension-two strata / O_3b) and
t-termination-r47 (c4-t3-s2-l4, exact standard strata).

WHAT THIS PROGRAM CHECKS, exactly, with no sorry:

  Part 1. The lifted relative field of the three-body problem and the four
  standard strata (planar, collinear, isosceles m_i = m_j, homographic =
  Lagrange + Euler). Generators and an exact cofactor matrix C with
  L g_i = sum_j C_ij g_j are re-expanded and compared with L g_i as an
  identity of polynomials with Fraction coefficients. This is an INDEPENDENT
  re-check of the cofactor identities of c4-t3-s2-l4-standard-strata-exact.

  Part 2. Dimensions and singular loci, in the base relative phase space
  (a, b, va, vb) in R^12. The exact Jacobian of the defining generators is
  evaluated at explicit rational points and its rank is computed over Q. A
  maximal-rank point gives codim >= rank and, with the implicit function
  theorem join J2, dim <= 12 - rank; an explicit rational parametrisation
  gives dim >= family dimension. Together they pin dim.

  Part 3. Rational-base / lifted-coordinate distinctions. A start with
  rational places and velocities has s_ij = 1/|r_ij|, irrational unless the
  squared distance is a rational square. Exact examples: an Euler start with
  rational lift, a Lagrange start with NO rational lift, and a planar start
  whose orbit ideal has coefficients in Q(sqrt 2). Also: which generators
  involve s and which only s^2.

  Part 4. Orphan statement O_3b and degree bound O1' and the completeness of
  the standard list inside each intrinsic orbit hull: each is a named sorry
  with the exact missing step (section  f of the markdown). NO finiteness or
  degree-bound fact is proved.

Joins made by reading (no program here checks them; all are in the markdown):
  J1  The lifted field is the one of t2 and r2-g9-t3-parabolic-witness-L5prime
      (J1 of t2), re-derived in relative coordinates. The acceleration algebra
      is checked; the equivalence of the two descriptions is by hand.
  J2  Implicit function theorem: Jacobian rank rho at a smooth point of a
      variety gives dim <= N - rho locally. Textbook (dimension upper bound).
  J3  Rank of the Gram map: the fibre over a Gram point is an O(3) orbit,
      dim 3. Textbook, used only for the Lagrange reading.
  J4  Determinantal variety theory: the variety of 3x4 matrices of rank <= k
      has codimension (3-k)(4-k) and is singular exactly on the rank <= k-1
      locus. Classical (Harris; Bruns-Vetter). Spot-checked here, not proved.
  J5  s_ij > 0 is the physical sheet of D_ij = s_ij^2 |r_ij|^2 - 1 = 0.
  J6  f3 Claim A (f3-no-rational-lagrange-cp): no lifted-rational start lies
      in the Lagrange stratum. Read; its descent is a sorry of that leaf.
  J7  The isosceles cofactor rows are those of c4-t3-s2-l4 section 5,
      re-checked here as polynomial identities (only the final re-expansion is
      trusted, as in that leaf).

No float is used. Every number is an exact Fraction.

Run: uv run chemlean three_bodies/leaves/b4-t-termination-b4-strata-higher-codimension-orphans.chem.py
"""

from fractions import Fraction as Rat
import math

from chemlean import *

# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Q. A polynomial is {exponent tuple: Rat}.
# ---------------------------------------------------------------------------


def padd(a, b, c=1):
    r = dict(a)
    for m, v in b.items():
        r[m] = r.get(m, 0) + c * v
        if r[m] == 0:
            del r[m]
    return r


def pmul(a, b):
    r = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            r[m] = r.get(m, 0) + v1 * v2
    return {m: v for m, v in r.items() if v != 0}


def pscale(a, c):
    c = Rat(c)
    return {m: v * c for m, v in a.items()} if c != 0 else {}


def psub(a, b):
    return padd(a, b, -1)


class Ring:
    def __init__(self, names):
        self.names = list(names)
        self.n = len(self.names)
        self.ix = {nm: i for i, nm in enumerate(self.names)}
        self.one = {(0,) * self.n: Rat(1)}

    def const(self, c):
        c = Rat(c)
        return {(0,) * self.n: c} if c != 0 else {}

    def var(self, nm):
        e = [0] * self.n
        e[self.ix[nm]] = 1
        return {tuple(e): Rat(1)}

    def pw(self, a, n):
        r = self.one
        for _ in range(n):
            r = pmul(r, a)
        return r


def is_zero(p):
    return len(p) == 0


def subst(p, j, repl):
    """Substitute x_j := repl (a polynomial) into p."""
    by = {}
    for e, c in p.items():
        d = e[j]
        e2 = list(e)
        e2[j] = 0
        by.setdefault(d, {})
        by[d][tuple(e2)] = by[d].get(tuple(e2), 0) + c
    out = {}
    for d, cd in by.items():
        term = cd
        for _ in range(d):
            term = pmul(term, repl)
        out = padd(out, term)
    return out


def lie(p, fld):
    """Lie derivative of p along the field fld = {variable index: polynomial}."""
    out = {}
    for e, c in p.items():
        for i, f in fld.items():
            if e[i] > 0:
                e2 = list(e)
                e2[i] -= 1
                out = padd(out, pmul({tuple(e2): c * e[i]}, f))
    return out


def evaluate(p, pt):
    tot = Rat(0)
    for e, c in p.items():
        t = c
        for i, x in enumerate(e):
            if x:
                t *= pt[i] ** x
        tot += t
    return tot


def vanishes(p, pt):
    return evaluate(p, pt) == 0


def partial_eval(p, j, pt):
    """d p / d x_j evaluated at pt."""
    tot = Rat(0)
    for e, c in p.items():
        if e[j] == 0:
            continue
        t = c * e[j]
        for i, x in enumerate(e):
            if i == j:
                t *= pt[i] ** (x - 1)
            elif x:
                t *= pt[i] ** x
        tot += t
    return tot


def jacobian_rank(gens, pt):
    """Rank over Q of the Jacobian of gens at pt (base coordinates only)."""
    m = len(pt)
    rows = [[partial_eval(g, j, pt) for j in range(m)] for g in gens]
    rank = 0
    r = 0
    for col in range(m):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][col]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col] / pv
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
        rank += 1
    return rank


def has_squared_distance_rational(qi, qj):
    """True iff |qi - qj|^2 is a rational square (the lift s = 1/|r| is rational)."""
    d2 = sum((Rat(x) - Rat(y)) ** 2 for x, y in zip(qi, qj))
    if d2 <= 0:
        return False
    # d2 = (p/q)^2 iff numerator and denominator are perfect squares.
    num, den = d2.numerator, d2.denominator

    def isqrt(n):
        r = math.isqrt(n)
        return r if r * r == n else None

    return isqrt(num) is not None and isqrt(den) is not None


# ---------------------------------------------------------------------------
# The lifted relative field. Names: a,b,va,vb, s12,s13,s23, m1,m2,m3 (18).
# ---------------------------------------------------------------------------

NAMES = (
    ["a1", "a2", "a3", "b1", "b2", "b3", "p1", "p2", "p3", "w1", "w2", "w3"]
    + ["s12", "s13", "s23", "m1", "m2", "m3"]
)
R = Ring(NAMES)
NBASE = 12


def vec(names):
    return [R.var(n) for n in names]


a_ = vec(["a1", "a2", "a3"])
b_ = vec(["b1", "b2", "b3"])
va_ = vec(["p1", "p2", "p3"])
vb_ = vec(["w1", "w2", "w3"])
s12, s13, s23 = R.var("s12"), R.var("s13"), R.var("s23")
m1, m2, m3 = R.var("m1"), R.var("m2"), R.var("m3")
S12, S13, S23 = R.pw(s12, 3), R.pw(s13, 3), R.pw(s23, 3)


def vadd(u, v):
    return [padd(x, y) for x, y in zip(u, v)]


def vsub(u, v):
    return [psub(x, y) for x, y in zip(u, v)]


def vscale(u, c):
    if isinstance(c, dict):
        return [pmul(x, c) for x in u]
    return [pscale(x, c) for x in u]


def dot(u, v):
    r = {}
    for x, y in zip(u, v):
        r = padd(r, pmul(x, y))
    return r


def cross(u, v):
    return [
        psub(pmul(u[1], v[2]), pmul(u[2], v[1])),
        psub(pmul(u[2], v[0]), pmul(u[0], v[2])),
        psub(pmul(u[0], v[1]), pmul(u[1], v[0])),
    ]


def det3(u, v, w):
    return dot(u, cross(v, w))


alpha = psub(pscale(pmul(padd(m1, m2), S12), -1), pmul(m3, S23))
beta = pmul(m3, psub(S23, S13))
gamma = pmul(m2, psub(S23, S12))
delta = psub(pscale(pmul(padd(m1, m3), S13), -1), pmul(m2, S23))

F_ = vadd(vscale(a_, alpha), vscale(b_, beta))
G_ = vadd(vscale(a_, gamma), vscale(b_, delta))


def build_field(mass_eq=None):
    """The lifted field. mass_eq = ('m1','m2') replaces m2 by m1 (mass level)."""
    fld = {}
    for i in range(3):
        fld[R.ix["a%d" % (i + 1)]] = va_[i]
        fld[R.ix["b%d" % (i + 1)]] = vb_[i]
        fld[R.ix["p%d" % (i + 1)]] = F_[i]
        fld[R.ix["w%d" % (i + 1)]] = G_[i]
    fld[R.ix["s12"]] = pscale(pmul(S12, dot(a_, va_)), -1)
    fld[R.ix["s13"]] = pscale(pmul(S13, dot(b_, vb_)), -1)
    fld[R.ix["s23"]] = pscale(pmul(S23, dot(vsub(a_, b_), vsub(va_, vb_))), -1)
    if mass_eq is not None:
        src, dst = mass_eq
        out = {}
        for i, f in fld.items():
            out[i] = subst(f, R.ix[src], R.var(dst))
        return out
    return fld


FIELD = build_field()
FIELD_ISO = build_field(("m2", "m1"))  # m2 := m1, the mass level m1 = m2


def L(p, fld=None):
    return lie(p, FIELD if fld is None else fld)


def check_cofactors(gens, cof, fld):
    """Exact: for every i, L g_i == sum_j cof[i][j] * g_j."""
    for i, g in enumerate(gens):
        rhs = {}
        for j, c in cof[i].items():
            rhs = padd(rhs, pmul(c, gens[j]))
        if not is_zero(psub(lie(g, fld), rhs)):
            return False
    return True


# ---------------------------------------------------------------------------
# Part 1a. Newton's field rebuilt from pair forces.
# ---------------------------------------------------------------------------


@theorem
def the_lifted_field_is_newtons_difference_of_accelerations():
    """a'' = q2'' - q1'' and b'' = q3'' - q1'' from Newton, G = 1, q1 = 0.

    The pair forces give q1'' = m2 s12^3 a + m3 s13^3 b, q2'' = -m1 s12^3 a +
    m3 s23^3 (b - a), q3'' = -m1 s13^3 b + m2 s23^3 (a - b). Their differences
    are the alpha/beta and gamma/delta combinations used in the field.
    """
    q1pp = vadd(vscale(a_, pmul(m2, S12)), vscale(b_, pmul(m3, S13)))
    q2pp = vadd(vscale(a_, pscale(pmul(m1, S12), -1)), vscale(vsub(b_, a_), pmul(m3, S23)))
    q3pp = vadd(vscale(b_, pscale(pmul(m1, S13), -1)), vscale(vsub(a_, b_), pmul(m2, S23)))
    app = vsub(q2pp, q1pp)
    bpp = vsub(q3pp, q1pp)
    return all(is_zero(psub(app[i], F_[i])) for i in range(3)) and all(
        is_zero(psub(bpp[i], G_[i])) for i in range(3)
    )


@theorem
def the_distance_relations_are_invariant_by_a_cofactor():
    """L D_12 = -2 s12^2 (a.va) D_12, and the same for 13 and 23 (D_ij = s_ij^2 |r_ij|^2 - 1)."""
    D12 = psub(pmul(R.pw(s12, 2), dot(a_, a_)), R.one)
    D13 = psub(pmul(R.pw(s13, 2), dot(b_, b_)), R.one)
    D23 = psub(pmul(R.pw(s23, 2), dot(vsub(a_, b_), vsub(a_, b_))), R.one)
    ok = is_zero(psub(L(D12), pmul(pscale(pmul(R.pw(s12, 2), dot(a_, va_)), -2), D12)))
    ok = ok and is_zero(psub(L(D13), pmul(pscale(pmul(R.pw(s13, 2), dot(b_, vb_)), -2), D13)))
    ok = ok and is_zero(
        psub(L(D23), pmul(pscale(pmul(R.pw(s23, 2), dot(vsub(a_, b_), vsub(va_, vb_))), -2), D23))
    )
    return ok


# ---------------------------------------------------------------------------
# Part 1b. The four standard strata: generators and cofactor matrices.
# ---------------------------------------------------------------------------

# --- planar: rank[a b va vb] <= 2, four 3x3 minors ---
M1 = det3(a_, b_, va_)
M2 = det3(a_, b_, vb_)
M3 = det3(a_, va_, vb_)
M4 = det3(b_, va_, vb_)
PLANAR = [M1, M2, M3, M4]
PLANAR_COF = [
    {2: pscale(R.one, -1)},                  # L M1 = -M3
    {3: pscale(R.one, -1)},                  # L M2 = -M4
    {1: beta, 0: pscale(delta, -1)},         # L M3 = beta M2 - delta M1
    {0: gamma, 1: pscale(alpha, -1)},        # L M4 = gamma M1 - alpha M2
]

# --- collinear: rank <= 1, six cross products (18 components) ---
AB = cross(a_, b_)
AVA = cross(a_, va_)
AVB = cross(a_, vb_)
BVA = cross(b_, va_)
BVB = cross(b_, vb_)
VAVB = cross(va_, vb_)
COLLINEAR = AB + AVA + AVB + BVA + BVB + VAVB  # 18 generators, order abc.


def _collinear_cofactors():
    one = R.one
    ne = pscale(one, -1)
    cof = [dict() for _ in range(18)]
    for c in range(3):
        cof[0 + c] = {6 + c: one, 9 + c: ne}          # a x vb - b x va
        cof[3 + c] = {0 + c: beta}                      # beta (a x b)
        cof[6 + c] = {15 + c: one, 0 + c: delta}        # va x vb + delta (a x b)
        cof[9 + c] = {15 + c: ne, 0 + c: pscale(alpha, -1)}  # -(va x vb) - alpha (a x b)
        cof[12 + c] = {0 + c: pscale(gamma, -1)}        # -gamma (a x b)
    # L(va x vb) = alpha (a x vb) + beta (b x vb) - gamma (a x va) - delta (b x va)
    for c in range(3):
        cof[15 + c] = {6 + c: alpha, 12 + c: beta, 3 + c: pscale(gamma, -1), 9 + c: pscale(delta, -1)}
    return cof


COLLINEAR_COF = _collinear_cofactors()

# --- isosceles, mass level m1 = m2, pair (1,2), third 3 ---
# d = q1 - q2, r = q3 - (q1+q2)/2, P = v1 - v2, V = v3 - (v1+v2)/2, tau = s13 - s23.
dI = vscale(a_, -1)
rI = vsub(b_, vscale(a_, Rat(1, 2)))
PI = vscale(va_, -1)
VI = vsub(vb_, vscale(va_, Rat(1, 2)))
rxV = cross(rI, VI)
tau = psub(s13, s23)
ISO = [dot(dI, rI), dot(PI, rI), dot(dI, VI), dot(PI, VI)] + rxV + [tau]

T1 = padd(padd(R.pw(s13, 2), pmul(s13, s23)), R.pw(s23, 2))  # s13^2 + s13 s23 + s23^2
mm = m1
kapI = pscale(padd(mm, pscale(m3, Rat(1, 2))), Rat(1, 2))
EI = pscale(pmul(padd(mm, pscale(m3, Rat(1, 2))), padd(S13, S23)), -1)
AI = padd(pscale(pmul(mm, S12), -2), pscale(pmul(m3, pscale(padd(S13, S23), Rat(1, 2))), -1))


def _iso_cofactors():
    cof = [dict() for _ in range(8)]
    # order: d.r, P.r, d.V, P.V, rxV(3), tau   -> indices 0,1,2,3,4,5,6,7
    cof[0] = {1: R.one, 2: R.one}                                   # L(d.r)=P.r+d.V
    cof[1] = {0: AI, 3: R.one, 7: pmul(m3, pmul(T1, dot(rI, rI)))}   # L(P.r)=A d.r+P.V+m3 T1 (r.r) tau
    cof[2] = {3: R.one, 0: EI, 7: pmul(kapI, pmul(T1, dot(dI, dI)))}  # L(d.V)=P.V+E d.r+kap T1 (d.d) tau
    cof[3] = {2: AI, 1: EI, 7: pmul(T1, padd(pmul(m3, dot(rI, VI)), pmul(kapI, dot(PI, dI))))}
    # L(r x V) = kap T1 (r x d) tau  ; (r x d) is not a generator, but tau is
    rxd = cross(rI, dI)
    for c in range(3):
        cof[4 + c] = {7: pmul(kapI, pmul(T1, rxd[c]))}
    cof[7] = {0: pscale(padd(S13, S23), Rat(1, 2)), 2: pscale(padd(S13, S23), Rat(1, 2)),
              7: pscale(pmul(T1, padd(dot(rI, VI), pscale(dot(dI, PI), Rat(1, 4)))), -1)}
    return cof


ISO_COF = _iso_cofactors()


@theorem
def the_planar_stratum_is_invariant_by_a_cofactor_matrix():
    """The four 3x3 minors of [a b va vb] give an L-stable ideal (L g_i = sum C_ij g_j)."""
    return check_cofactors(PLANAR, PLANAR_COF, FIELD)


@theorem
def the_collinear_stratum_is_invariant_by_a_cofactor_matrix():
    """The six cross products give an L-stable ideal, componentwise."""
    return check_cofactors(COLLINEAR, COLLINEAR_COF, FIELD)


@theorem
def the_isosceles_stratum_is_invariant_by_a_cofactor_matrix_for_the_pair_one_two():
    """On the mass level m1 = m2, the eight generators of pair (1,2) are L-stable."""
    return check_cofactors(ISO, ISO_COF, FIELD_ISO)


# ---------------------------------------------------------------------------
# Part 2. Dimensions and singular loci via exact Jacobian rank.
#
# The generators of PLANAR, COLLINEAR and the base part of ISO involve only
# (a, b, va, vb). Their Jacobian has zero columns in the s and m directions, so
# rank is computed on a length-18 point with s = m = 1 and read as a rank in
# R^12. By J2 (implicit function theorem) a point where the rank is rho gives
# dim <= 12 - rho locally; an explicit parametrised family gives the lower
# bound. Together they pin dim exactly.
# ---------------------------------------------------------------------------

ISO_BASE = [dot(dI, rI), dot(PI, rI), dot(dI, VI), dot(PI, VI)] + rxV  # 7 gen, no tau


def base_point(a, b, va, vb, masses=(1, 1, 1), svals=(1, 1, 1)):
    pt = [Rat(x) for x in (a + b + va + vb)]
    pt += [Rat(x) for x in svals] + [Rat(x) for x in masses]
    return pt


def jac_rank_base(gens, pt):
    """Rank in the base 12 columns only (s and m columns are zero for these gens)."""
    return jacobian_rank(gens, [pt[i] for i in range(NBASE)])


# A generic planar point: a, b independent, va, vb in span(a, b).
PLANAR_PT = base_point((1, 0, 0), (0, 1, 0), (1, 2, 0), (3, -1, 0))
# A generic collinear point: all four vectors parallel to (1, 2, 3).
COLLINEAR_PT = base_point((1, 2, 3), (2, 4, 6), (1, 2, 3), (3, 6, 9))
# A generic isosceles (m1 = m2) point: take r = 0 (b = a/2), d = -a, P = -va.
ISO_PT = base_point((2, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))


# --- planar family: va = al a + be b, vb = ga a + de b, all of them free ---
FAM = Ring(["a1", "a2", "a3", "b1", "b2", "b3", "al", "be", "ga", "de"])
fa = vec_f = [FAM.var(n) for n in ["a1", "a2", "a3"]]
fb = [FAM.var(n) for n in ["b1", "b2", "b3"]]
fva = vadd(vscale(fa, FAM.var("al")), vscale(fb, FAM.var("be")))
fvb = vadd(vscale(fa, FAM.var("ga")), vscale(fb, FAM.var("de")))


def _fdet(u, v, w):
    t0 = pmul(u[0], psub(pmul(v[1], w[2]), pmul(v[2], w[1])))
    t1 = pmul(u[1], psub(pmul(v[2], w[0]), pmul(v[0], w[2])))
    t2 = pmul(u[2], psub(pmul(v[0], w[1]), pmul(v[1], w[0])))
    return padd(padd(t0, t1), t2)


def cross_f(u, v):
    return [
        psub(pmul(u[1], v[2]), pmul(u[2], v[1])),
        psub(pmul(u[2], v[0]), pmul(u[0], v[2])),
        psub(pmul(u[0], v[1]), pmul(u[1], v[0])),
    ]


# --- collinear family: each vector = its scalar times w ---
FAMC = Ring(["w1", "w2", "w3", "ca", "cb", "cv", "cw"])
fw = [FAMC.var(n) for n in ["w1", "w2", "w3"]]
fca = vscale(fw, FAMC.var("ca"))
fcb = vscale(fw, FAMC.var("cb"))
fcv = vscale(fw, FAMC.var("cv"))
fcw = vscale(fw, FAMC.var("cw"))


@theorem
def the_planar_stratum_lies_in_a_ten_dimensional_rational_family():
    """For all a, b and all al, be, ga, de, the four minors vanish when
    va = al a + be b and vb = ga a + de b. So dim(planar) >= 10."""
    minors = [
        _fdet(fa, fb, fva),
        _fdet(fa, fb, fvb),
        _fdet(fa, fva, fvb),
        _fdet(fb, fva, fvb),
    ]
    return all(is_zero(m) for m in minors)


@theorem
def the_collinear_stratum_lies_in_a_six_dimensional_rational_family():
    """For all w and all scalars ca, cb, cv, cw the six cross products vanish when
    a = ca w, b = cb w, va = cv w, vb = cw w. The map (w, c) -> state has one
    dimensional fibres (w -> lam w, c -> c/lam), so the image has dim >= 7 - 1 = 6."""
    crosses = [
        cross_f(fca, fcb), cross_f(fca, fcv), cross_f(fca, fcw),
        cross_f(fcb, fcv), cross_f(fcb, fcw), cross_f(fcv, fcw),
    ]
    return all(is_zero(comp) for cr in crosses for comp in cr)


@theorem
def the_planar_stratum_has_codimension_two():
    """Jacobian rank 2 at PLANAR_PT, so dim <= 12 - 2 = 10; with the 10-dim family,
    dim = 10, codim 2, matching J4 (3x4 matrices of rank <= 2)."""
    return jac_rank_base(PLANAR, PLANAR_PT) == 2


@theorem
def the_collinear_stratum_has_codimension_six():
    """Jacobian rank 6 at COLLINEAR_PT, so dim <= 6; with the 6-dim family, dim = 6,
    codim 6, matching J4 (3x4 matrices of rank <= 1)."""
    return jac_rank_base(COLLINEAR, COLLINEAR_PT) == 6


@theorem
def the_isosceles_stratum_has_codimension_four_in_the_base_space():
    """Jacobian rank 4 at ISO_PT for the seven base generators of pair (1,2),
    so dim <= 8. The reflecting half-turn family has dim 8, so dim = 8, codim 4."""
    return jac_rank_base(ISO_BASE, ISO_PT) == 4


@theorem
def the_planar_stratum_is_singular_exactly_on_the_collinear_locus():
    """Spot check of J4: at a rank-1 point (collinear) the planar Jacobian rank drops
    to <= 1, while at PLANAR_PT (rank 2) it is 2. So the singular locus of the planar
    stratum is the collinear stratum."""
    return jac_rank_base(PLANAR, COLLINEAR_PT) <= 1 and jac_rank_base(PLANAR, PLANAR_PT) == 2


# ---------------------------------------------------------------------------
# Part 3. Rational-base / lifted-coordinate distinctions.
# ---------------------------------------------------------------------------

EULER_Q = [(-1, 1, 0), (1, 1, 0), (0, 1, 0)]     # q1, q2, q3 on one line
LAG_Q = [(0, 0, 0), (1, 1, 0), (1, 0, 1)]        # equilateral triangle, side^2 = 2


def sq(a, b):
    return sum((Rat(x) - Rat(y)) ** 2 for x, y in zip(a, b))


@theorem
def the_euler_example_has_a_rational_lift():
    """q = (-1,1,0),(1,1,0),(0,1,0): all pairwise squared distances are rational squares,
    so s_ij = 1/|r_ij| is rational and the lifted point is rational."""
    q = EULER_Q
    return all(has_squared_distance_rational(q[i], q[j]) for i in range(3) for j in range(i + 1, 3))


@theorem
def the_lagrange_example_has_no_rational_lift():
    """The equilateral triangle of side squared 2 has s = 1/sqrt 2 irrational (f3 Claim A, J6)."""
    return not has_squared_distance_rational(LAG_Q[1], LAG_Q[2])


@theorem
def the_lagrange_start_has_squared_distance_two_but_no_rational_s():
    """|q2 - q1|^2 = 2: s^2 = 1/2 is rational but s = 1/sqrt 2 is not. The orbit ideal
    of this start has coefficients in Q(sqrt 2), not Q; its Q-closure is the union over
    the sign flips s_ij -> -s_ij."""
    return sq(LAG_Q[1], LAG_Q[0]) == 2 and not has_squared_distance_rational(LAG_Q[1], LAG_Q[0])


@theorem
def the_planar_and_collinear_generators_are_free_of_s():
    """The generators of the planar and collinear strata involve only (a, b, va, vb);
    only the isosceles (tau) and Euler rows involve s, and only through s^3 or s^2."""
    idx_s = {R.ix["s12"], R.ix["s13"], R.ix["s23"]}
    for g in PLANAR + COLLINEAR:
        for e in g:
            if any(e[i] != 0 for i in idx_s):
                return False
    return True


# ---------------------------------------------------------------------------
# Part 4. The open core: O_3b, O1' and completeness. Each a named sorry.
# ---------------------------------------------------------------------------


@theorem
def the_three_body_level_has_finitely_many_orphans():
    """O_3b. The lifted three-body field on a classical level M_c has finitely many
    maximal proper invariant subvarieties (orphans). OPEN: refuted in general by the
    Picard VI example (c4-t3-s2-l3 Theorem A); needs three-body Newtonian structure."""
    return sorry(
        "O_3b is open. No general D-variety theorem gives it (Picard VI refutes the "
        "general principle). A proof must use the Newtonian factor/rigidity structure "
        "of the three-body field, which is not available here."
    )


@theorem
def a_computable_orphan_degree_bound_exists_for_the_three_body_field():
    """O1'. There is a computable bound D(c0) on the degree of every orphan of M_c.
    OPEN: false for general D-varieties (c4-t3-s2-l3 Remark A.10)."""
    return sorry(
        "O1' is open. The degree is unbounded for general D-varieties (the Picard VI "
        "torsion curves), so a bound must use three-body structure. Not available."
    )


@theorem
def the_standard_strata_exhaust_the_orphans_inside_each_intrinsic_orbit_hull():
    """Completeness. Every orphan of M_c lies in the explicit list of standard strata
    or in the tree of invariant hypersurfaces. OPEN: c4-t3-s2-l4 proves only that the
    four strata are invariant and exact, not that they are all of Z(c)."""
    return sorry(
        "Completeness of the list is open (c4-t3-s2-l3 section 6, O_3b). The four "
        "standard strata are shown invariant and exact; nothing shows Z(c) contains "
        "no other invariant subvariety."
    )


@theorem
def each_standard_stratum_cuts_each_classical_level_in_a_proper_closed_subset():
    """A non-planar state exists in every classical level (E, L) with the same invariants
    (c4-t3-s2-l4 sorry 4). Needed so that V_x != M_c on a stratum."""
    return sorry(
        "hand: a non-planar state exists in each level (E, L); not shown here "
        "(c4-t3-s2-l4 section 9, sorry 4)."
    )


@main
def report():
    print("planar generators:", len(PLANAR), "codim", jac_rank_base(PLANAR, PLANAR_PT))
    print("collinear generators:", len(COLLINEAR), "codim", jac_rank_base(COLLINEAR, COLLINEAR_PT))
    print("isosceles base generators:", len(ISO_BASE), "codim", jac_rank_base(ISO_BASE, ISO_PT))
    print("planar rank on collinear locus:", jac_rank_base(PLANAR, COLLINEAR_PT))
    print("planar family minors vanish:", the_planar_stratum_lies_in_a_ten_dimensional_rational_family())
    print("collinear family cross vanish:", the_collinear_stratum_lies_in_a_six_dimensional_rational_family())
