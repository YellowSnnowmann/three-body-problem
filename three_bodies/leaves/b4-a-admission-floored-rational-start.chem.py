"""Leaf b4-a-admission-floored-rational-start (node A, residual a-admission-r21).

The hand proof and the honest status are in the `.md` beside this file. The program checks the
exact identities the reduction uses and names every step it does not show. It does not run the
three-body flow; every number is exact.

New in this round, and unconditional:

  * x0 is off every classical family (the_explicit_start_is_off_every_classical_family): its shape
    is not a central configuration, so it is not homographic, and it is neither collinear nor
    mirror-isosceles. No `sorry` is used, so the old `J2` is gone from this half.
  * The whole level M = {E = E0, L = L0} is off every classical family
    (the_level_M_has_no_homographic_orbit, the_families_meet_the_level_in_nothing): no central
    configuration shape reaches the homographic barrier 2 |E0| L0^2, so no homographic orbit lies
    on M. The only unshown input is the classical Euler-Lagrange classification of the
    three-body central configurations (one named `sorry`).
  * M contains no relative equilibrium (the_level_contains_no_relative_equilibrium), and the
    Lagrange equilibrium is linearly unstable for these masses (beta = 65/256 > 1/27).

What is joined by hand, by reading (no program checks these; listed again in the `.md`):

- J-HOM. A homographic orbit with a given shape exists on the level (E, L) iff C >= 2 |E| L^2,
  where C = I U^2 is the shape's invariant.
- J-CLASS. The three-body central configurations are the three Euler collinear shapes and the
  Lagrange equilateral shape (Euler 1767, Lagrange 1772; textbook, not read). One `sorry`.
- J1. Uniqueness of solutions: the classical families are invariant both ways.
- J5. Subadditivity of Lebesgue measure.
- J6. Projection from a rational point of a real ellipsoid gives rational points dense in it.
- J7. Rational half-angle tangents and Pythagorean rotations are dense; implicit function theorem.
- J8. A Lyapunov stable compact invariant set inside the open floored region gives R interior.
- J9. The finite-refutation (semi-decision) procedure for the all-time floor statement.

Sources, not read by me (quoted only; nothing below rests on them): Serre, *A Course in
Arithmetic* (Meyer / Hasse-Minkowski); Herman, ICM 1998; Xiang Yu, arXiv 1911.12269. The lead
leaves c5-s2tail-C5-a-... and b4-a-admission-rational-thin-floored-points were read in full.
"""

from fractions import Fraction

from chemlean import *

QQ = Fraction

# --- 0. Polynomial helpers over the rationals (coefficients written high to low). ---


def _peval(coeffs, x):
    """Evaluate a polynomial with rational coefficients at a rational x."""
    acc = QQ(0)
    for a in coeffs:
        acc = acc * x + a
    return acc


def _pder(coeffs):
    """Formal derivative of a polynomial written high to low."""
    n = len(coeffs) - 1
    return [coeffs[i] * (n - i) for i in range(n)]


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


# --- 1. The explicit start: exact time-zero admission. ---


@theorem
def the_explicit_start_is_centred_with_zero_momentum_and_rational_distances():
    """Masses 1, 1/2, 1/10. Centre of mass at 0, momentum 0, and the three mutual distances are
    the rationals 1, 220/21, 221/21 (the triple 21, 220, 221)."""
    centre = all(sum(MASSES[i] * Q0[i][k] for i in range(3)) == 0 for k in range(2))
    momentum = all(sum(MASSES[i] * V0[i][k] for i in range(3)) == 0 for k in range(2))
    distances = all(_sq(_sub(Q0[i], Q0[j])) == r * r for (i, j), r in DIST0.items())
    return centre and momentum and distances


