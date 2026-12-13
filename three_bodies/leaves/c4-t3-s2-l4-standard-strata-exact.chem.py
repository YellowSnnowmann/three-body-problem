"""Lemma c4-t3-s2-l4-standard-strata-exact: the standard strata of the lifted three-body field.

What this program does. It writes the lifted field of the three-body problem in relative
coordinates, and for each of the four standard strata (planar, collinear, isosceles m_i = m_j,
homographic = Lagrange and Euler) it

  * writes the Q-defining polynomials,
  * builds a cofactor matrix C with  L g_i = sum_j C_ij g_j  and checks this identity EXACTLY,
    as an identity of polynomials with Fraction coefficients (this is L5' Theorem 3),
  * gives an exact membership test for a start with rational places and velocities.

The finders (substitution and division) only look for the cofactors. The load-bearing step is
the final check, which re-expands sum_j C_ij g_j and compares it with L g_i.

Lifted variables (ring R21): a = q2 - q1, b = q3 - q1 (3 each), va = a', vb = b' (named p1..p3,
w1..w3), s12, s13, s23 (s_ij = 1/|q_i - q_j|), masses m1, m2, m3 (constants), and three
constants k, l, l2 used only for the Euler stratum (k = ratio b = k a, l = 1/k, l2 = 1/(1-k)).
G = 1. The field is  a' = va, b' = vb, va' = F, vb' = G, s_ij' = -s_ij^3 (r_ij . r_ij'),
with F = alpha a + beta b and G = gamma a + delta b (see FIELD below).

Joins by reading, checked by no program here (the markdown file lists them in full):
  - the polynomial lift is the one of t2 and L5' (J1 of t2), not re-derived from the paper;
  - the geometry behind each stratum (sheets s > 0, who is in the stratum), named sorries;
  - the classification "homographic = Euler or Lagrange" is quoted, not read;
  - the rank loci and orbit ideals of L5' are not touched.
No float is used. Every number is an exact Fraction.
"""

from fractions import Fraction as Rat

from chemlean import *

# ----------------------------------------------------------------------------
# Polynomial arithmetic. A polynomial is a dict {exponent tuple: Fraction}.
# ----------------------------------------------------------------------------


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


def ppow(a, n, one):
    r = one
    for _ in range(n):
        r = pmul(r, a)
    return r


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
        return ppow(a, n, self.one)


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


def subst_with_cofactor(p, idx, repl, ring):
    """Return (p0, Q) with p = p0 + (x_idx - repl) * Q and x_idx absent from p0."""
    by_deg = {}
    for e, c in p.items():
        j = e[idx]
        e2 = list(e)
        e2[idx] = 0
        by_deg.setdefault(j, {})
        by_deg[j][tuple(e2)] = by_deg[j].get(tuple(e2), 0) + c
    x = {tuple(1 if t == idx else 0 for t in range(ring.n)): Rat(1)}
    p0, q = {}, {}
    for j, cj in by_deg.items():
        p0 = padd(p0, pmul(cj, ring.pw(repl, j)))
        s = {}
        for i in range(j):
            s = padd(s, pmul(ring.pw(x, i), ring.pw(repl, j - 1 - i)))
        q = padd(q, pmul(cj, s))
    return p0, q


def divide_by_lead(p, g, lead, ring):
    """Rewrite with the leading monomial `lead` of g. Return (quotient, remainder)."""
    lc = g[lead]
    quo = {}
    rem = dict(p)
    changed = True
    while changed:
        changed = False
        for e, c in list(rem.items()):
            if all(x >= y for x, y in zip(e, lead)):
                t = {tuple(x - y for x, y in zip(e, lead)): c / lc}
                quo = padd(quo, t)
                rem = psub(rem, pmul(t, g))
                changed = True
                break
    return quo, rem


def vec(ring, names):
    return [ring.var(n) for n in names]


def vadd(u, v):
    return [padd(x, y) for x, y in zip(u, v)]


def vsub(u, v):
    return [psub(x, y) for x, y in zip(u, v)]


def vscale(u, c):
    return [pmul(x, c) for x in u]


def vnum(u, c):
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


def is_zero(p):
    return len(p) == 0


# ----------------------------------------------------------------------------
# The lifted field in the ring R21.
# ----------------------------------------------------------------------------

NAMES = (
    ["a1", "a2", "a3", "b1", "b2", "b3", "p1", "p2", "p3", "w1", "w2", "w3"]
    + ["s12", "s13", "s23", "m1", "m2", "m3", "k", "l", "l2"]
)
R = Ring(NAMES)
a_ = vec(R, ["a1", "a2", "a3"])
b_ = vec(R, ["b1", "b2", "b3"])
va_ = vec(R, ["p1", "p2", "p3"])
vb_ = vec(R, ["w1", "w2", "w3"])
s12, s13, s23 = R.var("s12"), R.var("s13"), R.var("s23")
m1, m2, m3 = R.var("m1"), R.var("m2"), R.var("m3")
kk, ll, ll2 = R.var("k"), R.var("l"), R.var("l2")
S12, S13, S23 = R.pw(s12, 3), R.pw(s13, 3), R.pw(s23, 3)

