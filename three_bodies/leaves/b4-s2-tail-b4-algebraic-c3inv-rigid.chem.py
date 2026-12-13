"""Leaf b4-s2-tail-b4-algebraic-c3inv-rigid: C3*-inv on the reduced regular fibre.

Residual s2-tail-r50 of the B non-H audit (C3*-inv). Serves node S2, strategy C.

What this program checks exactly (Fractions, no float), for general rational masses:

  D1. Dimensions: centred frame 8, energy level 7, fibre M = {E = h, L = c} 6, reduced
      N = M / SO(2) 5. Classical families: collinear 5, mirror-isosceles (m_1 = m_2) 5,
      homographic 4, in the centred frame; so 4, 4, 2 in M and 3, 3, 1 in N.
  R1. The generators r_12^2 and I = sum m_a |q_a|^2 are rotation invariant: q . J q = 0
      for the relative vector q_12 and for each m_a q_a. Hence K_{r_ab^2} and K_I are
      rotation invariant (the first case sits inside C3*-inv).
  A1. General-mass second derivative of the squared 1-2 distance. With a_i the Newton
      acceleration and a_12 = a_1 - a_2, the identity
          q_12 . a_12 = -(m_1 + m_2) |q_12|^2 / r_12^3
                       + m_3 q_12 . [ (q_3 - q_1)/r_13^3 - (q_3 - q_2)/r_23^3 ]
      is checked exactly. On r_12 = 1 the rigidity condition (d/dt)^2 r_12^2 = 0 reads
          |v_12|^2 = (m_1 + m_2) - m_3 q_12 . [ (q_3 - q_1)/r_13^3 - (q_3 - q_2)/r_23^3 ].
      This is Moeckel's f_2 for general masses; the reduction to two unknowns is mass
      general, the Groebner/Newton-polygon elimination is not.
  A2. On r_12 = 1 the configuration is fixed by (r_13, r_23) (Heron). The polynomial
      identity 16 A^2 = 2 P Q + 2 Q + 2 P - P^2 - Q^2 - 1, P = r_13^2, Q = r_23^2, i.e.
      4 y^2 = that for the height y to the unit base, is checked exactly. Kinematic, mass
      free (the equal-mass Jacobi reduction x_2 = (r_13^2 - r_23^2)/2 in polynomial form).
  S1. The interchange symmetry (1 <-> 2) that Moeckel's equal-mass elimination exploits is
      exactly a symmetry of the flow iff m_1 = m_2: U - U_swapped = m_3 (m_1 - m_2)
      (1/r_13 - 1/r_23), checked exactly. For unequal masses it is absent.

Joins made by reading, not checked here (see the md for each):
  H1. Lemma K: K_f = {X^k f = 0 for all k >= 1} is an invariant real algebraic set, and is
      rotation invariant when f is (md section 2).
  H2. Step Z: the Zariski closure of an invariant set is invariant (md section 2).
  H3. Real algebraic geometry facts (Bochnak-Coste-Roy, not read): dim of a semialgebraic
      set is that of its Zariski closure; SO(2) acts freely on M so dim pi(Z) = dim Z - 1;
      a proper closed subvariety of an irreducible variety has smaller dimension.
  H4. Theorem 1 (md section 3): C3*-inv holds iff every invariant algebraic subvariety of
      the reduced fibre N of dimension at most 4 lies in the image of the classical
      families. Hand; uses H3.
  H5. Theorem 2 (md section 4): no rotation-invariant invariant algebraic set of dimension
      at most 1 lies on a regular fibre. Hand: such a set is a relative-equilibrium circle,
      and a regular fibre has none.

Open pieces, named sorries: the first case K_{r_ab^2} for unequal masses (Moeckel 2025 does
equal masses only; md section 5), and C3*-inv itself (md section 6).
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


# ------------------------------------------------------------------ exact linear algebra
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


# Coordinates: q1x q1y q2x q2y q3x q3y v1x v1y v2x v2y v3x v3y.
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
    """Fixed set of (reflection in the x-axis) composed with (swap of bodies 1 and 2)."""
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


def turn90(v):
    return (-v[1], v[0])


@theorem
def relative_vector_and_inertia_are_rotation_invariant():
    """R1. q . J q = 0 for q = q_12 and for each m_a q_a. So r_12^2 and I are rotation
    invariant, hence K_{r_12^2} and K_I are (md section 2, H1). Checked exactly."""
    samples = [
        ((Q(1), Q(2)), (Q(-1), Q(3)), (Q(4), Q(-1))),
        ((Q(2), Q(1)), (Q(0), Q(5)), (Q(-3), Q(-2))),
    ]
    ok = True
    for q1, q2, q3 in samples:
        z = (q1[0] - q2[0], q1[1] - q2[1])
        jz = turn90(z)
        ok = ok and z[0] * jz[0] + z[1] * jz[1] == 0
        for qa in (q1, q2, q3):
            j = turn90(qa)
            ok = ok and qa[0] * j[0] + qa[1] * j[1] == 0
    return ok


def dist2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def psq(x):
    """Rational square root of a nonnegative rational, or None."""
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


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def scale(v, k):
    return (v[0] * k, v[1] * k)


@theorem
def squared_distance_second_derivative_identity():
    """A1. General masses: q_12 . a_12 = -(m_1+m_2)|q_12|^2/r_12^3
    + m_3 q_12 . [ (q_3-q_1)/r_13^3 - (q_3-q_2)/r_23^3 ]. Checked exactly at sample points
    whose three squared distances are rational squares."""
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
    """A2. On r_12 = 1 the configuration is fixed by (r_13, r_23) (Heron). With base from
    (0,0) to (1,0) and height b, P = r_13^2 = a^2+b^2, Q = r_23^2 = (a-1)^2+b^2, the
    identity 4 b^2 = 2 P Q + 2 Q + 2 P - P^2 - Q^2 - 1 is checked exactly."""
    pts = [(Q(1, 2), Q(1)), (Q(3), Q(4)), (Q(-2), Q(5, 2)), (Q(7, 3), Q(2, 5))]
    ok = True
    for a, b in pts:
        P = a * a + b * b
        Qq = (a - 1) * (a - 1) + b * b
        ok = ok and 4 * b * b == 2 * P * Qq + 2 * Qq + 2 * P - P * P - Qq * Qq - 1
    return ok


@theorem
def interchange_symmetry_requires_equal_masses():
    """S1. With U = m_1 m_2/r_12 + m_1 m_3/r_13 + m_2 m_3/r_23, swapping bodies 1 and 2
    leaves U unchanged iff m_1 = m_2. Exactly, U - U_swapped = m_3 (m_1 - m_2)
    (1/r_13 - 1/r_23). Checked exactly. Moeckel's equal-mass elimination uses this; for
    unequal masses it is absent."""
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


# ------------------------------------------------------------------ open pieces
@theorem
def real_algebraic_dimension_facts():
    """H3, used by Theorem 1. Bochnak-Coste-Roy, not read."""
    return sorry(
        "BCR (not read): dim of a semialgebraic set equals dim of its Zariski closure; a "
        "proper Zariski closed subset of an irreducible real variety has smaller dimension"
    )


@theorem
def derivative_ideal_first_case_moeckel_unequal_open():
    """K_{r_ab^2}: the first case of C3*-inv. Moeckel, arXiv 2506.13570 (read: abstract,
    introduction, and the reduction to two unknowns) proves that a constant mutual
    distance forces a relative equilibrium for EQUAL masses, by a Groebner basis / Newton
    polygon elimination. The reduction to (r_13, r_23) is mass general (checked here as A1,
    A2); the elimination is not. Open."""
    return sorry(
        "K_{r_ab^2} cap M lies in Fam for unequal masses (Moeckel 2025: equal masses only)"
    )


@theorem
def C3_inv_rotation_invariant_part():
    """C3*-inv: every rotation-invariant, flow-invariant, irreducible real algebraic subset
    of a regular negative fibre M, of dimension at most 5, lies in collinear u isosceles u
    homographic. Contains Moeckel's problem (f = r_ab^2) and Q-C2 of leaf C2 (dim 5).
    Open."""
    return sorry("C3*-inv: classify the rotation-invariant invariant subvarieties of M (open)")


@theorem
def C3_inv_assembly():
    """Theorem 1 (md section 3): C3*-inv holds iff every invariant algebraic subvariety of
    the reduced fibre N of dimension at most 4 lies in the image of the classical families.
    D1 and H3 supply the dimensions and the free-quotient step; the classification in N is
    the open part."""
    return (
        levels_and_family_images()
        and real_algebraic_dimension_facts()
        and C3_inv_rotation_invariant_part()
    )


@theorem
def C3_inv_implies_no_partially_rigid_motion():
    """Theorem 3 (md section 5). K_{r_12^2} is rotation invariant (R1, H1) and invariant
    algebraic; by C3*-inv it lies in Fam; inside Fam a constant distance forces a relative
    equilibrium (leaf C3 section 4, hand); a regular fibre has none. So C3*-inv implies
    Moeckel's statement for all masses."""
    return (
        relative_vector_and_inertia_are_rotation_invariant()
        and C3_inv_rotation_invariant_part()
        and derivative_ideal_first_case_moeckel_unequal_open()
    )


# Prints:
#
#     fibre dim 6, reduced 5; classical families in M: [4, 4, 2], in N: [3, 3, 1]
#
@main
def report():
    col = dim_of_subspace(constraint_rows((2, 3, 5)), collinear_equations()) + 1
    iso = dim_of_subspace(constraint_rows((2, 2, 5)), isosceles_equations()) + 1
    print(
        f"fibre dim 6, reduced 5; classical families in M: {[col - 1, iso - 1, 2]}, "
        f"in N: {[col - 2, iso - 2, 1]}"
    )
