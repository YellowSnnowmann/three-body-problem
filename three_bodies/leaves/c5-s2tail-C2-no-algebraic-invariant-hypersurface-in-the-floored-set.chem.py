"""c5-s2tail-C2: invariant algebraic hypersurfaces of the extended planar three-body field.

What this program checks (exact, rational masses 2, 3, 5, G = 1, no float):
  P1. The extended field X is polynomial, on the ambient space of (q, p, rho) with rho_ab free.
  P2. E and L are Darboux polynomials with cofactor 0, as polynomial identities (no relation used).
  P3. R_ab = rho_ab^2 |q_ab|^2 - 1 is Darboux with cofactor -2 rho_ab^2 (q_ab . v_ab). So the
      variety V = {R_ab = 0} is invariant and X restricts to it.
  P4. Dimension counts of the classical families (collinear, isosceles, homographic) give codim >= 2
      inside a fibre M_{h,c}. Checked as rank counts at exact rational points.

  P5. (round 3) The algebra of Theorem D (old join J4): Lap_m U = sum (m_a+m_b) rho^3 on V, 1/I is
      harmonic on the 4-dim centre-of-mass space, and the Lagrange identity 2TI - L^2 >= 0.
  P6. (round 3) Lemma F's identity: the conormal dg of a Darboux polynomial solves the adjoint
      variational equation twisted by the cofactor; tested on E, L, R_ab, rho_ab.

Joins by reading or by hand, not checked by any program:
  J1. Liouville measure on a fibre M_{h,c} is invariant (textbook). Named sorry.
  J2. Semialgebraic dimension = dimension of Zariski closure (Bochnak-Coste-Roy, not read). Named sorry.
  J3. Birkhoff ergodic theorem on a finite invariant measure (textbook). Used in Proposition C only.
  J4. Now Theorem D. Its topology (projection to the Hill region, local maximum of a strictly
      subharmonic function) is a hand proof in the md, section 4.4; the algebra is P5.
  J6. The parameter counts of the classical families (by reading, section 5 of the md).
  J7. The mass Laplacian of a translation-invariant function equals the Laplacian on the
      centre-of-mass space (orthogonal splitting; hand, md section 4.4).
  J5. The open core C2: no X-stable height-one prime on the fibre. Named sorry.
  M, G. The two open targets of the variational route (md section 7). Named sorries.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *

# ---------------------------------------------------------------- tiny polynomial ring
# A polynomial is a dict {exponent tuple: Fraction}. Variables, in this order:
# q1x q1y q2x q2y q3x q3y p1x p1y p2x p2y p3x p3y r12 r13 r23   (r = rho = 1/distance)
NV = 15
MASS = (Q(2), Q(3), Q(5))
PAIRS = ((0, 1), (0, 2), (1, 2))


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Q(1)}


def const(c):
    return {tuple([0] * NV): Q(c)} if c != 0 else {}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def scale(a, c):
    return {k: v * c for k, v in a.items()} if c != 0 else {}


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v != 0}


def power(a, n):
    out = const(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def diff(a, i):
    out = {}
    for k, v in a.items():
        if k[i]:
            e = list(k)
            e[i] -= 1
            out[tuple(e)] = out.get(tuple(e), 0) + v * k[i]
    return {k: v for k, v in out.items() if v != 0}


Qv = [[var(2 * i), var(2 * i + 1)] for i in range(3)]
Pv = [[var(6 + 2 * i), var(7 + 2 * i)] for i in range(3)]
Rv = {pr: var(12 + n) for n, pr in enumerate(PAIRS)}


def dot(a, b):
    return add(mul(a[0], b[0]), mul(a[1], b[1]))


def cross(a, b):
    return sub(mul(a[0], b[1]), mul(a[1], b[0]))


def vsub(a, b):
    return [sub(a[0], b[0]), sub(a[1], b[1])]


def qab(a, b):
    return vsub(Qv[a], Qv[b])


def vab(a, b):
    return vsub([scale(Pv[a][0], 1 / MASS[a]), scale(Pv[a][1], 1 / MASS[a])],
                [scale(Pv[b][0], 1 / MASS[b]), scale(Pv[b][1], 1 / MASS[b])])


# The extended field: q_i' = p_i / m_i ; p_i' = - sum_j m_i m_j rho_ij^3 (q_i - q_j) ;
# rho_ab' = - rho_ab^3 (q_ab . v_ab).
def field():
    comp = [None] * NV
    for i in range(3):
        for c in range(2):
            comp[2 * i + c] = scale(Pv[i][c], 1 / MASS[i])
    for i in range(3):
        for c in range(2):
            acc = {}
            for j in range(3):
                if j == i:
                    continue
                pr = (min(i, j), max(i, j))
                r3 = power(Rv[pr], 3)
                acc = add(acc, scale(mul(r3, sub(Qv[i][c], Qv[j][c])), -MASS[i] * MASS[j]))
            comp[6 + 2 * i + c] = acc
    for n, (a, b) in enumerate(PAIRS):
        comp[12 + n] = scale(mul(power(Rv[(a, b)], 3), dot(qab(a, b), vab(a, b))), -1)
    return comp


XF = field()


def lie(f):
    out = {}
    for i in range(NV):
        if XF[i]:
            out = add(out, mul(XF[i], diff(f, i)))
    return out


def energy():
    kin = {}
    for i in range(3):
        kin = add(kin, scale(dot(Pv[i], Pv[i]), 1 / (2 * MASS[i])))
    pot = {}
    for a, b in PAIRS:
        pot = add(pot, scale(Rv[(a, b)], MASS[a] * MASS[b]))
    return sub(kin, pot)


def angmom():
    out = {}
    for i in range(3):
        out = add(out, cross(Qv[i], Pv[i]))
    return out


def rel(a, b):
    return sub(mul(power(Rv[(a, b)], 2), dot(qab(a, b), qab(a, b))), const(1))


@theorem
def energy_is_a_darboux_polynomial_with_cofactor_zero():
    """X E = 0 as a polynomial identity in the ambient ring (rho free, no relation used)."""
    return lie(energy()) == {}


@theorem
def angular_momentum_is_a_darboux_polynomial_with_cofactor_zero():
    """X L = 0 as a polynomial identity in the ambient ring."""
    return lie(angmom()) == {}


@theorem
def the_relation_rho2_r2_minus_1_is_darboux_with_the_stated_cofactor():
    """X R_ab = -2 rho_ab^2 (q_ab . v_ab) R_ab, identically. So V = {R = 0} is invariant."""
    for a, b in PAIRS:
        cof = scale(mul(power(Rv[(a, b)], 2), dot(qab(a, b), vab(a, b))), -2)
        if lie(rel(a, b)) != mul(cof, rel(a, b)):
            return False
    return True


@theorem
def rho_is_a_darboux_polynomial_whose_real_zero_set_misses_V():
    """X rho_ab = -rho_ab^2 (q.v) rho_ab. On V, rho_ab r_ab = 1, so rho_ab = 0 has no real point on V."""
    for a, b in PAIRS:
        cof = scale(mul(power(Rv[(a, b)], 2), dot(qab(a, b), vab(a, b))), -1)
        if lie(Rv[(a, b)]) != mul(cof, Rv[(a, b)]):
            return False
    return True


# ---------------------------------------------------------------- codimension of classical families
def rank(rows):
    m = [list(r) for r in rows]
    rk, col = 0, 0
    ncol = len(m[0]) if m else 0
    while rk < len(m) and col < ncol:
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[rk])]
        rk += 1
        col += 1
    return rk


def jac_at(polys, point):
    rows = []
    for f in polys:
        row = []
        for i in range(NV):
            d = diff(f, i)
            s = Q(0)
            for k, v in d.items():
                t = v
                for idx, e in enumerate(k):
                    t *= point[idx] ** e
                s += t
            row.append(s)
        rows.append(row)
    return rows


def collinear_point():
    """Three bodies on the x axis, velocities along the axis, centre of mass at rest at the origin,
    rho = 1/distance exactly. Positions 1, 3, -9/5... chosen so COM = 0 with masses 2, 3, 5:
    2*x1 + 3*x2 + 5*x3 = 0."""
    x = (Q(1), Q(3), Q(-11, 5))  # 2 + 9 - 11 = 0
    u = (Q(1, 2), Q(-1, 3), Q(-1, 25))  # momenta p = m u; sum p = 1 - 1 - 1/5... fixed below
    # choose velocities with sum of momenta zero: 2 a + 3 b + 5 c = 0
    a, b = Q(1, 2), Q(-1, 3)
    c = -(2 * a + 3 * b) / 5
    u = (a, b, c)
    pt = [Q(0)] * NV
    for i in range(3):
        pt[2 * i] = x[i]
        pt[6 + 2 * i] = MASS[i] * u[i]
    for n, (i, j) in enumerate(PAIRS):
        pt[12 + n] = 1 / abs(x[i] - x[j])
    return pt


@theorem
def collinear_family_has_codimension_two_in_a_fibre_with_c_equal_zero():
    """Collinear motion on a fixed line: all of a = q1-q2, b = q1-q3, a', b' parallel (3 conditions),
    plus rotating freedom is lost. In the 8-dim centre-of-mass phase space the family has dimension 5;
    L = 0 on it. A fibre M_{h,0} has dimension 6, the family meets it in dimension 4. Codim 2.
    Rank check: the three parallelism conditions have rank 3 at the exact collinear point, and dE
    is not in their span, so E = h cuts the family transversally."""
    pt = collinear_point()
    a, b = qab(0, 1), qab(0, 2)
    ap, bp = vab(0, 1), vab(0, 2)
    g = [cross(a, b), cross(a, ap), cross(a, bp)]
    # the ambient space has 12 coordinates besides rho (rho is a function of q on V); take the 12 columns
    jg = [r[:12] for r in jac_at(g, pt)]
    je = [r[:12] for r in jac_at([energy()], pt)]
    # on V, dE also moves through rho; use total derivative: rho_ab = 1/|q_ab| depends on q
    # d rho_ab / d q = - rho^3 q_ab. Add these terms to the energy row.
    row = list(je[0])
    for n, (i, j) in enumerate(PAIRS):
        r3 = pt[12 + n] ** 3
        # E contains - m_i m_j rho_ij ; rho_ij column is je[0][12+n] in the full row
        full = jac_at([energy()], pt)[0][12 + n]
        for c in range(2):
            qi = pt[2 * i + c] - pt[2 * j + c]
            row[2 * i + c] += full * (-r3 * qi)
            row[2 * j + c] += full * (r3 * qi)
    r3rank = rank(jg)
    r4rank = rank(jg + [row])
    return r3rank == 3 and r4rank == 4


@theorem
def classical_families_are_not_hypersurfaces_by_a_dimension_count():
    """Dimensions inside one fibre M_{h,c} (dimension 6; the 8-dim centre-of-mass space minus E and L):
       collinear on a fixed line (needs c = 0) : 5 parameters (s, t, alpha, beta, theta), minus E  -> 4
       mirror-symmetric, two equal masses (c = 0): 4 in a fixed axis frame, plus 1 for the axis, minus E,
                                                   and L = 0 holds on it                          -> 4
       homographic / relative equilibrium        : shape fixed (finitely many), scale, phase, two
                                                   velocity numbers, minus E and L                -> <= 3
    Each has codimension >= 2 in M_{h,c}, so none is an invariant hypersurface of the fibre.
    This checks the arithmetic only. Identifying the families and counting their parameters is by reading (J6)."""
    fibre = 6
    fams = {"collinear": 4, "isosceles": 4, "homographic": 3}
    return all(fibre - d >= 2 for d in fams.values())


# ---------------------------------------------------------------- Theorem D (J4): no compact clopen piece
def qidx(a, c):
    return 2 * a + c


def total_d(f, a, c):
    """Derivative in q_{a,c} on V: rho_ab depends on q through d rho_ab / d q_a = -rho^3 (q_a - q_b)."""
    out = diff(f, qidx(a, c))
    for n, (i, j) in enumerate(PAIRS):
        if a not in (i, j):
            continue
        df = diff(f, 12 + n)
        if not df:
            continue
        sgn = -1 if a == i else 1
        drho = scale(mul(power(Rv[(i, j)], 3), sub(Qv[i][c], Qv[j][c])), sgn)
        out = add(out, mul(df, drho))
    return out


def mass_laplacian(f):
    out = {}
    for a in range(3):
        for c in range(2):
            out = add(out, scale(total_d(total_d(f, a, c), a, c), 1 / MASS[a]))
    return out


def mass_grad_sq(f):
    out = {}
    for a in range(3):
        for c in range(2):
            d = total_d(f, a, c)
            out = add(out, scale(mul(d, d), 1 / MASS[a]))
    return out


def potential():
    out = {}
    for a, b in PAIRS:
        out = add(out, scale(Rv[(a, b)], MASS[a] * MASS[b]))
    return out


def inertia():
    """I = (1/M) sum m_a m_b |q_a - q_b|^2: translation invariant, equal to sum m |q|^2 in the cm frame."""
    tot = sum(MASS)
    out = {}
    for a, b in PAIRS:
        out = add(out, scale(dot(qab(a, b), qab(a, b)), MASS[a] * MASS[b] / tot))
    return out


@theorem
def mass_laplacian_of_the_potential_is_positive_on_V():
    """Lap_m U = sum_ab (m_a + m_b) rho_ab^3 (1 + 3 R_ab). On V (R = 0) it is sum (m_a+m_b) rho^3 > 0.
    Exact polynomial identity with rho free; the R_ab term is the ideal certificate."""
    target = {}
    for a, b in PAIRS:
        r3 = power(Rv[(a, b)], 3)
        target = add(target, scale(add(r3, scale(mul(r3, rel(a, b)), 3)), MASS[a] + MASS[b]))
    return mass_laplacian(potential()) == target


@theorem
def inverse_moment_of_inertia_is_harmonic_on_the_reduced_space():
    """Lap(1/I) = (2 |grad I|^2 - I Lap I) / I^3. Checked: I Lap_m I == 2 |grad_m I|^2 exactly.
    Also Lap_m I == 8 = 2 * (dimension 4 of the centre-of-mass space)."""
    i = inertia()
    lap = mass_laplacian(i)
    return mul(i, lap) == scale(mass_grad_sq(i), 2) and lap == const(8)


def cmul(z, w):
    """Complex product of two plane vectors (as complex numbers)."""
    return [sub(mul(z[0], w[0]), mul(z[1], w[1])), add(mul(z[0], w[1]), mul(z[1], w[0]))]


@theorem
def lagrange_identity_gives_the_hill_region():
    """(sum m|q|^2)(sum |p|^2/m) - L^2 = (sum q.p)^2 + sum_{a<b} |m_a q_a p_b - m_b q_b p_a|^2/(m_a m_b),
    an exact identity in q, p (complex products). In the cm frame the left side is 2 T I - L^2, so
    T >= L^2 / (2 I): over a configuration q the fibre is nonempty iff h + U(q) >= c^2 / (2 I(q))."""
    i0, t2, dd = {}, {}, {}
    for a in range(3):
        i0 = add(i0, scale(dot(Qv[a], Qv[a]), MASS[a]))
        t2 = add(t2, scale(dot(Pv[a], Pv[a]), 1 / MASS[a]))
        dd = add(dd, dot(Qv[a], Pv[a]))
    lhs = sub(mul(i0, t2), power(angmom(), 2))
    rhs = power(dd, 2)
    for a, b in PAIRS:
        u = cmul([scale(x, MASS[a]) for x in Qv[a]], Pv[b])
        w = cmul([scale(x, MASS[b]) for x in Qv[b]], Pv[a])
        diffv = vsub(u, w)
        rhs = add(rhs, scale(dot(diffv, diffv), 1 / (MASS[a] * MASS[b])))
    return lhs == rhs


# ---------------------------------------------------------------- Lemma F: conormal of a Darboux hypersurface
def jac_field(i, j):
    return diff(XF[j], i)


@theorem
def conormal_of_a_darboux_polynomial_solves_the_twisted_adjoint_equation():
    """If X g = K g then, for every coordinate i,
         X(d_i g) + sum_j (d_i X_j)(d_j g) - K d_i g = g d_i K   (identity).
    On {g = 0} the covector dg solves the adjoint variational equation twisted by K. This is calculus
    (differentiate X g = K g); here it is checked exactly on the known Darboux polynomials
    E, L (K = 0), R_ab and rho_ab (their cofactors), as a test of the formula used in the md."""
    cases = [(energy(), {}), (angmom(), {})]
    for a, b in PAIRS:
        qv = dot(qab(a, b), vab(a, b))
        cases.append((rel(a, b), scale(mul(power(Rv[(a, b)], 2), qv), -2)))
        cases.append((Rv[(a, b)], scale(mul(power(Rv[(a, b)], 2), qv), -1)))
    for g, k in cases:
        if lie(g) != mul(k, g):
            return False
        for i in range(NV):
            lhs = lie(diff(g, i))
            for j in range(NV):
                if XF[j]:
                    lhs = add(lhs, mul(jac_field(i, j), diff(g, j)))
            lhs = sub(lhs, mul(k, diff(g, i)))
            if lhs != mul(g, diff(k, i)):
                return False
    return True


# ---------------------------------------------------------------- named sorries
@theorem
def liouville_measure_on_the_fibre_is_invariant():
    """J1: nu = omega^4 / (dE ^ dL) is X-invariant on the regular part of M_{h,c}."""
    return sorry("textbook Liouville for two commuting integrals; not read, not rechecked")


@theorem
def semialgebraic_dimension_equals_zariski_dimension():
    """J2: dim S = dim of the Zariski closure of S for a semialgebraic S."""
    return sorry("Bochnak-Coste-Roy, real algebraic geometry; not read")


@theorem
def the_fibre_has_no_compact_component_away_from_collisions():
    """J4, now Theorem D of the md: M_{h,c} has no nonempty compact open-and-closed subset.
    The topology (projection to the Hill region, saturation, local maximum) is a hand proof in the
    md, section 4.4. What it needs from algebra is checked exactly here:
      (a) the mass Laplacian of U is sum (m_a + m_b) rho_ab^3 > 0 on V (identity modulo R_ab);
      (b) 1/I is harmonic on the centre-of-mass space: I * Lap I == 2 |grad I|^2;
      (c) the Lagrange identity 2 T I - L^2 = D^2 + sum of squares, so T >= c^2 / (2 I)."""
    return (
        mass_laplacian_of_the_potential_is_positive_on_V()
        and inverse_moment_of_inertia_is_harmonic_on_the_reduced_space()
        and lagrange_identity_gives_the_hill_region()
    )


@theorem
def no_invariant_height_one_prime_on_a_rational_fibre():
    """J5 = C2 itself, in the corrected form (fibre, ideal, compact invariant piece). OPEN."""
    return sorry("the open core: no X-stable height-one prime ideal of R[M_{h,c}] with a compact 5-dim real piece")


@theorem
def route_g_meeting_an_invariant_hypersurface_meets_a_lagrange_orbit():
    """M (md section 7): the complex Zariski closure Z of Sigma contains a complex elliptic Lagrange
    orbit of the fibre at a smooth point of Z. Equivalently the generator restricted to the complex
    Lagrange family is not a unit. OPEN; a precise target, not a step of any proof above."""
    return sorry("meeting lemma M for the Lagrange family on M_{h,c}; not shown")


@theorem
def route_g_normal_variational_equation_has_no_invariant_hyperplane():
    """G (md section 7): along the elliptic Lagrange orbit of M_{h,c} the reduced normal variational
    equation (rank 4 after removing X, X_L, dE, dL) has no hyperexponential solution of its adjoint,
    i.e. its differential Galois group fixes no line in the dual. OPEN; not computed here."""
    return sorry("irreducibility G of the Lagrange normal variational equation for h < 0; not shown")
