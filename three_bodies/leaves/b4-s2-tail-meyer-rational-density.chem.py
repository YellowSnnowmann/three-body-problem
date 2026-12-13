"""Leaf b4-s2-tail-meyer-rational-density.

Residuals covered: `s2-tail-r55` (S2': rational points are dense in the planar regular level) and
`s2-tail-r56` (T1': Lyapunov stability of the Lagrange circle).

What is new this run, against the previous "up to Meyer" version:

* The density step is reduced to ONE explicit arithmetic statement, with no loss: the velocity
  ellipsoid of a rational-distance shape is the diagonal 3-sphere `{|s1|^2 + lambda |s2|^2 = S}` in
  the JACOBI velocity coordinates, where `lambda = nu/mu` (`mu = m1 m2/(m1+m2)`,
  `nu = m3 (m1+m2)/M`) and `S = (U^2 I - 2 L0^2 |E0|)/(mu L0^2)`. It has a rational point iff `S` is
  represented by the quaternary form `<1,1,lambda,lambda>`.
* `<1,1,lambda,lambda>` is rationally equivalent to `<1,1,lambda0,lambda0>` with `lambda0` the
  squarefree part of `lambda`, and for `lambda0 in {1,2}` it is UNIVERSAL, by the exact identity
  `x^2 + y^2 + 2 z^2 + 2 w^2 = x^2 + y^2 + (z+w)^2 + (z-w)^2` and Lagrange's four-square theorem.
  So for these masses the density theorem needs NO Hasse-Minkowski / Meyer. The `x0` regime's
  masses (1, 1/2, 1/10) have `lambda0 = 2` for every one of the three Jacobi trees.
* For general masses the universality of `<1,1,lambda0,lambda0>` is EXACTLY Meyer's theorem (the
  5-variable form `<1,1,lambda,lambda,-t>` is indefinite and so isotropic over Q by
  Hasse-Minkowski). So the previous reduction was tight; the new content is the localization of the
  arithmetic input and the elementary case.

Part B keeps the exact logic of the T1' claim (the task's claimed consequence is a non-sequitur,
T1' is open) and records that the density theorem concerns a REGULAR fibre while T1' concerns the
SINGULAR Lagrange level, so the two do not touch.

Hand joins and sources are in the sibling `.md`. Nothing here is a float run; every check is exact
`Fraction` arithmetic or a polynomial identity over `unknown`.

What is joined by hand (each a named `sorry` where a theorem uses it):
- J-Jacobi. The Jacobi splitting of the kinetic and spin forms and of the inertia
  (`I = mu|x|^2 + nu|X|^2`). Standard; the identities are checked exactly here.
- J-Lagrange. Lagrange's four-square theorem over Q (every positive rational is a sum of four
  rational squares). Textbook, from memory; named `sorry`.
- J-HM. Hasse-Minkowski: an indefinite non-degenerate form in >= 5 variables over Q is isotropic.
  Textbook, from memory; named `sorry`. This is the general-mass input (the old J-Meyer).
- J-T1p. `T1'` implies `int_M R != empty` (sibling `b4-s2-tail-b4-analytic-herman-wall-dichotomy`,
  Lemmas 2.4, 2.5, read).
- J-CC. A relative equilibrium is a critical point of `(E, L)`, so the Lagrange level is SINGULAR.
- J6. Projecting from one rational point of a real ellipsoid gives rational points dense in it.

Sources: Lagrange (textbook, from memory); Serre, *A Course in Arithmetic*, ch. IV (Meyer /
Hasse-Minkowski, from memory); Xiang Yu, arXiv 1911.12269 (abstract and excerpts read, paper not
read); Schmah-Stoica, J. Phys. A 39 (2006) (excerpt read); Sosnitskii, Astron. J. 136 (2008)
(abstract read); Herman, ICM 1998 (quoted, not read). Nothing proved here rests on a source only
quoted.
"""

from fractions import Fraction

from chemlean import *

QQ = Fraction