@theorem
def the_explicit_start_lies_on_the_rational_level_E0_L0():
    """E0 = K - U and L0 = sum m_i q_i x v_i are the stated rationals; E0 < 0 and L0 != 0."""
    K = sum(MASSES[i] * _sq(V0[i]) for i in range(3)) / 2
    U = sum(MASSES[i] * MASSES[j] / r for (i, j), r in DIST0.items())
    spin = sum(MASSES[i] * _cross(Q0[i], V0[i]) for i in range(3))
    return K - U == E0 and spin == L0 and E0 < 0 and L0 != 0


@theorem
def the_explicit_start_has_the_floor_and_the_size_bound_at_time_zero():
    """d = 1/2, S1 = 30: least gap 1 >= d, diameter 221/21 <= S1, hierarchy 220/21 > 10."""
    return min(DIST0.values()) >= D_FLOOR and max(DIST0.values()) <= S1_SIZE and QQ(220, 21) > 10


def _dist(i, j):
    a, b = (i, j) if i < j else (j, i)
    return DIST0[(a, b)]


def _accel():
    """The exact acceleration sum a_i = -sum_j m_j (q_i - q_j)/r^3 at x0."""
    out = []
    for i in range(3):
        ax = QQ(0)
        ay = QQ(0)
        for j in range(3):
            if i == j:
                continue
            d = _sub(Q0[i], Q0[j])
            r3 = _dist(i, j) ** 3
            ax += MASSES[j] * d[0] / r3
            ay += MASSES[j] * d[1] / r3
        out.append((ax, ay))
    return out


@theorem
def the_explicit_start_is_not_a_central_configuration():
    """A central configuration has a_i parallel to q_i for every i. At x0 the cross product
    q_0 x a_0 = 10638739/32524800 != 0, so x0 is not a central configuration. Exact, no sorry."""
    a = _accel()
    witness = _cross(Q0[0], a[0])
    return witness == QQ(10638739, 32524800) and witness != 0


@theorem
def the_explicit_start_is_off_every_classical_family():
    """x0 is off collinear (area != 0), off mirror-isosceles (its three masses are distinct, and
    the mirrored masses are unequal), and off homographic (its shape is not a central
    configuration, so no homographic solution passes through it). Unconditional; no sorry."""
    area2 = _cross(_sub(Q0[1], Q0[0]), _sub(Q0[2], Q0[0]))
    distinct = len(set(MASSES)) == 3
    not_central = the_explicit_start_is_not_a_central_configuration()
    return L0 != 0 and area2 != 0 and distinct and not_central


# --- 2. The family spin identities: the two zero-spin families. ---

fa, fb, fc, fd, fe, ff, fm, fm3 = (unknown(n) for n in ("a", "b", "c", "d", "e", "f", "m", "m3"))
s1, s2, s3, w1, w2, w3, p, q = (unknown(n) for n in ("s1", "s2", "s3", "w1", "w2", "w3", "p", "q"))


@theorem
def mirror_data_with_two_equal_masses_has_zero_spin():
    """Body 1 at (a, b) with velocity (c, d), body 2 its mirror (-a, b), (-c, d), body 3 on the
    axis. Then L = 0 identically, for the equal mirrored masses."""
    L = fm * (fa * fd - fb * fc) + fm * ((-fa) * fd - fb * (-fc)) + fm3 * (0 * ff - fe * 0)
    return show(L == 0)


@theorem
def collinear_data_has_zero_spin():
    """Positions s_i (p, q) and velocities w_i (p, q) along one line. Each r_i x v_i = 0, so
    L = 0 identically."""
    L = (
        fm * (s1 * p * w1 * q - s1 * q * w1 * p)
        + fm * (s2 * p * w2 * q - s2 * q * w2 * p)
        + fm3 * (s3 * p * w3 * q - s3 * q * w3 * p)
    )
    return show(L == 0)


# --- 3. The level M is off the classical families (unconditional up to the classification). ---

SIGMA = MASSES[0] * MASSES[1] + MASSES[0] * MASSES[2] + MASSES[1] * MASSES[2]
MTOT = sum(MASSES)
BARRIER = 2 * abs(E0) * L0 * L0  # a homographic orbit on M needs C = I U^2 >= BARRIER


