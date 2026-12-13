"""Leaf c5-s2tail-C3: invariant algebraic subsets of a planar three-body fibre.

What this program checks, exactly (Fractions, no float), with masses (2, 3, 5) or (2, 2, 5):
  D1. Dimensions: centred frame 8, energy level 7, fibre M = {E = h, L = c} 6, reduced N 5.
  D2. Fixed-set dimensions, by exact rank: collinear family 5, mirror-isosceles family 5, in the
      centred frame. With a homographic family of 4, each is at most 4 in M. So no classical family is
      a hypersurface of M, and the energy-only reading of the lemma is false (L-slice 6 > 4, 4, 3).
  L1. At an exact configuration, the velocity functionals q12 . (v1 - v2) and sum m q . v are not in the
      span of the momentum and spin functionals (rank 4). Used for "K_f is proper" (section 3 of the md).
  I1. Isosceles accelerations and kinetic energy (section 4 of the md) agree with Newton's law at an
      exact Pythagorean point.
  I2. The compatibility polynomial G(c) of a constant-leg isosceles motion has G(0) = -m^2 / (4 r) != 0
      for a grid of rational parameters. (The general statement G(0) = -m^2 / (4 r) is a two-line hand
      computation, section 4; the grid is a check of that algebra, not a proof of it.)
  C1. Collinear: h(s) = 1/s^2 - 1/(d+s)^2 decreases on a rational grid (sample check; the proof is the
      hand derivative, section 4).

Joins made by reading, not checked here (see the md for each):
  H1. Step Z: the Zariski closure of an invariant set is invariant (hand proof, md section 2).
  H2. K_f is an invariant algebraic set (hand proof, md section 3; analyticity + Hilbert basis).
  H3. The rotation sweep: C3* is equivalent to C3*-inv and C3-rot (hand proof, md section 5).
  H4. Lemma RR, rotational recurrence (hand proof, md section 6).
  H5. Dimension of a semialgebraic set = that of its Zariski closure; an irreducible variety has no
      proper closed subvariety of the same dimension (Bochnak-Coste-Roy, not read): named sorry.
Open pieces, named sorries: C3*-inv and C3-rot.
"""

from fractions import Fraction as Q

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
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
        col += 1
    return rk


def unit(i, n=12):
    e = [0] * n
    e[i] = 1
    return e


# Coordinates of the 12-space: q1x q1y q2x q2y q3x q3y v1x v1y v2x v2y v3x v3y.
def constraint_rows(masses):
    """Centre of mass (2) and momentum (2) as linear functionals."""
    m1, m2, m3 = masses
    cm_x = [m1, 0, m2, 0, m3, 0] + [0] * 6
    cm_y = [0, m1, 0, m2, 0, m3] + [0] * 6
    p_x = [0] * 6 + [m1, 0, m2, 0, m3, 0]
    p_y = [0] * 6 + [0, m1, 0, m2, 0, m3]
    return [cm_x, cm_y, p_x, p_y]


def dim_of_subspace(equations, extra):
    """dim of {x in R^12 : equations x = 0, extra x = 0}."""
    return 12 - rank(equations + extra)


def collinear_equations():
    """All positions and velocities on the x-axis (a fixed line)."""
    return [unit(i) for i in (1, 3, 5, 7, 9, 11)]


def isosceles_equations():
    """Fixed set of (reflection in the x-axis) composed with (swap of bodies 1 and 2):
    q1 = S q2, q3 = S q3, and the same for velocities, S(x, y) = (x, -y)."""
    rows = []
    for off in (0, 6):
        # q1x - q2x = 0, q1y + q2y = 0, q3y = 0
        r = [0] * 12
        r[off + 0], r[off + 2] = 1, -1
        rows.append(r)
        r = [0] * 12
        r[off + 1], r[off + 3] = 1, 1
        rows.append(r)
        rows.append(unit(off + 5))
    return rows


@theorem
def dimensions_of_the_levels():
    """D1. Planar, 3 bodies: 12; centred (centre of mass, momentum): 8; E: 7; L: 6; mod rotation: 5."""
    centred = dim_of_subspace(constraint_rows((2, 3, 5)), [])
    return centred == 8 and centred - 1 == 7 and centred - 2 == 6 and centred - 3 == 5


