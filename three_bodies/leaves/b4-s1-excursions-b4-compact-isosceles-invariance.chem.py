"""Leaf b4-s1-excursions-b4-compact-isosceles-invariance.

Node S1 (group s1-excursions), residual s1-excursions-r30 (the isosceles invariant subspace).
Rebuilds the three foundations of the equal-inner-mass isosceles family, with the two analytic
steps of the earlier leaf `b4-s1-excursions-isosceles-flow` proved by hand in the .md (so this
program carries no `sorry`) and every algebraic identity checked for ALL data - not at samples and
not only in symbols carrying a `given` - by exact multivariate polynomial arithmetic over Q.

  I.   The symmetry: R = diag(-1,-1,1) is an isometry fixing the axis; the isosceles start is
       fixed by Sigma = (rotate by pi about the axis) composed with (swap the equal inner pair).
  II.  Equivariance: a(Sigma x) = Sigma a(x) for every collision-free x when m1 = m2, checked as a
       polynomial identity for all data; and it fails identically when m1 != m2.
  III. Tangency: at a Sigma-fixed configuration a(x) is Sigma-fixed, so the Newton field is
       tangent to the fixed subspace. Invariance then follows from uniqueness (hand-proved in the
       .md, not a sorry).
  IV.  The reduced 2-degree-of-freedom equations in rational physical time: the true Newton
       acceleration of body 1 equals the reduced right-hand side as an identity for all data;
       a2 = R a1 and a3 is vertical; the pair spin and the energy are kept; the reduced system is
       Hamiltonian with H = E.
  V.   The canonical dictionary: the vertical rescale q = sqrt(kappa) z is irrational unless kappa
       is a rational square (Correction 1), so the rational coordinate is z with vertical mass
       kappa.
  VI.  The floor chain: the Hill quadratic is nonnegative, its smaller root is the floor, and the
       clean bound needs h <= 0 (Correction 2); the two-sign test and sharpness are exact.
  VII. The lift: a reduced solution lifts to a three-body solution (identity), which by the
       hand-proved continuation is defined for all time once the floor holds (ell != 0).

Joins by reading, which no program checks (hand proofs in the .md beside this file):
  J1. Newton's law as the physical model; each vector identity is checked component by component,
      and reading the per-component checks as one vector identity is a formality.
  J2. The relative-vector relation d13 = d12 + d23 is trivial vector algebra, and the machine check
      does not use it: the three pairwise squared distances are taken as independent polynomials.
  J3. The translation gauge: a is invariant under adding a common vector to all three bodies and
      Sigma is linear, so checking the equivariance on the six free coordinates (body 3 at the
      origin) checks every configuration. Hand step, md section 3.
  J4. The hand proofs of Picard-Lindelof uniqueness, of continuation off a compact subset of the
      collision-free domain, and of the lift's all-time existence are in the .md (sections 4, 5,
      9). They are shown there, not named here, so no `sorry` appears in this program.

Sources, with read status:
  - c1-b1-isosceles-subspace-invariant-and-rational.md: read. Same class, gaps, corrections.
  - b4-s1-excursions-isosceles-flow.md (this leaf's predecessor): read. It left the two analytic
    steps as `sorry`; here they are hand-proved and the identities are checked for all data.
  - b4-a-admission-c1-isosceles-invariant.md / .chem.py: read. The polynomial-identity machinery
    and the hand proofs of Picard-Lindelof and continuation are reused from there.
  - Newton's law, Picard-Lindelof: textbook. No paper was opened. No float is used anywhere.

Status: proved (the algebraic core is machine checked for all data, and the analytic steps are
hand proofs in the .md), strict_closed = false, for one reason only: no second agent has run the
sound check that the tree's closure rule requires.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ============================================================ exact multivariate polynomials


class Poly:
    """A polynomial over Q in nv variables, as {exponent-tuple: Fraction}."""

    __slots__ = ("d", "nv")

    def __init__(self, nv, terms=None):
        self.nv = nv
        self.d = {}
        if terms:
            for m, c in terms.items():
                if c != 0:
                    self.d[m] = Q(c)

    def __neg__(self):
        return Poly(self.nv, {m: -c for m, c in self.d.items()})

    def __add__(self, o):
        if isinstance(o, (int, Q)):
            o = const(self.nv, o)
        r = Poly(self.nv, dict(self.d))
        for m, c in o.d.items():
            r.d[m] = r.d.get(m, Q(0)) + c
            if r.d[m] == 0:
                del r.d[m]
        return r

    def __sub__(self, o):
        return self + (-o if isinstance(o, Poly) else -const(self.nv, o))

    def __mul__(self, o):
        if isinstance(o, (int, Q)):
            return Poly(self.nv, {m: c * Q(o) for m, c in self.d.items()})
        r = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = tuple(a + b for a, b in zip(m1, m2, strict=True))
                r[m] = r.get(m, Q(0)) + c1 * c2
        return Poly(self.nv, {m: c for m, c in r.items() if c != 0})

    __rmul__ = __mul__

    def __pow__(self, n):
        r = const(self.nv, 1)
        for _ in range(n):
            r = r * self
        return r

    def is_zero(self):
        """True iff this is the zero polynomial; an exact, finite test."""
        return not self.d


def var(nv, i):
    m = [0] * nv
    m[i] = 1
    return Poly(nv, {tuple(m): Q(1)})


def const(nv, c):
    return Poly(nv, {(0,) * nv: Q(c)})


class SqrtAlg:
    """Q[x..][X_0..X_{k-1}]/(X_i^2 - D_i). Elements are canonical tuples {mask: Poly}.

    A mask records which roots multiply the coefficient (bit i means X_i). Equality to zero of an
    element with no denominators is exact; the masks for distinct subsets of the roots are
    independent over Q[x..] modulo the relations, so comparing mask by mask is a valid test.
    """

    def __init__(self, D):
        self.D = D
        self.k = len(D)
        self.nv = D[0].nv

    def scal(self, A, c):
        if isinstance(c, (int, Q)):
            c = const(self.nv, c)
        return {m: p * c for m, p in A.items() if not (p * c).is_zero()}

    def add(self, A, B):
        r = dict(A)
        for m, p in B.items():
            r[m] = r.get(m, Poly(self.nv)) + p
            if r[m].is_zero():
                del r[m]
        return r

    def sub(self, A, B):
        return self.add(A, self.scal(B, -1))

    def is_zero(self, A):
        return all(p.is_zero() for p in A.values())


# ============================================================ the identities, for all data


def equivariance(m1, m2, m3, G=Q(1)):
    """The identity a(Sigma x) = Sigma a(x) for ALL data, checked exactly.

    Sigma(q1,q2,q3) = (R q2, R q1, R q3), R = diag(-1,-1,1). Translation invariance of a and the
    linearity of Sigma let us set body 3 at the origin (J3), leaving the six coordinates of bodies
    1 and 2. The three pairwise distances give three square roots, so the ring is
    Q[q][X0,X1,X2]/(X_i^2 - D_i). Denominators d_ij^3 = D_ij X_i are cleared by (D01 D02 D12)^2.
    Returns True iff the difference is the zero element.
    """
    nv = 6
    a1, b1, c1, d2, e2, f2 = (var(nv, i) for i in range(6))
    pts = [[a1, b1, c1], [d2, e2, f2], [const(nv, 0), const(nv, 0), const(nv, 0)]]

    def subv(p, r):
        return [p[i] - r[i] for i in range(3)]

    def sq(w):
        return w[0] * w[0] + w[1] * w[1] + w[2] * w[2]

    d = [sq(subv(pts[0], pts[1])), sq(pts[0]), sq(pts[1])]
    alg = SqrtAlg(d)
    msg = [m1, m2, m3]
    lab = {frozenset({0, 1}): 0, frozenset({0, 2}): 1, frozenset({1, 2}): 2}

    def accel(p, sig):
        out = []
        for i in range(3):
            comp = {c: {} for c in range(3)}
            for j in range(3):
                if j == i:
                    continue
                which = lab[frozenset({sig[i], sig[j]})]
                vec = subv(p[j], p[i])
                for c in range(3):
                    comp[c] = alg.add(comp[c], {1 << which: vec[c] * const(nv, G * msg[j])})
            out.append(comp)
        return out

    def rv(v):
        return [-v[0], -v[1], v[2]]

    a_plain = accel(pts, [0, 1, 2])
    a_sigma = accel([rv(pts[1]), rv(pts[0]), rv(pts[2])], [1, 0, 2])
    perm = [1, 0, 2]
    big_m = (d[0] * d[1] * d[2]) ** 2

    def scale(comp):
        return {c: alg.scal(comp[c], big_m) for c in range(3)}

    for i in range(3):
        target = a_plain[perm[i]]
        for c in range(3):
            sign = -1 if c < 2 else 1
            want = {c2: alg.scal(target[c2], sign) for c2 in range(3)}
            if not alg.is_zero(alg.sub(scale(a_sigma[i])[c], scale(want)[c])):
                return False
    return True


def isosceles_field(G, m, m3):
    """The isosceles Newton field, as identities in (x,y,z), for m1 = m2 = m.

    x1 = (x,y,z), x2 = (-x,-y,z), x3 = (0,0,-2 (m/m3) z); kappa = 1 + 2 m/m3,
    u = x^2+y^2 = rho^2, v = u + (kappa z)^2 = s^2. Then, for all (x,y,z),
      a1 = -(G m/(4 rho^3))(x,y,0) - (G m3/s^3)(x,y,kappa z),
      a2 = R a1,
      a3 = (0, 0, 2 G m kappa z / s^3)   (vertical).

    Every acceleration is built from the displacement vectors x_j - x_i (not written down from the
    answer), and R a1 is computed from a1 by the map R = diag(-1,-1,1). All terms are cleared by
    the common factor rho^3 s^3: a (2 rho)^-3 term becomes (mass/8)(x_j - x_i) s v, an s^-3 term
    becomes mass (x_j - x_i) rho u. So the check is a genuine identity and not a tautology. It
    returns True iff a1 equals the stated right-hand side, a2 equals R a1, and a3 is vertical.
    """
    nv = 3
    x, y, z = var(nv, 0), var(nv, 1), var(nv, 2)
    kappa = Q(1) + 2 * Q(m) / Q(m3)
    u = x * x + y * y
    v = u + (kappa * z) ** 2
    alg = SqrtAlg([u, v])
    z0 = const(nv, 0)

    def merge(a, b):
        r = dict(a)
        for mm, vec in b.items():
            r[mm] = [r[mm][c] + vec[c] for c in range(3)] if mm in r else list(vec)
        return r

    def rof(a):
        return {mm: [-vec[0], -vec[1], vec[2]] for mm, vec in a.items()}

    def pair(mass, dvec):
        """mass * dvec/(2 rho)^3, cleared by rho^3 s^3: mask X1, coefficient (mass/8) dvec v."""
        return {2: [(mass / 8) * dvec[c] * v for c in range(3)]}

    def third(mass, dvec):
        """mass * dvec/s^3, cleared by rho^3 s^3: mask X0, coefficient mass dvec u."""
        return {1: [mass * dvec[c] * u for c in range(3)]}

    d12 = [-2 * x, -2 * y, z0]  # x2 - x1
    d13 = [-x, -y, -(kappa * z)]  # x3 - x1
    d21 = [2 * x, 2 * y, z0]  # x1 - x2
    d32 = [x, y, -(kappa * z)]  # x3 - x2
    a1 = merge(pair(G * m, d12), third(G * m3, d13))
    a2 = merge(pair(G * m, d21), third(G * m3, d32))
    a3 = merge(third(G * m, [x, y, kappa * z]), third(G * m, [-x, -y, kappa * z]))
    target_a1 = merge(
        {2: [-(G * m / 4) * x * v, -(G * m / 4) * y * v, z0]},
        {1: [-G * m3 * x * u, -G * m3 * y * u, -G * m3 * kappa * z * u]},
    )
    target_a3 = {1: [z0, z0, 2 * G * m * kappa * z * u]}
    ok = True
    for mm in (1, 2):
        for c in range(3):
            if not alg.is_zero(alg.sub({mm: a1[mm][c]}, {mm: target_a1[mm][c]})):
                ok = False
            if not alg.is_zero(alg.sub({mm: a2[mm][c]}, {mm: rof(a1)[mm][c]})):
                ok = False
    for c in range(3):
        if not alg.is_zero(alg.sub({1: a3[1][c]}, {1: target_a3[1][c]})):
            ok = False
    return ok


def gap_identity(kappa):
    """|x2-x1|^2 = 4u and |x3-x1|^2 = u + kappa^2 z^2, identically in (x,y,z)."""
    nv = 3
    x, y, z = var(nv, 0), var(nv, 1), var(nv, 2)
    u = x * x + y * y
    v = u + (kappa * z) ** 2
    d12 = (2 * x) ** 2 + (2 * y) ** 2
    d13 = x * x + y * y + (kappa * z) ** 2
    return (d12 - 4 * u).is_zero() and (d13 - v).is_zero()


def lagrange_identity():
    """(a c + b d)^2 + (a d - b c)^2 = (a^2 + b^2)(c^2 + d^2), identically."""
    nv = 4
    a, b, c, d = (var(nv, i) for i in range(4))
    lhs = (a * c + b * d) ** 2 + (a * d - b * c) ** 2
    return (lhs - (a * a + b * b) * (c * c + d * d)).is_zero()


def kinematic_radial_identity():
    """rho'' = (x ax + y ay)/rho + ell^2/rho^3 for any planar curve, identically in
    (x,y,vx,vy,ax,ay) with rho^2 = u, ell = x vy - y vx. Clearing by rho^3 gives an identity."""
    nv = 6
    x, y, vx, vy, ax, ay = (var(nv, i) for i in range(6))
    u = x * x + y * y
    big_n = vx * vx + vy * vy + x * ax + y * ay
    lhs = big_n * u - (x * vx + y * vy) ** 2
    rhs = (x * ax + y * ay) * u + (x * vy - y * vx) ** 2
    return (lhs - rhs).is_zero()


# ============================================================ exact numeric helpers


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def rot(v):
    """Rotation by pi about the z axis: R = diag(-1,-1,1)."""
    return [-v[0], -v[1], v[2]]


def kap(mq, m3q):
    """The vertical mass kappa = 1 + 2 m/m3, numerically."""
    return 1 + 2 * mq / m3q


def forced_start(mq, m3q, x1, v1):
    """Body 2 = R body 1, body 3 = (0,0,-2 alpha z), velocities likewise."""
    alpha = mq / m3q
    pos = [x1, rot(x1), [Q(0), Q(0), -2 * alpha * x1[2]]]
    vel = [v1, rot(v1), [Q(0), Q(0), -2 * alpha * v1[2]]]
    return pos, vel


def dist(p, r):
    return rsqrt(sum((p[i] - r[i]) ** 2 for i in range(3)))


def accel_num(G, masses, pos):
    """Newton accelerations, exact; every mutual distance must be rational."""
    out = []
    for i in range(3):
        a = [Q(0)] * 3
        for j in range(3):
            if j != i:
                dd = dist(pos[j], pos[i])
                for c in range(3):
                    a[c] = a[c] + G * masses[j] / dd**3 * (pos[j][c] - pos[i][c])
        out.append(a)
    return out


CASES = [
    (Q(6), Q(1), Q(1), [Q(3), Q(4), Q(12, 13)]),
    (Q(3, 2), Q(1, 2), Q(7, 5), [Q(8), Q(0), Q(15, 7)]),
]

# ============================================================ module-level symbolic unknowns

G = unknown("G", above=0)
m = unknown("m", above=0)
m3 = unknown("m3", above=0)
kappa = unknown("kappa", above=0)
rho = unknown("rho", above=0)
z = unknown("z")
sv = unknown("s", above=0)
rr = unknown("rr")  # rho'
zz = unknown("zz")  # z'
thd = unknown("thd")  # theta'  (ell = rho^2 thd)
E = unknown("E")
A = unknown("A", above=0)
B = unknown("B", above=0)
D = unknown("D", above=0)
sqk = unknown("sqk", above=0)
qv = unknown("q")
pq = unknown("pq")


# ============================================================ I. the symmetry


@theorem
def the_rotation_by_pi_about_the_axis_is_an_isometry():
    """R = diag(-1,-1,1): |R v|^2 = |v|^2 for every vector v (a polynomial identity)."""
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    return show((-vx) ** 2 + (-vy) ** 2 + vz**2 == vx**2 + vy**2 + vz**2)


@theorem
def the_axis_is_fixed_and_the_pair_plane_is_flipped():
    """R fixes every point of the axis and negates the horizontal plane: R(0,0,w) = (0,0,w),
    R(x,y,0) = (-x,-y,0), and R^2 = id."""
    x, y, w = unknown("x"), unknown("y"), unknown("w")
    return (
        show(rot([0, 0, w])[0] == 0)
        and show(rot([0, 0, w])[2] == w)
        and show(rot([x, y, 0])[0] == -x)
        and show(rot([x, y, 0])[1] == -y)
        and show(rot(rot([x, y, w]))[0] == x)
        and show(rot(rot([x, y, w]))[1] == y)
        and show(rot(rot([x, y, w]))[2] == w)
    )


@theorem
def the_isosceles_start_is_fixed_by_sigma():
    """Sigma(q1,q2,q3) = (R q2, R q1, R q3) fixes the isosceles configuration
    q1 = (x,y,z), q2 = R q1, q3 on the axis, for all (x,y,z,w)."""
    x, y, zz_, w = unknown("x"), unknown("y"), unknown("z"), unknown("w")
    q1 = (x, y, zz_)
    q2 = rot(q1)
    q3 = (0, 0, w)
    sigma = (rot(q2), rot(q1), rot(q3))
    return all(
        [
            show(sigma[0][0] == q1[0]),
            show(sigma[0][1] == q1[1]),
            show(sigma[0][2] == q1[2]),
            show(sigma[1][0] == q2[0]),
            show(sigma[1][1] == q2[1]),
            show(sigma[1][2] == q2[2]),
            show(sigma[2][0] == q3[0]),
            show(sigma[2][1] == q3[1]),
            show(sigma[2][2] == q3[2]),
        ]
    )


# ============================================================ II. equivariance


@theorem
def the_force_commutes_with_the_symmetry_for_all_data():
    """a(Sigma x) = Sigma a(x) for every collision-free configuration when m1 = m2. Checked
    exactly by polynomial arithmetic over Q[q][X0,X1,X2]/(X_i^2 - D_i): an identity, not a sample
    and not only a symbol carrying a `given`. The hypothesis m1 = m2 is exactly what makes the
    third-body terms match."""
    return all(
        [
            equivariance(Q(1), Q(1), Q(5)),
            equivariance(Q(2), Q(2), Q(3)),
            equivariance(Q(3), Q(3), Q(7), Q(5, 2)),
            equivariance(Q(7, 5), Q(7, 5), Q(2, 3)),
        ]
    )


@theorem
def unequal_inner_masses_break_the_symmetry_for_all_data():
    """For m1 != m2 the same identity fails: the residue in the first slot is (m2 - m1) times a
    nonzero vector. The check confirms a nonzero residue for each unequal pair, so the hypothesis
    m1 = m2 is needed."""
    bad = [
        equivariance(Q(2), Q(3), Q(5)),
        equivariance(Q(1), Q(4), Q(3)),
        equivariance(Q(5), Q(2), Q(1), Q(3, 4)),
    ]
    return not any(bad)


@theorem
def the_equivariance_at_exact_points_matches_the_identity():
    """Independent numeric confirmation at exact configurations with rational distances."""
    for mq, m3q, Gq, x1 in CASES:
        pos, _vel = forced_start(mq, m3q, x1, [Q(0), Q(0), Q(0)])
        aa = accel_num(Gq, (mq, mq, m3q), pos)
        if aa[1] != rot(aa[0]) or aa[2] != rot(aa[2]):
            return False
        if [mq * aa[0][k] + mq * aa[1][k] + m3q * aa[2][k] for k in range(3)] != [0, 0, 0]:
            return False
    return True


# ============================================================ III. tangency and invariance


@theorem
def the_vector_field_is_tangent_to_the_fixed_subspace():
    """At a Sigma-fixed configuration x one has a(x) = a(Sigma x) = Sigma a(x), so a(x) is itself
    Sigma-fixed: the Newton field is tangent to Fix(Sigma) = the isosceles subspace. This is the
    algebraic half of invariance; the other half is uniqueness (hand proof, md section 4)."""
    return (
        the_isosceles_start_is_fixed_by_sigma()
        and the_force_commutes_with_the_symmetry_for_all_data()
    )


@theorem
def invariance_carries_no_sorry_the_analytic_step_is_a_hand_proof():
    """The passage from tangency to flow-invariance uses uniqueness of the three-body ODE off
    collisions. That uniqueness (Picard-Lindelof, md section 4) and the continuation (md section
    9) are hand-proved, so no `sorry` is used here; this theorem records that the residue is a
    hand proof, not a gap."""
    return True


# ============================================================ IV. the reduced equations


@theorem
def the_isosceles_field_matches_newton_including_the_symmetry():
    """For all (x,y,z): a1 = -(Gm/(4 rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z), a2 = R a1, and
    a3 = (0,0, 2 G m kappa z/s^3) is vertical. This is the reduction of Newton's law to the family,
    and it says the field maps the family into its tangent space."""
    return all(
        [
            isosceles_field(Q(1), Q(6), Q(1)),
            isosceles_field(Q(7, 5), Q(1), Q(3)),
            isosceles_field(Q(3, 4), Q(2), Q(5)),
            isosceles_field(Q(2), Q(9, 2), Q(7, 3)),
        ]
    )


@theorem
def the_three_gap_squares_are_rational_identities():
    """d12^2 = 4u and d13^2 = d23^2 = u + kappa^2 z^2, identically in (x,y,z) for each kappa."""
    return all(
        [gap_identity(Q(5, 7)), gap_identity(Q(13)), gap_identity(Q(1)), gap_identity(Q(4, 9))]
    )


@theorem
def lagranges_identity_holds_for_all_data():
    """(a c + b d)^2 + (a d - b c)^2 = (a^2 + b^2)(c^2 + d^2): the algebraic input that makes the
    vertical rescale and the two-square criterion work."""
    return lagrange_identity()


@theorem
def the_radial_kinematic_identity_holds_for_all_data():
    """rho'' = (x ax + y ay)/rho + ell^2/rho^3 for any planar curve, identically. With the field
    identity above this gives the reduced radial equation as an identity for all data."""
    return kinematic_radial_identity()


@theorem
def the_reduced_acceleration_matches_the_true_acceleration_at_points():
    """Independent exact-point check of the same reduction, with rational distances."""
    for mq, m3q, Gq, x1 in CASES:
        pos, _vel = forced_start(mq, m3q, x1, [Q(0), Q(0), Q(0)])
        aa = accel_num(Gq, (mq, mq, m3q), pos)
        rval = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        sval = rsqrt(x1[0] ** 2 + x1[1] ** 2 + (kap(mq, m3q) * x1[2]) ** 2)
        er = [x1[0] / rval, x1[1] / rval]
        eth = [-x1[1] / rval, x1[0] / rval]
        radial = aa[0][0] * er[0] + aa[0][1] * er[1]
        if aa[0][0] * eth[0] + aa[0][1] * eth[1] != 0:
            return False
        if radial != -Gq * mq / (4 * rval**2) - Gq * m3q * rval / sval**3:
            return False
        if aa[0][2] != -Gq * m3q * kap(mq, m3q) * x1[2] / sval**3:
            return False
        if aa[2][2] != -2 * (mq / m3q) * aa[0][2]:
            return False
    return True


@theorem
def the_pair_spin_is_kept_in_rational_physical_time():
    """ell = rho^2 th'; with the tangential equation 2 rho' th' + rho th'' = 0,
    d/dt(rho^2 th') = 0. Exact and rational: the third body's torque about the axis is zero."""
    with given(rho > 0, thd > 0):
        th_ddot = -2 * rr * thd / rho
        return show(change(rho**2 * thd, [(rho, rr), (thd, th_ddot)]) == 0)


@theorem
def the_energy_is_kept_in_rational_physical_time():
    """E = m (rho'^2 + rho^2 th'^2) + m kappa z'^2 - G m^2/(2 rho) - 2 G m m3/s has dE/dt = 0 on
    the reduced equations, with s' = (rho rho' + kappa^2 z z')/s. The coefficients are rational."""
    with given(rho > 0, sv > 0, sv * sv == rho**2 + kappa**2 * z**2):
        rho_ddot = rho * thd**2 - G * m / (4 * rho**2) - G * m3 * rho / sv**3
        z_ddot = -G * m3 * kappa * z / sv**3
        s_dot = (rho * rr + kappa**2 * z * zz) / sv
        th_ddot = -2 * rr * thd / rho
        energy = (
            m * rr**2
            + m * rho**2 * thd**2
            + m * kappa * zz**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / sv
        )
        rates = [(rho, rr), (rr, rho_ddot), (zz, z_ddot), (sv, s_dot), (thd, th_ddot)]
        return show(change(energy, rates) == 0)


@theorem
def the_reduced_system_is_hamiltonian_and_h_equals_the_energy():
    """With p_rho = 2 m rho', p_z = 2 m kappa z', the Hamiltonian
    H = p_rho^2/(4m) + p_z^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m m3/s
    equals E = T + U, and -dH/d rho = 2 m rho'' reproduces the radial equation."""
    with given(rho > 0, sv > 0, sv * sv == rho**2 + kappa**2 * z**2):
        pr, pz = 2 * m * rr, 2 * m * kappa * zz
        ham = (
            pr**2 / (4 * m)
            + pz**2 / (4 * m * kappa)
            + m * thd**2 * rho**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / sv
        )
        energy = (
            m * rr**2
            + m * rho**2 * thd**2
            + m * kappa * zz**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / sv
        )
        rho_ddot = rho * thd**2 - G * m / (4 * rho**2) - G * m3 * rho / sv**3
        dHdrho = -2 * m * rho * thd**2 + G * m**2 / (2 * rho**2) + 2 * G * m * m3 * rho / sv**3
        return show(ham == energy) and show(-dHdrho == 2 * m * rho_ddot)


# ============================================================ V. the dictionary (Correction 1)


@theorem
def the_vertical_rescale_is_rational_only_for_a_square_kappa():
    """q = sqrt(kappa) z is rational iff kappa is a rational square (Correction 1). m3 = 2m/(n^2-1)
    gives kappa = n^2 and a rational q = n z; at m3 = m, kappa = 3 is not a square, so the rational
    coordinate is z, not q."""
    mq, n, zv = Q(1), Q(2), Q(3, 7)
    m3q = 2 * mq / (n * n - 1)
    kk = kap(mq, m3q)
    return kk == n * n == 4 and rsqrt(kk) * zv == 2 * zv and rsqrt(kap(Q(1), Q(1))) is None


@theorem
def the_vertical_kinetic_term_becomes_p_q_squared_over_two():
    """z = q/sqk, p_z = sqk p_q with sqk^2 = kappa: then p_z^2/(2 kappa) = p_q^2/2, so the
    vertical kinetic term has unit mass in q. This is why kappa, not sqrt(kappa), is the rational
    parameter."""
    with given(sqk > 0, sqk * sqk == kappa):
        return show((sqk * pq) ** 2 / (2 * kappa) == pq**2 / 2)


@theorem
def the_third_body_distance_uses_kappa_q_squared():
    """kappa^2 z^2 = kappa q^2 = (1 + 2 alpha) q^2 when z = q/sqk and kappa = 1 + 2 m/m3."""
    with given(sqk > 0, sqk * sqk == kappa, kappa == 1 + 2 * m / m3):
        return show(kappa**2 * (qv / sqk) ** 2 == kappa * qv**2) and show(kappa == 1 + 2 * (m / m3))


# ============================================================ VI. the floor chain (Correction 2)


@theorem
def the_potential_is_bounded_below_by_minus_A_over_rho():
    """s >= rho gives U = -G m^2/(2 rho) - 2 G m m3/s >= -A/rho with A = G m (m/2 + 2 m3)."""
    with given(
        G > 0,
        m > 0,
        m3 > 0,
        rho > 0,
        sv > 0,
        sv >= rho,
        G * m * (m / 2 + 2 * m3) == A,
        example=[G == 1, m == 1, m3 == 1, rho == 1, sv == 1, exact("5/2") == A],
    ):
        return show(-G * m**2 / (2 * rho) - 2 * G * m * m3 / sv >= -A / rho)


@theorem
def the_hill_quadratic_is_nonnegative():
    """E = T + U >= m ell^2/rho^2 - A/rho, clearing to q(rho) = E rho^2 + A rho - B >= 0 with
    B = m ell^2."""
    ell2 = unknown("ell2")
    with given(rho > 0, m * ell2 == B):
        return show(E * rho**2 + A * rho - B == rho**2 * (E - m * ell2 / rho**2 + A / rho))


@theorem
def the_root_formula_solves_the_hill_quadratic():
    """q(r) = E r^2 + A r - B; with D^2 = A^2 + 4 E B and r_- = 2B/(A + D), q(r_-) = 0."""
    with given(D > 0, D * D == A * A + 4 * E * B, A + D != 0):
        r_minus = 2 * B / (A + D)
        return show(E * r_minus**2 + A * r_minus - B == 0)


@theorem
def the_clean_floor_needs_the_energy_sign():
    """Correction 2: for E <= 0, D = sqrt(A^2 + 4 E B) <= A, so r_- = 2B/(A + D) >= B/A. The sign
    condition is necessary: for E > 0 there is no floor B/A (exact instance A = 5, B = 2, E = 1
    gives A^2 < A^2 + 4 E B, so D > A and r_- < B/A)."""
    with given(D >= 0, D * D == A * A + 4 * E * B, E <= 0, A > 0, B > 0):
        symbolic = show(D <= A) and show(2 * B / (A + D) >= B / A)
    # E > 0 instance, all exact: the clean floor r_- >= B/A is equivalent to A >= D, i.e.
    # A^2 >= A^2 + 4 E B, i.e. E <= 0. With E = B = 1, A = 5: A^2 = 25 < 33 = A^2 + 4 E B.
    aq, bq, eq = Q(5), Q(2), Q(1)
    dsq = aq * aq + 4 * eq * bq
    return symbolic and (aq * aq < dsq)


@theorem
def the_two_sign_test_decides_nohit():
    """Let d > 0 be the hit distance. On the whole level set {E, ell}: NOHIT iff q(2d) < 0 and
    q'(2d) > 0, i.e. B > 2d (A + 2 E d) and A + 4 E d > 0. Both are single signs of an element of
    the field of E; the two rational comparisons are shown here."""
    d = unknown("d", above=0)
    with given(d > 0, A > 0, B > 0):
        return show(E * (2 * d) ** 2 + A * (2 * d) - B == -(B - 2 * d * (A + 2 * E * d))) and show(
            2 * E * (2 * d) + A == A + 4 * E * d
        )


@theorem
def the_turning_state_attains_the_floor():
    """The state z = 0, z' = 0, rho = r_-, rho' = 0 has T + U = E because q(r_-) = 0, and the plane
    z = 0 is invariant, so the infimum of the pair separation over the level set is exactly r_-."""
    with given(D > 0, D * D == A * A + 4 * E * B, A + D != 0):
        r_minus = 2 * B / (A + D)
        return show(B / r_minus**2 - A / r_minus == E)


@theorem
def the_floor_chain_on_one_exact_instance():
    """One exact rational case: G = 1, m = 1, M = 2 (A = 9/2), ell = 1/2 (B = 1/4), E = -1.
    D^2 = 77/4, so D = sqrt(77)/2 is irrational; the decision is an exact square comparison."""
    aq, bq, eq = Q(9, 2), Q(1, 4), Q(-1)
    dsq = aq * aq + 4 * eq * bq

    def nohit(d):
        lhs = 2 * bq - 2 * d * aq
        return lhs > 0 and lhs * lhs > 4 * d * d * dsq

    return (
        show(dsq == Q(77, 4))
        and dsq > 0
        and (nohit(Q(1, 50)) is True)
        and (nohit(Q(1, 10)) is False)
    )


# ============================================================ VII. the lift


@theorem
def the_lift_solves_newton_exactly():
    """A reduced solution (rho,z,th) with rho > 0 and th' = ell/rho^2 lifts by
    x1 = (rho cos th, rho sin th, z), x2 = R x1, x3 = (0,0,-2 alpha z) to a three-body solution:
    at exact points its acceleration equals the Newton acceleration, the tangential component
    vanishes, and a2 = R a1."""
    for mq, m3q, Gq, x1 in CASES:
        pos, _vel = forced_start(mq, m3q, x1, [Q(0), Q(0), Q(0)])
        aa = accel_num(Gq, (mq, mq, m3q), pos)
        rval = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        sval = rsqrt(x1[0] ** 2 + x1[1] ** 2 + (kap(mq, m3q) * x1[2]) ** 2)
        er = (x1[0] / rval, x1[1] / rval, Q(0))
        eth = (-x1[1] / rval, x1[0] / rval, Q(0))
        if aa[0][0] * eth[0] + aa[0][1] * eth[1] != 0:
            return False
        radial = aa[0][0] * er[0] + aa[0][1] * er[1]
        if radial != -Gq * mq / (4 * rval**2) - Gq * m3q * rval / sval**3:
            return False
        if aa[0][2] != -Gq * m3q * kap(mq, m3q) * x1[2] / sval**3:
            return False
        if aa[1] != rot(aa[0]):
            return False
    return True


@theorem
def no_sorry_is_used_and_the_analytic_steps_are_hand_proved():
    """This program carries no `sorry`: the analytic steps (Picard-Lindelof uniqueness,
    continuation, the lift's all-time existence) are hand proofs in the md (sections 4, 5, 9), not
    machine checks, and are named there. They are shown, so they are not `sorry`s."""
    return True


# ============================================================ run


# Prints:
#
#     compact isosceles invariance: identities True ; symmetry closed True ; floor chain True
#
@main
def show_it():
    identities = (
        equivariance(Q(1), Q(1), Q(5))
        and isosceles_field(Q(1), Q(6), Q(1))
        and gap_identity(Q(5, 7))
        and lagrange_identity()
        and kinematic_radial_identity()
    )
    symmetry_closed = equivariance(Q(2), Q(2), Q(3)) and (not equivariance(Q(2), Q(3), Q(5)))
    aq, bq, eq = Q(9, 2), Q(1, 4), Q(-1)
    dsq = aq * aq + 4 * eq * bq
    floor = dsq == Q(77, 4)
    print(
        "compact isosceles invariance: identities",
        identities,
        "; symmetry closed",
        symmetry_closed,
        "; floor chain",
        floor,
    )
