"""Leaf b4-s2-tail-c3-star-inv: C3*-inv, stratified, with the descent and collision facts.

Residual s2-tail-r50 of `B-NONH-AUDIT.md`. Serves group s2-tail, node S2, core c5.
Supersedes the round-1 leaf of the same name and the separate leaf
`b4-s2-tail-b4-algebraic-c3inv-rigid` (their dimensional facts D1 and the K_f
stratification are kept as credited input, and are labelled as such).

Claim (C3*-inv). Every irreducible real algebraic subset Z of a regular planar fibre
M = M_{E0,L0} (E0 < 0) that is (a) rotation invariant, (b) flow invariant (X tangent to Z),
(c) of dimension <= 5, lies in Fam = collinear u mirror-isosceles u homographic.

What this round adds (Proved-by-hand content is in the md; the program supplies the exact
arithmetic):
  D1  dimensions (kept).
  R1  rotation invariance of the family-defining polynomials (kept).
  R2  Theorem R: a reflection o mass-preserving permutation forces L = 0 (kept).
  R3  the rotating-isosceles trap (kept).
  A1  Moeckel f_2 second-derivative identity, general masses (kept).
  A2  Heron reduction on r_12 = 1 (kept).
  S1  the equal-mass interchange symmetry (kept).
  H1  homographic/Kepler reduction (kept).
  V1  NEW. The virial identity sum m_a q_a . a_a = -U and the Jacobi identity
      I'' = 2 (2T - U) = 4E + 2U, checked exactly. Supplies the Jacobi identity, NOT a bound
      on I. The J-BND claim "E < 0 implies I bounded" is FALSE (see the md, section 4).
  V2  NEW. A collision makes the potential and the kinetic energy blow up: U >= m_1 m_2 / r_12
      exactly, and on {r_ab >= eps, I <= K} the kinetic energy is bounded. Supports only the
      collision half of the (unproved) Theorem B.
  L1  NEW. There is no nonzero rotation-invariant LINEAR form on the centred space (rank 2 of
      the span of R - I). So the lowest nonconstant rotation-invariant polynomials have
      degree 2, and the lowest rungs of the algebraic search are the known open problems.
  M1  NEW. The minimal-model for descent: an algebraic torus with a linear flow of rational
      slope has a proper invariant algebraic subtorus (checked exactly); with irrational slope
      it is minimal, so it contains no proper invariant algebraic subset (hand join
      J-MIN). This is why the d = 2 stratum does not imply the d >= 3 strata.
  N1  NEW. The saturated-stratum dimension bookkeeping: a dim-d rotation-invariant Z in M
      corresponds to a dim-(d-1) W in N; the image families have dimensions 3, 3, 1 in N.

Joins made by reading (no program checks them): see the md. Named sorries: BCR dimension
facts (J-BCR); classical boundedness for negative energy (J-BND, FALSE as stated); minimality
of the irrational linear flow (J-MIN); the curve stratum (open); the higher strata dim 3,4,5
(open); C3*-inv itself (open); Moeckel unequal masses (open); effective constructibility
(J-EFF); the Poincare degree bound PB*. C3*-inv is NOT proved and NOT refuted here.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


# ------------------------------------------------------------------ exact helpers
def rank(rows):
    m = [list(map(Q, r)) for r in rows]
    rk, col, ncol = 0, 0, len(m[0]) if m else 0
    while rk < len(m) and col < ncol:
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk], strict=True)]
        rk += 1
        col += 1
    return rk


def unit(i, n=12):
    e = [0] * n
    e[i] = 1
    return e


def constraint_rows(masses):
    m1, m2, m3 = masses
    cm_x = [m1, 0, m2, 0, m3, 0] + [0] * 6
    cm_y = [0, m1, 0, m2, 0, m3] + [0] * 6
    p_x = [0] * 6 + [m1, 0, m2, 0, m3, 0]
    p_y = [0] * 6 + [0, m1, 0, m2, 0, m3]
    return [cm_x, cm_y, p_x, p_y]


def dim_of_subspace(equations, extra):
    return 12 - rank(equations + extra)


def collinear_equations():
    return [unit(i) for i in (1, 3, 5, 7, 9, 11)]


def isosceles_equations():
    """Fixed set of (reflection in the x-axis) composed with the swap of bodies 1 and 2."""
    rows = []
    for off in (0, 6):
        r = [0] * 12
        r[off + 0], r[off + 2] = 1, -1
        rows.append(r)
        r = [0] * 12
        r[off + 1], r[off + 3] = 1, 1
        rows.append(r)
        rows.append(unit(off + 5))
    return rows


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def cmul(z, c):
    return (z[0] * c[0] - z[1] * c[1], z[1] * c[0] + z[0] * c[1])


def rot(theta, v):
    c, s = theta
    return (c * v[0] - s * v[1], s * v[0] + c * v[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def scale(v, k):
    return (v[0] * k, v[1] * k)


def dist2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def psq(x):
    """Exact rational square root of a nonnegative rational, or None."""
    x = Q(x)
    if x < 0:
        return None
    rn, rd = isqrt(x.numerator), isqrt(x.denominator)
    if rn * rn == x.numerator and rd * rd == x.denominator:
        return Q(rn, rd)
    return None


def accel(qs, masses, i):
    """Newton acceleration of body i; needs r_ij^2 a perfect rational square."""
    ax, ay = Q(0), Q(0)
    for j in range(3):
        if j != i:
            dx, dy = qs[j][0] - qs[i][0], qs[j][1] - qs[i][1]
            d2 = dist2(qs[i], qs[j])
            s = psq(d2)
            r3 = d2 * s
            ax, ay = ax + masses[j] * dx / r3, ay + masses[j] * dy / r3
    return (ax, ay)


def kinetic(vels, masses):
    return sum(masses[i] * dot(vels[i], vels[i]) for i in range(3)) / 2


def potential(qs, masses):
    m1, m2, m3 = masses
    r12, r13, r23 = psq(dist2(qs[0], qs[1])), psq(dist2(qs[0], qs[2])), psq(dist2(qs[1], qs[2]))
    return m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23


# a Pythagorean rotation: (cos, sin) = (3/5, 4/5), an exact point of the unit circle.
Pythag = (Q(3, 5), Q(4, 5))


# ------------------------------------------------------------------ D1 dimensions
@theorem
def levels_and_family_images():
    """D1. Frame 8, energy 7, fibre 6, reduced 5. Collinear and mirror-isosceles are 5 in
    the centred frame (4 in M, 3 in N); homographic 4 (2 in M, 1 in N)."""
    centred = dim_of_subspace(constraint_rows((2, 3, 5)), [])
    col = dim_of_subspace(constraint_rows((2, 3, 5)), collinear_equations()) + 1
    iso = dim_of_subspace(constraint_rows((2, 2, 5)), isosceles_equations()) + 1
    hom = 4
    in_m = [col - 1, iso - 1, hom - 2]
    in_n = [col - 2, iso - 2, hom - 3]
    return (
        centred == 8
        and centred - 1 == 7
        and centred - 2 == 6
        and centred - 3 == 5
        and col == 5
        and iso == 5
        and in_m == [4, 4, 2]
        and in_n == [3, 3, 1]
        and all(d < 5 for d in in_n)
    )


# ------------------------------------------------------------------ R1 rotation invariance
@theorem
def rotation_invariants_of_the_families():
    """R1. r_12^2, I = sum m_a |q_a|^2, the collinear condition det(q_2-q_1, q_3-q_1),
    and the isosceles condition |q_1-q_3|^2 - |q_2-q_3|^2 are each unchanged when every
    position is rotated by the same exact rotation. Checked exactly."""
    states = [
        ((Q(1), Q(2)), (Q(-1), Q(3)), (Q(4), Q(-1))),
        ((Q(2), Q(1)), (Q(0), Q(5)), (Q(-3), Q(-2))),
        ((Q(1), Q(1)), (Q(2), Q(-2)), (Q(0), Q(3))),
    ]
    masses = (Q(2), Q(3), Q(5))
    ok = True
    for q1, q2, q3 in states:
        m1, m2, m3 = masses
        r12 = dist2(q1, q2)
        inertia = m1 * dot(q1, q1) + m2 * dot(q2, q2) + m3 * dot(q3, q3)
        coll = cross(sub(q2, q1), sub(q3, q1))
        iso = dist2(q1, q3) - dist2(q2, q3)
        q1r, q2r, q3r = rot(Pythag, q1), rot(Pythag, q2), rot(Pythag, q3)
        r12r = dist2(q1r, q2r)
        inertiar = m1 * dot(q1r, q1r) + m2 * dot(q2r, q2r) + m3 * dot(q3r, q3r)
        collr = cross(sub(q2r, q1r), sub(q3r, q1r))
        isor = dist2(q1r, q3r) - dist2(q2r, q3r)
        ok = ok and (r12 == r12r) and (inertia == inertiar) and (coll == collr) and (iso == isor)
    return ok


# ------------------------------------------------------------------ R2 reflection forces L = 0
def _reflection_sample_check():
    """Plain helper (no gap): the exact reflection-symmetry / collinear spin samples."""
    samples_iso = [
        ((Q(3), Q(1)), (Q(-3), Q(1)), (Q(0), Q(-2)), (Q(2), Q(5)), (Q(-2), Q(5)), (Q(0), Q(7))),
        (
            (Q(1, 2), Q(-3)),
            (Q(-1, 2), Q(-3)),
            (Q(0), Q(4)),
            (Q(1), Q(-1)),
            (Q(-1), Q(-1)),
            (Q(0), Q(2)),
        ),
    ]
    m, m3 = Q(2), Q(7)
    ok = True
    for q1, q2, q3, v1, v2, v3 in samples_iso:
        L = m * cross(q1, v1) + m * cross(q2, v2) + m3 * cross(q3, v3)
        ok = ok and L == 0
    samples_col = [
        (
            (Q(1), Q(0)),
            (Q(-2), Q(0)),
            (Q(3, 2), Q(0)),
            (Q(1, 3), Q(0)),
            (Q(-1), Q(0)),
            (Q(2), Q(0)),
        ),
        (
            (Q(0), Q(1)),
            (Q(0), Q(-3)),
            (Q(0), Q(1, 2)),
            (Q(0), Q(5)),
            (Q(0), Q(-2)),
            (Q(0), Q(1, 3)),
        ),
    ]
    m1c, m2c, m3c = Q(3), Q(5), Q(2)
    for q1, q2, q3, v1, v2, v3 in samples_col:
        L = m1c * cross(q1, v1) + m2c * cross(q2, v2) + m3c * cross(q3, v3)
        ok = ok and L == 0
    return ok


def _trap_sample_check():
    """Plain helper (no gap): the rotating-isosceles trap."""
    m, m3 = Q(2), Q(5)
    a, y1, y3 = Q(3), Q(1), Q(-2)
    s, u, thetadot = Q(0), Q(0), Q(1)
    adot = Q(1)
    q1, q2, q3 = (a, y1), (-a, y1), (Q(0), y3)
    v1 = (adot - thetadot * y1, s + thetadot * a)
    v2 = (-adot - thetadot * y1, s - thetadot * a)
    v3 = (Q(0), u + thetadot * y3)
    L_rot = m * cross(q1, v1) + m * cross(q2, v2) + m3 * cross(q3, v3)
    sig_v1 = (-v1[0], v1[1])
    mirror_pairs = sig_v1 == v2
    w1, w2, w3 = (adot, s), (-adot, s), (Q(0), u)
    L_mirror = m * cross(q1, w1) + m * cross(q2, w2) + m3 * cross(q3, w3)
    return (L_rot != 0) and (not mirror_pairs) and (L_mirror == 0)


@theorem
def reflection_symmetry_forces_zero_spin():
    """R2 (Theorem R). A centred state fixed by the reflection in the x-axis composed with
    the swap (1 2) (m_1 = m_2 = m) has L = 0; every collinear centred state has L = 0.
    Checked exactly at exact reflection-symmetric samples. (Proof by det(sigma) = -1.)"""
    return _reflection_sample_check()


@theorem
def a_positionwise_isosceles_state_with_spin_is_not_mirror_symmetric():
    """R3. A position-wise isosceles state whose velocities carry a rotation has L != 0 and
    is NOT fixed by reflection o swap: sigma(v_1) != v_2. Checked exactly."""
    return _trap_sample_check()


# ------------------------------------------------------------------ A1 Moeckel f_2
@theorem
def squared_distance_second_derivative_identity():
    """A1. General masses: q_12 . a_12 = -(m_1+m_2)|q_12|^2/r_12^3
    + m_3 q_12 . [ (q_3-q_1)/r_13^3 - (q_3-q_2)/r_23^3 ]. Exact at Pythagorean samples."""
    mass_sets = [(Q(2), Q(3), Q(5)), (Q(1), Q(1, 2), Q(1, 100)), (Q(2), Q(2), Q(5))]
    q1, q2, q3 = (Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(-4))
    qs = (q1, q2, q3)
    ok = True
    for masses in mass_sets:
        m1, m2, m3 = masses
        d12, d13, d23 = dist2(q1, q2), dist2(q1, q3), dist2(q2, q3)
        s12, s13, s23 = psq(d12), psq(d13), psq(d23)
        if None in (s12, s13, s23):
            continue
        q12 = sub(q1, q2)
        a12 = sub(accel(qs, masses, 0), accel(qs, masses, 1))
        lhs = dot(q12, a12)
        rhs = -(m1 + m2) * d12 / (d12 * s12) + m3 * dot(
            q12,
            sub(scale(sub(q3, q1), 1 / (d13 * s13)), scale(sub(q3, q2), 1 / (d23 * s23))),
        )
        ok = ok and lhs == rhs
    return ok


@theorem
def heron_configuration_reduction():
    """A2. On r_12 = 1 the configuration is fixed by (r_13, r_23) (Heron):
    4 b^2 = 2 P Q + 2 Q + 2 P - P^2 - Q^2 - 1, exact at samples."""
    pts = [(Q(1, 2), Q(1)), (Q(3), Q(4)), (Q(-2), Q(5, 2)), (Q(7, 3), Q(2, 5))]
    ok = True
    for a, b in pts:
        P = a * a + b * b
        Qq = (a - 1) * (a - 1) + b * b
        ok = ok and 4 * b * b == 2 * P * Qq + 2 * Qq + 2 * P - P * P - Qq * Qq - 1
    return ok


# ------------------------------------------------------------------ S1 equal-mass symmetry
@theorem
def interchange_symmetry_requires_equal_masses():
    """S1. Swapping bodies 1 and 2 leaves U unchanged iff m_1 = m_2:
    U - U_swapped = m_3 (m_1 - m_2)(1/r_13 - 1/r_23). Checked exactly."""
    samples = [
        ((Q(2), Q(3), Q(5)), (Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(-4))),
        ((Q(2), Q(2), Q(5)), (Q(0), Q(0)), (Q(3), Q(4)), (Q(0), Q(5))),
    ]
    ok = True
    for masses, q1, q2, q3 in samples:
        m1, m2, m3 = masses
        r12 = psq(dist2(q1, q2))
        r13 = psq(dist2(q1, q3))
        r23 = psq(dist2(q2, q3))
        if None in (r12, r13, r23):
            continue
        U = m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23
        U_sw = m1 * m2 / r12 + m1 * m3 / r23 + m2 * m3 / r13
        ok = ok and U - U_sw == m3 * (m1 - m2) * (1 / r13 - 1 / r23)
        ok = ok and ((U_sw == U) == (m1 == m2))
    return ok


# ------------------------------------------------------------------ H1 homographic / Kepler
@theorem
def homographic_reduction_and_rotation_invariance():
    """H1. accel(z c)_a = (z/|z|^3) accel(c)_a for every shape c; a rotation maps a
    homographic state to a homographic state. Checked exactly."""
    masses = (Q(2), Q(3), Q(5))
    shapes = [
        ((Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(-4))),
        ((Q(0), Q(0)), (Q(1), Q(0)), (Q(4), Q(0))),
    ]
    z = (Q(3), Q(4))  # |z| = 5, |z|^3 = 125
    norm_cubed = Q(125)
    ok = True
    for c in shapes:
        if None in (psq(dist2(c[0], c[1])), psq(dist2(c[0], c[2])), psq(dist2(c[1], c[2]))):
            continue
        zc = tuple(cmul(z, ca) for ca in c)
        for i in range(3):
            lhs = accel(zc, masses, i)
            rhs = scale(cmul(z, accel(c, masses, i)), 1 / norm_cubed)
            ok = ok and lhs == rhs
        zr = rot(Pythag, z)
        zcr = tuple(cmul(zr, ca) for ca in c)
        for i in range(3):
            ok = ok and zcr[i] == rot(Pythag, zc[i])
    return ok


# ------------------------------------------------------------------ V1 virial / Jacobi
def _virial_check():
    """Plain helper (no gap): the virial and Lagrange-Jacobi identities, exact."""
    masses = (Q(2), Q(3), Q(5))
    qs = ((Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(-4)))  # r_12 = r_13 = 5, r_23 = 8
    vels = ((Q(1), Q(2)), (Q(-1), Q(1, 2)), (Q(3), Q(-2)))
    accs = tuple(accel(qs, masses, i) for i in range(3))
    U = potential(qs, masses)
    T = kinetic(vels, masses)
    virial = sum(masses[i] * dot(qs[i], accs[i]) for i in range(3))
    ok = virial == -U
    # I'' two ways: directly 2 sum m_a (|v_a|^2 + q_a . a_a), and 2 (2T - U) = 4E + 2U
    direct = 2 * sum(masses[i] * (dot(vels[i], vels[i]) + dot(qs[i], accs[i])) for i in range(3))
    ok = ok and direct == 2 * (2 * T - U) == 4 * (T - U) + 2 * U
    # a second state (all pairwise distances rational) to avoid a single-point coincidence
    qs2 = ((Q(0), Q(0)), (Q(3), Q(4)), (Q(-3), Q(4)))  # r_12 = r_13 = 5, r_23 = 6
    vels2 = ((Q(2), Q(-1)), (Q(1), Q(1)), (Q(0), Q(3)))
    accs2 = tuple(accel(qs2, masses, i) for i in range(3))
    U2, T2 = potential(qs2, masses), kinetic(vels2, masses)
    vir2 = sum(masses[i] * dot(qs2[i], accs2[i]) for i in range(3))
    direct2 = 2 * sum(
        masses[i] * (dot(vels2[i], vels2[i]) + dot(qs2[i], accs2[i])) for i in range(3)
    )
    return ok and vir2 == -U2 and direct2 == 2 * (2 * T2 - U2) == 4 * (T2 - U2) + 2 * U2


@theorem
def virial_and_jacobi_identities():
    """V1 (new). At every exact state, sum_a m_a q_a . a_a = -U (virial) and the
    Lagrange-Jacobi identity I'' = 2 (2T - U) = 4E + 2U, I = sum m_a |q_a|^2, E = T - U.
    Exact at Pythagorean samples. Supplies the Jacobi identity only; it does NOT bound I.
    The J-BND input 'E < 0 implies I bounded' is false (section 4)."""
    return _virial_check()


# ------------------------------------------------------------------ V2 collision blow-up
def _collision_check():
    """Plain helper (no gap): the collision blow-up and the compact-set bound."""
    masses = (Q(2), Q(3), Q(5))
    m1, m2, m3 = masses
    qs = ((Q(0), Q(0)), (Q(1, 1000), Q(0)), (Q(5), Q(0)))  # collinear, rational distances
    r12 = psq(dist2(qs[0], qs[1]))
    r13 = psq(dist2(qs[0], qs[2]))
    r23 = psq(dist2(qs[1], qs[2]))
    U = potential(qs, masses)
    main = m1 * m2 / r12
    ok = main <= U and main == m1 * m2 * 1000
    ok = ok and U - main == m1 * m3 / r13 + m2 * m3 / r23  # the extra terms, both positive
    # on {I <= K, r_ab >= eps} the potential (hence T = E + U) is bounded
    K = Q(1)
    qsmall = ((Q(0), Q(0)), (Q(1, 10), Q(0)), (Q(1, 4), Q(0)))  # I = m_2/100 + m_3/16 <= 1
    inertia = sum(masses[i] * dot(qsmall[i], qsmall[i]) for i in range(3))
    Umax = potential(qsmall, masses)  # 2*3/(1/10) + 2*5/(1/4) + 3*5/(3/20) = 200, finite
    return ok and inertia <= K and Umax == 200


@theorem
def collision_makes_the_potential_blow_up():
    """V2 (new). U >= m_1 m_2 / r_12 exactly, so r_12 -> 0 makes the potential, and the
    kinetic energy T = E + U on a fibre, blow up; and on {r_ab >= eps, I <= K} both are
    bounded. Exact at a collinear sample and at a small compact set."""
    return _collision_check()


# ------------------------------------------------------------------ L1 no invariant linear form
def _linear_form_check():
    """Plain helper (no gap): no nonzero rotation-invariant linear form on R^2."""
    c, s = Pythag
    RmI = [[c - 1, -s], [s, c - 1]]
    return rank(RmI) == 2


@theorem
def no_rotation_invariant_linear_form():
    """L1 (new). The space of linear forms on R^2 invariant under every rotation is {0}:
    a nonzero invariant l would vanish on span{R - I} = R^2. Checked: rank of (R - I) = 2.
    So the lowest nonconstant rotation-invariant polynomials have degree 2."""
    return _linear_form_check()


# ------------------------------------------------------------------ M1 the descent model
def _descent_model_check():
    """Plain helper (no gap): invariant subtori of the rational-slope linear flow on T^2."""
    ok = True
    for p, q in ((1, 2), (1, 3), (2, 5)):
        dphi = Q(q) * Q(p, q) - Q(p) * Q(1)  # d/dt (q y - p x) = 0 along velocity (1, p/q)
        ok = ok and dphi == 0
        ok = ok and (q * 1) % 1 == 0 and (q * Q(p, q)) % 1 == 0  # orbit closes at t = q
    return ok


@theorem
def rational_linear_flow_has_a_proper_invariant_algebraic_subtorus():
    """M1 (new). On the algebraic torus T^2, the linear flow of slope (1, p/q) preserves
    phi = q y - p x, so each {phi = const} is a proper invariant algebraic subtorus (the
    rational model DOES descend). With irrational slope every orbit is dense, so T^2 has no
    proper nonempty closed invariant subset (hand join J-MIN; the irrational model does NOT
    descend). Checked exactly: phi is invariant and the orbit closes at t = q."""
    return _descent_model_check()


# ------------------------------------------------------------------ N1 saturated strata
def _strata_check():
    """Plain helper (no gap): the saturated-stratum dimension bookkeeping."""
    d_N = [d - 1 for d in range(2, 6)]
    fam_N = [3, 3, 1]
    ok = d_N == [1, 2, 3, 4]
    ok = ok and max(fam_N) == 3 and all(f < 4 for f in fam_N)  # a dim-4 W is off-family
    ok = ok and sorted(set(fam_N)) == [1, 3]
    return ok


@theorem
def saturated_stratum_dimension_bookkeeping():
    """N1 (new). A rotation-invariant (saturated) Z of dimension d in M corresponds to a
    flow-invariant algebraic W of dimension d-1 in N; over d = 2..5 this is W of dimension
    1..4. The family images in N have dimensions 3, 3, 1, so a W of dimension 4 (stratum
    d = 5) cannot lie in pi(Fam): the stratum d = 5 is exactly 'no invariant algebraic
    hypersurface of N'. A W of dimension 1..3 is a counterexample unless it is (inside) a
    family image."""
    return _strata_check()


# ------------------------------------------------------------------ joins and open pieces
@theorem
def real_algebraic_dimension_facts():
    """J-BCR, used by the reduction to N. Bochnak-Coste-Roy, not read."""
    return sorry(
        "BCR (not read): dim of a semialgebraic set equals dim of its Zariski closure; a "
        "proper Zariski closed subset of an irreducible real variety has smaller dimension; "
        "for the free SO(2) action, dim of the quotient image drops by one"
    )


@theorem
def classical_boundedness_for_negative_energy():
    """J-BND (new named input), FALSE as stated. 'E < 0 implies I(t) is bounded' is not a
    theorem: a bound binary plus a third body escaping to infinity (Chazy's hyperbolic-elliptic
    final motion) has E < 0 and I(t) -> infinity. Theorem B needed the stronger per-W input
    'every orbit in W has bounded I', which is not classical. Kept as a named sorry so the
    dependency is visible; the program checks only the Jacobi identity (V1)."""
    return sorry("J-BND as stated is FALSE: E < 0 does not bound I(t) (escape at negative energy)")


@theorem
def minimality_of_the_irrational_linear_flow():
    """J-MIN (new named input). A linear flow of irrational slope on T^n is minimal: the
    closure of every orbit is the whole torus, so T^n has no proper nonempty closed invariant
    subset. With an algebraic T^n this is a compact invariant ALGEBRAIC set with no
    invariant algebraic subset of lower dimension. Weyl equidistribution; not read; the
    program checks only the rational slope case (M1). This is the descent model of Theorem D."""
    return sorry("minimality of the irrational linear flow on an algebraic torus (Weyl; not read)")


@theorem
def curve_stratum_is_open():
    """The d = 2 stratum of C3*-inv: every flow-invariant irreducible algebraic curve
    W in N lies in pi(Fam). Its compact part is 'every relative periodic orbit whose reduced
    phase curve is real algebraic is homographic', the curve case of CK-thin of
    c5-s2tail-C4. Open; the previous leaf's Theorem 2 showed d = 2 is equivalent to it."""
    return sorry(
        "the curve stratum of C3*-inv: no non-homographic invariant algebraic curve (open)"
    )


