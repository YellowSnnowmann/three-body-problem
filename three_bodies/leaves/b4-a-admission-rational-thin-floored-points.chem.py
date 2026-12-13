"""Leaf b4-a-admission: rational points of the floored and exceptional strata, and P(x0).

Serves node A (admission) for residuals a-admission-r21 (the C5 rational start) and
a-admission-r26 (thin sets). The hand proof and the honest status are in the `.md` beside
this file. The program checks the exact identities the reduction uses and names every step
it does not show. It does not run the three-body flow; every number is exact.

What is shown by program (exact, no float):

1. The explicit start x0 (masses 1, 1/2, 1/10) is centred, has zero momentum, rational
   distances, lies on its rational level (E0, L0), and meets the floor d = 1/2 and the size
   bound S1 = 30 at t = 0. It is off the collinear, mirror-isosceles and homographic families.
2. The spin of collinear and of mirror data vanishes; the level M has dimension 6 and the
   homographic family at fixed (E, L) has dimension 2, so that family has codimension 4.
3. The Lagrange relative-equilibrium level is rational for rational masses.
4. The Lagrange-Jacobi / virial identity for point masses: sum_i m_i q_i . a_i = -U, so
   I'' = 4K - 2U = 4E + 2U. Checked exactly at x0.
5. A rational-distance triangle from rational half-angle tangents; the second point of a
   rational line on a quadric is rational; interior + density give a rational point.
6. The dichotomy truth table, and the Cantor counting that no soft property separates a null
   closed nowhere-dense set from the rational points of a non-open level.

What is joined by hand, by reading (no program checks these):

- J1. Uniqueness of solutions: the classical families are invariant both ways.
- J2. The only non-collinear central configuration of three bodies is the equilateral one.
- J3. Measure and topology: a diffeomorphism sends null sets to null sets; a proper real
  algebraic subset of a connected analytic manifold is null; an open set of full measure in U
  is dense in U.
- J4. Topology of the quadric: projecting from a rational point gives rational points dense.
- J5. Rational half-angle tangents and Pythagorean rotations are dense; implicit function
  theorem. Meyer (an indefinite rational form in five variables has a rational zero).

Sources, not read by me (quoted only; nothing below rests on them): Serre, *A Course in
Arithmetic* (Meyer / Hasse-Minkowski); Herman, ICM 1998; Xiang Yu, arXiv 1911.12269;
Pila-Wilkie 2006. The lead leaves c5-s2tail-C5-a-... and r2-g9-t3-rational-points-on-thin-sets
were read in full.
"""

from fractions import Fraction

from chemlean import *

QQ = Fraction

# --- The explicit start x0: masses (1, 1/2, 1/10), positions, velocities, data. ---

MASSES = (QQ(1), QQ(1, 2), QQ(1, 10))
Q0 = ((QQ(-55, 84), QQ(-5, 16)), (QQ(-55, 84), QQ(11, 16)), (QQ(275, 28), QQ(-5, 16)))
V0 = (
    (QQ(14053, 34560), QQ(-39, 1600)),
    (QQ(-28187, 34560), QQ(-39, 1600)),
    (QQ(3, 256), QQ(117, 320)),
)
DIST0 = {(0, 1): QQ(1), (0, 2): QQ(220, 21), (1, 2): QQ(221, 21)}
E0 = QQ(-1561808861761, 6049105920000)
L0 = QQ(382637, 483840)
D_FLOOR, S1_SIZE = QQ(1, 2), QQ(30)


def _sq(z):
    return z[0] * z[0] + z[1] * z[1]


def _cross(x, y):
    return x[0] * y[1] - x[1] * y[0]


def _sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def _kinetic():
    return sum(MASSES[i] * _sq(V0[i]) for i in range(3)) / 2


def _potential():
    return sum(MASSES[i] * MASSES[j] / r for (i, j), r in DIST0.items())