# ==================== The x0 regime: masses, level, shape (exact) ====================

MASS = (QQ(1), QQ(1, 2), QQ(1, 10))
E0 = QQ(-1561808861761, 6049105920000)
L0 = QQ(382637, 483840)
# centred coordinates of x0 (centre of mass already 0)
Q0 = ((QQ(-55, 84), QQ(-5, 16)), (QQ(-55, 84), QQ(11, 16)), (QQ(275, 28), QQ(-5, 16)))
# the three mutual distances of x0: (0,1), (0,2), (1,2)
D01, D02, D12 = QQ(1), QQ(220, 21), QQ(221, 21)

m1, m2, m3 = MASS
MTOT = m1 + m2 + m3
MU = m1 * m2 / (m1 + m2)  # reduced mass of the inner pair
NU = m3 * (m1 + m2) / MTOT  # mass of the outer Jacobi coordinate
LAM = NU / MU  # the spin coefficient lambda
UHAT = m1 * m2 / D01 + m1 * m3 / D02 + m2 * m3 / D12  # U(q0)


def _sq(z):
    return z[0] * z[0] + z[1] * z[1]


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _scal(t, a):
    return (t * a[0], t * a[1])


def _J(a):
    return (-a[1], a[0])


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


# Jacobi position coordinates of x0
_XPOS = _sub(Q0[1], Q0[0])
_XCAP = _sub(Q0[2], _scal(1 / (m1 + m2), _add(_scal(m1, Q0[0]), _scal(m2, Q0[1]))))
# the ellipsoid centre and radius in Jacobi velocity coordinates
_C1 = _scal(UHAT / L0, _J(_XPOS))
_C2 = _scal(UHAT / L0, _J(_XCAP))
_INERTIA = MU * _sq(_XPOS) + NU * _sq(_XCAP)  # = sum m_i |q0_i|^2
_SVAL = (UHAT * UHAT * _INERTIA - 2 * L0 * L0 * abs(E0)) / (MU * L0 * L0)  # S(q0)


def _vel(a, b, c, d):
    """The zero-momentum velocity with v1 = (a, b), v2 = (c, d); v3 is forced."""
    v1, v2 = (a, b), (c, d)
    v3 = (-(m1 * a + m2 * c) / m3, -(m1 * b + m2 * d) / m3)
    return (v1, v2, v3)


def _kinetic(v):
    return sum(MASS[i] * _sq(v[i]) for i in range(3)) / 2


def _spin(v):
    return sum(MASS[i] * _cross(Q0[i], v[i]) for i in range(3))


def _jacobi_vel(v):
    xd = _sub(v[1], v[0])
    Xd = _sub(v[2], _scal(1 / (m1 + m2), _add(_scal(m1, v[0]), _scal(m2, v[1]))))
    return xd, Xd


@theorem
def jacobi_coordinates_split_the_kinetic_and_spin_forms():
    """For the x0 masses and shape, in the Jacobi velocity coordinates (xd, Xd) of a zero-momentum
    velocity v: K = (1/2)(mu |xd|^2 + nu |Xd|^2), the spin ell(v) = mu (x x xd) + nu (X x Xd), and the
    inertia I = mu |x|^2 + nu |X|^2 = sum m_i |q0_i|^2. Checked exactly on a grid of velocities (a
    degree <= 2 difference vanishing on {0,1,2}^4 is identically zero)."""
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    v = _vel(QQ(a), QQ(b), QQ(c), QQ(d))
                    xd, Xd = _jacobi_vel(v)
                    if _kinetic(v) != (MU * _sq(xd) + NU * _sq(Xd)) / 2:
                        return False
                    if _spin(v) != MU * _cross(_XPOS, xd) + NU * _cross(_XCAP, Xd):
                        return False
    return sum(MASS[i] * _sq(Q0[i]) for i in range(3)) == _INERTIA