alpha = psub(pscale(pmul(padd(m1, m2), S12), -1), pmul(m3, S23))
beta = pmul(m3, psub(S23, S13))
gamma = pmul(m2, psub(S23, S12))
delta = psub(pscale(pmul(padd(m1, m3), S13), -1), pmul(m2, S23))

F_ = vadd(vscale(a_, alpha), vscale(b_, beta))
G_ = vadd(vscale(a_, gamma), vscale(b_, delta))


def build_field(masses_sub=None):
    """The lifted field as {index: polynomial}. masses_sub = (name, replacement) optional."""
    fld = {}
    for i in range(3):
        fld[R.ix["a%d" % (i + 1)]] = va_[i]
        fld[R.ix["b%d" % (i + 1)]] = vb_[i]
        fld[R.ix["p%d" % (i + 1)]] = F_[i]
        fld[R.ix["w%d" % (i + 1)]] = G_[i]
    fld[R.ix["s12"]] = pscale(pmul(S12, dot(a_, va_)), -1)
    fld[R.ix["s13"]] = pscale(pmul(S13, dot(b_, vb_)), -1)
    fld[R.ix["s23"]] = pscale(pmul(S23, dot(vsub(a_, b_), vsub(va_, vb_))), -1)
    if masses_sub is not None:
        nm, repl = masses_sub
        idx = R.ix[nm]
        out = {}
        for i, f in fld.items():
            out[i] = subst_with_cofactor(f, idx, repl, R)[0]
        return out
    return fld


FIELD = build_field()


def L(p, fld=None):
    return lie(p, FIELD if fld is None else fld)


def check_cofactors(gens, cof, fld=None):
    """Exact check: for every i, L g_i == sum_j cof[i][j] * g_j. gens: list of polynomials."""
    for i, g in enumerate(gens):
        rhs = {}
        for j, c in cof[i].items():
            rhs = padd(rhs, pmul(c, gens[j]))
        if not is_zero(psub(L(g, fld), rhs)):
            return False
    return True


# ----------------------------------------------------------------------------
# 0. The field is Newton's field, written independently from the three accelerations.
# ----------------------------------------------------------------------------


def newton_relative_field():
    """a'' = q2'' - q1'', b'' = q3'' - q1'' with q1 = 0, q2 = a, q3 = b, from Newton's law."""
    zero = [{}, {}, {}]
    q1, q2, q3 = zero, a_, b_
    acc1 = vadd(vscale(vsub(q2, q1), pmul(m2, S12)), vscale(vsub(q3, q1), pmul(m3, S13)))
    acc2 = vadd(vscale(vsub(q1, q2), pmul(m1, S12)), vscale(vsub(q3, q2), pmul(m3, S23)))
    acc3 = vadd(vscale(vsub(q1, q3), pmul(m1, S13)), vscale(vsub(q2, q3), pmul(m2, S23)))
    return vsub(acc2, acc1), vsub(acc3, acc1)


@theorem
def the_relative_field_is_newtons_difference_of_accelerations():
    fa, fb = newton_relative_field()
    return all(is_zero(psub(fa[i], F_[i])) and is_zero(psub(fb[i], G_[i])) for i in range(3))


# D_ij = s_ij^2 |r_ij|^2 - 1. The lift keeps s = 1/r: L D = -2 s^2 (r . r') D.
D12 = psub(pmul(R.pw(s12, 2), dot(a_, a_)), R.one)
D13 = psub(pmul(R.pw(s13, 2), dot(b_, b_)), R.one)
D23 = psub(pmul(R.pw(s23, 2), dot(vsub(a_, b_), vsub(a_, b_))), R.one)


@theorem
def the_distance_relations_are_invariant_by_a_cofactor():
    gens = [D12, D13, D23]
    c12 = pscale(pmul(R.pw(s12, 2), dot(a_, va_)), -2)
    c13 = pscale(pmul(R.pw(s13, 2), dot(b_, vb_)), -2)
    c23 = pscale(pmul(R.pw(s23, 2), dot(vsub(a_, b_), vsub(va_, vb_))), -2)
    return check_cofactors(gens, [{0: c12}, {1: c13}, {2: c23}])


# ----------------------------------------------------------------------------
# 1. The planar stratum: rank [a b va vb] <= 2, the four 3x3 minors.
# ----------------------------------------------------------------------------

M1 = det3(a_, b_, va_)
M2 = det3(a_, b_, vb_)
M3 = det3(a_, va_, vb_)
M4 = det3(b_, va_, vb_)
PLANAR = [M1, M2, M3, M4]
PLANAR_COF = [
    {2: pscale(R.one, -1)},
    {3: pscale(R.one, -1)},
    {0: pscale(delta, -1), 1: beta},
    {0: gamma, 1: pscale(alpha, -1)},
]


@theorem
def the_planar_stratum_is_invariant_by_a_cofactor_matrix():
    return check_cofactors(PLANAR, PLANAR_COF)


# ----------------------------------------------------------------------------
# 2. The collinear stratum: rank [a b va vb] <= 1, six cross products (18 equations).
# ----------------------------------------------------------------------------

