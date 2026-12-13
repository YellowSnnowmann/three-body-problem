"""Leaf c5-s2tail-C5-a: is there a rational start in the floored set R(d, S1), off the classical families?

The hand proofs are in `c5-s2tail-C5-a-rational-start-in-the-floored-set-off-the-families.md`.
The question itself is NOT decided here. The program checks the exact parts of a reduction and
names every step it does not show.

New in this round (the .md says what is new):

A. S2' (rational points are dense in the planar level M) is shown, except for one textbook theorem
   (Meyer: an indefinite rational quadratic form in five variables has a rational zero), which is a
   named sorry. The construction: a rational-distance triangle (rational half-angle tangents), then a
   rational zero of a five-variable form, then a rational rescaling that lands exactly on E0 and L0.
B. An explicit hierarchical regime and an explicit rational start x0 in it, off the families, with
   the floor and the size bound at time 0. Exact. Whether its orbit keeps them for ever is a named
   sorry (a single Pi-1 statement); a float run (not here, in the .md) is only a guess.
C. A sharper sufficient target for "contains": Lyapunov stability of one relative equilibrium in its
   level. For Lagrange's equilateral one the level can be rational (exact identities). Open.

What is joined by hand (no program checks these; listed again in the .md):
- J1. Uniqueness of solutions: each family is invariant under the flow both ways.
- J2. Central configurations of three bodies: the only non-collinear one is equilateral. Textbook, not read.
- J5. Subadditivity of Lebesgue measure.
- J6. Topology: projecting from a rational point of an ellipsoid gives rational points dense in it.
- J7. Rational half-angle tangents and Pythagorean rotations are dense; implicit function theorem.
- J8. A Lyapunov stable compact invariant set inside the open floored region gives R interior.
Sources: Meyer's theorem (Serre, A Course in Arithmetic, ch. IV), from memory, not re-read.
Xiang Yu, arXiv 1911.12269: abstract and excerpts read, the paper not read; nothing proved rests on it.
Herman ICM 1998: quoted, not read.
"""

from fractions import Fraction

from chemlean import *

QQ = Fraction  # 'Fr' would be francium

# --- 1. Spin of the families (unchanged from the first round). ---

a, b, c, d, e, f, m, m3 = (unknown(n) for n in ("a", "b", "c", "d", "e", "f", "m", "m3"))
s1, s2, s3, w1, w2, w3, p, q = (unknown(n) for n in ("s1", "s2", "s3", "w1", "w2", "w3", "p", "q"))


@theorem
def mirror_data_with_two_equal_masses_has_zero_spin():
    """Body 1 at (a, b) with velocity (c, d), body 2 its mirror (-a, b), (-c, d), body 3 on the axis."""
    L = m * (a * d - b * c) + m * ((-a) * d - b * (-c)) + m3 * (0 * f - e * 0)
    return show(L == 0)


@theorem
def collinear_data_has_zero_spin():
    """Positions s_i (p, q) and velocities w_i (p, q) along one line through the centre of mass."""
    L = (
        m * (s1 * p * w1 * q - s1 * q * w1 * p)
        + m * (s2 * p * w2 * q - s2 * q * w2 * p)
        + m3 * (s3 * p * w3 * q - s3 * q * w3 * p)
    )
    return show(L == 0)


@theorem
def the_level_is_bigger_than_a_homographic_family():
    """Centred planar frame 8, fix E and L: 6. A homographic family at fixed (E, L): 2."""
    level = 8 - 1 - 1
    homographic = 1 + 1
    return level == 6 and homographic == 2 and level > homographic


# --- 2. S2': rational points are dense in the planar level. ---

u, w, t = unknown("u"), unknown("w"), unknown("t")


@theorem
def a_triangle_from_rational_half_angle_tangents_has_rational_sides():
    """u = tan(A/2), w = tan(B/2). sin and cos of A, B and C = pi - A - B are rational functions of u, w.
    P1 = (0, 0), P2 = (sin C, 0), P3 = (sin B cos A, sin B sin A). Then |P1P3| = sin B, |P1P2| = sin C and
    |P2P3| = sin A (law of sines, circumdiameter 1). All coordinates and all sides are rational for rational
    u, w. Conversely every triangle with rational vertices and rational sides has rational cos A and
    sin A = 2 area / (b c), hence rational tan(A/2) (hand, section 3 of the .md)."""
    sA = 2 * u / (1 + u * u)
    cA = (1 - u * u) / (1 + u * u)
    sB = 2 * w / (1 + w * w)
    cB = (1 - w * w) / (1 + w * w)
    sC = sA * cB + cA * sB
    side_23 = show((sB * cA - sC) ** 2 + (sB * sA) ** 2 == sA * sA)
    side_13 = show((sB * cA) ** 2 + (sB * sA) ** 2 == sB * sB)
    return side_23 and side_13