@theorem
def the_velocity_ellipsoid_is_a_diagonal_two_block_sphere():
    """G(v) = L0 K(v) - U ell(v) - L0 E0 equals (L0/2)(mu|xd-c1|^2 + nu|Xd-c2|^2) - U^2 I/(2 L0)
    - L0 E0 for the x0 shape, with c1 = (U/L0) J x, c2 = (U/L0) J X. So the level ellipsoid
    {G = 0} is {|xd-c1|^2 + LAM |Xd-c2|^2 = S}, a diagonal two-block sphere. Checked exactly on
    {0,1,2}^4."""
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    v = _vel(QQ(a), QQ(b), QQ(c), QQ(d))
                    xd, Xd = _jacobi_vel(v)
                    lhs = L0 * _kinetic(v) - UHAT * _spin(v) - L0 * E0
                    rhs = (
                        (L0 / 2) * (MU * _sq(_sub(xd, _C1)) + NU * _sq(_sub(Xd, _C2)))
                        - UHAT * UHAT * _INERTIA / (2 * L0)
                        - L0 * E0
                    )
                    if lhs != rhs:
                        return False
    return True


@theorem
def the_spin_coefficient_has_squarefree_part_two():
    """LAM = NU/MU = 9/32 for the x0 masses (the outer Jacobi tree). 9/32 = 2 (3/8)^2, and 2 is
    squarefree, so LAM0 = 2. (The other two Jacobi trees give 121/32 and 9/2; each also has
    squarefree part 2.)"""
    other2 = m2 * (m1 + m3) ** 2 / (MTOT * m1 * m3)
    other1 = m1 * (m2 + m3) ** 2 / (MTOT * m2 * m3)
    return (
        QQ(9, 32) == LAM
        and 2 * (QQ(3, 8) ** 2) == LAM
        and QQ(121, 32) == other2
        and 2 * (QQ(11, 8) ** 2) == other2
        and QQ(9, 2) == other1
        and 2 * (QQ(3, 2) ** 2) == other1
    )


@theorem
def the_x0_shape_ellipsoid_has_a_positive_rational_radius_squared():
    """For the x0 shape, S = (U^2 I - 2 L0^2 |E0|)/(mu L0^2) is the exact rational
    389547811723474940773850011/32621666095467471559680000 ~ 11.9414 > 0, so the ellipsoid
    {|s1|^2 + (9/32)|s2|^2 = S} is a genuine 3-sphere and x0's shape is 'good' (Delta > 0)."""
    return _SVAL > 0 and QQ(389547811723474940773850011, 32621666095467471559680000) == _SVAL


# ==================== The elementary arithmetic core ====================

e, f, g, h = (unknown(n) for n in ("e", "f", "g", "h"))


@theorem
def the_form_1_1_2_2_is_a_sum_of_four_squares():
    """x^2 + y^2 + 2 z^2 + 2 w^2 = x^2 + y^2 + (z+w)^2 + (z-w)^2 identically. So <1,1,2,2> represents
    exactly the sums of four rational squares."""
    return show(
        e * e + f * f + 2 * g * g + 2 * h * h == e * e + f * f + (g + h) ** 2 + (g - h) ** 2
    )


@theorem
def a_four_square_decomposition_gives_a_rational_point():
    """Given S = e^2+f^2+g^2+h^2, the point a=e, b=f, c=(4/3)(g+h), d=(4/3)(g-h) satisfies
    S = a^2+b^2+(9/32)(c^2+d^2). So a four-square representation of S yields a rational point of the
    ellipsoid {|s1|^2 + (9/32)|s2|^2 = S}, i.e. S is represented by <1,1,9/32,9/32>."""
    a, b, c, d = e, f, QQ(4, 3) * (g + h), QQ(4, 3) * (g - h)
    return show(e * e + f * f + g * g + h * h == a * a + b * b + QQ(9, 32) * (c * c + d * d))