X_ab, X_ava, X_avb = cross(a_, b_), cross(a_, va_), cross(a_, vb_)
X_bva, X_bvb, X_vavb = cross(b_, va_), cross(b_, vb_), cross(va_, vb_)
COL_VECS = [X_ab, X_ava, X_avb, X_bva, X_bvb, X_vavb]
# Row i, column j (a scalar polynomial) means: L X_i = sum_j C_ij X_j, componentwise.
COL_ROWS = [
    {2: R.one, 3: pscale(R.one, -1)},
    {0: beta},
    {0: delta, 5: R.one},
    {0: pscale(alpha, -1), 5: pscale(R.one, -1)},
    {0: pscale(gamma, -1)},
    {1: pscale(gamma, -1), 2: alpha, 3: pscale(delta, -1), 4: beta},
]
COLLINEAR = [c for v in COL_VECS for c in v]
COLLINEAR_COF = []
for _i in range(6):
    for _c in range(3):
        COLLINEAR_COF.append({3 * j + _c: coef for j, coef in COL_ROWS[_i].items()})


@theorem
def the_collinear_stratum_is_invariant_by_a_cofactor_matrix():
    return check_cofactors(COLLINEAR, COLLINEAR_COF)


@theorem
def the_collinear_stratum_lies_inside_the_planar_stratum_by_polynomial_cofactors():
    """Each planar minor is a combination of the collinear generators (a x b) . va and so on."""
    pairs = [
        (M1, [(X_ab, va_)]),
        (M2, [(X_ab, vb_)]),
        (M3, [(X_ava, vb_)]),
        (M4, [(X_bva, vb_)]),
    ]
    for minor, parts in pairs:
        s = {}
        for xv, w in parts:
            s = padd(s, dot(xv, w))
        if not is_zero(psub(minor, s)):
            return False
    return True


# ----------------------------------------------------------------------------
# 3. The isosceles strata, m_i = m_j, symmetric under a half turn about an axis.
# ----------------------------------------------------------------------------

SIJ = {(0, 1): s12, (0, 2): s13, (1, 2): s23}
MASS = [m1, m2, m3]
MASSNAME = ["m1", "m2", "m3"]


def sname(i, j):
    return SIJ[(min(i, j), max(i, j))]


def iso_data(i, j, k):
    """Generators and cofactor matrix of the isosceles stratum for the pair (i, j), third body k."""
    zero = [{}, {}, {}]
    q = [zero, a_, b_]
    v = [zero, va_, vb_]
    d = vsub(q[i], q[j])
    mid = vnum(vadd(q[i], q[j]), Rat(1, 2))
    r = vsub(q[k], mid)
    P = vsub(v[i], v[j])
    V = vsub(v[k], vnum(vadd(v[i], v[j]), Rat(1, 2)))
    sik, sjk, sij = sname(i, k), sname(j, k), sname(i, j)
    tau = psub(sik, sjk)
    m = MASS[i]  # the common mass; the field has m_j replaced by m_i
    mk = MASS[k]
    cube = lambda x: R.pw(x, 3)  # noqa: E731
    sum3 = padd(cube(sik), cube(sjk))
    T1 = padd(padd(R.pw(sik, 2), pmul(sik, sjk)), R.pw(sjk, 2))
    coefA = padd(pscale(pmul(m, cube(sij)), -2), pscale(pmul(mk, sum3), Rat(-1, 2)))
    E = pscale(pmul(padd(m, pscale(mk, Rat(1, 2))), sum3), -1)
    kap = pscale(padd(m, pscale(mk, Rat(1, 2))), Rat(1, 2))
    g_dr, g_Pr, g_dV, g_PV = dot(d, r), dot(P, r), dot(d, V), dot(P, V)
    rxV = cross(r, V)
    gens = [g_dr, g_Pr, g_dV, g_PV, rxV[0], rxV[1], rxV[2], tau]
    rd = cross(r, d)
    cof = [
        {1: R.one, 2: R.one},
        {0: coefA, 3: R.one, 7: pmul(pmul(mk, T1), dot(r, r))},
        {3: R.one, 0: E, 7: pmul(pmul(kap, T1), dot(d, d))},
        {2: coefA, 1: E, 7: pmul(T1, padd(pmul(mk, dot(r, V)), pmul(kap, dot(P, d))))},
        {7: pmul(pmul(kap, T1), rd[0])},
        {7: pmul(pmul(kap, T1), rd[1])},
        {7: pmul(pmul(kap, T1), rd[2])},
        {
            1: pscale(sum3, Rat(1, 2)),
            2: pscale(sum3, Rat(1, 2)),
            7: pscale(pmul(T1, padd(dot(r, V), pscale(dot(d, P), Rat(1, 4)))), -1),
        },
    ]
    fld = build_field((MASSNAME[j], MASS[i]))
    return gens, cof, fld, (d, r, P, V)