@theorem
def a_pythagorean_rotation_keeps_lengths_and_rational_points():
    """R(t) = ((1 - t^2)/(1 + t^2), -2t/(1 + t^2); 2t/(1 + t^2), (1 - t^2)/(1 + t^2)) has rational
    entries for rational t and is a rotation: columns of length 1, orthogonal."""
    cr = (1 - t * t) / (1 + t * t)
    sr = 2 * t / (1 + t * t)
    return show(cr * cr + sr * sr == 1)


Kv, E0s, Uh, L0s, ell = (unknown(n) for n in ("K", "E0", "Uh", "L0", "ell"))


@theorem
def a_zero_of_the_five_variable_form_rescales_onto_the_level():
    """q_hat: a centred configuration with rational coordinates and rational distances, Uh = U(q_hat) > 0.
    v: a rational velocity with zero momentum, K = K(v), ell = sum m_i q_hat_i x v_i. If
    L0 (K - E0) = Uh ell (the affine form of F(v, z) = L0 K(v) - Uh ell(v) z - L0 E0 z^2 = 0 at z = 1),
    put lambda = Uh / (K - E0) (rational, positive since K >= 0 > E0) and q = lambda q_hat. Then
    U(q) = Uh / lambda, so E(q, v) = K - Uh / lambda = E0, and L(q, v) = lambda ell = L0. Exactly."""
    with given(Uh > 0), given(Kv - E0s > 0):
        ell_on_quadric = L0s * (Kv - E0s) / Uh
        lam = Uh / (Kv - E0s)
        return show(Kv - Uh / lam == E0s) and show(lam * ell_on_quadric == L0s)


x1, x2, y1, y2, h11, h12, h22, g1, g2, k0 = (
    unknown(n) for n in ("x1", "x2", "y1", "y2", "h11", "h12", "h22", "g1", "g2", "k0")
)


@theorem
def the_second_point_of_a_rational_line_on_a_quadric_is_rational():
    """G(x) = x^T H x + 2 g.x + k0 with G(p0) = 0 (p0 = (x1, x2)) and direction y = (y1, y2).
    G(p0 + s y) = s (2 y^T H p0 + 2 g.y) + s^2 y^T H y, so the second root
    s1 = -2 (y^T H p0 + g.y) / (y^T H y) is a rational function of the data. Shown in two variables with a
    generic symmetric H; the identity is the same in any number (hand). For the level, H is the positive
    definite kinetic form, so y^T H y > 0 for y != 0 and the denominator never vanishes."""
    with given(h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2 > 0):

        def G(z1, z2):
            return h11 * z1 * z1 + 2 * h12 * z1 * z2 + h22 * z2 * z2 + 2 * (g1 * z1 + g2 * z2) + k0

        yHy = h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2
        yHp = y1 * (h11 * x1 + h12 * x2) + y2 * (h12 * x1 + h22 * x2)
        s_root = -2 * (yHp + g1 * y1 + g2 * y2) / yHy
        return show(G(x1 + s_root * y1, x2 + s_root * y2) - G(x1, x2) == 0)


# The explicit regime: masses, the start x0 and its level (section 4 of the .md).
MASSES = (QQ(1), QQ(1, 2), QQ(1, 10))
Q0 = ((QQ(-55, 84), QQ(-5, 16)), (QQ(-55, 84), QQ(11, 16)), (QQ(275, 28), QQ(-5, 16)))
V0 = ((QQ(14053, 34560), QQ(-39, 1600)), (QQ(-28187, 34560), QQ(-39, 1600)), (QQ(3, 256), QQ(117, 320)))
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


def _solve(A, rhs):
    n = len(rhs)
    rows = [list(A[i]) + [rhs[i]] for i in range(n)]
    for i in range(n):
        piv = next(r for r in range(i, n) if rows[r][i] != 0)
        rows[i], rows[piv] = rows[piv], rows[i]
        for r in range(n):
            if r != i:
                fac = rows[r][i] / rows[i][i]
                rows[r] = [rows[r][k] - fac * rows[i][k] for k in range(n + 1)]
    return [rows[i][n] / rows[i][i] for i in range(n)]