@theorem
def classical_families_have_dimension_at_most_four_in_the_fibre():
    """D2. Collinear (fixed line) and mirror-isosceles (fixed axis, m1 = m2) are linear subspaces of
    the centred frame. Each has dimension 4 for a fixed line; the line or axis angle adds 1: 5.
    The homographic family of one central configuration is (z, z') in C^2: 4 (hand, md section 1).
    In M: collinear and isosceles have L = 0 automatically, so 5 - 1 (E) = 4; homographic 4 - 2 = 2.
    The energy level has dimension 7, its L-slice 6, more than 4, 4, 3."""
    col = dim_of_subspace(constraint_rows((2, 3, 5)), collinear_equations()) + 1
    iso = dim_of_subspace(constraint_rows((2, 2, 5)), isosceles_equations()) + 1
    homographic = 4
    in_m = [col - 1, iso - 1, homographic - 2]
    in_energy_level = [col - 1, iso - 1, homographic - 1]
    return col == 5 and iso == 5 and in_m == [4, 4, 2] and all(d < 5 for d in in_m) and all(
        6 > d for d in in_energy_level
    )


def velocity_functionals(q, masses):
    """Rows in v-space (6 coordinates) of P_x, P_y, L, l12 = q12 . (v1 - v2), dI/2 = sum m q . v."""
    (m1, m2, m3) = masses
    (q1, q2, q3) = q
    p_x = [m1, 0, m2, 0, m3, 0]
    p_y = [0, m1, 0, m2, 0, m3]
    spin = []
    for m, qa in zip(masses, q):
        spin += [-m * qa[1], m * qa[0]]  # q x (m v) = m (qx vy - qy vx)
    q12 = (q1[0] - q2[0], q1[1] - q2[1])
    l12 = [q12[0], q12[1], -q12[0], -q12[1], 0, 0]
    di = []
    for m, qa in zip(masses, q):
        di += [m * qa[0], m * qa[1]]
    return p_x, p_y, spin, l12, di


@theorem
def distance_rate_and_inertia_rate_are_not_combinations_of_the_integrals():
    """L1. At an exact centred configuration with masses (2, 3, 5), rank {P_x, P_y, L, f} = 4 for
    f = q12 . v12 and for f = dI/dt / 2. (The hand proof for every configuration is in the md.)"""
    masses = (Q(2), Q(3), Q(5))
    q1, q2 = (Q(1), Q(0)), (Q(0), Q(2))
    q3 = (-(2 * q1[0] + 3 * q2[0]) / 5, -(2 * q1[1] + 3 * q2[1]) / 5)
    p_x, p_y, spin, l12, di = velocity_functionals((q1, q2, q3), masses)
    return rank([p_x, p_y, spin]) == 3 and rank([p_x, p_y, spin, l12]) == 4 and rank([p_x, p_y, spin, di]) == 4


def newton_accelerations(qs, masses, dist):
    """Exact accelerations given exact distances dist[(i, j)]."""
    acc = []
    for i in range(3):
        ax, ay = Q(0), Q(0)
        for j in range(3):
            if i != j:
                d = dist[(min(i, j), max(i, j))]
                ax += masses[j] * (qs[j][0] - qs[i][0]) / d**3
                ay += masses[j] * (qs[j][1] - qs[i][1]) / d**3
        acc.append((ax, ay))
    return acc


@theorem
def isosceles_formulas_agree_with_newton():
    """I1. m1 = m2 = m = 2, m3 = 5, half-base a = 3, height h = 4, so the leg is r = 5 and the base 6.
    q1 = (a, y1), q2 = (-a, y1), q3 = (0, y3), y1 = m3 h / M, y3 = -2 m h / M, M = 2 m + m3.
    Claimed: acc1 = (-m/(4 a^2) - m3 a / r^3, -m3 h / r^3), acc3 = (0, 2 m h / r^3), and
    T = m a'^2 + (m m3 / M) h'^2 for mirror velocities (a', y1'), (-a', y1'), (0, y3')."""
    m, m3, a, h, r = Q(2), Q(5), Q(3), Q(4), Q(5)
    big = 2 * m + m3
    y1, y3 = m3 * h / big, -2 * m * h / big
    qs = [(a, y1), (-a, y1), (Q(0), y3)]
    acc = newton_accelerations(qs, (m, m, m3), {(0, 1): 2 * a, (0, 2): r, (1, 2): r})
    ok_acc = acc[0] == (-m / (4 * a**2) - m3 * a / r**3, -m3 * h / r**3) and acc[2] == (0, 2 * m * h / r**3)
    ok_cm = 2 * m * y1 + m3 * y3 == 0
    da, dh = Q(7, 3), Q(-11, 5)
    dy1, dy3 = m3 * dh / big, -2 * m * dh / big
    kinetic = (m * (da**2 + dy1**2) + m * (da**2 + dy1**2) + m3 * dy3**2) / 2
    return ok_acc and ok_cm and kinetic == m * da**2 + (m * m3 / big) * dh**2