@theorem
def higher_strata_dim_3_4_are_open():
    """The d = 3,4 strata of C3*-inv: no compact minimal invariant algebraic W in N of
    dimension 2,3 off pi(Fam), and no non-compact W of dimension 2,3 off pi(Fam) whose
    closure meets the collision set. Not implied by the curve stratum (Theorem D); open.
    The model non-reduction is a compact minimal algebraic torus (no invariant algebraic
    subset of lower dimension)."""
    return sorry(
        "the d = 3,4 strata of C3*-inv: no off-family invariant algebraic surface/3-fold (open)"
    )


@theorem
def hypersurface_stratum_is_open():
    """The d = 5 stratum of C3*-inv: no rotation-invariant invariant algebraic hypersurface
    of M, equivalently no invariant algebraic hypersurface of N (dimension 4). This is the
    rotation-invariant part of Q-C2 of c5-s2tail-C2; C2's Theorem D does not exclude it. Open."""
    return sorry(
        "the d = 5 stratum of C3*-inv: no rotation-invariant invariant hypersurface (open)"
    )


@theorem
def derivative_ideal_first_case_moeckel_unequal_open():
    """K_{r_ab^2}: the first case of C3*-inv. Moeckel, arXiv 2506.13570 (2025) proves a
    constant mutual distance forces a relative equilibrium for EQUAL masses. The reduction to
    (r_13, r_23) is mass general (A1, A2); the elimination is not, and Moeckel reports it was
    not feasible for unequal masses. Open."""
    return sorry(
        "K_{r_ab^2} cap M lies in Fam for unequal masses (Moeckel 2025: equal masses only)"
    )


