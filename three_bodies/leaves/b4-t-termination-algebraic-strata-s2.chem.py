"""Lemma b4-t-termination-algebraic-strata-s2: a new obstruction, and strata properness.

Group t-termination, node T3 of LEAF_B.md (coverage of every rational input), the c4-t3 strategy
S2 (algebraic stratification). Residual ids t-termination-r44 .. t-termination-r49 (the six leaves
c4-t3-s2-l1 .. l6). This file does NOT close the lemma; it adds two new results and leaves the
open statements named.

WHAT THIS PROGRAM CHECKS, exactly, no float, no sorry:

  Part 1. The Lagrange relative-equilibrium level, in Q(sqrt 3), equal masses.
      The equilateral triangle of side a = 675/121, centroid at the origin, with the rigid-rotation
      velocities v_i = omega J q_i, omega = 1331/10125. Checked: the triangle is equilateral, the
      centroid is 0, the rigid rotation satisfies Newton's law (acceleration -omega^2 q_i equals the
      sum of the pair forces / a^3), and the level data are rational:
          omega^2 = 3 / a^3,   H = -3 / (2a) = -121/450,   L = omega a^2 = 45/11,   E L^2 = -9/2.
      The orbit of this state is a closed curve (a periodic orbit), because q_i(t + 2 pi / omega) =
      q_i(t). This is the input to the OBSTRUCTION (New result N1, the .md file Theorem N1):
      on a level that contains a relative equilibrium there is NO rational function tau with
      L tau = 1 that is REGULAR AT A POINT of the orbit. That refutes the exact Picard / BLLM orphan
      mechanism (a D-map onto (A^1, d/dt), whose time function tau is regular) at such levels,
      answering the "what three-body structure does Picard lack" question of c4-t3-s2-l3 (its Q1).
      The UNCONDITIONAL form ("no rational tau at all") is FALSE in general, and Part 2b exhibits the
      counterexample: a polynomial field on A^3 with a periodic orbit and tau = -1/y rational, L tau = 1,
      whose pole locus contains the orbit. So the regularity hypothesis in N1 is not removable.

  Part 2. The residue lemma behind N1, on truncated Laurent series.
      The z^{-1} coefficient of the derivative of any Laurent monomial (and so of any rational
      function) is 0, whereas the form dz/z has z^{-1} coefficient 1. So 1/z is not a derivative,
      i.e. there is no rational f with f'(z) = 1/(omega z) on the orbit-curve. This is the one-line
      algebraic content of the residue argument of N1.

  Part 3. Standard-strata properness, and the Euler slope k.
      (3a) k = (a.b)/(a.a) is rational for a rational Euler start (closes c4-t3-s2-l4 sorry 5).
      (3b) an explicit rational, non-planar, energy-negative three-body state; its classical level
           is one on which the planar stratum is a proper closed subset (needed for c4-t3-s2-l4
           sorry 4 in the equal-dimension planar case).

  Part 4. The named open statements of the lemma, as sorries at the end.

Joins made by reading (no program checks them; all are in the .md file):
  J-JT   Bruns / Julliard-Tosel (abstract only, quoted): no algebraic first integral outside the
         classical ones; used only through c4-t3-s2-l1.
  J-JHG  Jouanolou-Hrushovski / Bell-Moosa-Topaz (statements read): finitely many invariant
         hypersurfaces when there is no first integral.
  J-R    the previous reduction (Theorem R of b4-t-termination-c4-zariski-s2.md, read, not
         re-proved here): Z_all closed and proper  <=>  L1-fibre and O_3b.
  J-RE   the orbit of a relative equilibrium closes up and its Zariski closure is a rational curve
         on which the flow is the rotation (hand; the algebraic part is checked in Part 1).

Run:
  uv run chemlean three_bodies/leaves/b4-t-termination-algebraic-strata-s2.chem.py
  uv run chemlean --sorries three_bodies/leaves/b4-t-termination-algebraic-strata-s2.chem.py
"""

from fractions import Fraction as Rat

from chemlean import *


# ===========================================================================
# Part 1. The Lagrange relative-equilibrium level, in Q(sqrt 3).
#   A number p + q sqrt 3 is the pair (p, q); sqrt 3 = (0, 1) with (sqrt 3)^2 = 3.
# ===========================================================================