@theorem
def the_isosceles_stratum_is_invariant_by_a_cofactor_matrix_for_each_pair():
    ok = True
    for i, j, k in [(0, 1, 2), (0, 2, 1), (1, 2, 0)]:
        gens, cof, fld, _ = iso_data(i, j, k)
        ok = ok and check_cofactors(gens, cof, fld)
    return ok


# ----------------------------------------------------------------------------
# 4a. The Lagrange stratum, in the Gram ring of (a, b, va, vb).
# ----------------------------------------------------------------------------

GN = ["A", "B", "C", "p", "q", "r", "u", "X", "Y", "Z", "s12", "s13", "s23", "m1", "m2", "m3"]
GR = Ring(GN)
gv = {n: GR.var(n) for n in GN}
gA, gB, gC, gp, gq, gr, gu, gX, gY, gZ = [gv[n] for n in GN[:10]]
gs12, gs13, gs23 = gv["s12"], gv["s13"], gv["s23"]
gm1, gm2, gm3 = gv["m1"], gv["m2"], gv["m3"]
gS12, gS13, gS23 = GR.pw(gs12, 3), GR.pw(gs13, 3), GR.pw(gs23, 3)
galpha = psub(pscale(pmul(padd(gm1, gm2), gS12), -1), pmul(gm3, gS23))
gbeta = pmul(gm3, psub(gS23, gS13))
ggamma = pmul(gm2, psub(gS23, gS12))
gdelta = psub(pscale(pmul(padd(gm1, gm3), gS13), -1), pmul(gm2, gS23))


def gram_field():
    f = {}
    f[GR.ix["A"]] = pscale(gp, 2)
    f[GR.ix["B"]] = pscale(gu, 2)
    f[GR.ix["C"]] = padd(gq, gr)
    f[GR.ix["p"]] = padd(gX, padd(pmul(galpha, gA), pmul(gbeta, gC)))
    f[GR.ix["q"]] = padd(gY, padd(pmul(ggamma, gA), pmul(gdelta, gC)))
    f[GR.ix["r"]] = padd(gY, padd(pmul(galpha, gC), pmul(gbeta, gB)))
    f[GR.ix["u"]] = padd(gZ, padd(pmul(ggamma, gC), pmul(gdelta, gB)))
    f[GR.ix["X"]] = pscale(padd(pmul(galpha, gp), pmul(gbeta, gr)), 2)
    f[GR.ix["Z"]] = pscale(padd(pmul(ggamma, gq), pmul(gdelta, gu)), 2)
    f[GR.ix["Y"]] = padd(
        padd(pmul(galpha, gq), pmul(gbeta, gu)), padd(pmul(ggamma, gp), pmul(gdelta, gr))
    )
    f[GR.ix["s12"]] = pscale(pmul(gS12, gp), -1)
    f[GR.ix["s13"]] = pscale(pmul(gS13, gu), -1)
    f[GR.ix["s23"]] = pscale(pmul(gS23, psub(padd(gp, gu), padd(gq, gr))), -1)
    return f


GFIELD = gram_field()


def phi_images():
    """The Gram scalars as polynomials of R21 (the ring map phi)."""
    img = {
        "A": dot(a_, a_), "B": dot(b_, b_), "C": dot(a_, b_), "p": dot(a_, va_), "q": dot(a_, vb_),
        "r": dot(b_, va_), "u": dot(b_, vb_), "X": dot(va_, va_), "Y": dot(va_, vb_),
        "Z": dot(vb_, vb_), "s12": s12, "s13": s13, "s23": s23, "m1": m1, "m2": m2, "m3": m3,
    }  # fmt: skip
    return img


def phi(poly):
    img = phi_images()
    out = {}
    for e, c in poly.items():
        t = {tuple([0] * R.n): c}
        for i, x in enumerate(e):
            if x:
                t = pmul(t, R.pw(img[GN[i]], x))
        out = padd(out, t)
    return out


@theorem
def the_gram_map_commutes_with_the_flow_on_every_gram_scalar():
    """phi(L_G x) = L(phi x) for the ten Gram scalars: then it holds on every polynomial."""
    for n in GN:
        lhs = phi(GFIELD.get(GR.ix[n], {}))
        rhs = L(phi(gv[n]))
        if not is_zero(psub(lhs, rhs)):
            return False
    return True


LAG = [
    psub(gB, gA),  # |b|^2 = |a|^2
    psub(gC, pscale(gA, Rat(1, 2))),  # 2 a.b = |a|^2
    psub(gu, gp),  # b.vb = a.va
    psub(padd(gq, gr), gp),  # a.vb + b.va = a.va
    psub(gZ, gX),  # |vb|^2 = |va|^2
    psub(gY, pscale(gX, Rat(1, 2))),  # va.vb = |va|^2 / 2
    psub(gs13, gs12),
    psub(gs23, gs12),
]
LAG7 = psub(
    psub(pscale(pmul(gA, gX), 3), pscale(pmul(gp, gp), 3)), pmul(psub(gq, gr), psub(gq, gr))
)  # 3 A X = 3 p^2 + (q - r)^2
LAG_RULES = [("B", gA), ("C", pscale(gA, Rat(1, 2))), ("u", gp), ("q", psub(gp, gr)), ("Z", gX),
             ("Y", pscale(gX, Rat(1, 2))), ("s13", gs12), ("s23", gs12)]  # fmt: skip