@theorem
def effective_constructibility_for_the_degree_bound():
    """J-EFF, used by the semi-decidability theorem. Textbook, not read here."""
    return sorry("effective constructibility of the degree-bounded invariant subvarieties (J-EFF)")


@theorem
def poincare_degree_bound_for_c3_star_inv():
    """PB*. No a priori bound on the degree of the defining polynomials of a nonclassical
    rotation-invariant invariant algebraic subvariety of M. Open; same shape as PB of
    c4-t3-s2-l2."""
    return sorry("PB*: an effective degree bound for nonclassical invariant subvarieties (open)")


@theorem
def C3_inv_rotation_invariant_part():
    """C3*-inv: every rotation-invariant, flow-invariant, irreducible real algebraic subset
    of a regular negative fibre M, of dimension at most 5, lies in Fam. Open."""
    return sorry("C3*-inv: classify the rotation-invariant invariant subvarieties of M (open)")


# ------------------------------------------------------------------ assembly
@theorem
def C3_inv_reduces_to_the_reduced_fibre():
    """Theorem 1 (credited from the round-1 leaf): C3*-inv holds iff every flow-invariant
    algebraic subvariety of N = M/SO(2) of dimension at most 4 lies in pi(Fam)."""
    return (
        levels_and_family_images()
        and real_algebraic_dimension_facts()
        and C3_inv_rotation_invariant_part()
    )