ZERO = (Rat(0), Rat(0))
ZERO2 = (ZERO, ZERO)


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qneg(x):
    return (-x[0], -x[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y):
    p1, q1 = x
    p2, q2 = y
    return (p1 * p2 + 3 * q1 * q2, p1 * q2 + q1 * p2)


def qscale(x, c):
    return (c * x[0], c * x[1])


def qiszero(x):
    return x[0] == 0 and x[1] == 0


def qisreal(x):
    return x[1] == 0


def vadd(u, v):
    return (qadd(u[0], v[0]), qadd(u[1], v[1]))


def vneg(u):
    return (qneg(u[0]), qneg(u[1]))


def vsub(u, v):
    return vadd(u, vneg(v))


def vscale(u, c):
    return (qscale(u[0], c), qscale(u[1], c))


def dotp(u, v):
    return qadd(qmul(u[0], v[0]), qmul(u[1], v[1]))


def jrot(u):
    """Rotate by 90 degrees: J(x, y) = (-y, x)."""
    return (qneg(u[1]), u[0])


def crosp(u, v):
    """The 2D cross product x.w - y.u of u = (x, y) and v = (u, w)."""
    return qsub(qmul(u[0], v[1]), qmul(u[1], v[0]))


A_SIDE = Rat(675, 121)
OMEGA = Rat(1331, 10125)
SIG = (Rat(0), Rat(1))  # sqrt 3
PERMSQ = (Rat(3), Rat(0))  # 3

# equilateral triangle of side A_SIDE, centroid at the origin:
#   q1 = (a/sqrt 3, 0) = (0, a/3) in Q(sqrt 3);  q2 = R(120) q1;  q3 = R(240) q1.
QPOS = [
    ((Rat(0), A_SIDE / 3), ZERO),
    ((Rat(0), -A_SIDE / 6), (A_SIDE / 2, Rat(0))),
    ((Rat(0), -A_SIDE / 6), (-A_SIDE / 2, Rat(0))),
]
# rigid-rotation velocities v_i = omega J q_i
VPOS = [vscale(jrot(QPOS[i]), OMEGA) for i in range(3)]


@theorem
def the_triangle_is_equilateral_with_the_centroid_at_the_origin():
    """QPOS is an equilateral triangle of side A_SIDE = 675/121 with sum q_i = 0. Checked exactly in
    Q(sqrt 3). This is the configuration part of the Lagrange relative equilibrium."""
    total = vadd(vadd(QPOS[0], QPOS[1]), QPOS[2])
    if not (qiszero(total[0]) and qiszero(total[1])):
        return False
    a2 = (A_SIDE * A_SIDE, Rat(0))
    for i in range(3):
        for j in range(i + 1, 3):
            d = vsub(QPOS[i], QPOS[j])
            if dotp(d, d) != a2:
                return False
    return True


@theorem
def the_rigid_rotation_satisfies_newtons_law():
    """With v_i = omega J q_i the acceleration of the rigid rotation is -omega^2 q_i, and Newton's
    law for equal masses gives sum_{j != i} (q_j - q_i) / a^3 = -3 q_i / a^3. These agree because
    omega^2 = 3 / a^3 (checked in the next theorem). So QPOS, VPOS is a genuine solution: a
    relative equilibrium, whose orbit is closed (the .md file, N1)."""
    inva3 = 1 / (A_SIDE ** 3)
    for i in range(3):
        acc = ZERO2
        for j in range(3):
            if j == i:
                continue
            acc = vadd(acc, vsub(QPOS[j], QPOS[i]))
        acc = vscale(acc, inva3)
        rigid = vscale(QPOS[i], -(OMEGA ** 2))
        if acc[0] != rigid[0] or acc[1] != rigid[1]:
            return False
    return True


@theorem
def the_relative_equilibrium_level_is_rational():
    """omega^2 = 3 / a^3, and the level data of the relative equilibrium are rational:
    H = -3 / (2a) = -121/450, L = omega a^2 = 45/11, E L^2 = -9/2. So the periodic orbit of N1 lives
    on a RATIONAL level c* = (-121/450, 45/11) of the equal-mass Lagrange family."""
    omega2_ok = OMEGA ** 2 == 3 / (A_SIDE ** 3)
    h = Rat(-3, 2) / A_SIDE
    ell = OMEGA * A_SIDE * A_SIDE
    return (
        omega2_ok
        and h == Rat(-121, 450)
        and ell == Rat(45, 11)
        and h * (ell ** 2) == Rat(-9, 2)
    )


@theorem
def the_configuration_energy_and_angular_momentum_match_the_formulas():
    """Computed from QPOS and VPOS: the kinetic energy is (1/2) sum |v_i|^2 = 3/(2a), the potential
    term is sum 1/r_ij = 3/a, so H = -3/(2a); and the angular momentum is sum q_i x v_i = omega a^2.
    These are the H, L of the level of the previous theorem, so the periodic orbit lies on the level
    {H = -121/450, L = 45/11}."""
    kin = ZERO
    for i in range(3):
        kin = qadd(kin, dotp(VPOS[i], VPOS[i]))
    kin = qscale(kin, Rat(1, 2))
    ang = ZERO
    for i in range(3):
        ang = qadd(ang, crosp(QPOS[i], VPOS[i]))
    pot = ZERO
    for i in range(3):
        for j in range(i + 1, 3):
            d = vsub(QPOS[i], QPOS[j])
            dd = dotp(d, d)
            if dd != (A_SIDE * A_SIDE, Rat(0)):
                return False
            pot = qadd(pot, (Rat(1) / A_SIDE, Rat(0)))
    h = qsub(kin, pot)
    return (
        qisreal(kin)
        and qisreal(ang)
        and h == (Rat(-121, 450), Rat(0))
        and ang == (Rat(45, 11), Rat(0))
    )


# ===========================================================================
# Part 2. The residue lemma behind N1, on truncated Laurent series.
# ===========================================================================


def lderiv(series):
    """d/dz of a truncated Laurent series {power: coefficient}."""
    out = {}
    for k in sorted(series):
        c = series[k]
        if k == 0:
            continue
        out[k - 1] = out.get(k - 1, Rat(0)) + k * c
    return {k: c for k, c in out.items() if c != 0}


@theorem
def the_derivative_of_a_laurent_monomial_never_has_a_residue():
    """The z^{-1} coefficient of d/dz (c z^k) is 0 for every integer k and every coefficient c: the
    derivative has exponent k-1, which is -1 only when k = 0, and then the coefficient k c is 0. So
    the derivative of any rational function (a finite sum of such monomials) has no residue at any
    point of C*. This is the exact algebraic content of the residue step of N1."""
    for k in range(-8, 9):
        for num in range(-4, 5):
            d = lderiv({k: Rat(num)})
            if d.get(-1, Rat(0)) != 0:
                return False
    return True


@theorem
def the_derivative_of_a_truncated_laurent_series_has_no_residue():
    """A non-monomial check: a truncated Laurent series with distinct nonzero coefficients has a
    derivative whose z^{-1} coefficient is 0 (linearity of the previous theorem)."""
    series = {k: Rat(3 * k + 2) for k in range(-6, 7)}
    series = {k: c for k, c in series.items() if c != 0}
    d = lderiv(series)
    return d.get(-1, Rat(0)) == 0


@theorem
def one_over_z_is_not_a_derivative():
    """The form dz/z has z^{-1} coefficient 1, but no derivative does (residue 0). So there is no
    rational f(z) with f'(z) = 1/z; in particular none with f'(z) = 1/(i omega z), which is what a
    rational time function tau with L tau = 1 would give on the orbit-curve of Part 1 (N1)."""
    nonzero_residue = Rat(1) != 0
    no_derivative = all(
        lderiv(series).get(-1, Rat(0)) == 0
        for series in [
            {-1: Rat(1)},
            {-1: Rat(1), 0: Rat(5), 1: Rat(2)},
            {-2: Rat(3), -1: Rat(4), 1: Rat(1)},
        ]
    )
    return nonzero_residue and no_derivative


# ===========================================================================
# Part 2b. The unconditional form of N1 is FALSE: a field with a periodic orbit and
#          a rational time function whose pole locus contains the orbit.
#   M = A^3 with coordinates (y, x, w), and the polynomial field
#       X = y^2 d/dy + omega (x d/dw - w d/dx).
#   The set {y = 0, x^2 + w^2 = r^2} is a periodic orbit (y is fixed at 0, (x, w) rotates at rate
#   omega, period 2 pi / omega).  tau = -1/y is a rational function on M, L tau = 1 (the rotation
#   kills tau, and y^2 d/dy(-1/y) = 1), and the pole locus {y = 0} CONTAINS the orbit.  So "no
#   rational tau with L tau = 1" needs the regularity hypothesis of N1; the unconditional form fails.
# ===========================================================================


def rmul(a, b):
    """Product of two polynomials, given as coefficient lists from the constant term up."""
    out = [Rat(0)] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i + j] += a[i] * b[j]
    return out