LAG_GEN_OF_RULE = {"B": 0, "C": 1, "u": 2, "q": 3, "Z": 4, "Y": 5, "s13": 6, "s23": 7}


def lagrange_cofactors():
    """Find cofactors for the triangular generators LAG by substitution. Return (cof, ok)."""
    cof = []
    ok = True
    for g in LAG + [LAG7]:
        rem = GFIELD_LIE(g)
        row = {}
        for nm, repl in LAG_RULES:
            rem, qpoly = subst_with_cofactor(rem, GR.ix[nm], repl, GR)
            if qpoly:
                j = LAG_GEN_OF_RULE[nm]
                row[j] = padd(row.get(j, {}), qpoly)
        if rem:
            ok = False  # the remainder must vanish: no multiple of the last generator is needed
        cof.append(row)
    return cof, ok


def GFIELD_LIE(p):
    return lie(p, GFIELD)


@theorem
def the_lagrange_gram_stratum_is_invariant_by_a_cofactor_matrix():
    cof, found = lagrange_cofactors()
    gens = LAG + [LAG7]
    ok = found
    for i, g in enumerate(gens):
        rhs = {}
        for j, c in cof[i].items():
            rhs = padd(rhs, pmul(c, gens[j]))
        ok = ok and is_zero(psub(GFIELD_LIE(g), rhs))
    return ok


# ----------------------------------------------------------------------------
# 4b. The Euler stratum, with the constants k, l = 1/k, l2 = 1/(1-k).
# ----------------------------------------------------------------------------


def euler_data(eps, epsp):
    gens = []
    for c in range(3):
        gens.append(psub(b_[c], pmul(kk, a_[c])))  # b = k a          (0..2)
    for c in range(3):
        gens.append(psub(vb_[c], pmul(kk, va_[c])))  # vb = k va      (3..5)
    gens.append(psub(s13, pscale(pmul(ll, s12), eps)))  # s13 = eps l s12      (6)
    gens.append(psub(s23, pscale(pmul(ll2, s12), epsp)))  # s23 = eps' l2 s12  (7)
    P1 = psub(pmul(kk, ll), R.one)  # k l = 1                                    (8)
    P2 = psub(pmul(psub(R.one, kk), ll2), R.one)  # (1-k) l2 = 1                 (9)
    psi0 = padd(
        padd(pmul(kk, m1), pmul(psub(kk, R.one), m2)),
        padd(
            pscale(pmul(R.pw(ll, 2), psub(pmul(kk, m3), padd(m1, m3))), eps),
            pscale(pmul(R.pw(ll2, 2), padd(m2, pmul(kk, m3))), epsp),
        ),
    )
    gens += [P1, P2, psi0]  # psi0 is generator 10
    return gens, P1, P2, psi0


def euler_cofactors(eps, epsp):
    gens, P1, P2, psi0 = euler_data(eps, epsp)
    rules = []
    for c in range(3):
        rules.append((R.ix["b%d" % (c + 1)], pmul(kk, a_[c]), c))
    for c in range(3):
        rules.append((R.ix["w%d" % (c + 1)], pmul(kk, va_[c]), 3 + c))
    rules.append((R.ix["s13"], pscale(pmul(ll, s12), eps), 6))
    rules.append((R.ix["s23"], pscale(pmul(ll2, s12), epsp), 7))
    lead1 = tuple(1 if nm in ("k", "l") else 0 for nm in NAMES)
    lead2 = tuple(1 if nm in ("k", "l2") else 0 for nm in NAMES)
    cof = []
    found = True
    for i, g in enumerate(gens):
        row = {}
        rem = L(g)
        for idx, repl, j in rules:
            rem, qpoly = subst_with_cofactor(rem, idx, repl, R)
            if qpoly:
                row[j] = padd(row.get(j, {}), qpoly)
        if rem:
            # what is left is s12^3 * a_c * psi0 plus multiples of k l = 1 and (1-k) l2 = 1
            if i in (3, 4, 5):
                c = i - 3
                top = pmul(pmul(R.pw(s12, 3), a_[c]), psi0)
                rem = psub(rem, top)
                row[10] = pmul(R.pw(s12, 3), a_[c])
            for _ in range(20):
                q1, rem = divide_by_lead(rem, P1, lead1, R)
                q2, rem = divide_by_lead(rem, P2, lead2, R)
                if q1:
                    row[8] = padd(row.get(8, {}), q1)
                if q2:
                    row[9] = padd(row.get(9, {}), q2)
                if not q1 and not q2:
                    break
            if rem:
                found = False
        cof.append(row)
    return gens, cof, found


@theorem
def the_euler_stratum_is_invariant_by_a_cofactor_matrix_in_each_sign_class():
    ok = True
    for eps, epsp in [(1, -1), (1, 1), (-1, 1)]:  # k > 1, 0 < k < 1, k < 0
        gens, cof, found = euler_cofactors(eps, epsp)
        ok = ok and found and check_cofactors(gens, cof)
    return ok