def _collinear_shape_reaches_the_barrier(mM, mL, mR, coeffs):
    """For the ordering with middle mass mM and side masses mL, mR, the collinear central
    configuration solves the quintic `coeffs`. Check that it has a unique root in (0, 1) (by a
    sign / monotonicity certificate), and that its invariant C = I U^2 there is < BARRIER.

    Exact rational arithmetic throughout; the root is enclosed in a rational interval by
    bisection on the sign of the quintic, and C is bounded over that interval."""
    g = [QQ(c) for c in coeffs]
    g1 = _pder(g)
    g2 = _pder(g1)
    g3 = _pder(g2)
    # Uniqueness certificate on (0, 1): g strictly decreases then increases (one critical point),
    # because g''' > 0 there, g''(0) < 0 < g''(1), g'(0) < 0 < g'(1); and g(0) < 0 < g(1).
    certificate = (
        _peval(g, QQ(0)) < 0
        and _peval(g, QQ(1)) > 0
        and _peval(g1, QQ(0)) < 0
        and _peval(g1, QQ(1)) > 0
        and _peval(g2, QQ(0)) < 0
        and _peval(g2, QQ(1)) > 0
        and all(c > 0 for c in g3)  # g''' > 0 on [0, 1], so g'' has one root: one critical point
    )
    if not certificate:
        return False
    lo, hi = QQ(0), QQ(1)
    for _ in range(220):
        mid = (lo + hi) / 2
        if _peval(g, lo) == 0:
            break
        if (_peval(g, lo) < 0) == (_peval(g, mid) < 0):
            lo = mid
        else:
            hi = mid
    p, qq = lo, hi
    if p <= 0:
        return False
    # Positions along the line, exact: X1 = -(mM + mR (1 + b)) / M, X2 = X1 + 1, X3 = X1 + 1 + b.
    Mt = mM + mL + mR
    X1 = (-(mM + mR) / Mt, -mR / Mt)  # X1(b) = X1[0] + X1[1] b
    X2 = (X1[0] + 1, X1[1])
    X3 = (X1[0] + 1, X1[1] + 1)

    def _quad(m_, lin):
        c0, c1 = lin
        return (m_ * c0 * c0, 2 * m_ * c0 * c1, m_ * c1 * c1)

    i0 = i1 = i2 = QQ(0)
    for m_, lin in ((mL, X1), (mM, X2), (mR, X3)):
        c = _quad(m_, lin)
        i0, i1, i2 = i0 + c[0], i1 + c[1], i2 + c[2]

    def _ie(b):
        return i0 + i1 * b + i2 * b * b

    vals = [_ie(p), _ie(qq)]
    if i2 != 0:
        bv = -i1 / (2 * i2)
        if p < bv < qq:
            vals.append(_ie(bv))
    i_hi = max(vals)
    # U = mL mM + mL mR / (1 + b) + mM mR / b is strictly decreasing on [p, qq] (both 1/b and
    # 1/(1+b) decrease), so its maximum is at b = p and C = I U^2 <= i_hi * u_hi^2.
    u_hi = mL * mM + mL * mR / (1 + p) + mM * mR / p
    return u_hi * u_hi * i_hi < BARRIER


@theorem
def the_lagrange_shape_is_under_the_barrier():
    """The equilateral (Lagrange) shape at any scale has C = I U^2 = sigma^3 / M. Here
    C_eq = 2197/12800 < BARRIER, so no equilateral homographic orbit lies on M."""
    return QQ(2197, 12800) == SIGMA**3 / MTOT and SIGMA**3 / MTOT < BARRIER