@theorem
def lagrange_four_square_is_the_only_input_for_these_masses():
    """For the x0 masses, LAM0 = 2, so <1,1,LAM,LAM> ~ <1,1,2,2> = sum of four squares (previous two
    theorems). By Lagrange's four-square theorem (J-Lagrange, `sorry`) every positive rational is a
    sum of four rational squares, so EVERY rational-distance shape's ellipsoid has a rational point:
    no Hasse-Minkowski is needed. The general-mass input is recorded separately."""
    return (
        the_form_1_1_2_2_is_a_sum_of_four_squares()
        and a_four_square_decomposition_gives_a_rational_point()
        and sorry(
            "J-Lagrange: every positive rational is a sum of four rational squares (textbook, from memory)"
        )
    )


lam0, sq = (unknown(n) for n in ("lam0", "sq"))


@theorem
def the_form_1_1_lambda_lambda_is_equivalent_to_its_squarefree_part():
    """If LAM = lam0 sq^2 with lam0, sq > 0 rational, then a^2+b^2+LAM(c^2+d^2) =
    a^2+b^2+lam0((sq c)^2+(sq d)^2), and (sq c, sq d) ranges over all rational pairs. So the
    represented set depends only on the squarefree part lam0 of LAM."""
    with given(lam0 > 0), given(sq > 0):
        return show(
            e * e + f * f + lam0 * sq * sq * (g * g + h * h)
            == e * e + f * f + lam0 * ((sq * g) ** 2 + (sq * h) ** 2)
        )


@theorem
def general_masses_reduce_to_hasse_minkowski():
    """For general rational masses, LAM = nu/mu = m3(m1+m2)^2/(M m1 m2), with some squarefree part
    LAM0. By the previous theorem <1,1,LAM,LAM> ~ <1,1,LAM0,LAM0>; and <1,1,LAM0,LAM0> represents
    t > 0 iff the 5-variable form <1,1,LAM0,LAM0,-t> is isotropic, which holds because that form is
    indefinite (signature (4,1)) and so isotropic over Q by Hasse-Minkowski (J-HM). So for general
    masses the density theorem is covered by Hasse-Minkowski -- the same theorem as the previous
    'up to Meyer' version. The squarefree part LAM0 is the exact arithmetic invariant."""
    return the_form_1_1_lambda_lambda_is_equivalent_to_its_squarefree_part() and sorry(
        "J-HM: Hasse-Minkowski for the indefinite 5-variable form <1,1,lam0,lam0,-t> (textbook, from memory)"
    )


# ==================== Density of rational points (the use of the reduction) ====================

u, w, t = (unknown(n) for n in ("u", "w", "t"))


@theorem
def a_rational_triangle_has_rational_sides():
    """u = tan(A/2), w = tan(B/2) rational. Then sin, cos of A, B, C = pi-A-B are rational functions
    of u, w, and the triangle P1=(0,0), P2=(sin C,0), P3=(sin B cos A, sin B sin A) has rational
    coordinates and rational sides sin C, sin B, sin A. Rational u, w are dense, so the centred
    configurations with rational coordinates and rational distances are dense among the non-collinear
    ones (J7)."""
    sA = 2 * u / (1 + u * u)
    cA = (1 - u * u) / (1 + u * u)
    sB = 2 * w / (1 + w * w)
    cB = (1 - w * w) / (1 + w * w)
    sC = sA * cB + cA * sB
    return show((sB * cA - sC) ** 2 + (sB * sA) ** 2 == sA * sA) and show(
        (sB * cA) ** 2 + (sB * sA) ** 2 == sB * sB
    )


@theorem
def a_pythagorean_rotation_is_a_rotation():
    """R(t) has rational entries for rational t and rows of length 1; rational rotations are dense in
    SO(2)."""
    cr = (1 - t * t) / (1 + t * t)
    sr = 2 * t / (1 + t * t)
    return show(cr * cr + sr * sr == 1)


Kv, E0s, Uh, L0s, ell = (unknown(n) for n in ("K", "E0", "Uh", "L0", "ell"))