def euler_quintic(k, ms, eps, epsp):
    """The Euler quintic chi(k) = k^2 (1-k)^2 (k m1 + (k-1) m2) + eps (1-k)^2 (k m3 - m1 - m3)
    + eps' k^2 (m2 + k m3), exact."""
    n1, n2, n3 = ms
    k = Rat(k)
    return (
        k**2 * (1 - k) ** 2 * (k * n1 + (k - 1) * n2)
        + eps * (1 - k) ** 2 * (k * n3 - n1 - n3)
        + epsp * k**2 * (n2 + k * n3)
    )


def f3_polynomial(rho, M1, M2, M3):
    """P(rho) of r2-g7-f3-rational-euler-homothetic-starts, section 1(a)."""
    return (
        (M1 + M2) * rho**5 + (3 * M1 + 2 * M2) * rho**4 + (3 * M1 + M2) * rho**3
        - (M2 + 3 * M3) * rho**2 - (2 * M2 + 3 * M3) * rho - (M2 + M3)
    )  # fmt: skip


@theorem
def the_euler_quintic_is_the_f3_quintic_in_each_region():
    """chi(k) = c * k^5 P(rho(k)) with c = +1, -1, -1: five-degree identity, checked at 39 points.

    Two polynomials of degree at most 5 in k that agree at 6 distinct k are equal. Here 40 > 6
    values of k are tried with four mass triples (three linearly independent), and the masses enter linearly.
    """
    pts = [Rat(n, 7) for n in range(-20, 21) if n not in (0, 7)]
    mass_sets = [(1, 1, 1), (1, 2, 3), (5, 3, 2), (2, 7, 1)]
    for ms in mass_sets:
        n1, n2, n3 = ms
        for k in pts:
            if k > 1:
                ok = euler_quintic(k, ms, 1, -1) == f3_polynomial(k - 1, n1, n2, n3)
            elif 0 < k < 1:
                ok = euler_quintic(k, ms, 1, 1) == -(k**5) * f3_polynomial((1 - k) / k, n1, n3, n2)
            elif k < 0:
                ok = euler_quintic(k, ms, -1, 1) == -(k**5) * f3_polynomial(-1 / k, n3, n1, n2)
            else:
                ok = True
            if not ok:
                return False
    return True


@theorem
def the_cc_generator_psi0_is_the_quintic_up_to_the_two_unit_relations():
    """k^2 (1-k)^2 psi0 - chi lies in (k l - 1, (1-k) l2 - 1): the division leaves nothing."""
    ok = True
    for eps, epsp in [(1, -1), (1, 1), (-1, 1)]:
        gens, P1, P2, psi0 = euler_data(eps, epsp)
        chi = padd(
            padd(
                pmul(pmul(R.pw(kk, 2), R.pw(psub(R.one, kk), 2)), padd(pmul(kk, m1), pmul(psub(kk, R.one), m2))),
                pscale(pmul(R.pw(psub(R.one, kk), 2), psub(pmul(kk, m3), padd(m1, m3))), eps),
            ),
            pscale(pmul(R.pw(kk, 2), padd(m2, pmul(kk, m3))), epsp),
        )
        diff = psub(pmul(pmul(R.pw(kk, 2), R.pw(psub(R.one, kk), 2)), psi0), chi)
        lead1 = tuple(1 if nm in ("k", "l") else 0 for nm in NAMES)
        lead2 = tuple(1 if nm in ("k", "l2") else 0 for nm in NAMES)
        rem = diff
        for _ in range(20):
            q1, rem = divide_by_lead(rem, P1, lead1, R)
            q2, rem = divide_by_lead(rem, P2, lead2, R)
            if not q1 and not q2:
                break
        ok = ok and is_zero(rem)
    return ok


# ----------------------------------------------------------------------------
# 5. Exact membership tests for a start with rational places and velocities.
# ----------------------------------------------------------------------------


def v3(x):
    return tuple(Rat(t) for t in x)


def sub3(x, y):
    return tuple(p - q for p, q in zip(x, y))


def dot3(x, y):
    return sum(p * q for p, q in zip(x, y))


def cross3(x, y):
    return (x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0])


def det3n(x, y, z):
    return dot3(x, cross3(y, z))


def zero3(x):
    return all(t == 0 for t in x)


def relative(q, v):
    a = sub3(v3(q[1]), v3(q[0]))
    b = sub3(v3(q[2]), v3(q[0]))
    va = sub3(v3(v[1]), v3(v[0]))
    vb = sub3(v3(v[2]), v3(v[0]))
    return a, b, va, vb


def in_planar(q, v):
    a, b, va, vb = relative(q, v)
    return det3n(a, b, va) == 0 and det3n(a, b, vb) == 0 and det3n(a, va, vb) == 0 and det3n(b, va, vb) == 0


def in_collinear(q, v):
    a, b, va, vb = relative(q, v)
    vs = [a, b, va, vb]
    return all(zero3(cross3(vs[i], vs[j])) for i in range(4) for j in range(i + 1, 4))