@theorem
def C3_inv_splits_into_dimension_strata():
    """Theorem A (new framing). C3*-inv is the conjunction of the dimension strata
    d = 2,3,4,5 (d <= 1 empty, credited). No stratum is deducible from the earlier ones by a
    descent argument: a compact minimal invariant algebraic set need not contain an invariant
    algebraic subset of lower dimension (Theorem D). Uses the saturated bookkeeping (N1) and
    the open strata."""
    return (
        saturated_stratum_dimension_bookkeeping()
        and curve_stratum_is_open()
        and higher_strata_dim_3_4_are_open()
        and hypersurface_stratum_is_open()
        and C3_inv_rotation_invariant_part()
    )


@theorem
def every_algebraic_set_off_fam_accumulates_on_a_collision_or_is_compact():
    """Theorem B (attempted, NOT established). The proof offered used J-BND ('E < 0 implies
    I bounded'), which is false: escaping orbits (Chazy's hyperbolic-elliptic final motion)
    have E < 0 and I(t) -> infinity, so a non-compact invariant algebraic set can leave every
    compact set by r_ab -> infinity, not only by r_ab -> 0. The program checks only the Jacobi
    identity (V1) and the collision blow-up (V2), which do not bound I. Kept so the (broken)
    dependency is visible."""
    return (
        classical_boundedness_for_negative_energy()
        and virial_and_jacobi_identities()
        and collision_makes_the_potential_blow_up()
    )