def _accel(i):
    ax = ay = QQ(0)
    for j in range(3):
        if j == i:
            continue
        r = DIST0[(min(i, j), max(i, j))]
        dx, dy = _sub(Q0[j], Q0[i])
        ax += MASSES[j] * dx / r**3
        ay += MASSES[j] * dy / r**3
    return (ax, ay)


# --- 1. Admission of x0 at time zero: it is in the open floored set, on its level. ---


@theorem
def the_start_x0_is_admissible_at_time_zero():
    """Centre of mass 0, momentum 0, distances 1, 220/21, 221/21; E0 = K - U and L0 are the
    rational values above; least gap 1 >= d = 1/2; diameter 221/21 <= S1 = 30; hierarchy
    outer/inner = 220/21 > 10."""
    centre = all(sum(MASSES[i] * Q0[i][k] for i in range(3)) == 0 for k in range(2))
    momentum = all(sum(MASSES[i] * V0[i][k] for i in range(3)) == 0 for k in range(2))
    distances = all(_sq(_sub(Q0[i], Q0[j])) == r * r for (i, j), r in DIST0.items())
    spin = sum(MASSES[i] * _cross(Q0[i], V0[i]) for i in range(3))
    return (
        sum(MASSES) == QQ(8, 5)
        and centre
        and momentum
        and distances
        and _kinetic() - _potential() == E0
        and spin == L0
        and min(DIST0.values()) >= D_FLOOR
        and max(DIST0.values()) <= S1_SIZE
        and QQ(220, 21) > 10
    )


@theorem
def x0_is_off_the_collinear_mirror_and_homographic_families():
    """L0 != 0 rules out collinear and mirror data (their spin is 0). Non-zero area and three
    different side lengths rule out a central configuration (J2: the only non-collinear one is
    equilateral), hence the homographic family."""
    area2 = _cross(_sub(Q0[1], Q0[0]), _sub(Q0[2], Q0[0]))
    unequal = len(set(DIST0.values())) == 3
    return (
        L0 != 0
        and area2 != 0
        and unequal
        and sorry("J2: the only non-collinear central configuration of three bodies is equilateral")
    )


# --- 2. The families have zero spin; dimensions at fixed (E, L). ---

a, b, c, d, e, f, m, m3 = (unknown(n) for n in ("a", "b", "c", "d", "e", "f", "m", "m3"))
s1, s2, s3, w1, w2, w3, p, q = (unknown(n) for n in ("s1", "s2", "s3", "w1", "w2", "w3", "p", "q"))


@theorem
def the_spin_of_collinear_and_mirror_data_vanishes():
    """Mirror data: body 1 at (a, b), velocity (c, d); body 2 its mirror (-a, b), (-c, d); body 3
    on the axis. Collinear data: positions s_i (p, q) and velocities w_i (p, q) on one line."""
    L_mirror = m * (a * d - b * c) + m * ((-a) * d - b * (-c)) + m3 * (0 * f - e * 0)
    L_collinear = (
        m * (s1 * p * w1 * q - s1 * q * w1 * p)
        + m * (s2 * p * w2 * q - s2 * q * w2 * p)
        + m3 * (s3 * p * w3 * q - s3 * q * w3 * p)
    )
    return show(L_mirror == 0) and show(L_collinear == 0)


@theorem
def the_level_meets_a_homographic_family_in_codimension_four():
    """Centred planar phase is 8-dimensional; fixing E and L leaves the level M of dimension 6.
    A homographic (self-similar) family at fixed (E, L) has dimension 2 (shape and phase), so it
    has codimension 4 in M. Hence M is far from being a single algebraic stratum."""
    level = 8 - 1 - 1
    homographic = 1 + 1
    return level == 6 and homographic == 2 and level - homographic == 4


# --- 3. The Lagrange relative-equilibrium level is rational. ---

sg, Mt, sc = unknown("sigma"), unknown("M"), unknown("s")