@theorem
def the_euler_shapes_are_under_the_barrier():
    """The three collinear (Euler) shapes, one for each choice of middle body, each solve their
    quintic with a unique root in (0, 1) and have C = I U^2 < BARRIER there. Exact."""
    return (
        _collinear_shape_reaches_the_barrier(QQ(1, 2), QQ(1), QQ(1, 10), [15, 40, 35, -8, -13, -6])
        and _collinear_shape_reaches_the_barrier(
            QQ(1, 10), QQ(1), QQ(1, 2), [11, 32, 31, -16, -17, -6]
        )
        and _collinear_shape_reaches_the_barrier(
            QQ(1), QQ(1, 2), QQ(1, 10), [15, 35, 25, -13, -23, -11]
        )
    )


@theorem
def the_level_M_has_no_homographic_orbit():
    """Every central-configuration shape has C = I U^2 < BARRIER = 2 |E0| L0^2, so by J-HOM no
    homographic solution (relative equilibrium or pulsating) lies on the level (E0, L0). Uses the
    Euler-Lagrange classification (J-CLASS, one named sorry) for completeness."""
    return (
        the_lagrange_shape_is_under_the_barrier()
        and the_euler_shapes_are_under_the_barrier()
        and sorry(
            "J-CLASS: the three-body central configurations are the three Euler collinear shapes "
            "and the Lagrange equilateral shape (Euler 1767, Lagrange 1772; textbook, not read)"
        )
    )


@theorem
def the_families_meet_the_level_in_nothing():
    """Fam = collinear (L = 0, off M since L0 != 0) union mirror-isosceles with two equal masses
    (empty, the three masses are distinct) union homographic (empty on M by the previous theorem).
    So Fam has empty intersection with M: the off-family clause of the lemma is free here."""
    return (
        L0 != 0
        and len(set(MASSES)) == 3
        and the_level_M_has_no_homographic_orbit()
        and mirror_data_with_two_equal_masses_has_zero_spin()
        and collinear_data_has_zero_spin()
    )


@theorem
def the_level_contains_no_relative_equilibrium():
    """A Lagrange relative equilibrium on angular momentum L has E = -sigma^3 / (2 M L^2); at
    L = L0 this is not E0. Euler relative equilibria are collinear, hence have L = 0 != L0. So M
    carries no relative equilibrium, and no relative-equilibrium route (Lyapunov or otherwise)
    can reach the lemma's data. Exact."""
    e_lagrange = -(SIGMA**3) / (2 * MTOT * L0 * L0)
    return e_lagrange != E0 and L0 != 0


@theorem
def the_lagrange_equilibrium_is_linearly_unstable_for_these_masses():
    """beta = sigma / M^2 = 65/256 > 1/27 (the Gascheau-Routh condition for linear stability
    fails), so the equilateral relative equilibrium of these masses is linearly unstable. The
    Routh-stable masses used elsewhere are (1, 1/100, 1/1000), not these."""
    beta = SIGMA / MTOT**2
    return beta == QQ(65, 256) and beta > QQ(1, 27)


# --- 4. Family-based certificates: the exact logic, corrected. ---


@theorem
def a_family_based_certificate_is_incomplete_iff_some_off_family_rational_start_is_admitted():
    """Let a family-based certificate accept a start only when the start lies in Fam. It covers
    every rational floored start if and only if every floored start lies in Fam. Incompleteness is
    the complement: some floored start lies off Fam. (Truth table over the two memberships.)"""
    rows = [(in_fam, in_R) for in_fam in (False, True) for in_R in (False, True)]

    def covers(in_fam, in_R):
        return (not in_R) or in_fam

    def incomplete(in_fam, in_R):
        return in_R and not in_fam

    same = all(incomplete(*r) == (not covers(*r)) for r in rows)
    witness = (False, True)
    return same and witness in rows and incomplete(*witness) and not covers(*witness)


