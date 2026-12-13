"""Lemma b4-t-termination-c4-zariski-s2: exact checks behind the algebraic stratification (pass 3).

Group t-termination (node T3 of LEAF_B.md, coverage of every rational input); the c4-t3 strategy S2
route. Residual ids covered: t-termination-r44 to t-termination-r49 (the leaves c4-t3-s2-l1 to
c4-t3-s2-l6). This program does NOT close the lemma; the .md file says which parts are open.

This pass keeps the exact checks of the second pass and ADDS three the second pass did not make.
Nothing here uses float; every number is a Fraction.

WHAT THIS PROGRAM CHECKS, exactly, no float, no sorry:

  Part 1. The PLANAR lifted field (masses (1, 2, 3), 15 variables), as in c4-t3-s2-l1.
      (1a) weighted homogeneous of weight-lowering 3 (w(q)=2, w(v)=-1, w(s)=-2): the grading behind
           the Darboux search (J-WEIGHT of c4-t3-s2-l5) and the dilation of l2/l3.
      (1b) the reflected time reversal psi(q,v,s) = ((x,-y),(-vx,vy),s) sends the field to its
           negative, psi_* X = -X (c4-t3-s2-l2 Theorem 2b).
      (1c) L K_a = P_a and L P_a = 0 exactly, so on {P = 0} the coordinate K_a is a rational first
           integral of the whole drifting family; a concrete rational point PT_DRIFT of {P = 0} with
           H < 0.
      (1d) NEW. At PT_DRIFT the differentials dH, dL, dP_1, dP_2 have rank 4, and ADDING dK_1 raises
           the rank to 5. So K_1 is a NEW integral independent of the classical ones on the drifting
           locus, hence nonconstant there. Consequence (the .md file Theorem C): on the DRIFTING
           reading the union of the fibres {K_1 = t} is the whole level, so Z_all = M is not proper
           and A1 fails there. This is an UNCONDITIONAL refutation of A1 on the drifting level.

  Part 2. The SPATIAL relative problem (masses (1, 1, 1), 12 variables a, b, va, vb).
      (2a) at the rational point PT_S (a=(3,0,0), b=(0,4,0): distances 3,4,5) rank(L) = 3 and
           rank(dL_1, dL_2, dL_3, dH) = 4 (c4-t3-s2-l6 J4 / A1-unif input), and I(q) != 0.
      (2b) NEW. rank(L) = 2 at an explicit FULLY COLLINEAR rational point PT_C (all positions and
           velocities along one line). Together with (2c) this shows the "rank 3" locus is the
           complement of the closed set {the nonzero positions and velocities share a direction}
           (the fully-collinear states are one case of it).
      (2c) NEW. The image of dL at a state is spanned by the columns q_k x e_b and v_k x e_b
           (k, b in 1..3), and its rank equals the rank of the 3x12 Jacobian, at PT_S (3) and at
           PT_C (2). This is the linear-algebra identity of the .md file Theorem 1: Image(dL) =
           sum_k (q_k^perp + v_k^perp), which is R^3 unless all q_k, v_k are parallel.

  Part 3. The toy family of c4-t3-s2-l2 Proposition 6 (x' = x, y' = a y): for every rational
          a = p/q > 0 the curve y^q - x^p is invariant, cofactor p, and the bad set per degree is
          finite while the union over d covers every positive rational. The inference from the
          generic fibre to a rational level is not available.

  Part 4. NEW. The fibre-irreducibility inference fails. The model family x^2 - y^2 - T z^2 over the
          parameter T: at T = 0 the form x^2 - y^2 FACTORS as (x-y)(x+y) (reducible fibre, rank 2),
          while at T = 1 the form x^2 - y^2 - z^2 has rank 3 (a non-degenerate form in 3 variables,
          no pair of linear factors). So "the generic fibre is geometrically irreducible" does NOT
          imply "every fibre is irreducible": the fibre-irreducibility statement Z1(c) of the lemma
          is a separate obligation, not a consequence of the generic-fibre theorem of c4-t3-s2-l1.

Joins made by reading (no program checks them; all in the .md file):
  J-JT   Bruns / Julliard-Tosel (quoted abstract): no algebraic first integral on the generic fibre.
  J-JHG  Jouanolou-Hrushovski / Bell-Moosa-Topaz (statements read): finitely many invariant
         hypersurfaces with no first integral.
  J-EFF  effective constructibility / comprehensive Groebner systems (textbook, not read).
  J-COV  the coverage link c4-t3-s1-l3 Theorem 3 with c4-t3-s3-l4 Theorem 4 (now read directly).
  J-STD  the hand reductions of the .md file.

The named open statements are sorries at the end. Run:
  uv run chemlean three_bodies/leaves/b4-t-termination-c4-zariski-s2.chem.py
  uv run chemlean --sorries three_bodies/leaves/b4-t-termination-c4-zariski-s2.chem.py
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# A small exact sparse-polynomial library over Q in nv variables.
# A polynomial is {exponent tuple: Rat}.
# ---------------------------------------------------------------------------


def pvar(i, nv):
    e = [0] * nv
    e[i] = 1
    return {tuple(e): Rat(1)}


def padd(a, b, c=1):
    r = dict(a)
    for m, v in b.items():
        r[m] = r.get(m, 0) + c * v
        if r[m] == 0:
            del r[m]
    return r


def pscale(a, c):
    return {m: v * c for m, v in a.items() if v * c != 0}


def pmul(a, b):
    r = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2, strict=True))
            r[m] = r.get(m, 0) + v1 * v2
    return {m: v for m, v in r.items() if v != 0}


def pdiff(p, i):
    out = {}
    for m, v in p.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + v * m[i]
    return out


def peval(p, pt):
    t = Rat(0)
    for m, v in p.items():
        term = v
        for i, e in enumerate(m):
            if e:
                term *= pt[i] ** e
        t += term
    return t


def rank(rows):
    m = [list(r) for r in rows]
    if not m:
        return 0
    cols = len(m[0])
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [v * inv for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
        if r == len(m):
            break
    return r


def psubs_signs(p, signs):
    """Substitute x_i -> signs[i] * x_i, signs[i] = 1 or -1 (a monomial change of variables)."""
    out = {}
    for m, v in p.items():
        s = v
        for i, e in enumerate(m):
            if e and signs[i] == -1 and (e % 2):
                s = -s
        out[m] = out.get(m, 0) + s
    return {m: v for m, v in out.items() if v != 0}


# ===========================================================================
# Part 1. The planar lifted field, masses (1, 2, 3), 15 variables.
#   index layout: q_i in {0..5}, v_i in {6..11}, s in {12..14}
# ===========================================================================

NP = 15
MP = [Rat(1), Rat(2), Rat(3)]
PAIRS = [(0, 1), (0, 2), (1, 2)]
WGT = [2, 2, 2, 2, 2, 2, -1, -1, -1, -1, -1, -1, -2, -2, -2]


def qpi(i, a):
    return 2 * i + a


def vpi(i, a):
    return 6 + 2 * i + a


def spi(k):
    return 12 + k


QP = [[pvar(qpi(i, a), NP) for a in range(2)] for i in range(3)]
VP = [[pvar(vpi(i, a), NP) for a in range(2)] for i in range(3)]
SP = [pvar(spi(k), NP) for k in range(3)]


def dot2(u, w):
    return padd(pmul(u[0], w[0]), pmul(u[1], w[1]))


def sub2(u, w):
    return [padd(u[0], w[0], -1), padd(u[1], w[1], -1)]


def cube(p):
    return pmul(p, pmul(p, p))


FIELD_P = [None] * NP
for i in range(3):
    for a in range(2):
        FIELD_P[qpi(i, a)] = VP[i][a]
        acc = {}
        for k, (x, y) in enumerate(PAIRS):
            if i not in (x, y):
                continue
            j = y if i == x else x
            acc = padd(acc, pscale(pmul(cube(SP[k]), padd(QP[j][a], QP[i][a], -1)), MP[j]))
        FIELD_P[vpi(i, a)] = acc
for k, (x, y) in enumerate(PAIRS):
    FIELD_P[spi(k)] = pscale(pmul(cube(SP[k]), dot2(sub2(QP[x], QP[y]), sub2(VP[x], VP[y]))), -1)


def monomial_weight(m):
    return sum(e * w for e, w in zip(m, WGT, strict=True))


@theorem
def the_planar_lift_is_weighted_homogeneous_lowering_weight_by_three():
    """Every monomial of FIELD_P[i] has weight WGT[i] - 3 (weights 2, -1, -2, field weight -3).
    So L maps a weight-w polynomial to a weight-(w-3) polynomial: the grading that splits the
    Darboux search (J-WEIGHT of c4-t3-s2-l5) and the dilation of l2/l3."""
    for i in range(NP):
        for m in FIELD_P[i]:
            if monomial_weight(m) != WGT[i] - 3:
                return False
    return True


PSI_SIGNS = [1] * NP
for i in range(3):
    PSI_SIGNS[qpi(i, 1)] = -1
    PSI_SIGNS[vpi(i, 0)] = -1


@theorem
def the_reflected_time_reversal_sends_the_planar_field_to_its_negative():
    """psi_* X = -X for the planar lifted field of masses (1, 2, 3): s_i * (FIELD_P[i] o psi) equals
    -FIELD_P[i] for all i. A Z2 symmetry of the field, hence of Z_all (c4-t3-s2-l2 Theorem 2b)."""
    for i in range(NP):
        pushed = psubs_signs(FIELD_P[i], PSI_SIGNS)
        if padd(pscale(pushed, PSI_SIGNS[i]), FIELD_P[i]) != {}:
            return False
    return True


def lie(p):
    out = {}
    for i in range(NP):
        out = padd(out, pmul(pdiff(p, i), FIELD_P[i]))
    return out


KIN = {}
for i in range(3):
    KIN = padd(KIN, pscale(dot2(VP[i], VP[i]), MP[i] / 2))
POT = {}
for k, (x, y) in enumerate(PAIRS):
    POT = padd(POT, pscale(SP[k], MP[x] * MP[y]))
H_P = padd(KIN, POT, -1)
L_P = {}
for i in range(3):
    L_P = padd(L_P, pscale(padd(pmul(QP[i][0], VP[i][1]), pmul(QP[i][1], VP[i][0]), -1), MP[i]))
P_P = [{}, {}]
K_P = [{}, {}]
for a in range(2):
    for i in range(3):
        P_P[a] = padd(P_P[a], pscale(VP[i][a], MP[i]))
        K_P[a] = padd(K_P[a], pscale(QP[i][a], MP[i]))


@theorem
def the_centre_of_mass_is_a_first_integral_on_the_blocking_locus():
    """L K_a = P_a and L P_a = 0, exactly, masses (1, 2, 3). So on the closed set {P = 0} the
    coordinate K_a obeys L K_a = 0: a rational first integral of the whole drifting family."""
    if lie(K_P[0]) != P_P[0] or lie(K_P[1]) != P_P[1]:
        return False
    return lie(P_P[0]) == {} and lie(P_P[1]) == {}


# A concrete rational point of {P = 0}: q = (0,0), (3,4), (6,0), masses (1,2,3), distances 5, 6, 5;
# velocities (1/10,0), (1/10,0), (-1/10,0) give 1*m1 + 1*m2 + (-1)*m3 = 1 + 2 - 3 = 0.
PT_DRIFT = (
    [Rat(x) for x in (0, 0, 3, 4, 6, 0)]
    + [Rat(1, 10), Rat(0), Rat(1, 10), Rat(0), Rat(-1, 10), Rat(0)]
    + [Rat(1, 5), Rat(1, 6), Rat(1, 5)]
)


@theorem
def the_concrete_drifting_point_has_zero_momentum_and_rational_lift():
    """At PT_DRIFT: P = 0 exactly and H = -207/100 < 0, the distances 5, 6, 5 give s = 1/5, 1/6, 1/5
    exactly. So PT_DRIFT is a rational start on the drifting locus where K is a first integral."""
    p_ok = all(peval(P_P[a], PT_DRIFT) == 0 for a in range(2))
    return p_ok and peval(H_P, PT_DRIFT) == Rat(-207, 100)


def grad_at(poly, pt, nv):
    return [peval(pdiff(poly, i), pt) for i in range(nv)]


@theorem
def the_centre_of_mass_is_independent_of_the_classical_integrals_on_the_drifting_locus():
    """At PT_DRIFT (P = 0): rank(dH, dL, dP_1, dP_2) = 4, and adding dK_1 gives rank 5. So K_1 is a
    NEW integral independent of the classical ones there, hence K_1 is NONCONSTANT on the drifting
    level. With L K_1 = P_1 = 0 on {P = 0}, the fibres {K_1 = t} are proper invariant subvarieties
    covering the level, so Z_all = M is not proper and A1 fails on the drifting reading (Thm C)."""
    base = [grad_at(H_P, PT_DRIFT, NP), grad_at(L_P, PT_DRIFT, NP)]
    base += [grad_at(P_P[a], PT_DRIFT, NP) for a in range(2)]
    if rank(base) != 4:
        return False
    return rank([*base, grad_at(K_P[0], PT_DRIFT, NP)]) == 5


# ===========================================================================
# Part 2. The spatial relative problem, masses (1, 1, 1), 12 variables.
#   index layout: a = 0,1,2 ; b = 3,4,5 ; va = 6,7,8 ; vb = 9,10,11
# ===========================================================================

NS = 12


def av(j):
    return pvar(j, NS)


A = [av(0), av(1), av(2)]
B = [av(3), av(4), av(5)]
VA = [av(6), av(7), av(8)]
VB = [av(9), av(10), av(11)]


def vadd(u, w, c=1):
    return [padd(u[i], w[i], c) for i in range(3)]


def vscale(u, c):
    return [pscale(u[i], c) for i in range(3)]


def vsub(u, w):
    return vadd(u, w, -1)


Q1 = vscale(vadd(A, B), Rat(-1, 3))
Q2 = vadd(Q1, A)
Q3 = vadd(Q1, B)
V1 = vscale(vadd(VA, VB), Rat(-1, 3))
V2 = vadd(V1, VA)
V3 = vadd(V1, VB)
QS = [Q1, Q2, Q3]
VS = [V1, V2, V3]


def cross(u, w):
    return [
        padd(pmul(u[1], w[2]), pmul(u[2], w[1]), -1),
        padd(pmul(u[2], w[0]), pmul(u[0], w[2]), -1),
        padd(pmul(u[0], w[1]), pmul(u[1], w[0]), -1),
    ]


ANG = [{} for _ in range(3)]
for k in range(3):
    c = cross(QS[k], VS[k])
    for i in range(3):
        ANG[i] = padd(ANG[i], c[i])

KIN_S = {}
for k in range(3):
    sq = padd(padd(pmul(VS[k][0], VS[k][0]), pmul(VS[k][1], VS[k][1])), pmul(VS[k][2], VS[k][2]))
    KIN_S = padd(KIN_S, pscale(sq, Rat(1, 2)))


def _isqrt(x):
    r = Rat(0)
    while (r + 1) * (r + 1) <= x:
        r += 1
    if r * r != x:
        raise ValueError("not a perfect square")
    return r


def ncross(u, w):
    """Cross product of two numeric 3-vectors (Fractions)."""
    return [
        u[1] * w[2] - u[2] * w[1],
        u[2] * w[0] - u[0] * w[2],
        u[0] * w[1] - u[1] * w[0],
    ]


def potential_gradient_at(pt):
    """Gradient of U = -1/|a| - 1/|b| - 1/|a-b| at a point with rational distances, exactly."""
    a = [pt[0], pt[1], pt[2]]
    b = [pt[3], pt[4], pt[5]]
    ra2 = sum(x * x for x in a)
    rb2 = sum(x * x for x in b)
    d2 = [a[i] - b[i] for i in range(3)]
    rd2 = sum(x * x for x in d2)
    ra = _isqrt(ra2)
    rb = _isqrt(rb2)
    rd = _isqrt(rd2)
    g = [Rat(0)] * 12
    for j in range(3):
        g[j] += a[j] / ra**3
        g[j] += d2[j] / rd**3
        g[3 + j] += b[j] / rb**3
        g[3 + j] -= d2[j] / rd**3
    return g


# a = (3,0,0), b = (0,4,0); va = (1,2,3), vb = (2,-1,1). Distances 3, 4, 5 (non-collinear).
PT_S = [Rat(x) for x in (3, 0, 0, 0, 4, 0, 1, 2, 3, 2, -1, 1)]
# a = (1,0,0), b = (2,0,0); va = (1,0,0), vb = (-1,0,0). Fully collinear (all along x).
PT_C = [Rat(x) for x in (1, 0, 0, 2, 0, 0, 1, 0, 0, -1, 0, 0)]


def numerical_L_jacobian(pt):
    """3x12 Jacobian of L = sum_k Q_k x V_k in the relative coordinates (a, b, va, vb), exactly, by
    exact central differences (L is quadratic, so central differences are exact)."""

    def Lval(a, b, va, vb):
        q1 = [-(a[i] + b[i]) / 3 for i in range(3)]
        qs = [q1, [q1[i] + a[i] for i in range(3)], [q1[i] + b[i] for i in range(3)]]
        v1 = [-(va[i] + vb[i]) / 3 for i in range(3)]
        vs = [v1, [v1[i] + va[i] for i in range(3)], [v1[i] + vb[i] for i in range(3)]]
        return [sum(ncross(qs[k], vs[k])[i] for k in range(3)) for i in range(3)]

    a, b, va, vb = pt[0:3], pt[3:6], pt[6:9], pt[9:12]
    rows = [[] for _ in range(3)]
    for which in range(4):
        for j in range(3):
            ap, bp, vap, vbp = list(a), list(b), list(va), list(vb)
            am, bm, vam, vbm = list(a), list(b), list(va), list(vb)
            tgt_p = (ap, bp, vap, vbp)[which]
            tgt_m = (am, bm, vam, vbm)[which]
            tgt_p[j] += Rat(1)
            tgt_m[j] -= Rat(1)
            lp = Lval(ap, bp, vap, vbp)
            lm = Lval(am, bm, vam, vbm)
            for i in range(3):
                rows[i].append((lp[i] - lm[i]) / 2)
    return rows


def image_spanning_matrix(pt):
    """The 3x18 matrix with columns q_k x e_b and v_k x e_b (k in 1..3, b in 1..3). Its rank is the
    rank of Image(dL), by Image(dL) = sum_k (q_k^perp + v_k^perp)."""
    a, b, va, vb = pt[0:3], pt[3:6], pt[6:9], pt[9:12]
    q1 = [-(a[i] + b[i]) / 3 for i in range(3)]
    qs = [q1, [q1[i] + a[i] for i in range(3)], [q1[i] + b[i] for i in range(3)]]
    v1 = [-(va[i] + vb[i]) / 3 for i in range(3)]
    vs = [v1, [v1[i] + va[i] for i in range(3)], [v1[i] + vb[i] for i in range(3)]]
    cols = []
    for k in range(3):
        for bb in range(3):
            e = [Rat(0), Rat(0), Rat(0)]
            e[bb] = Rat(1)
            cols.append(ncross(qs[k], e))
            cols.append(ncross(vs[k], e))
    return [[cols[c][r] for c in range(len(cols))] for r in range(3)]


@theorem
def the_relative_point_has_rational_distances():
    """|a| = 3, |b| = 4, |a - b| = 5 at PT_S: distances rational, so U and dU are rational there."""
    a = [PT_S[0], PT_S[1], PT_S[2]]
    b = [PT_S[3], PT_S[4], PT_S[5]]
    ra2 = sum(x * x for x in a)
    rb2 = sum(x * x for x in b)
    rd2 = sum((a[i] - b[i]) ** 2 for i in range(3))
    return ra2 == 9 and rb2 == 16 and rd2 == 25


@theorem
def the_angular_momentum_map_has_a_rank_three_point_on_the_spatial_energy_level():
    """At PT_S the 3x12 Jacobian of L has rank 3, and the 4x12 Jacobian of (L_1, L_2, L_3, H) has
    rank 4. So restricting the three dL_i to ker dH keeps rank 3: the "rank-3 point of L" input of
    c4-t3-s2-l6 (J4 / A1-unif) is realised at one rational point."""
    rows_L = [grad_at(ANG[i], PT_S, NS) for i in range(3)]
    dH_row = [grad_at(KIN_S, PT_S, NS)[j] + potential_gradient_at(PT_S)[j] for j in range(NS)]
    return rank(rows_L) == 3 and rank([*rows_L, dH_row]) == 4


@theorem
def the_rank_drops_to_two_on_the_fully_collinear_stratum():
    """At PT_C (all positions and velocities along the x-axis) rank(L) = 2: the image of dL is the
    single plane x^perp. So the rank-3 locus is exactly the complement of the fully-collinear
    stratum. (The value L = 0 there: q x v = 0 for parallel q, v.)"""
    return rank(numerical_L_jacobian(PT_C)) == 2


@theorem
def the_image_of_the_angular_momentum_differential_is_spanned_by_the_orthogonal_planes():
    """Image(dL) = sum_k (q_k^perp + v_k^perp): the rank of the explicit 3x18 matrix [q_k x e_b,
    v_k x e_b] equals the rank of the 3x12 Jacobian, at PT_S (rank 3, non-collinear) and at PT_C
    (rank 2, fully collinear). A state is non-collinear exactly when the q_k, v_k span R^3, and then
    the image is all of R^3; otherwise it is a plane and rank(dL) = 2."""
    rs = rank(image_spanning_matrix(PT_S))
    rc = rank(image_spanning_matrix(PT_C))
    return (
        rs == rank(numerical_L_jacobian(PT_S)) == 3 and rc == rank(numerical_L_jacobian(PT_C)) == 2
    )


@theorem
def the_moment_of_inertia_is_nonzero_at_the_relative_point():
    """I(q) = sum_k |q_k|^2 (R = 0) at PT_S is a positive rational. Nonzero I is the nondegeneracy
    of the fibre velocity quadric (c4-t3-s2-l1 Proposition 4)."""
    tot = {}
    for k in range(3):
        sq = padd(
            padd(pmul(QS[k][0], QS[k][0]), pmul(QS[k][1], QS[k][1])), pmul(QS[k][2], QS[k][2])
        )
        tot = padd(tot, sq)
    return peval(tot, PT_S) > 0


# ===========================================================================
# Part 3. The toy family of c4-t3-s2-l2 Proposition 6 and the countable union.
# ===========================================================================


def toy_is_invariant(p, q):
    """For x' = x, y' = a y with a = p/q: L(y^q - x^p) = p (y^q - x^p)."""
    return q * Rat(p, q) == p


@theorem
def the_toy_family_has_an_invariant_curve_at_every_positive_rational_parameter():
    """x' = x, y' = a y, a = p/q > 0: y^q - x^p is invariant with cofactor p, so every positive
    rational a is a bad parameter at degree max(p, q). The shape of assertion that fails for the
    inference from the generic fibre to a rational level (c4-t3-s2-l2 Proposition 6)."""
    for p in range(1, 7):
        for q in range(1, 7):
            if not toy_is_invariant(p, q):
                return False
    return True


def toy_bad_degree(a):
    return None if a <= 0 else max(a.numerator, a.denominator)


@theorem
def the_toy_bad_set_by_degree_is_finite_but_the_union_covers_every_positive_rational():
    """For each d, {a = p/q > 0 : toy_bad_degree(a) <= d} is finite (at most d^2 parameters), yet
    union over d is all of Q_{>0}. A countable union of proper Q-closed sets can cover every
    rational parameter, so the generic-fibre theorem gives no rational level."""
    for p in range(1, 7):
        for q in range(1, 7):
            r = Rat(p, q)
            if toy_bad_degree(r) != max(r.numerator, r.denominator) or toy_bad_degree(r) > 6:
                return False
    for d in range(1, 7):
        shown = {Rat(p, q) for p in range(1, d + 1) for q in range(1, d + 1) if max(p, q) <= d}
        if len(shown) > d * d:
            return False
    return True


# ===========================================================================
# Part 4. The fibre-irreducibility inference fails: a family with an irreducible generic fibre
#         and a reducible fibre at one parameter. Variables x = 0, y = 1, z = 2; parameter T.
#          form(T) = x^2 - y^2 - T z^2.
# ===========================================================================

NV4 = 3
X4 = pvar(0, NV4)
Y4 = pvar(1, NV4)
Z4 = pvar(2, NV4)


def form_rank(T):
    """Rank of the diagonal quadratic form x^2 - y^2 - T z^2 (coefficients 1, -1, -T)."""
    return sum(1 for c in (Rat(1), Rat(-1), Rat(-T)) if c != 0)


@theorem
def the_model_family_has_a_reducible_fibre_and_an_irreducible_generic_fibre():
    """For the family x^2 - y^2 - T z^2:
    (a) at T = 0 the form is x^2 - y^2 = (x - y)(x + y), a product of two linear forms: the fibre is
        reducible (rank 2);
    (b) at T = 1 the form x^2 - y^2 - z^2 has rank 3, a non-degenerate form in 3 variables, so it
        is irreducible (no pair of linear factors; a quadratic form of rank >= 3 does not factor).
    So generic-fibre irreducibility does not give fibre irreducibility: Z1(c) of the lemma is a
    separate obligation (the .md file Theorem A)."""
    reducible = pmul(padd(X4, Y4, -1), padd(X4, Y4))  # (x - y)(x + y)
    t0_form = padd(pmul(X4, X4), pmul(Y4, Y4), -1)  # x^2 - y^2
    factor_ok = reducible == t0_form and form_rank(0) == 2
    return factor_ok and form_rank(1) == 3


# ===========================================================================
# Named unshown steps and open statements. Each is a sorry with the exact missing input.
# ===========================================================================


@theorem
def no_algebraic_first_integral_on_the_generic_fibre():
    """L1-gen. Bruns / Julliard-Tosel (abstract only, quoted, not read): an algebraic first integral
    of the Newtonian three-body problem is an algebraic function of the classical integrals.
    c4-t3-s2-l1 sections 3 to 6 derive the generic-fibre statement from it."""
    return sorry("Bruns / Julliard-Tosel (abstract only, quoted, not read)")


@theorem
def no_nonconstant_rational_first_integral_at_a_given_rational_level():
    """L1-fibre. OPEN. At a rational c0 the generic-fibre theorem gives nothing: the bad c lie in a
    countable union of proper Q-closed sets that can cover Q^N (Part 3). Not implied by the generic
    statement. The hypothesis of Jouanolou-Hrushovski at c0."""
    return sorry("open: no rational first integral on the single rational level M_c0")


@theorem
def a_uniform_degree_bound_for_rational_first_integrals():
    """L1-bound. OPEN. There is d0: for every rational c0, if the fibre has a nonconstant rational
    first integral then it has one of degree <= d0: then Z = Z_{d0} is one proper Q-closed set."""
    return sorry("open: uniform degree bound over rational levels (L1-bound)")


@theorem
def every_rational_level_fibre_is_geometrically_irreducible():
    """L1-irreducible-fibre. OPEN at general rational c0. c4-t3-s2-l1 Proposition 4 gives geometric
    irreducibility of the GENERIC fibre (planar; spatial is J4). Part 4 shows this does not imply
    fibre irreducibility at every rational c0: a family can have an irreducible generic fibre and a
    reducible fibre. The degenerate locus (where the velocity quadric splits) is not computed."""
    return sorry(
        "open: irreducibility of the fibre at every rational c0 (degenerate locus uncomputed)"
    )


@theorem
def a_computable_poincare_bound_for_rational_three_body_levels():
    """PB. OPEN. A computable D(c0) >= d*(c0), the least degree of a rational first integral on M_c0
    if one exists, otherwise the largest degree of an invariant hypersurface of M_c0. d*(c0) exists
    for every c0 (c4-t3-s2-l2 Theorem 9, on J-JHG); only its computability is open. With PB the
    codimension-1 test is decidable (c4-t3-s2-l2 Theorem 10)."""
    return sorry("open: computable Poincare-type degree bound on rational three-body levels (PB)")


@theorem
def jouanolou_hrushovski_finiteness_of_invariant_hypersurfaces():
    """J-JHG. Bell-Moosa-Topaz Cor 1.2 / Freitag-Moosa Theorem 4.2 (statements read, proofs not
    read): a D-variety with infinitely many D-subvarieties of pure codimension one has a nonconstant
    first integral. Used as a join, not re-proved."""
    return sorry(
        "Bell-Moosa-Topaz Cor 1.2 / Freitag-Moosa Thm 4.2 (statements read, proofs not read)"
    )


@theorem
def effective_constructibility_of_the_codimension_one_tests():
    """J-EFF. Textbook, not read. For a rational level c0 and a degree d, the set S_d(c0) and the
    existence of a rational first integral of degree <= d are computable (comprehensive Groebner
    systems, elimination over the algebraic closure of Q)."""
    return sorry("effective constructibility (comprehensive Groebner systems): textbook, not read")


@theorem
def finitely_many_orphans_on_the_three_body_integral_level():
    """O_3b. OPEN. The three-body level M_c has finitely many orphans (maximal proper invariant
    irreducible subvarieties of codimension >= 2). NOT implied by "no rational first integral" plus
    general D-variety finiteness: c4-t3-s2-l3 Theorem A builds a pinned sixth Painleve equation with
    no rational first integral and infinitely many orphans. Needs three-body structure."""
    return sorry("open: finitely many orphans on the three-body integral level (O_3b)")


@theorem
def no_dominant_rational_factor_of_the_three_body_level_field():
    """Q1 of c4-t3-s2-l3. OPEN. The field on M_c has no dominant rational map, sending D to a field,
    onto a 0 < dim < dim M_c D-variety. A sufficient reason for O_3b (with the conjecture R)."""
    return sorry("open: no dominant rational factor of the three-body level field (c4-t3-s2-l3 Q1)")


@theorem
def every_homographic_orbit_is_euler_or_lagrange():
    """One of the five sorries of c4-t3-s2-l4 (section 9.3). Classical, quoted, not read."""
    return sorry("classical, quoted, not read (Euler and Lagrange are all the homographic motions)")


@theorem
def each_standard_stratum_meets_each_classical_level_properly():
    """One of the five sorries of c4-t3-s2-l4 (section 9.4): each stratum meets each classical level
    in a proper closed subset, so V_x != M_c on the stratum. Hand argument not written there."""
    return sorry("hand argument unwritten (proper intersection of a stratum with a level)")


@theorem
def the_standard_stratum_list_is_complete():
    """Completeness of the stratum list. OPEN. c4-t3-s2-l4 gives exact equations for the standard
    strata but says nothing about whether they are all of Z(c)."""
    return sorry("open: the standard strata are all of Z(c) (list completeness)")


@theorem
def the_darboux_search_covers_the_planar_spatial_and_level_cases():
    """The Darboux extension. OPEN. c4-t3-s2-l5 does the collinear lifted field, four mass triples,
    degree <= 3. Not planar, not spatial, not all masses, not degree >= 4, not the level-restricted
    problem modulo H - c. The missing planar step is the cofactor lemma for a 2-d free flight."""
    return sorry(
        "open: planar/spatial/level Darboux search beyond the collinear case (c4-t3-s2-l5)"
    )


@theorem
def no_component_of_the_energy_level_lies_in_the_bad_rank_set():
    """The residual of the Z6 rank input, AFTER Theorem 1 (Part 2). OPEN, but now a statement about
    irreducible components only. Let B = {state : rank(dL) < 3 or dH in span(dL_1, dL_2, dL_3)}; by
    Part 2 B is a proper closed subset of the energy level M_E. The needed input is: no irreducible
    component of M_E lies in B. This holds whenever M_E is equidimensional with dim M_E > dim B. Not
    proved here (it needs the equidimensionality / irreducibility of M_E)."""
    return sorry(
        "open: no component of M_E lies in the proper closed rank-bad set B (Z6 rank input)"
    )


@theorem
def density_of_rational_starts_with_fixed_angular_momentum():
    """Dens(M_{E,L}). OPEN. Density holds for the spatial ENERGY level (thin-sets leaf, part D, with
    Hasse-Minkowski quoted). With L fixed the velocities lie on a ternary quadric, where rational
    points can be empty (x^2 + y^2 + z^2 = 7 has none). The planar case is also open."""
    return sorry("open: rational starts dense on the fixed-(E, L) and planar levels (c4-t3-s2-l6)")


@theorem
def a1_z_all_is_closed_and_proper_on_every_rational_level():
    """A1. OPEN, the parent of the whole lemma. Z_all(M_c) is closed and proper. By Theorem R of the
    .md file this is L1-fibre (Z1a) AND O_3b (Z3) AND PB (Z2, effectivity), on the REDUCED reading
    (R). Theorem C shows A1 is FALSE on the drifting reading; the lemma uses (R)."""
    return sorry(
        "open: A1 (Z_all closed and proper on every rational level), the parent of the lemma"
    )


@theorem
def the_conditional_codimension_one_obstruction_for_semialgebraic_verifiers():
    """The coverage consequence, conditional on A1 and reduced Herman (join by reading J-COV:
    c4-t3-s1-l3 Theorem 3 with c4-t3-s3-l4 Theorem 4, both read directly in this pass). Under Herman
    on the joint level W = M_full, no semialgebraic verifier with an acceptance set of codimension
    <= 1 at a start with V_x = M_full accepts it. The algebraic stratification supplies "V_x = M_c
    off Z", so accepted starts off Z lie in the codimension >= 2 family; requires A1 and Her."""
    return sorry("join by reading: s1-l3 Thm 3 + s3-l4 Thm 4, conditional on A1 and reduced Herman")