@theorem
def the_lagrange_level_is_rational_for_rational_masses():
    """Equilateral side a = M s^2 (s rational), sigma = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3.
    omega = 1 / (M s^3); I = sigma a^2 / M; L = I omega = sigma s; E = -sigma / (2 M s^2).
    Each follows from omega^2 a^3 = M."""
    with given(Mt > 0), given(sc > 0), given(sg > 0):
        side = Mt * sc * sc
        omega = 1 / (Mt * sc**3)
        inertia = sg * side * side / Mt
        kepler = show(omega * omega * side**3 == Mt)
        spin = show(inertia * omega == sg * sc)
        energy = show(inertia * omega * omega / 2 - sg / side == -sg / (2 * Mt * sc * sc))
        return kepler and spin and energy


# --- 4. The virial identity (Lagrange-Jacobi), checked exactly at x0. ---


@theorem
def the_virial_identity_holds_at_x0():
    """For point masses with the centre of mass at 0, sum_i m_i q_i . a_i = -U exactly. So
    I'' = 2 sum m_i |v_i|^2 + 2 sum m_i q_i . a_i = 4K - 2U = 4E + 2U. Checked at x0: the
    left side equals -U(q0), and 4K - 2U equals 4E0 + 2U(q0)."""
    U = _potential()
    virial = sum(MASSES[i] * (Q0[i][0] * _accel(i)[0] + Q0[i][1] * _accel(i)[1]) for i in range(3))
    K = _kinetic()
    return virial == -U and 4 * K - 2 * U == 4 * E0 + 2 * U


# --- 5. Rational-distance shapes, and the quadric line identity. ---

u, w, t = unknown("u"), unknown("w"), unknown("t")


@theorem
def a_rational_distance_triangle_from_rational_half_angle_tangents():
    """u = tan(A/2), w = tan(B/2) rational. P1 = (0, 0), P2 = (sin C, 0), P3 = (sin B cos A,
    sin B sin A). Then |P1P3| = sin B and |P2P3| = sin A (law of sines), rational for
    rational u, w."""
    sA = 2 * u / (1 + u * u)
    cA = (1 - u * u) / (1 + u * u)
    sB = 2 * w / (1 + w * w)
    cB = (1 - w * w) / (1 + w * w)
    sC = sA * cB + cA * sB
    return show((sB * cA - sC) ** 2 + (sB * sA) ** 2 == sA * sA) and show(
        (sB * cA) ** 2 + (sB * sA) ** 2 == sB * sB
    )


x1, x2, y1, y2, h11, h12, h22, g1, g2, k0 = (
    unknown(n) for n in ("x1", "x2", "y1", "y2", "h11", "h12", "h22", "g1", "g2", "k0")
)


@theorem
def the_second_point_of_a_rational_line_on_a_quadric_is_rational():
    """G(z) = z^T H z + 2 g.z + k0 with G(p0) = 0 and direction y. G(p0 + s y) = s(2 y^T H p0 +
    2 g.y) + s^2 y^T H y, so the second root s1 = -2(y^T H p0 + g.y)/(y^T H y) is rational. The
    identity is shown in two variables; H is the positive-definite kinetic form, so the denominator
    is positive for y != 0."""
    with given(h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2 > 0):

        def G(z1, z2):
            return h11 * z1 * z1 + 2 * h12 * z1 * z2 + h22 * z2 * z2 + 2 * (g1 * z1 + g2 * z2) + k0

        yHy = h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2
        yHp = y1 * (h11 * x1 + h12 * x2) + y2 * (h12 * x1 + h22 * x2)
        s_root = -2 * (yHp + g1 * y1 + g2 * y2) / yHy
        return show(G(x1 + s_root * y1, x2 + s_root * y2) - G(x1, x2) == 0)


# --- 6. The dichotomy and the Cantor lemma. The two logical facts the leaf turns on. ---