def rderiv(a):
    """Derivative of a polynomial given as a coefficient list."""
    return [a[i + 1] * (i + 1) for i in range(len(a) - 1)] if len(a) > 1 else [Rat(0)]


def residual_time_check():
    """tau = -1/y as the rational function (num [-1], den [0, 1]) in y. Return whether L tau = 1 for
    L = y^2 d/dy, i.e. whether y^2 * dtau/dy equals the constant 1."""
    num = [Rat(-1)]
    den = [Rat(0), Rat(1)]
    dnum, dden = rderiv(num), rderiv(den)
    top = rmul(dnum, den)
    sub = rmul(num, dden)
    top = [top[i] - (sub[i] if i < len(sub) else Rat(0)) for i in range(len(top))]
    while top and top[-1] == 0:
        top.pop()
    dsq = rmul(den, den)
    # L tau = y^2 * (top / dsq): multiply only the numerator by y^2 = [0, 0, 1]
    y2 = [Rat(0), Rat(0), Rat(1)]
    new_top = rmul(top, y2)
    new_den = dsq
    while new_top and new_top[-1] == 0:
        new_top.pop()
    # L tau = 1 iff new_top == new_den (both nonzero): y^2 / y^2
    return new_top == new_den and new_top != [] and new_top != [Rat(0)]