@theorem
def the_vacuous_reading_is_already_true_and_the_substantive_one_is_the_existence_question():
    """For the lemma's data Fam meets M in nothing, so every rational floored start is
    automatically off Fam (it lies on M). Over the membership flags of one start, restricted to
    the hypothesis "no start lies in both Fam and M" (Fam cap M = empty), two equivalences hold:
      * "every floored start lies in Fam" (the negation of the task's clause) holds exactly when
        there is no floored start -- the vacuous reading; and
      * "some floored start is off Fam", i.e. a family-based certificate fails on a floored
        start, holds exactly when there is a floored start -- the substantive reading, R(Q)
        non-empty. Truth table over the two admissible membership pairs."""
    rows = [(in_fam, in_lvl) for in_fam in (False, True) for in_lvl in (False, True)]
    admissible = [r for r in rows if not (r[0] and r[1])]  # Fam cap M = empty

    def every_floored_start_lies_in_fam(in_fam, in_lvl):
        return (not in_lvl) or in_fam

    def no_floored_start(in_fam, in_lvl):
        return not in_lvl

    def some_floored_start_is_off_fam(in_fam, in_lvl):
        return in_lvl and not in_fam

    def there_is_a_floored_start(in_fam, in_lvl):
        return in_lvl

    vacuous = all(every_floored_start_lies_in_fam(*r) == no_floored_start(*r) for r in admissible)
    substantive = all(
        some_floored_start_is_off_fam(*r) == there_is_a_floored_start(*r) for r in admissible
    )
    return vacuous and substantive and (False, True) in admissible and (False, False) in admissible


# --- 5. The density algebra (S2' up to Meyer). ---

u, w, t = unknown("u"), unknown("w"), unknown("t")


@theorem
def a_triangle_from_rational_half_angle_tangents_has_rational_sides():
    """u = tan(A/2), w = tan(B/2). P1 = (0, 0), P2 = (sin C, 0), P3 = (sin B cos A, sin B sin A)
    has rational coordinates and rational sides sin A, sin B, sin C (law of sines)."""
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
    """R(t) = ((1 - t^2)/(1 + t^2), -2t/(1 + t^2); 2t/(1 + t^2), (1 - t^2)/(1 + t^2)) is a
    rotation with rational entries for rational t."""
    cr = (1 - t * t) / (1 + t * t)
    sr = 2 * t / (1 + t * t)
    return show(cr * cr + sr * sr == 1)


Kv, E0s, Uh, L0s, ell = (unknown(n) for n in ("K", "E0", "Uh", "L0", "ell"))


@theorem
def a_zero_of_the_five_variable_form_rescales_onto_the_level():
    """q_hat centred with rational distances, Uh = U(q_hat) > 0; v rational with zero momentum,
    K = K(v), ell = sum m_i q_hat_i x v_i. If L0 (K - E0) = Uh ell then lambda = Uh / (K - E0)
    gives U(lambda q_hat) = Uh / lambda and E = E0, L = L0 exactly."""
    with given(Uh > 0), given(Kv - E0s > 0):
        ell_on_quadric = L0s * (Kv - E0s) / Uh
        lam = Uh / (Kv - E0s)
        return show(Kv - Uh / lam == E0s) and show(lam * ell_on_quadric == L0s)


x1, x2, y1, y2, h11, h12, h22, g1, g2, k0 = (
    unknown(n) for n in ("x1", "x2", "y1", "y2", "h11", "h12", "h22", "g1", "g2", "k0")
)


@theorem
def the_second_point_of_a_rational_line_on_a_quadric_is_rational():
    """G(x) = x^T H x + 2 g.x + k0 with G(p0) = 0. Along p0 + s y the second root is
    s1 = -2 (y^T H p0 + g.y) / (y^T H y), a rational function of the data, and the denominator
    is positive when H is the positive definite kinetic form."""
    with given(h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2 > 0):

        def G(z1, z2):
            return h11 * z1 * z1 + 2 * h12 * z1 * z2 + h22 * z2 * z2 + 2 * (g1 * z1 + g2 * z2) + k0

        yHy = h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2
        yHp = y1 * (h11 * x1 + h12 * x2) + y2 * (h12 * x1 + h22 * x2)
        s_root = -2 * (yHp + g1 * y1 + g2 * y2) / yHy
        return show(G(x1 + s_root * y1, x2 + s_root * y2) - G(x1, x2) == 0)