@theorem
def a_second_shape_in_the_same_level_gives_an_indefinite_nondegenerate_form():
    """Same masses, E0, L0. A different rational-distance shape: P1 = (0, 0), P2 = (0, 1), P3 = (84/13, 0),
    sides 1, 84/13, 85/13 (not similar to the shape of x0: 220/21 != 84/13). Velocities with zero
    momentum have coordinates (a, b, c, e): v1 = (a, b), v2 = (c, e), v3 = -(m1 v1 + m2 v2) / m3.
    With K = x^T A x and ell = beta . x, the form F = L0 K - Uh ell z - L0 E0 z^2 has the block matrix
    (L0 A, -Uh beta / 2; ., -L0 E0). L0 A is positive definite (leading minors checked), and the Schur
    complement s = -L0 E0 - Uh^2 beta^T A^-1 beta / (4 L0) is negative. So F is non-degenerate with
    signature (4, 1): indefinite, and Meyer applies to it."""
    m1, m2, m3_ = MASSES
    M = m1 + m2 + m3_
    P = ((QQ(0), QQ(0)), (QQ(0), QQ(1)), (QQ(84, 13), QQ(0)))
    sides = _sq(_sub(P[0], P[1])) == 1 and _sq(_sub(P[0], P[2])) == QQ(84, 13) ** 2
    sides = sides and _sq(_sub(P[1], P[2])) == QQ(85, 13) ** 2
    cm = (sum(MASSES[i] * P[i][0] for i in range(3)) / M, sum(MASSES[i] * P[i][1] for i in range(3)) / M)
    qh = [_sub(P[i], cm) for i in range(3)]
    Uhat = m1 * m2 / 1 + m1 * m3_ / QQ(84, 13) + m2 * m3_ / QQ(85, 13)

    def vel(x):
        aa, bb, cc, ee = x
        return ((aa, bb), (cc, ee), (-(m1 * aa + m2 * cc) / m3_, -(m1 * bb + m2 * ee) / m3_))

    def kin(x):
        return sum(MASSES[i] * _sq(vel(x)[i]) for i in range(3)) / 2

    def spin(x):
        return sum(MASSES[i] * _cross(qh[i], vel(x)[i]) for i in range(3))

    basis = [[QQ(int(i == j)) for j in range(4)] for i in range(4)]
    A = [[(kin([basis[i][k] + basis[j][k] for k in range(4)]) - kin(basis[i]) - kin(basis[j])) / 2 for j in range(4)] for i in range(4)]
    beta = [spin(basis[i]) for i in range(4)]

    def det(Mx):
        if len(Mx) == 1:
            return Mx[0][0]
        return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1 :] for row in Mx[1:]]) for j in range(len(Mx)))

    minors_positive = all(det([row[:k] for row in A[:k]]) > 0 for k in range(1, 5))
    y = _solve(A, beta)
    schur = -L0 * E0 - Uhat**2 * sum(beta[i] * y[i] for i in range(4)) / (4 * L0)
    return sides and L0 > 0 and minors_positive and schur < 0 and QQ(84, 13) != QQ(220, 21)


@theorem
def meyer_indefinite_forms_in_five_variables_have_a_rational_zero():
    """A non-degenerate quadratic form over Q in at least five variables that is indefinite over R has a
    non-trivial rational zero (Meyer 1884; a corollary of Hasse-Minkowski). For F of signature (4, 1) a
    zero has z != 0, since z = 0 forces K(v) = 0, so v = 0."""
    return sorry(
        "Meyer's theorem: Serre, A Course in Arithmetic, ch. IV, Hasse-Minkowski and its corollary for "
        "n >= 5; textbook, from memory, not re-read now"
    )


@theorem
def rational_points_of_the_planar_level_are_dense():
    """S2'. Hand proof in section 3 of the .md: rational-distance configurations are dense (J7);
    near (q*, v*) in M the affine quadric G_qhat has a real point with non-zero gradient (implicit
    function theorem, J7); Meyer gives one rational zero; lines from it give rational zeros dense in the
    real ellipsoid (J6, using the identity above); the rescaling lands each exactly on the level."""
    return (
        a_triangle_from_rational_half_angle_tangents_has_rational_sides()
        and a_pythagorean_rotation_keeps_lengths_and_rational_points()
        and a_zero_of_the_five_variable_form_rescales_onto_the_level()
        and the_second_point_of_a_rational_line_on_a_quadric_is_rational()
        and a_second_shape_in_the_same_level_gives_an_indefinite_nondegenerate_form()
        and meyer_indefinite_forms_in_five_variables_have_a_rational_zero()
        and sorry("J6, J7: density of the projected points and of the rational-distance shapes; hand, .md section 3")
    )