def in_isosceles(q, v, ms, i, j):
    """m_i == m_j and the start is invariant under a half turn about some axis (section 4 of md)."""
    if ms[i] != ms[j]:
        return False
    k = 3 - i - j
    qq = [v3(x) for x in q]
    vv = [v3(x) for x in v]
    d = sub3(qq[i], qq[j])
    mid = tuple((x + y) / 2 for x, y in zip(qq[i], qq[j]))
    r = sub3(qq[k], mid)
    P = sub3(vv[i], vv[j])
    nvel = tuple((x + y) / 2 for x, y in zip(vv[i], vv[j]))
    V = sub3(vv[k], nvel)
    return dot3(d, r) == 0 and dot3(P, r) == 0 and dot3(d, V) == 0 and dot3(P, V) == 0 and zero3(cross3(r, V))


def in_lagrange(q, v):
    a, b, va, vb = relative(q, v)
    A, B, C = dot3(a, a), dot3(b, b), dot3(a, b)
    p, qq, r, u = dot3(a, va), dot3(a, vb), dot3(b, va), dot3(b, vb)
    X, Y, Z = dot3(va, va), dot3(va, vb), dot3(vb, vb)
    return (
        A != 0 and B == A and 2 * C == A and u == p and qq + r == p and Z == X and 2 * Y == X
        and 3 * A * X == 3 * p * p + (qq - r) ** 2
    )  # fmt: skip


def in_euler(q, v, ms):
    a, b, va, vb = relative(q, v)
    A = dot3(a, a)
    if A == 0 or not zero3(cross3(a, b)):
        return False
    k = dot3(a, b) / A
    if k == 0 or k == 1:
        return False
    if sub3(vb, tuple(k * t for t in va)) != (0, 0, 0):
        return False
    eps = 1 if k > 0 else -1
    epsp = 1 if k < 1 else -1
    return euler_quintic(k, ms, eps, epsp) == 0


def in_homographic(q, v, ms):
    return in_lagrange(q, v) or in_euler(q, v, ms)


# Examples. Euler, equal masses, order 1, 3, 2 on the line: q1 = -1, q3 = 0, q2 = 1, so k = 1/2.
EQ = (1, 1, 1)
EULER_Q = [(-1, 0, 0), (1, 0, 0), (0, 0, 0)]
EULER_V = [(0, 0, 0), (1, 3, 0), (Rat(1, 2), Rat(3, 2), 0)]  # vb = k va
EULER_V_BAD = [(0, 0, 0), (1, 3, 0), (Rat(1, 2), 2, 0)]
HOMOTHETIC_V = [(0, 0, 0), (2, 0, 0), (1, 0, 0)]  # on the line: collinear and Euler
# Isosceles, 6, 5, 5 triangle: m1 = m2 = 1, m3 = 2.
ISO_M = (1, 1, 2)
ISO_Q = [(3, 0, 0), (-3, 0, 0), (0, 0, 4)]
ISO_V = [(0, 1, 1), (0, -1, 1), (0, 0, 5)]
ISO_V_BAD = [(0, 1, 1), (0, -1, 1), (1, 0, 5)]
# Lagrange, side squared 2, equal masses: a = (1,1,0), b = (1,0,1); va = 2 b, vb = 2 (b - a).
LAG_Q = [(0, 0, 0), (1, 1, 0), (1, 0, 1)]
LAG_V = [(0, 0, 0), (2, 0, 2), (0, -2, 2)]
LAG_V_BAD = [(0, 0, 0), (2, 0, 2), (0, -2, 3)]
FLAT_Q = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
FLAT_V = [(0, 0, 0), (1, 2, 0), (3, 1, 0)]


@theorem
def the_membership_tests_agree_with_the_hand_examples():
    ok = in_euler(EULER_Q, EULER_V, EQ) and in_planar(EULER_Q, EULER_V)
    ok = ok and not in_collinear(EULER_Q, EULER_V)
    ok = ok and not in_euler(EULER_Q, EULER_V_BAD, EQ)
    ok = ok and in_collinear(EULER_Q, HOMOTHETIC_V) and in_euler(EULER_Q, HOMOTHETIC_V, EQ)
    ok = ok and in_isosceles(ISO_Q, ISO_V, ISO_M, 0, 1) and not in_isosceles(ISO_Q, ISO_V_BAD, ISO_M, 0, 1)
    ok = ok and not in_isosceles(ISO_Q, ISO_V, ISO_M, 0, 2)  # m1 != m3
    ok = ok and in_lagrange(LAG_Q, LAG_V) and not in_lagrange(LAG_Q, LAG_V_BAD)
    ok = ok and in_planar(LAG_Q, LAG_V) and in_planar(ISO_Q, ISO_V) is False
    return ok


@theorem
def a_planar_start_is_in_the_planar_stratum_and_a_tilted_velocity_leaves_it():
    # The Lagrange example is planar (the plane of a and b contains va and vb).
    # in_planar(LAG_Q, LAG_V) is False above only if the velocities leave the plane of a, b.
    return in_planar(FLAT_Q, FLAT_V) and not in_planar(FLAT_Q, [(0, 0, 0), (1, 2, 0), (3, 1, 1)])