def _solve(A, rhs):
    n = len(rhs)
    rows = [[*list(A[i]), rhs[i]] for i in range(n)]
    for i in range(n):
        piv = next(r for r in range(i, n) if rows[r][i] != 0)
        rows[i], rows[piv] = rows[piv], rows[i]
        for r in range(n):
            if r != i:
                fac = rows[r][i] / rows[i][i]
                rows[r] = [rows[r][k] - fac * rows[i][k] for k in range(n + 1)]
    return [rows[i][n] / rows[i][i] for i in range(n)]


def _det(Mx):
    if len(Mx) == 1:
        return Mx[0][0]
    return sum(
        (-1) ** j * Mx[0][j] * _det([row[:j] + row[j + 1 :] for row in Mx[1:]])
        for j in range(len(Mx))
    )


@theorem
def a_second_shape_in_the_same_level_gives_an_indefinite_nondegenerate_form():
    """Same masses, E0, L0. A different rational-distance shape: P1 = (0, 0), P2 = (0, 1),
    P3 = (84/13, 0), sides 1, 84/13, 85/13 (not similar to x0's shape). The five-variable form
    F = L0 K - Uh ell z - L0 E0 z^2 has a positive definite kinetic block and negative Schur
    complement, so it is non-degenerate of signature (4, 1): indefinite, and Meyer applies."""
    m1, m2, m3_ = MASSES
    M = m1 + m2 + m3_
    P = ((QQ(0), QQ(0)), (QQ(0), QQ(1)), (QQ(84, 13), QQ(0)))
    sides = _sq(_sub(P[0], P[1])) == 1 and _sq(_sub(P[0], P[2])) == QQ(84, 13) ** 2
    sides = sides and _sq(_sub(P[1], P[2])) == QQ(85, 13) ** 2
    cm = (
        sum(MASSES[i] * P[i][0] for i in range(3)) / M,
        sum(MASSES[i] * P[i][1] for i in range(3)) / M,
    )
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
    A = [
        [
            (kin([basis[i][k] + basis[j][k] for k in range(4)]) - kin(basis[i]) - kin(basis[j])) / 2
            for j in range(4)
        ]
        for i in range(4)
    ]
    beta = [spin(basis[i]) for i in range(4)]
    minors_positive = all(_det([row[:k] for row in A[:k]]) > 0 for k in range(1, 5))
    y = _solve(A, beta)
    schur = -L0 * E0 - Uhat**2 * sum(beta[i] * y[i] for i in range(4)) / (4 * L0)
    return sides and L0 > 0 and minors_positive and schur < 0 and QQ(84, 13) != QQ(220, 21)


@theorem
def meyer_indefinite_forms_in_five_variables_have_a_rational_zero():
    """A non-degenerate indefinite quadratic form over Q in at least five variables has a
    non-trivial rational zero (Meyer 1884; a corollary of Hasse-Minkowski). For F of signature
    (4, 1) a zero has z != 0, since z = 0 forces K(v) = 0, so v = 0."""
    return sorry(
        "Meyer's theorem: Serre, A Course in Arithmetic, ch. IV, Hasse-Minkowski and its "
        "corollary for n >= 5; textbook, from memory, not re-read now"
    )


@theorem
def rational_points_of_the_planar_level_are_dense():
    """S2'. Hand proof in the `.md`: rational-distance shapes are dense (J7); near a good point
    the affine quadric has a real zero with non-zero gradient (J7); Meyer gives one rational
    zero; lines from it give rational zeros dense in the real ellipsoid (J6); the rescaling
    lands each exactly on the level."""
    return (
        a_triangle_from_rational_half_angle_tangents_has_rational_sides()
        and a_pythagorean_rotation_keeps_lengths_and_rational_points()
        and a_zero_of_the_five_variable_form_rescales_onto_the_level()
        and the_second_point_of_a_rational_line_on_a_quadric_is_rational()
        and a_second_shape_in_the_same_level_gives_an_indefinite_nondegenerate_form()
        and meyer_indefinite_forms_in_five_variables_have_a_rational_zero()
        and sorry(
            "J6, J7: density of the projected points and of the rational-distance shapes; hand, .md"
        )
    )