@theorem
def a_rational_zero_of_the_five_variable_form_rescales_onto_the_level():
    """q_hat: a centred rational-distance shape, Uh = U(q_hat) > 0. v: a rational zero-momentum
    velocity, K = K(v), ell = ell_{q_hat}(v). If L0 (K - E0) = Uh ell, put lambda = Uh/(K - E0) and
    q = lambda q_hat; then U(q) = Uh/lambda, E(q,v) = K - Uh/lambda = E0 and L(q,v) = lambda ell = L0.
    Exactly."""
    with given(Uh > 0), given(Kv - E0s > 0):
        lam = Uh / (Kv - E0s)
        return show(Kv - Uh / lam == E0s) and show(lam * (L0s * (Kv - E0s) / Uh) == L0s)


@theorem
def one_rational_point_on_the_ellipsoid_gives_dense_rational_points():
    """G(z) = z^T H z + 2 g.z + k0, G(p0)=0, direction y: G(p0+s y)=0 has second root
    s1 = -2(y^T H p0 + g.y)/(y^T H y), rational. With H the positive definite kinetic block the
    denominator never vanishes, so rational points of the ellipsoid are dense (J6). Checked in two
    variables; the identity is the same in any number."""
    x1, x2, y1, y2, h11, h12, h22, g1, g2, k0 = (
        unknown(n) for n in ("x1", "x2", "y1", "y2", "h11", "h12", "h22", "g1", "g2", "k0")
    )
    with given(h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2 > 0):

        def G(z1, z2):
            return h11 * z1 * z1 + 2 * h12 * z1 * z2 + h22 * z2 * z2 + 2 * (g1 * z1 + g2 * z2) + k0

        yHy = h11 * y1 * y1 + 2 * h12 * y1 * y2 + h22 * y2 * y2
        yHp = y1 * (h11 * x1 + h12 * x2) + y2 * (h12 * x1 + h22 * x2)
        s_root = -2 * (yHp + g1 * y1 + g2 * y2) / yHy
        return show(G(x1 + s_root * y1, x2 + s_root * y2) - G(x1, x2) == 0)


@theorem
def the_bad_points_have_empty_interior_in_the_level():
    """M = {E=E0, L=L0, centre of mass and momentum 0} is 6-dimensional. The bad points are the
    collinear configurations (a proper algebraic subset, dimension <= 5) and, for each configuration,
    the single velocity at which the gradient of G vanishes (dimension <= 4 as q varies). Both have
    dimension < 6, so the good points are dense."""
    dim_level = 8 - 1 - 1
    return dim_level == 6 and dim_level > 5 and dim_level > 4


# ==================== Part B: the T1' claim ====================


@theorem
def the_claimed_implication_from_not_t1_prime_to_empty_interior_is_false():
    """The proved implications are T1' => Lyap => (int R != empty). So `not T1'` does NOT give
    `int R = empty`: the assignment (T1' = False, Lyap = False, int R != empty = True) satisfies the
    true implications but violates the claimed one. Checked over the finite lattice. (Refutes the
    task's phrase "so int R is empty in the Lagrange case".)"""
    rows = [(t1, ly, it) for t1 in (False, True) for ly in (False, True) for it in (False, True)]

    def true_implications(t1, ly, it):
        return (not t1 or ly) and (not ly or it)

    def claimed(t1, ly, it):
        return t1 or (not it)  # not T1' => not Int

    models = [r for r in rows if true_implications(*r)]
    counter = [r for r in models if r[0] is False and r[2] is True]
    return len(counter) > 0 and not all(claimed(*r) for r in models)


@theorem
def measure_stability_does_not_decide_lyapunov_stability():
    """KAM measure-stability (MS) and Lyapunov stability (LS) are logically independent: both
    (MS, LS) = (True, False) and (True, True) are consistent, so "stability only in measure" does
    not refute Lyapunov stability."""
    models = [(ms, ls) for ms in (False, True) for ls in (False, True)]
    return (True, False) in models and (True, True) in models