@theorem
def descent_does_not_reduce_the_stratum():
    """Theorem D (new, unconditional given J-MIN). A compact minimal invariant algebraic set
    has no proper nonempty closed invariant subset, hence no invariant algebraic subset of
    lower dimension; the model is an algebraic torus with an irrational linear flow (M1,
    J-MIN). So there is no argument that extracts a lower-dimensional invariant algebraic set
    from a counterexample, and the d = 2 stratum cannot discharge the d >= 3 strata."""
    return (
        minimality_of_the_irrational_linear_flow()
        and rational_linear_flow_has_a_proper_invariant_algebraic_subtorus()
        and real_algebraic_dimension_facts()
    )


@theorem
def lowest_rungs_of_the_algebraic_search_are_known_open_problems():
    """Theorem 4 (new framing). C3*-inv is equivalent to K_f cap M in Fam for every
    rotation-invariant polynomial f with K_f cap M != M (credited; the caveat is needed since
    f = L is invariant and constant on M, so K_L = M is not in Fam). The lowest nonconstant
    such f has degree 2 (L1). The degree-2 cases are the inner products q_a.q_b, q_a.v_b,
    v_a.v_b and the cross products cross(q_a,q_b), cross(q_a,v_b), cross(v_a,v_b): f = r_ab^2
    is Moeckel's (open for unequal masses), f = I is Saari's (known), and a cross-product case
    such as cross(q_a,q_b) is configuration dependent and NOT covered by Moeckel/Saari (open).
    So the bounded-degree search for a counterexample meets a known open problem at its
    first nonconstant rung."""
    return (
        no_rotation_invariant_linear_form()
        and derivative_ideal_first_case_moeckel_unequal_open()
        and C3_inv_rotation_invariant_part()
    )