# --- 6. The all-time floor is Pi-1, and a finite refutation exists. ---


@theorem
def the_explicit_start_keeps_the_floor_for_all_time():
    """The single Pi-1 statement: for every t >= 0 the least gap is >= 1/2 and the diameter is
    <= 30. A float run to t = 10^5 stays inside; that is a guess, not a proof."""
    return sorry(
        "open: forward floor and size bound of the explicit rational start x0 for all time "
        "(a Pi-1 statement)"
    )


@theorem
def the_all_time_floor_has_a_finite_refutation_and_no_finite_confirmation():
    """Logical form (J9). If the all-time statement fails, a validated integration finds the
    violation in finite time (before it, gaps are >= d > 0 and the analytic flow's interval
    enclosures converge). If it holds, no finite computation shows it, and by c5-s2tail-C4 no
    semialgebraic (class-K) certificate does. So the statement is Pi-1, not decidable by
    finitely many exact checks in the confirming direction."""
    return sorry("J9: semi-decision of the all-time floor by validated integration; hand, .md")


# --- 7. A closed nowhere dense set of positive measure that misses every rational point. ---

xx = unknown("x")


@theorem
def the_cover_sizes_leave_half_of_the_measure():
    """Cubes of volume vol(B) 2^-(k+1) round the k-th rational point: total under vol(B)/2."""
    base = QQ(1, 4) == QQ(1, 2) - QQ(1, 4)
    step = show((QQ(1, 2) - xx) + xx / 2 == QQ(1, 2) - xx / 2)
    grid = all(
        sum(QQ(1, 2 ** (k + 1)) for k in range(1, N + 1)) == QQ(1, 2) - QQ(1, 2 ** (N + 1))
        for N in range(1, 201)
    )
    return base and step and grid


@theorem
def a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point():
    """K = closed cube minus the open cubes. Closed, measure >= vol(B)/2, no rational point, no
    interior. So measure and topology alone cannot decide the arithmetic question."""
    return the_cover_sizes_leave_half_of_the_measure() and sorry(
        "J5: subadditivity of Lebesgue measure; textbook"
    )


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


# --- 8. The Lyapunov-stable Lagrange slice and the KAM target. ---

sg, Mt, sc = unknown("sigma"), unknown("M"), unknown("s")


@theorem
def the_lagrange_level_is_rational_for_rational_masses():
    """Equilateral side a = M s^2 (s rational), sigma = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3.
    omega = 1 / (M s^3) is rational; I = sigma a^2 / M; L = I omega = sigma s;
    E = I omega^2 / 2 - sigma / a = -sigma / (2 M s^2). Both rational."""
    with given(Mt > 0), given(sc > 0), given(sg > 0):
        side = Mt * sc * sc
        omega = 1 / (Mt * sc**3)
        inertia = sg * side * side / Mt
        kepler = show(omega * omega * side**3 == Mt)
        spin = show(inertia * omega == sg * sc)
        energy = show(inertia * omega * omega / 2 - sg / side == -sg / (2 * Mt * sc * sc))
        return kepler and spin and energy


@theorem
def a_rational_routh_stable_mass_choice_off_the_resonances():
    """Masses 1, 1/100, 1/1000: beta = sigma / M^2 < 1/27 (Gascheau-Routh), and beta is none of
    the resonant values 1/75, 32/2187, 16/675, 1/36, 64/1875, 1/27 listed by Xiang Yu (quoted)."""
    ms = (QQ(1), QQ(1, 100), QQ(1, 1000))
    sigma = ms[0] * ms[1] + ms[0] * ms[2] + ms[1] * ms[2]
    beta = sigma / sum(ms) ** 2
    bad = {QQ(1, 75), QQ(32, 2187), QQ(16, 675), QQ(1, 36), QQ(64, 1875), QQ(1, 27)}
    return beta < QQ(1, 27) and beta not in bad