# --- 3. An explicit hierarchical regime and an explicit rational start. ---


@theorem
def the_explicit_start_lies_on_its_rational_level():
    """Masses 1, 1/2, 1/10. Inner pair 1-2 at distance 1, body 3 at 220/21 and 221/21 (the triple
    21, 220, 221). Positions and velocities rational, centre of mass at 0, momentum 0, distances rational,
    so E0 = K - U and L0 are rational; their exact values are checked."""
    M = sum(MASSES)
    centre = all(sum(MASSES[i] * Q0[i][k] for i in range(3)) == 0 for k in range(2))
    momentum = all(sum(MASSES[i] * V0[i][k] for i in range(3)) == 0 for k in range(2))
    distances = all(_sq(_sub(Q0[i], Q0[j])) == r * r for (i, j), r in DIST0.items())
    K = sum(MASSES[i] * _sq(V0[i]) for i in range(3)) / 2
    U = sum(MASSES[i] * MASSES[j] / r for (i, j), r in DIST0.items())
    spin = sum(MASSES[i] * _cross(Q0[i], V0[i]) for i in range(3))
    return M == QQ(8, 5) and centre and momentum and distances and K - U == E0 and spin == L0 and E0 < 0


@theorem
def the_explicit_start_is_off_the_classical_families():
    """L0 != 0, so it is not collinear or mirror data (section 1). It is not homographic: its triangle has
    non-zero area and unequal sides, so it is not a central configuration (J2: the only non-collinear
    central configuration of three bodies is the equilateral one)."""
    area2 = _cross(_sub(Q0[1], Q0[0]), _sub(Q0[2], Q0[0]))
    unequal = len(set(DIST0.values())) == 3
    return L0 != 0 and area2 != 0 and unequal and sorry("J2: non-collinear central configurations are equilateral")


@theorem
def the_explicit_start_has_the_floor_and_the_size_bound_at_time_zero():
    """d = 1/2, S1 = 30: least gap 1 >= d, diameter 221/21 <= S1. Hierarchy: outer over inner 220/21 > 10."""
    return min(DIST0.values()) >= D_FLOOR and max(DIST0.values()) <= S1_SIZE and QQ(220, 21) > 10


@theorem
def the_explicit_start_keeps_the_floor_for_all_time():
    """The single Pi-1 statement: for every t >= 0 the least gap is >= 1/2 and the diameter <= 30.
    A float run to t = 10^5 (about 600 outer periods) stays inside; that is a guess, not a proof."""
    return sorry("open: forward floor and size bound of the explicit rational start x0 for all time (a Pi-1 statement)")


# --- 4. A closed nowhere dense set of positive measure that misses every rational point. ---

xx = unknown("x")


@theorem
def the_cover_sizes_leave_half_of_the_measure():
    """Cubes of volume vol(B) 2^-(k+1) round the k-th rational point: total under vol(B)/2."""
    base = QQ(1, 4) == QQ(1, 2) - QQ(1, 4)
    step = show((QQ(1, 2) - xx) + xx / 2 == QQ(1, 2) - xx / 2)
    grid = all(
        sum(QQ(1, 2 ** (k + 1)) for k in range(1, N + 1)) == QQ(1, 2) - QQ(1, 2 ** (N + 1)) for N in range(1, 201)
    )
    return base and step and grid


@theorem
def a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point():
    """K = closed cube minus the open cubes. Closed, measure >= vol(B)/2, no rational point, no interior."""
    return the_cover_sizes_leave_half_of_the_measure() and sorry("J5: subadditivity of Lebesgue measure; textbook")


# --- 5. The dichotomy, now with S2' shown up to Meyer. ---


@theorem
def interior_plus_density_gives_a_rational_point_and_nothing_else_follows():
    """Truth table over Int, Dense, Contains with the premise (Int and Dense) -> Contains."""
    rows = [(i, dn, ct) for i in (False, True) for dn in (False, True) for ct in (False, True)]

    def premise(i, dn, ct):
        return (not (i and dn)) or ct

    def contra(i, dn, ct):
        return (not (dn and not ct)) or (not i)

    same = all(premise(*r) == contra(*r) for r in rows)
    free = [(i, dn, ct) for (i, dn, ct) in rows if premise(i, dn, ct) and (not i) and dn]
    return same and (False, True, True) in free and (False, True, False) in free