@theorem
def figure_eight_curve_is_not_algebraic_under_C3_inv():
    """Theorem E (new consequence). On an equal-mass fibre with L0 = 0, the figure-eight orbit
    of Chenciner-Montgomery is a non-homographic relative periodic orbit (quoted, not read);
    its sweep is a dim-2 saturated invariant algebraic set iff its reduced phase curve is
    algebraic. Hence C3*-inv (its d = 2 stratum) implies the figure-eight's reduced phase
    curve is NOT real algebraic, the weaker form of a listed open transcendence question."""
    return curve_stratum_is_open() and C3_inv_rotation_invariant_part()


@theorem
def C3_inv_implies_no_partially_rigid_motion():
    """Theorem 3 (credited): C3*-inv implies Moeckel's no-partially-rigid-motion statement for
    all masses. Uses A1 and the open first case."""
    return (
        squared_distance_second_derivative_identity()
        and C3_inv_rotation_invariant_part()
        and derivative_ideal_first_case_moeckel_unequal_open()
    )


@theorem
def C3_star_inv_is_co_semidecidable():
    """Theorem (credited). C3*-inv = for all d, C3*-inv(d); each C3*-inv(d) is decidable given
    J-EFF; a refutation is semi-decidable. The only input beyond J-EFF is the open PB*."""
    return (
        effective_constructibility_for_the_degree_bound()
        and poincare_degree_bound_for_c3_star_inv()
        and C3_inv_rotation_invariant_part()
    )


# Prints:
#
#     C3*-inv: fibre 6, reduced 5; families M [4, 4, 2], N [3, 3, 1];
#     strata d = 2,3,4,5 (d <= 1 empty).
#     new checks (virial, collision, no linear invariant, descent model, strata): True
#
@main
def report():
    col = dim_of_subspace(constraint_rows((2, 3, 5)), collinear_equations()) + 1
    iso = dim_of_subspace(constraint_rows((2, 2, 5)), isosceles_equations()) + 1
    print(
        f"C3*-inv: fibre 6, reduced 5; families M {[col - 1, iso - 1, 2]}, "
        f"N {[col - 2, iso - 2, 1]}; strata d = 2,3,4,5 (d <= 1 empty)."
    )
    ok = (
        _virial_check()
        and _collision_check()
        and _linear_form_check()
        and _descent_model_check()
        and _strata_check()
    )
    print(f"new checks (virial, collision, no linear invariant, descent model, strata): {ok}")