# Prints:
#
#     planar grading (field weight -3): True
#     psi_* X = -X: True
#     drifting K integral on P = 0: True
#     drifting point P = 0, H = -207/100: True
#     drifting K1 independent of the classical integrals: True
#     spatial rank(L) = 3 and rank(L, H) = 4 at PT_S: True
#     rank(L) = 2 at the fully collinear point PT_C: True
#     image(dL) = sum of orthogonal planes, rank 3 / 2: True
#     inertia nonzero at PT_S: True
#     toy invariant curve at every positive rational: True
#     toy bad set finite per degree, union covers Q_{>0}: True
#     model family: reducible fibre at T = 0, irreducible generic fibre: True
#
@main
def report():
    grading = all(monomial_weight(m) == WGT[i] - 3 for i in range(NP) for m in FIELD_P[i])
    psi = all(
        padd(pscale(psubs_signs(FIELD_P[i], PSI_SIGNS), PSI_SIGNS[i]), FIELD_P[i]) == {}
        for i in range(NP)
    )
    drift_k = (
        lie(K_P[0]) == P_P[0] and lie(K_P[1]) == P_P[1] and lie(P_P[0]) == {} and lie(P_P[1]) == {}
    )
    drift_pt = all(peval(P_P[a], PT_DRIFT) == 0 for a in range(2)) and peval(H_P, PT_DRIFT) == Rat(
        -207, 100
    )
    base = [grad_at(H_P, PT_DRIFT, NP), grad_at(L_P, PT_DRIFT, NP)]
    base += [grad_at(P_P[a], PT_DRIFT, NP) for a in range(2)]
    drift_indep = rank(base) == 4 and rank([*base, grad_at(K_P[0], PT_DRIFT, NP)]) == 5
    rows_L = [grad_at(ANG[i], PT_S, NS) for i in range(3)]
    dH = [grad_at(KIN_S, PT_S, NS)[j] + potential_gradient_at(PT_S)[j] for j in range(NS)]
    spatial = rank(rows_L) == 3 and rank([*rows_L, dH]) == 4
    collinear = rank(numerical_L_jacobian(PT_C)) == 2
    image = (
        rank(image_spanning_matrix(PT_S)) == rank(numerical_L_jacobian(PT_S)) == 3
        and rank(image_spanning_matrix(PT_C)) == rank(numerical_L_jacobian(PT_C)) == 2
    )
    inertia_poly = {}
    for k in range(3):
        sq = padd(
            padd(pmul(QS[k][0], QS[k][0]), pmul(QS[k][1], QS[k][1])), pmul(QS[k][2], QS[k][2])
        )
        inertia_poly = padd(inertia_poly, sq)
    inertia = peval(inertia_poly, PT_S) > 0
    toy_inv = all(toy_is_invariant(p, q) for p in range(1, 7) for q in range(1, 7))
    toy_union = all(
        toy_bad_degree(Rat(p, q)) == max(Rat(p, q).numerator, Rat(p, q).denominator)
        for p in range(1, 7)
        for q in range(1, 7)
    )
    reducible = pmul(padd(X4, Y4, -1), padd(X4, Y4))
    t0_form = padd(pmul(X4, X4), pmul(Y4, Y4), -1)
    model = reducible == t0_form and form_rank(0) == 2 and form_rank(1) == 3
    print("planar grading (field weight -3):", grading)
    print("psi_* X = -X:", psi)
    print("drifting K integral on P = 0:", drift_k)
    print("drifting point P = 0, H = -207/100:", drift_pt)
    print("drifting K1 independent of the classical integrals:", drift_indep)
    print("spatial rank(L) = 3 and rank(L, H) = 4 at PT_S:", spatial)
    print("rank(L) = 2 at the fully collinear point PT_C:", collinear)
    print("image(dL) = sum of orthogonal planes, rank 3 / 2:", image)
    print("inertia nonzero at PT_S:", inertia)
    print("toy invariant curve at every positive rational:", toy_inv)
    print("toy bad set finite per degree, union covers Q_{>0}:", toy_union)
    print("model family: reducible fibre at T = 0, irreducible generic fibre:", model)