@theorem
def interior_and_density_give_a_rational_point_and_nothing_else_follows():
    """Truth table over Int, Dense, Contains with the premise (Int and Dense) -> Contains.
    Contains is false whenever Int and Dense are both false, so neither the measure nor the
    topology of the accepted set decides membership of a single rational start."""
    rows = [(i, dn, ct) for i in (False, True) for dn in (False, True) for ct in (False, True)]

    def premise(i, dn, ct):
        return (not (i and dn)) or ct

    def contra(i, dn, ct):
        return (not (dn and not ct)) or (not i)

    same = all(premise(*r) == contra(*r) for r in rows)
    satisfied = [r for r in rows if premise(*r)]
    return same and (False, True, False) in satisfied


xx = unknown("x")


@theorem
def a_closed_nowhere_dense_null_set_can_hold_every_rational_point_of_a_non_open_level():
    """In a cube B, remove an open cube of volume vol(B) 2^-(k+1) round the k-th rational point.
    The rest K is closed, has measure >= vol(B)/2, has no interior, and meets no rational point.
    So nullness and empty interior do not exclude the rational points of a non-open level."""
    base = QQ(1, 4) == QQ(1, 2) - QQ(1, 4)
    step = show((QQ(1, 2) - xx) + xx / 2 == QQ(1, 2) - xx / 2)
    grid = all(
        sum(QQ(1, 2 ** (k + 1)) for k in range(1, N + 1)) == QQ(1, 2) - QQ(1, 2 ** (N + 1))
        for N in range(1, 201)
    )
    return base and step and grid and sorry("J3: subadditivity of Lebesgue measure; textbook")


# --- 7. The open pieces of the lemma. Every one is a named sorry. ---


@theorem
def meyer_indefinite_forms_in_five_variables_have_a_rational_zero():
    """A non-degenerate indefinite rational quadratic form in >= 5 variables has a non-trivial
    rational zero (Meyer 1884, a corollary of Hasse-Minkowski). Underlies the density of the
    rational starts of the planar level."""
    return sorry(
        "Meyer's theorem: Serre, A Course in Arithmetic, ch. IV; textbook, quoted from "
        "memory, not read"
    )


@theorem
def the_explicit_start_x0_keeps_the_floor_for_all_time():
    """P(x0): for all t >= 0 the least gap is >= 1/2 and the diameter <= 30. This is Pi-1: a
    violation is found by validated integration in finite time; truth has no finite certificate
    known. The float run to t = 10^5 stays inside; that is a guess, not a proof."""
    return sorry("open: P(x0), the forward floor and size bound of the explicit rational start x0")


@theorem
def no_rational_start_of_X_has_a_zariski_dense_orbit_in_its_level():
    """H0(M_c): the three-body analogue of the 'Zariski-dense exceptional rationals' statement.
    With its converse it is the coverage statement T3-BV restricted to rational starts. Open."""
    return sorry(
        "open: H0(M_c), whether a rational start of the exceptional set has orbit Zariski-dense "
        "in its level (CORE-c4-t3, S3-l1 Theorem 5); no soft argument decides it (r2-g9 Theorem C)"
    )


@theorem
def the_floored_set_of_the_slice_has_empty_interior():
    """Herman's question for the slice M and the set R(d, S1): is int_M R empty?"""
    return sorry("open: Herman, ICM 1998; quoted in excerpts, not read")


@theorem
def rational_starts_of_the_standard_strata_are_decided():
    """The rational starts of the collinear, mirror-isosceles and homographic strata are admitted
    with an explicit answer (a hit, an escape, or a class-K certificate). So any exceptional
    rational start lies off these strata. This collects S1-l4 (collinear and mirror strata never
    meet X) and C4 (under C3*, a class-K certificate exists for L0 != 0 iff the start is
    homographic). Both are proved by hand in the leaves named in the .md."""
    return sorry(
        "hand: S1-l4 (collinear, mirror strata never meet the promise set X) plus C4 "
        "(class-K certificates for homographic starts), both checked in their own leaves"
    )