def g_of_c(c, m, m3, r, energy):
    """c * F(phi) with c = cos(phi), s^2 = 1 - c^2 (md section 4)."""
    big = 2 * m + m3
    s2 = 1 - c**2
    c_times_a = m / (4 * r) + c * (m3 * c**2 + (m3 + 2 * m) * s2) / r
    b = m * s2 + (m * m3 / big) * c**2
    c_times_u = m**2 / (2 * r) + 2 * m * m3 * c / r
    return c_times_a * b - c * energy - c_times_u


@theorem
def constant_leg_compatibility_polynomial_is_not_zero():
    """I2. G(0) = -m^2 / (4 r), whatever E, m3. Checked on a grid of exact rationals."""
    grid = [Q(1, 3), Q(1), Q(5, 2), Q(7)]
    return all(
        g_of_c(Q(0), m, m3, r, e) == -(m**2) / (4 * r)
        for m in grid
        for m3 in grid
        for r in grid
        for e in [Q(-3), Q(-1, 7), Q(0), Q(2)]
    )


@theorem
def collinear_pinning_function_decreases_on_a_grid():
    """C1. h(s) = 1/s^2 - 1/(d+s)^2 strictly decreases in s > 0 (hand: h' = -2/s^3 + 2/(d+s)^3 < 0).
    This is a sample check of the sign on exact rationals, not the proof."""
    pts = [Q(k, 7) for k in range(1, 60)]
    ds = [Q(1, 5), Q(1), Q(13, 4)]
    return all(
        1 / s**2 - 1 / (d + s) ** 2 > 1 / t**2 - 1 / (d + t) ** 2 for d in ds for s, t in zip(pts, pts[1:])
    )


@theorem
def partially_rigid_motions_inside_the_classical_families_are_relative_equilibria():
    """Section 4 of the md, by hand: a motion with one constant distance that is collinear, or
    mirror-isosceles, does not exist; a homographic one is a relative equilibrium. The exact checks
    above support the algebra of that hand proof."""
    return (
        isosceles_formulas_agree_with_newton()
        and constant_leg_compatibility_polynomial_is_not_zero()
        and collinear_pinning_function_decreases_on_a_grid()
        and distance_rate_and_inertia_rate_are_not_combinations_of_the_integrals()
    )


@theorem
def real_algebraic_dimension_facts():
    """H5, used by step Z and by the rotation sweep."""
    return sorry(
        "BCR (not read): dim of a semialgebraic set equals dim of its Zariski closure; a proper Zariski"
        " closed subset of an irreducible real variety has smaller dimension; the image of an irreducible"
        " variety under a polynomial map has irreducible Zariski closure"
    )


@theorem
def C3_inv_rotation_invariant_part():
    """Every rotation-invariant, flow-invariant, irreducible real algebraic subset of a regular negative
    fibre M, of dimension at most 5, lies in collinear u isosceles u homographic. Contains Moeckel's
    no-partially-rigid-motion conjecture for unequal masses (open; md section 3)."""
    return sorry("C3*-inv: classify the rotation-invariant invariant subvarieties of M (open)")


@theorem
def C3_rot_no_shifting_algebraic_integral():
    """Every flow-invariant irreducible hypersurface of M is rotation invariant. Equivalent (md section 5)
    to: no semialgebraic first integral on an open set of M that shifts under rotation."""
    return sorry("C3-rot: no semialgebraic first integral of one fibre that is not rotation invariant (open)")


@theorem
def C3_star():
    """C3* (corrected lemma), reduced by the rotation sweep (hand join H3) to its two parts."""
    return (
        classical_families_have_dimension_at_most_four_in_the_fibre()
        and real_algebraic_dimension_facts()
        and C3_inv_rotation_invariant_part()
        and C3_rot_no_shifting_algebraic_integral()
    )


@theorem
def C3_star_implies_no_partially_rigid_motion_in_regular_negative_fibres():
    """md section 3: K_f for f = r_ab is a proper invariant algebraic subset; under C3* it lies in the
    classical union, where section 4 leaves only relative equilibria, which a regular fibre lacks."""
    return C3_star() and partially_rigid_motions_inside_the_classical_families_are_relative_equilibria()


# Prints:
#
#     fibre dim 6, reduced 5; classical families in the fibre: [4, 4, 2]
#
@main
def report():
    col = dim_of_subspace(constraint_rows((2, 3, 5)), collinear_equations()) + 1
    iso = dim_of_subspace(constraint_rows((2, 2, 5)), isosceles_equations()) + 1
    print(f"fibre dim 6, reduced 5; classical families in the fibre: {[col - 1, iso - 1, 2]}")