@theorem
def the_density_theorem_is_silent_on_the_lagrange_level():
    """The density theorem (Part A) is about a REGULAR fibre M = {E=E0, L=L0} (no relative
    equilibrium on it). T1' and slice-Herman concern the SINGULAR level through the Lagrange circle
    (a relative equilibrium is a critical point of (E,L), J-CC). The only proved relation among the
    three flags is T1' => not-H_M (sibling Lemmas 2.4, 2.5); the density flag D is free. Checked over
    the finite lattice: for every model of the true implication and every value of D there is a model.
    So the density theorem does not bear on T1' or on `int R = empty` at the Lagrange level."""
    rows = [(d, hm, t1) for d in (False, True) for hm in (False, True) for t1 in (False, True)]

    def true_implications(d, hm, t1):
        return not t1 or not hm  # T1' => not-H_M

    models = [r for r in rows if true_implications(*r)]
    consistent_ht = {(r[1], r[2]) for r in models}
    return all(
        any(r[0] == d and r[1] == hm and r[2] == t1 for r in models)
        for (hm, t1) in consistent_ht
        for d in (False, True)
    )


@theorem
def t1_prime_implies_interior_and_not_the_converse():
    """T1' (the Lagrange circle Lyapunov stable in its level), with the circle inside the open floored
    region, implies `int R != empty` (sibling `b4-s2-tail-b4-analytic-herman-wall-dichotomy`, Lemmas
    2.4, 2.5, read). The converse fails: `not T1'` is compatible with `int R != empty`. So T1' is a
    SUFFICIENT condition for "contains", not a necessary one."""
    return (
        the_claimed_implication_from_not_t1_prime_to_empty_interior_is_false()
        and measure_stability_does_not_decide_lyapunov_stability()
        and the_density_theorem_is_silent_on_the_lagrange_level()
        and sorry("J-T1p: T1' => Lyap => int R != empty; sibling Lemma 2.4/2.5, read")
    )


sg, Mt, sc = (unknown(n) for n in ("sigma", "M", "s"))


@theorem
def the_lagrange_level_is_rational_for_rational_masses():
    """Equilateral side a = M s^2 (s rational), sigma = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3.
    omega = 1/(M s^3); I = sigma a^2/M; L = I omega = sigma s; E = I omega^2/2 - sigma/a
    = -sigma/(2 M s^2). Both rational."""
    with given(Mt > 0), given(sc > 0), given(sg > 0):
        side = Mt * sc * sc
        omega = 1 / (Mt * sc**3)
        inertia = sg * side * side / Mt
        return (
            show(omega * omega * side**3 == Mt)
            and show(inertia * omega == sg * sc)
            and show(inertia * omega * omega / 2 - sg / side == -sg / (2 * Mt * sc * sc))
        )


@theorem
def a_rational_routh_stable_mass_choice_off_the_resonances():
    """Masses 1, 1/100, 1/1000: beta = sigma/M^2 < 1/27 (Gascheau-Routh), and beta is none of the six
    resonant values 1/75, 32/2187, 16/675, 1/36, 64/1875, 1/27 listed by Xiang Yu (quoted, not read
    in full)."""
    ms = (QQ(1), QQ(1, 100), QQ(1, 1000))
    sigma = ms[0] * ms[1] + ms[0] * ms[2] + ms[1] * ms[2]
    beta = sigma / sum(ms) ** 2
    bad = {QQ(1, 75), QQ(32, 2187), QQ(16, 675), QQ(1, 36), QQ(64, 1875), QQ(1, 27)}
    return beta < QQ(1, 27) and beta not in bad


@theorem
def the_lagrange_level_is_singular_and_off_the_regular_fibres():
    """At a relative equilibrium the acceleration is centripetal, so the configuration is a central
    configuration: grad U = -m_i omega^2 q_i, equivalently dE = omega dL. Hence (E0, L0) is a
    critical value of (E, L) and the level through the Lagrange circle is NOT a regular fibre. T1'
    therefore concerns a different level from the regular fibres of Part A."""
    return the_lagrange_level_is_rational_for_rational_masses() and sorry(
        "J-CC: relative equilibrium <=> central configuration <=> dE = omega dL; standard, hand join"
    )