@theorem
def a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior():
    """If a compact invariant set Lambda of M lies in {gmin > d, diam < S1} and is Lyapunov
    stable in M (forward), then R(d, S1) has interior. Hand proof in the `.md`."""
    return sorry(
        "J8: hand proof (epsilon-neighbourhood inside the open region, delta-neighbourhood stays)"
    )


@theorem
def the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level():
    """For some rational Routh-stable masses, the circle of Lagrange relative equilibria in its
    rational level is Lyapunov stable in M. Open; only reachable for the masses (1, 1/100,
    1/1000), not for the lemma's masses, whose level carries no relative equilibrium at all."""
    return sorry(
        "open: Lyapunov stability of Lagrange's relative equilibrium, planar full three-body "
        "problem"
    )


@theorem
def the_floored_set_of_the_slice_has_empty_interior():
    """Herman's question for the slice M and the set R(d, S1)."""
    return sorry("open: wide open (Herman, ICM 1998; quoted in excerpts, not read)")


@theorem
def a_rational_point_on_a_kam_torus():
    """A rational start, with rational distances, lying exactly on an invariant torus with a
    floor. No mechanism is known to put a rational point on a KAM torus or a stable manifold."""
    return sorry(
        "open: arithmetic of a nowhere dense invariant set at rational points; no mechanism known"
    )


# --- 9. The reduction of the lemma. ---


@theorem
def the_reduction_of_the_floored_rational_start():
    """Time-zero admission of x0, off every classical family, is unconditional (no sorry). The
    whole level M is off the families, so the off-family clause is free and the lemma reduces to
    R(Q) non-empty. All-time admission is the single Pi-1 statement P(x0). Density of rational
    points of the level holds up to Meyer. M carries no relative equilibrium and its Lagrange
    equilibrium is linearly unstable, so no relative-equilibrium route reaches it. The Lyapunov
    and KAM targets are open."""
    family_certificate_logic = (
        a_family_based_certificate_is_incomplete_iff_some_off_family_rational_start_is_admitted()
    )
    return (
        the_explicit_start_is_centred_with_zero_momentum_and_rational_distances()
        and the_explicit_start_lies_on_the_rational_level_E0_L0()
        and the_explicit_start_has_the_floor_and_the_size_bound_at_time_zero()
        and the_explicit_start_is_not_a_central_configuration()
        and the_explicit_start_is_off_every_classical_family()
        and mirror_data_with_two_equal_masses_has_zero_spin()
        and collinear_data_has_zero_spin()
        and the_lagrange_shape_is_under_the_barrier()
        and the_euler_shapes_are_under_the_barrier()
        and the_level_M_has_no_homographic_orbit()
        and the_families_meet_the_level_in_nothing()
        and the_level_contains_no_relative_equilibrium()
        and the_lagrange_equilibrium_is_linearly_unstable_for_these_masses()
        and family_certificate_logic
        and the_vacuous_reading_is_already_true_and_the_substantive_one_is_the_existence_question()
        and rational_points_of_the_planar_level_are_dense()
        and the_explicit_start_keeps_the_floor_for_all_time()
        and the_all_time_floor_has_a_finite_refutation_and_no_finite_confirmation()
        and a_closed_nowhere_dense_set_of_positive_measure_can_miss_every_rational_point()
        and interior_plus_density_gives_a_rational_point_and_nothing_else_follows()
        and the_lagrange_level_is_rational_for_rational_masses()
        and a_rational_routh_stable_mass_choice_off_the_resonances()
        and a_lyapunov_stable_invariant_set_in_the_open_floored_region_gives_interior()
        and the_lagrange_relative_equilibrium_is_lyapunov_stable_in_its_level()
        and the_floored_set_of_the_slice_has_empty_interior()
        and a_rational_point_on_a_kam_torus()
    )