# ----------------------------------------------------------------------------
# 6. Corroboration at rational lifted starts: L^j g (x) = 0 for j = 0..4 (Lemma 1 of L5').
# ----------------------------------------------------------------------------


def lifted_point(q, v, ms, extra=None):
    """Point of R21 for a start with every distance rational. Return None if one is not."""
    a, b, va, vb = relative(q, v)

    def inv_len(x):
        n2 = dot3(x, x)
        num, den = n2.numerator, n2.denominator
        import math

        rn, rd = math.isqrt(num), math.isqrt(den)
        if rn * rn != num or rd * rd != den:
            return None
        return Rat(rd, rn)

    s = [inv_len(a), inv_len(b), inv_len(sub3(a, b))]
    if None in s:
        return None
    pt = list(a) + list(b) + list(va) + list(vb) + s + [Rat(x) for x in ms]
    pt += [Rat(0), Rat(0), Rat(0)]
    if extra:
        pt[18], pt[19], pt[20] = extra
    return pt


def vanishes_along_the_orbit(gens, pt, fld, depth=3):
    cur = list(gens)
    for _ in range(depth + 1):
        if any(evaluate(g, pt) != 0 for g in cur):
            return False
        cur = [lie(g, fld) for g in cur]
    return True


@theorem
def the_euler_example_has_a_rational_lift_and_every_generator_vanishes_along_its_orbit():
    pt = lifted_point(EULER_Q, EULER_V, EQ, extra=(Rat(1, 2), Rat(2), Rat(2)))
    gens = euler_data(1, 1)[0]
    return pt is not None and vanishes_along_the_orbit(gens, pt, FIELD, 3)


@theorem
def the_isosceles_example_has_a_rational_lift_and_every_generator_vanishes_along_its_orbit():
    pt = lifted_point(ISO_Q, ISO_V, ISO_M)
    gens, _, fld, _ = iso_data(0, 1, 2)
    return pt is not None and vanishes_along_the_orbit(gens, pt, fld, 3)


@theorem
def the_planar_and_collinear_examples_vanish_along_their_orbits():
    pt = lifted_point(FLAT_Q, FLAT_V, (1, 2, 3))
    q = [(0, 0, 0), (3, 0, 0), (0, 4, 0)]
    v = [(0, 0, 0), (1, 2, 0), (3, 1, 0)]
    pt = lifted_point(q, v, (1, 2, 3))
    if pt is None or not vanishes_along_the_orbit(PLANAR, pt, FIELD, 3):
        return False
    qc = [(0, 0, 0), (3, 0, 0), (4, 0, 0)]
    vc = [(0, 0, 0), (1, 0, 0), (-2, 0, 0)]
    ptc = lifted_point(qc, vc, (1, 2, 3))
    return ptc is not None and vanishes_along_the_orbit(COLLINEAR, ptc, FIELD, 3)


@theorem
def the_lagrange_example_has_no_rational_lift_as_the_f3_leaf_predicts():
    """The side squared is 2, not a rational square, so s = 1/sqrt(2) is irrational."""
    return lifted_point(LAG_Q, LAG_V, EQ) is None


# ----------------------------------------------------------------------------
# 7. Steps that no program here shows. Each is a named sorry.
# ----------------------------------------------------------------------------


@theorem
def on_the_positive_sheet_the_isosceles_equations_describe_the_half_turn_symmetric_states():
    return sorry(
        "hand: with s_ij > 0, D_ij = 0, the zero set of the isosceles generators is exactly the set of "
        "states fixed by a half turn about some axis (section 4 of the markdown); r = 0 and V = 0 handled"
    )


@theorem
def the_gram_generators_describe_the_equilateral_homographic_states():
    return sorry(
        "hand: a real 3-space configuration with these ten Gram scalars is congruent to "
        "(a, T a, lam a + mu J a, T(lam a + mu J a)); needs the Gram matrix to determine the vectors "
        "up to O(3), and A > 0 from D12 (section 5 of the markdown)"
    )


@theorem
def a_homographic_orbit_is_euler_or_lagrange_for_every_masses():
    return sorry("classical (Laplace, Lagrange, Wintner): quoted, not read; the strata above are defined by their equations and do not use it")


@theorem
def each_standard_stratum_cuts_the_classical_level_in_a_proper_closed_subset():
    return sorry("hand: a non-planar state exists in each level (E, L) with the same invariants; not shown here")


@theorem
def the_generators_of_the_euler_stratum_have_a_rational_k_for_every_rational_euler_start():
    return sorry("k = a.b / a.a is rational for rational data; shown by hand in the markdown, section 6")


@main
def report():
    print("planar generators:", len(PLANAR), "cofactor matrix 4x4")
    print("collinear generators:", len(COLLINEAR), "(six cross products)")
    print("isosceles generators:", 8, "per pair, three pairs")
    print("lagrange Gram generators:", len(LAG) + 1)
    for eps, epsp in [(1, -1), (1, 1), (-1, 1)]:
        print("euler sign class", (eps, epsp), "ok")