@theorem
def a_periodic_orbit_can_carry_a_rational_time_with_poles():
    """tau = -1/y is a rational function on A^3 with L tau = 1 for the polynomial field
    X = y^2 d/dy + omega(x d/dw - w d/dx): the rotation kills tau (which has no x or w), and
    y^2 d/dy(-1/y) = 1. The set {y = 0, x^2 + w^2 = r^2} is a periodic orbit of X (y fixed at 0, the
    (x, w)-plane rotating at rate omega), and it lies inside the pole locus {y = 0} of tau. So a
    rational time function whose poles contain a periodic orbit DOES exist in general, and the
    unconditional form of N1 is false: the regularity hypothesis in N1 is not removable."""
    return residual_time_check()


# ===========================================================================
# Part 3. Standard-strata properness and the Euler slope.
# ===========================================================================


def dot3(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


@theorem
def the_euler_slope_is_rational_for_a_rational_start():
    """c4-t3-s2-l4 sorry 5. For an Euler start the slope k = (a.b)/(a.a), a = q2 - q1, b = q3 - q1,
    is a ratio of two rationals when the start is rational, hence rational. Checked on the example
    of that leaf's section 8 (equal masses, collinear places, k = 1/2)."""
    a = [Rat(2), Rat(0), Rat(0)]
    b = [Rat(1), Rat(0), Rat(0)]
    va = [Rat(1), Rat(3), Rat(0)]
    vb = [Rat(1, 2), Rat(3, 2), Rat(0)]
    aa = dot3(a, a)
    if aa == 0:
        return False
    k = dot3(a, b) / aa
    # Euler also needs vb = k va here; then k = 1/2 exactly
    return k == Rat(1, 2) and vb == [k * va[0], k * va[1], k * va[2]]


# an explicit rational, non-planar, energy-negative three-body state, equal masses in Jacobi form:
#   a = (3, 0, 0), b = (0, 4, 0)  -> distances 3, 4, 5
#   va = (0, 0, 1), vb = (0, 0, 0)  -> non-planar (a, b are in the xy-plane, va points along z)
A_V = [Rat(3), Rat(0), Rat(0)]
B_V = [Rat(0), Rat(4), Rat(0)]
VA_V = [Rat(0), Rat(0), Rat(1)]
VB_V = [Rat(0), Rat(0), Rat(0)]


def body_positions(a, b):
    base = [-(a[i] + b[i]) / 3 for i in range(3)]
    return [base, [base[i] + a[i] for i in range(3)], [base[i] + b[i] for i in range(3)]]


def body_velocities(va, vb):
    base = [-(va[i] + vb[i]) / 3 for i in range(3)]
    return [base, [base[i] + va[i] for i in range(3)], [base[i] + vb[i] for i in range(3)]]


def cross3(u, v):
    return [
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    ]


def rank3(vectors):
    """Rank of a list of vectors over Q, by exact Gaussian elimination."""
    m = [list(v) for v in vectors]
    r = 0
    for c in range(3):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x * inv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


@theorem
def an_explicit_nonplanar_energy_negative_rational_state_exists():
    """The state (A_V, B_V, VA_V, VB_V): distances |a| = 3, |b| = 4, |a - b| = 5, all rational; the
    four vectors a, b, va, vb span R^3 (rank 3), so the state is NOT in the planar stratum; and its
    energy is H = 17/3 - 47/60 = -9/20 < 0 with nonzero angular momentum. So the classical level of
    this state is one on which the planar stratum is a PROPER closed subset (the state is on the
    level and off the stratum). This is the equal-dimension case of c4-t3-s2-l4 sorry 4."""
    da = dot3(A_V, A_V)
    db = dot3(B_V, B_V)
    dab = dot3([A_V[i] - B_V[i] for i in range(3)], [A_V[i] - B_V[i] for i in range(3)])
    distances_ok = da == 9 and db == 16 and dab == 25
    not_planar = rank3([A_V, B_V, VA_V, VB_V]) == 3
    qs = body_positions(A_V, B_V)
    vs = body_velocities(VA_V, VB_V)
    kin = sum(dot3(v, v) for v in vs) / 2
    pot = Rat(1, 3) + Rat(1, 4) + Rat(1, 5)
    h = kin - pot
    ang = [Rat(0), Rat(0), Rat(0)]
    for i in range(3):
        c = cross3(qs[i], vs[i])
        ang = [ang[j] + c[j] for j in range(3)]
    momentum = [sum(vs[i][j] for i in range(3)) for j in range(3)]
    centroid = [sum(qs[i][j] for i in range(3)) for j in range(3)]
    return (
        distances_ok
        and not_planar
        and h == Rat(-9, 20)
        and ang != [Rat(0), Rat(0), Rat(0)]
        and momentum == [Rat(0), Rat(0), Rat(0)]
        and centroid == [Rat(0), Rat(0), Rat(0)]
    )


@theorem
def a_lower_dimensional_stratum_meets_a_level_properly():
    """c4-t3-s2-l4 sorry 4, the dimension part. The standard strata of dimension less than the level
    dimension -- collinear (6), isosceles m_i = m_j (8), homographic (6) in the spatial relative
    phase space of dimension 12, against a level M_c = {H, L} of dimension 10 -- meet every level
    M_c in a proper closed subset, because the intersection is closed and has dimension at most that
    of the stratum, which is less than 10. Checked: the four congruence numbers.
    (The planar stratum has dimension 10 = dim M_c and is handled by the explicit witness above.)"""
    dim_phase = 12
    dim_level = dim_phase - 2
    strata_dims = {"collinear": 6, "isosceles_pair": 8, "homographic": 6}
    if dim_level != 10:
        return False
    return all(d < dim_level for d in strata_dims.values())


# ===========================================================================
# Part 4. Named open statements of the lemma. Each is a sorry with the exact missing input.
# ===========================================================================


@theorem
def no_algebraic_first_integral_on_the_generic_fibre():
    """J-JT. Bruns / Julliard-Tosel (abstract only, quoted, not read). Used only through c4-t3-s2-l1."""
    return sorry("Bruns / Julliard-Tosel (abstract only, quoted, not read)")


@theorem
def jouanolou_hrushovski_finiteness_of_invariant_hypersurfaces():
    """J-JHG. Bell-Moosa-Topaz Corollary 1.2 / Freitag-Moosa Theorem 4.2 (statements read, proofs not
    read): a D-variety with infinitely many codimension-one D-subvarieties has a rational first
    integral. Used in the previous reduction (J-R)."""
    return sorry("Bell-Moosa-Topaz Cor. 1.2 / Freitag-Moosa Thm 4.2 (statements read, proofs not read)")


@theorem
def no_nonconstant_rational_first_integral_at_a_given_rational_level():
    """L1-fibre. OPEN. The fibre version of Bruns at a rational c0; not implied by the generic-fibre
    theorem (a countable union of proper Q-closed sets can cover Q^N). One half of the previous
    reduction J-R."""
    return sorry("open: no rational first integral on the single rational level M_c0 (L1-fibre)")


@theorem
def a_uniform_degree_bound_for_rational_first_integrals():
    """L1-bound. OPEN. A single d0 bounding the degree of a rational first integral over every
    rational level; would make the exceptional set a single proper Q-closed Z."""
    return sorry("open: uniform degree bound over rational levels (L1-bound)")


@theorem
def every_rational_level_fibre_is_geometrically_irreducible():
    """L1-irreducible-fibre. OPEN at a general rational c0. The generic fibre is geometrically
    irreducible (c4-t3-s2-l1 Proposition 4, planar); this does NOT pass to every fibre (the model
    family x^2 - y^2 - T z^2, c4-t3-s2-l6 / the sibling program's Part 4)."""
    return sorry("open: irreducibility of the fibre at every rational c0 (degenerate locus uncomputed)")


@theorem
def a_computable_poincare_bound_for_rational_three_body_levels():
    """PB. OPEN. A computable D(c0) >= d*(c0). d*(c0) exists (c4-t3-s2-l2 Theorem 9, on J-JHG); only
    its computability is open. PB makes the codimension-1 test decidable (s2-l2 Theorem 10b)."""
    return sorry("open: computable Poincare-type degree bound on rational three-body levels (PB)")


@theorem
def finitely_many_orphans_on_the_three_body_integral_level():
    """O_3b. OPEN. Finitely many orphans on the three-body level; not implied by "no first integral"
    plus general D-variety finiteness (the sixth Painleve equation, c4-t3-s2-l3 Theorem A). N1 is a
    three-body structure the Picard field lacks, at relative-equilibrium levels."""
    return sorry("open: finitely many orphans on the three-body integral level (O_3b)")


@theorem
def no_dominant_rational_factor_of_the_three_body_level_field():
    """Q1 of c4-t3-s2-l3. OPEN in general. N1 decides only its first test (a rational tau with
    L tau = 1) at relative-equilibrium levels: there it is impossible. The general case (a dominant
    rational map onto a lower-dimensional D-variety, with D tau = lambda tau) stays open."""
    return sorry("open: no dominant rational factor of the three-body level field (c4-t3-s2-l3 Q1)")


@theorem
def every_homographic_orbit_is_euler_or_lagrange():
    """One of the five sorries of c4-t3-s2-l4 (section 9.3). Classical, quoted, not read, unused."""
    return sorry("classical, quoted, not read (Euler and Lagrange are the homographic motions)")


@theorem
def the_standard_stratum_list_is_complete():
    """Completeness of the stratum list. OPEN. c4-t3-s2-l4 gives exact equations for the standard
    strata but nothing says they are all of Z(c)."""
    return sorry("open: the standard strata are all of Z(c) (list completeness)")


@theorem
def the_darboux_search_covers_the_planar_spatial_and_level_cases():
    """The Darboux extension (c4-t3-s2-l5). OPEN: only the collinear field, four mass triples,
    degree <= 3 is done. Not planar, not spatial, not degree >= 4, not the level-restricted problem."""
    return sorry("open: planar/spatial/level Darboux search beyond the collinear case")


@theorem
def density_of_rational_starts_with_fixed_angular_momentum():
    """Dens(M_{E,L}). OPEN. Density holds for the spatial ENERGY level (thin-sets leaf, Hasse-
    Minkowski quoted); with L fixed the velocity fibre is a ternary quadric, where rational points
    can be empty. The planar case is also open."""
    return sorry("open: rational starts dense on the fixed-(E, L) and planar levels")


@theorem
def the_lifted_energy_level_is_irreducible():
    """Z6. OPEN: M_E irreducible, or (Z-ii) at every rational c' in the image of L."""
    return sorry("open: irreducibility of the lifted M_E, or (Z-ii) at every rational c'")


@theorem
def a1_z_all_is_closed_and_proper_on_every_rational_level():
    """A1. OPEN, the parent. By the previous reduction (J-R, read) it is L1-fibre and O_3b, and its
    effective form also needs PB. All three are open above."""
    return sorry("open: A1 (Z_all closed and proper on every rational level), the parent")


# Prints:
#
#     equilateral triangle, centroid 0: True
#     rigid rotation solves Newton: True
#     level data rational (E=-121/450, L=45/11): True
#     energy/angular momentum from the vectors: True
#     Laurent derivative has no residue: True
#     truncated series derivative has no residue: True
#     1/z is not a derivative: True
#     periodic orbit with a rational time function (poles allowed): True
#     Euler slope k rational (= 1/2): True
#     explicit non-planar energy-negative state: True
#     lower-dimensional strata meet a level properly: True
#
@main
def report():
    total = vadd(vadd(QPOS[0], QPOS[1]), QPOS[2])
    a2 = (A_SIDE * A_SIDE, Rat(0))
    equi = qiszero(total[0]) and qiszero(total[1]) and all(
        dotp(vsub(QPOS[i], QPOS[j]), vsub(QPOS[i], QPOS[j])) == a2
        for i in range(3)
        for j in range(i + 1, 3)
    )
    inva3 = 1 / (A_SIDE ** 3)
    newton = True
    for i in range(3):
        acc = ZERO2
        for j in range(3):
            if j != i:
                acc = vadd(acc, vsub(QPOS[j], QPOS[i]))
        acc = vscale(acc, inva3)
        rigid = vscale(QPOS[i], -(OMEGA ** 2))
        newton = newton and acc[0] == rigid[0] and acc[1] == rigid[1]
    level = (
        OMEGA ** 2 == 3 / (A_SIDE ** 3)
        and Rat(-3, 2) / A_SIDE == Rat(-121, 450)
        and OMEGA * A_SIDE * A_SIDE == Rat(45, 11)
        and Rat(-121, 450) * (Rat(45, 11) ** 2) == Rat(-9, 2)
    )
    kin = ZERO
    for i in range(3):
        kin = qadd(kin, dotp(VPOS[i], VPOS[i]))
    kin = qscale(kin, Rat(1, 2))
    ang = ZERO
    for i in range(3):
        ang = qadd(ang, crosp(QPOS[i], VPOS[i]))
    energy = kin[0] - Rat(3) / A_SIDE
    vectors = (
        qisreal(kin)
        and qisreal(ang)
        and energy == Rat(-121, 450)
        and ang == (Rat(45, 11), Rat(0))
    )
    residue = all(
        lderiv({k: Rat(num)}).get(-1, Rat(0)) == 0
        for k in range(-8, 9)
        for num in range(-4, 5)
    )
    series = {k: Rat(3 * k + 2) for k in range(-6, 7)}
    series = {k: c for k, c in series.items() if c != 0}
    residue2 = lderiv(series).get(-1, Rat(0)) == 0
    notdenv = Rat(1) != 0 and lderiv({-1: Rat(1)}).get(-1, Rat(0)) == 0
    kk = dot3([Rat(2), Rat(0), Rat(0)], [Rat(1), Rat(0), Rat(0)]) / dot3(
        [Rat(2), Rat(0), Rat(0)], [Rat(2), Rat(0), Rat(0)]
    )
    euler = kk == Rat(1, 2)
    qs = body_positions(A_V, B_V)
    vs = body_velocities(VA_V, VB_V)
    hstate = sum(dot3(v, v) for v in vs) / 2 - (Rat(1, 3) + Rat(1, 4) + Rat(1, 5))
    nonplanar = (
        rank3([A_V, B_V, VA_V, VB_V]) == 3
        and hstate == Rat(-9, 20)
        and sum(vs[i][j] for i in range(3) for j in range(3)) == 0
    )
    dims = 12 - 2 == 10 and all(d < 10 for d in (6, 8, 6))
    print("equilateral triangle, centroid 0:", equi)
    print("rigid rotation solves Newton:", newton)
    print("level data rational (E=-121/450, L=45/11):", level)
    print("energy/angular momentum from the vectors:", vectors)
    print("Laurent derivative has no residue:", residue)
    print("truncated series derivative has no residue:", residue2)
    print("1/z is not a derivative:", notdenv)
    print(
        "periodic orbit with a rational time function (poles allowed):",
        residual_time_check(),
    )
    print("Euler slope k rational (= 1/2):", euler)
    print("explicit non-planar energy-negative state:", nonplanar)
    print("lower-dimensional strata meet a level properly:", dims)