@theorem
def the_families_are_invariant_both_ways():
    """A start that enters a family after a finite time is already in it."""
    return sorry("J1: uniqueness of solutions; hand proof in the .md, section 2")


# --- 6. A sharper target for 'contains': a Lyapunov stable relative equilibrium. ---

sg, Mt, sc = unknown("sigma"), unknown("M"), unknown("s")


@theorem
def the_lagrange_level_is_rational_for_rational_masses():
    """Equilateral side a = M s^2 (s rational), sigma = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3.
    omega = sqrt(M / a^3) = 1 / (M s^3) is rational; I = sigma a^2 / M; L = I omega = sigma s;
    E = I omega^2 / 2 - sigma / a = -sigma / (2 M s^2). Both rational."""
    with given(Mt > 0), given(sc > 0), given(sg > 0):
        side = Mt * sc * sc
        omega = 1 / (Mt * sc**3)
        I = sg * side * side / Mt
        kepler = show(omega * omega * side**3 == Mt)
        spin = show(I * omega == sg * sc)
        energy = show(I * omega * omega / 2 - sg / side == -sg / (2 * Mt * sc * sc))
        return kepler and spin and energy


@theorem
def a_rational_routh_stable_mass_choice_off_the_resonances():
    """Masses 1, 1/100, 1/1000: beta = sigma / M^2 < 1/27 (Gascheau-Routh), and beta is none of the
    resonant values 1/75, 32/2187, 16/675, 1/36, 64/1875, 1/27 listed by Xiang Yu (quoted, not read)."""
    ms = (QQ(1), QQ(1, 100), QQ(1, 1000))
    sigma = ms[0] * ms[1] + ms[0] * ms[2] + ms[1] * ms[2]
    beta = sigma / sum(ms) ** 2
    bad = {QQ(1, 75), QQ(32, 2187), QQ(16, 675), QQ(1, 36), QQ(64, 1875), QQ(1, 27)}
    return beta < QQ(1, 27) and beta not in bad


@theorem
def a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior():
    """If a compact invariant set Lambda of M lies in {gmin > d, diam < S1} and is Lyapunov stable in M
    (forward), then R(d, S1) has interior in M. Hand proof in the .md, section 6."""
    return sorry("J8: hand proof (epsilon-neighbourhood inside the open region, delta-neighbourhood stays)")


@theorem
def the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level():
    """For some rational Routh-stable masses, the circle of Lagrange relative equilibria in its rational
    level is Lyapunov stable in M. Open: KAM stability in measure is claimed (Xiang Yu, quoted), Lyapunov
    stability is solved only in the restricted problem (same source). Herman's conjecture would make it
    false."""
    return sorry("open: Lyapunov stability of Lagrange's relative equilibrium, planar full three-body problem")


@theorem
def the_floored_set_of_the_slice_has_empty_interior():
    """Herman's question for the slice M and the set R(d, S1)."""
    return sorry("open: wide open (Herman, ICM 1998; quoted in excerpts, not read)")


@theorem
def a_rational_point_on_a_kam_torus():
    """A rational start, with rational distances, lying exactly on an invariant torus with a floor."""
    return sorry("open: arithmetic of a nowhere dense invariant set at rational points; no mechanism known")


@theorem
def the_reduction_of_c5_a():
    """Contains <= (R has interior)  [S2' up to Meyer]  <= (a Lyapunov stable relative equilibrium).
    Contains <= (the explicit start keeps its floor for ever).
    Misses => (R has empty interior), an open Herman-type statement.
    Empty interior decides nothing (Cantor lemma). Neither answer is shown."""
    return (
        mirror_data_with_two_equal_masses_has_zero_spin()
        and collinear_data_has_zero_spin()
        and the_level_is_bigger_than_a_homographic_family()
        and rational_points_of_the_planar_level_are_dense()
        and the_explicit_start_lies_on_its_rational_level()
        and the_explicit_start_is_off_the_classical_families()
        and the_explicit_start_has_the_floor_and_the_size_bound_at_time_zero()
        and the_explicit_start_keeps_the_floor_for_all_time()
        and a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point()
        and interior_plus_density_gives_a_rational_point_and_nothing_else_follows()
        and the_families_are_invariant_both_ways()
        and the_lagrange_level_is_rational_for_rational_masses()
        and a_rational_routh_stable_mass_choice_off_the_resonances()
        and a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior()
        and the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level()
        and the_floored_set_of_the_slice_has_empty_interior()
        and a_rational_point_on_a_kam_torus()
    )