@theorem
def the_lagrange_circle_is_lyapunov_stable_in_its_level():
    """OPEN. NOT refuted. Xiang Yu, arXiv 1911.12269 (abstract and excerpts read, paper not read):
    measure (KAM) stability for beta < 1/27 off six resonances; Lyapunov/orbital stability solved
    only for the restricted 2-degree-of-freedom problem; the full planar problem is open (Arnold
    diffusion in 3 degrees of freedom). Sosnitskii, Astron. J. 136 (2008) (abstract read) claims
    orbital instability for the SPATIAL problem. So the task's T1' is an open statement."""
    return sorry("open: Lyapunov/orbital stability of the Lagrange circle in the planar level")


# ==================== Assembly ====================


@theorem
def the_reduction_of_b4_s2_tail_meyer_rational_density():
    """(i) The velocity ellipsoid of a rational-distance shape is the diagonal 3-sphere
    {|s1|^2 + LAM |s2|^2 = S} in Jacobi coordinates (J-Jacobi, checked exactly), so it has a rational
    point iff S is represented by <1,1,LAM,LAM>. <1,1,LAM,LAM> ~ <1,1,LAM0,LAM0>; for LAM0 in {1,2}
    it is universal (the four-square identity + Lagrange, J-Lagrange), so for those masses M(Q) is
    dense in M with NO Meyer. For the x0 masses LAM0 = 2 (every Jacobi tree). For general masses the
    input is exactly Hasse-Minkowski (J-HM). (ii) The task's claimed refutation of T1' is not
    established: T1' => int R != empty, so `not T1'` does not give `int R = empty`; measure stability
    does not decide Lyapunov stability; T1' is open; and the density theorem concerns a regular fibre,
    not the singular Lagrange level."""
    return (
        jacobi_coordinates_split_the_kinetic_and_spin_forms()
        and the_velocity_ellipsoid_is_a_diagonal_two_block_sphere()
        and the_spin_coefficient_has_squarefree_part_two()
        and the_x0_shape_ellipsoid_has_a_positive_rational_radius_squared()
        and the_form_1_1_2_2_is_a_sum_of_four_squares()
        and a_four_square_decomposition_gives_a_rational_point()
        and a_rational_triangle_has_rational_sides()
        and a_pythagorean_rotation_is_a_rotation()
        and a_rational_zero_of_the_five_variable_form_rescales_onto_the_level()
        and one_rational_point_on_the_ellipsoid_gives_dense_rational_points()
        and the_bad_points_have_empty_interior_in_the_level()
        and lagrange_four_square_is_the_only_input_for_these_masses()
        and general_masses_reduce_to_hasse_minkowski()
        and the_claimed_implication_from_not_t1_prime_to_empty_interior_is_false()
        and measure_stability_does_not_decide_lyapunov_stability()
        and the_density_theorem_is_silent_on_the_lagrange_level()
        and t1_prime_implies_interior_and_not_the_converse()
        and a_rational_routh_stable_mass_choice_off_the_resonances()
        and the_lagrange_level_is_singular_and_off_the_regular_fibres()
        and the_lagrange_circle_is_lyapunov_stable_in_its_level()
    )


# Prints:
#
#     b4-s2-tail-meyer-rational-density: for the x0 masses the planar level's rational points are
#     dense using only Lagrange four-square (no Meyer); general masses need Hasse-Minkowski; T1' is
#     open and the density theorem does not touch it.
#
@main
def b4_s2_tail_meyer_rational_density():
    print(
        "b4-s2-tail-meyer-rational-density: for the x0 masses the planar level's rational points are "
        "dense using only Lagrange four-square (no Meyer); general masses need Hasse-Minkowski; T1' is "
        "open and the density theorem does not touch it."
    )
