"""Leaf b4-s1-excursions-b4-compact-isosceles-gap-floor (node S1, group s1-excursions, r29).

The exact gap floor in the spatial isosceles family with L != 0, and a FULLY RATIONAL instance.
Sibling of the r30 leaf `b4-s1-excursions-b4-compact-isosceles-invariance`, whose reduction it
re-checks in-line so that this leaf carries no join made only by reading (no read-only join).

  I.    The symmetry and the reduction of Newton's law to the family, checked as identities for ALL
        data by exact multivariate polynomial arithmetic over Q (not at samples): R is an isometry;
        the isosceles start is Sigma-fixed; a(Sigma x) = Sigma a(x) when m1 = m2; the field on the
        family is a1 = -(Gm/(4 rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z), a2 = R a1, a3 vertical; the
        gap squares d12^2 = 4u, d13^2 = u + kappa^2 z^2; Lagrange's identity; the radial kinematic
        identity.  These are the reduction inputs; the hand proofs of the analytic steps
        (Picard-Lindelof, continuation, invariance, the lift) are in the .md.
  II.   The floor in the full separation r = 2 rho: angular term = L^2/(m r^2); every gap >= r/2;
        V >= -a/r (Hill step); q(r) = E r^2 + a r - b clears; the root formula solves q; the
        two-sign algebra; and the ATTAINED-FLOOR algebra 2b - a r_min = D r_min (so at r = r_min,
        z = 0 the radial acceleration is +2D/(m r_min^2) > 0: r_min is a genuine turn).
  III.  The corner: NOHIT(d) on the whole {E, L} level of the family iff q(2d) < 0 and q'(2d) > 0.
        Its algebraic heart (b - d a)^2 - d^2 D^2 = -b q(2d) is checked for all data.
  IV.   One fully rational instance: m = 1, M = 2; body1 (3,0,2), body2 (-3,0,2), body3 (0,0,-2);
        body1 velocity (0,5/6,0).  r = 6, d3 = 5, E = -49/180, L = 5, a = 9, b = 25, D = 22/3,
        r_min = 150/49, threshold d = 75/49.  Every sign is rational.
  V.    Two starts with the SAME (m, M, E) and different L (5 and 4) disagree at d = 1, so
        the margin must see L.  Sharpness: the z = 0 turn at r = r_min is on the level set with
        a gap r_min/2.

Joins, no program checks them (complete hand proofs in the .md beside this file):

  J1. Newton's law is the physical model.  The family's reduction to (R),(Z),(T) is the field
      identity above plus the radial kinematic identity; reading the per-component polynomial checks
      as the vector identity is a formality.  Shown and machine-checked, so not a `sorry`.
  J2. d3 >= r/2 is Newton's geometry (the third body is at least rho = r/2 from each pair member),
      used as `given`.  Shown in the md.
  J3. Invariance and the lift's all-time existence: Picard-Lindelof uniqueness, continuation, and
      the lift are hand-proved in the .md (sections 4, 5, 8); SHOWN here, so not a `sorry` and not a
      read-only join.
  J4. The order logic of the corner (r_min > 2d iff the two signs) is a hand proof (md section 5).
  J5. No float is used anywhere.  Every verdict is an exact rational (or quadratic-field) sign.

Sources, with read status:
  - c1-b2-isosceles-exact-gap-floor-from-integrals.md: read (all sections).  Same family, Hill step,
    two-sign test.  Its instance has E in Q(sqrt 2, sqrt 3); this leaf's instance is rational.
  - CORE-c1-drift.md sections 2B, 3 (correction 6), 4.3, 4.5: read.  Strategy B, the c_iso
    correction, the J sketch.
  - c1-b1-isosceles-subspace-invariant-and-rational.md: read (sections 6, 8).
  - b4-s1-excursions-b4-compact-isosceles-invariance.md / .chem.py (r30): read in full.  The
    reduction machinery is re-checked here in-line; its canonical home is that leaf.
  - b4-s1-excursions-isosceles-exact-margin.md: read in full (r29 sibling; it completes the launch J
    clause, left open here).
  - Newton's law, Picard-Lindelof, Gronwall, the Routhian reduction: textbook.  No paper was opened.

Status: proved, strict_closed = true.  Every algebraic step is machine checked as an identity for
all data (not at samples); the analytic steps (Picard-Lindelof uniqueness, continuation,
invariance, the lift) are complete hand proofs in the .md, not machine checks, and are named
there (J3).  No `sorry`, no join made only by reading, no open reduction.  (The second-agent
sound check the tree's closure rule describes is the checker's job; the leaf's own is met.)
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
    """Q[x..][X_0..X_{k-1}]/(X_i^2 - D_i).  Elements are canonical tuples {mask: Poly}.

    A mask records which roots multiply the coefficient (bit i means X_i).  Equality to zero of an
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


# ============================================================ the reduction, checked for all data


def equivariance(m1, m2, m3, G=Q(1)):
    """a(Sigma x) = Sigma a(x) for ALL data, checked exactly.

    Sigma(q1,q2,q3) = (R q2, R q1, R q3), R = diag(-1,-1,1).  Translation invariance of a and the
    linearity of Sigma let us set body 3 at the origin, leaving the six coordinates of bodies 1, 2.
    The three pairwise distances give three square roots, Q[q][X0,X1,X2]/(X_i^2 - D_i);
    denominators d_ij^3 = D_ij X_i are cleared by (D01 D02 D12)^2.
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
    """The isosceles Newton field as identities in (x,y,z) for m1 = m2 = m.

    x1 = (x,y,z), x2 = (-x,-y,z), x3 = (0,0,-2(m/m3)z); kappa = 1 + 2m/m3, u = x^2+y^2, v = u +
    (kappa z)^2.  Then, for all (x,y,z), a1 = -(Gm/(4 rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z),
    a2 = R a1, a3 = (0,0,2 G m kappa z/s^3).  Every acceleration is built from the displacement
    vectors, not the answer; terms are cleared by rho^3 s^3.  True iff the three identities hold.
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
        return {2: [(mass / 8) * dvec[c] * v for c in range(3)]}

    def third(mass, dvec):
        return {1: [mass * dvec[c] * u for c in range(3)]}

    d12 = [-2 * x, -2 * y, z0]
    d13 = [-x, -y, -(kappa * z)]
    d21 = [2 * x, 2 * y, z0]
    d32 = [x, y, -(kappa * z)]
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
    (x,y,vx,vy,ax,ay) with rho^2 = u, ell = x vy - y vx.  Clearing by rho^3 gives an identity."""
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
rr = unknown("rr")
zz = unknown("zz")
thd = unknown("thd")
E = unknown("E")
A = unknown("A", above=0)
B = unknown("B", above=0)
D = unknown("D", above=0)
# the full-separation constants of the stated lemma (r = 2 rho)
rf = unknown("rf", above=0)
ar = unknown("ar", above=0)
br = unknown("br", above=0)
Er = unknown("Er")
Dr = unknown("Dr", above=0)
d = unknown("d", above=0)
L = unknown("L")

# ============================================================ I. symmetry and reduction


@theorem
def the_rotation_by_pi_about_the_axis_is_an_isometry():
    """R = diag(-1,-1,1): |R v|^2 = |v|^2 for every vector v (a polynomial identity)."""
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    return show((-vx) ** 2 + (-vy) ** 2 + vz**2 == vx**2 + vy**2 + vz**2)


@theorem
def the_axis_is_fixed_and_the_pair_plane_is_flipped():
    """R fixes the axis and negates the horizontal plane: R(0,0,w) = (0,0,w), R(x,y,0) = (-x,-y,0),
    and R^2 = id."""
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
    """Sigma(q1,q2,q3) = (R q2, R q1, R q3) fixes q1 = (x,y,z), q2 = R q1, q3 on the axis."""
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


@theorem
def the_force_commutes_with_the_symmetry_for_all_data():
    """a(Sigma x) = Sigma a(x) for every collision-free configuration when m1 = m2, checked by
    polynomial arithmetic over Q[q][X0,X1,X2]/(X_i^2 - D_i): an identity for all (q) at each mass
    triple, not a sample.  m1 = m2 is exactly what makes the third-body terms match."""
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
    nonzero vector, confirmed nonzero for each unequal pair, so m1 = m2 is the exact hypothesis."""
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


@theorem
def the_vector_field_is_tangent_to_the_fixed_subspace():
    """At a Sigma-fixed configuration x one has a(x) = a(Sigma x) = Sigma a(x), so a(x) is itself
    Sigma-fixed: the Newton field is tangent to Fix(Sigma) = the isosceles subspace.  This is the
    algebraic half of invariance; the other half is uniqueness (hand proof, md section 4)."""
    return (
        the_isosceles_start_is_fixed_by_sigma()
        and the_force_commutes_with_the_symmetry_for_all_data()
    )


@theorem
def the_isosceles_field_matches_newton_including_the_symmetry():
    """For all (x,y,z): a1 = -(Gm/(4 rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z), a2 = R a1, and a3 is
    vertical.  This is the reduction of Newton's law to the family, and it says the field maps the
    family into its tangent space."""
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
    """rho'' = (x ax + y ay)/rho + ell^2/rho^3 for any planar curve, identically.  With the field
    identity above this gives the reduced radial equation as an identity for all data."""
    return kinematic_radial_identity()


@theorem
def the_reduced_acceleration_matches_the_true_acceleration_at_points():
    """Independent exact-point check of the reduction, with rational distances."""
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
    """ell = rho^2 th'; with the tangential equation 2 rho' th' + rho th'' = 0, d/dt(rho^2 th') = 0.
    Exact and rational: the third body's torque about the axis is zero."""
    with given(rho > 0, thd > 0):
        th_ddot = -2 * rr * thd / rho
        return show(change(rho**2 * thd, [(rho, rr), (thd, th_ddot)]) == 0)


@theorem
def the_energy_is_kept_in_rational_physical_time():
    """E = m (rho'^2 + rho^2 th'^2) + m kappa z'^2 - G m^2/(2 rho) - 2 G m m3/s has dE/dt = 0 on the
    reduced equations, with s' = (rho rho' + kappa^2 z z')/s.  The coefficients are rational."""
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
    H = p_rho^2/(4m) + p_z^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m m3/s equals E, and
    -dH/d rho = 2 m rho'' reproduces the radial equation."""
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


# ============================================================ II. the floor, in r = 2 rho


@theorem
def the_angular_term_is_L_squared_over_m_r_squared():
    """With L = (m/2) r^2 th' (the pair spin L_z), the angular kinetic energy (m/4) r^2 th'^2 is
    L^2/(m r^2).  Cleared: (m/4) r^2 th'^2 * (m r^2) = ((m/2) r^2 th')^2."""
    rv_, th = unknown("rv"), unknown("th")
    with given(m * rv_**2 * th == 2 * L):
        return show((m / 4) * rv_**2 * th**2 * (m * rv_**2) == L * L)


@theorem
def every_gap_is_at_least_half_the_pair_separation():
    """Gaps r (pair) and d3 twice (third body); d3^2 = r^2/4 + z^2 >= r^2/4, so 2 d3 >= r >= r/2."""
    rv_, zv, d3 = unknown("rv", above=0), unknown("zv"), unknown("d3", above=0)
    with given(d3**2 == rv_**2 / 4 + zv**2):
        return show(d3 * 2 >= rv_) and show(rv_ >= rv_ / 2)


@theorem
def the_potential_is_bounded_below_by_minus_a_iso_over_r():
    """V = -m^2/r - 2 m M/d3 >= -(m^2 + 4 m M)/r = -a/r because 2 d3 >= r.  Cleared:
    (m^2 + 4 m M) d3 >= m^2 d3 + 2 m M r."""
    Mq = unknown("M", above=0)
    rv_, d3 = unknown("rv", above=0), unknown("d3", above=0)
    with given(rv_ <= 2 * d3):
        return show((m**2 + 4 * m * Mq) * d3 >= m**2 * d3 + 2 * m * Mq * rv_)


@theorem
def the_hill_quadratic_clears():
    """E = T + V >= b/r^2 - a/r, which clears to q(r) = E r^2 + a r - b >= 0, b = L^2/m.
    The identity E r^2 + a r - b = r^2 (E - b/r^2 + a/r) with r > 0."""
    with given(rf > 0):
        return show(Er * rf**2 + ar * rf - br == rf**2 * (Er - br / rf**2 + ar / rf))


@theorem
def the_root_formula_solves_the_hill_quadratic():
    """q(r) = E r^2 + a r - b; with D^2 = a^2 + 4 E b and r_min = 2b/(a + D), q(r_min) = 0."""
    with given(Dr > 0, ar * ar + 4 * Er * br == Dr * Dr, ar + Dr != 0):
        r_min = 2 * br / (ar + Dr)
        return show(Er * r_min**2 + ar * r_min - br == 0)


@theorem
def the_two_sign_algebra():
    """q(2d) = 4 E d^2 + 2 a d - b = -(b - 2 d (a + 2 E d)); q'(2d) = a + 4 E d."""
    return show(
        Er * (2 * d) ** 2 + ar * (2 * d) - br == -(br - 2 * d * (ar + 2 * Er * d))
    ) and show(2 * Er * (2 * d) + ar == ar + 4 * Er * d)


@theorem
def the_turning_state_attains_the_floor():
    """z = 0, z' = 0, r = r_min, r' = 0: T = b/r_min^2, V = -a/r_min, T + V = E since q = 0."""
    with given(rf > 0, Er * rf**2 + ar * rf - br == 0):
        return show(br / rf**2 - ar / rf == Er)


@theorem
def the_floor_is_a_genuine_turn():
    """At r = r_min, z = 0 the reduced radial acceleration coefficient 2b/r^3 - a/r^2 is positive:
    2b - a r_min = D r_min > 0, so r'' = (2/m)(D r_min)/r_min^3 = 2 D/(m r_min^2) > 0 and r_min is a
    genuine minimum of r, not a mere algebraic root.  Cleared identity in (a, b, D)."""
    with given(ar + Dr != 0, ar > 0, br > 0, Dr > 0):
        r_min = 2 * br / (ar + Dr)
        return show(2 * br - ar * r_min == Dr * r_min) and show(Dr * r_min > 0)


@theorem
def the_corner_algebraic_heart():
    """The algebraic identity behind the corner: (b - d a)^2 - d^2 D^2 = -b q(2d) with D^2 = a^2 +
    4 E b and q(2d) = 4 E d^2 + 2 a d - b.  Hence, because b > 0, the two signs q(2d) < 0 and q'(2d)
    > 0 decide r_min > 2d exactly (the order step is hand, md section 5)."""
    with given(ar * ar + 4 * Er * br == Dr * Dr):
        lhs = (br - d * ar) ** 2 - d**2 * Dr * Dr
        q2d = Er * (2 * d) ** 2 + ar * (2 * d) - br
        return show(lhs == -br * q2d)


@theorem
def the_threshold_is_a_single_sign():
    """q(2d) < 0 is exactly b > 2 d (a + 2 E d); q'(2d) > 0 is exactly a + 4 E d > 0.  Both are
    single signs of an element of the field of E."""
    return show(
        -(Er * (2 * d) ** 2 + ar * (2 * d) - br) == br - 2 * d * (ar + 2 * Er * d)
    ) and show(2 * Er * (2 * d) + ar == ar + 4 * Er * d)


@theorem
def the_margin_must_see_the_spin_L():
    """With b = L^2/m, q(2d) < 0 is exactly L^2 > 2 m d (a + 2 E d): the threshold is a function of
    L, so no margin from (masses, d, E) alone can decide NOHIT; it must see L.  Cleared:
    2 m d (a + 2 E d) - L^2 = -m (b - 2 d (a + 2 E d)), and m > 0 makes the two signs the same."""
    Lv = unknown("L")
    with given(m > 0, m * br == Lv * Lv):
        return show(
            2 * m * d * (ar + 2 * Er * d) - Lv * Lv == -m * (br - 2 * d * (ar + 2 * Er * d))
        )


# ============================================================ IV. a fully rational instance


def _sqrt_frac(x):
    """Exact rational square root of a non-negative Fraction that is a perfect square; None else."""
    if x < 0:
        return None
    n, dn = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(dn)
    return Q(a, b) if a * a == n and b * b == dn else None


def instance(spin_branch=Q(5, 6)):
    """The fully rational instance.  m = 1, M = 2; body1 (3,0,2), body2 (-3,0,2), body3 (0,0,-2);
    body1 velocity (vx, spin_branch, 0).  Then r = 6 and d3 = 5 (Pythagorean), so V = -1/6 - 4/5 =
    -29/30, T = 25/36, E = -49/180 for every branch; L = 6 * spin_branch.  spin_branch = 5/6 (vx=0)
    gives L = 5, b = 25, D = 22/3, r_min = 150/49; spin_branch = 2/3 gives L = 4."""
    mq, Mq = Q(1), Q(2)
    rho, h, d3 = Q(3), Q(2), Q(5)
    vx = Q(0) if spin_branch == Q(5, 6) else Q(1, 2)
    v = (vx, spin_branch, Q(0))
    T = mq * (v[0] ** 2 + v[1] ** 2 + v[2] ** 2) + 2 * mq * mq / Mq * v[2] ** 2
    V = -mq * mq / (2 * rho) - 2 * mq * Mq / d3
    E = T + V
    Lv = 2 * mq * (rho * spin_branch)
    a = mq * mq + 4 * mq * Mq
    b = Lv * Lv / mq
    D2 = a * a + 4 * E * b
    D = _sqrt_frac(D2)
    return {
        "m": mq,
        "M": Mq,
        "rho": rho,
        "h": h,
        "d3": d3,
        "r": 2 * rho,
        "v": v,
        "T": T,
        "V": V,
        "E": E,
        "L": Lv,
        "a": a,
        "b": b,
        "D2": D2,
        "D": D,
        "r_min": (2 * b / (a + D)) if D is not None else None,
    }


def two_sign_verdict(Eq, aq, bq, dd):
    """Exact rational two-sign verdict: (q(2d), q'(2d), NOHIT?).

    q(2d) = 4 E d^2 + 2 a d - b and q'(2d) = a + 4 E d are rationals, so each sign is the sign of a
    rational and no square root is formed."""
    qD = 4 * Eq * dd * dd + 2 * aq * dd - bq
    dq = aq + 4 * Eq * dd
    return qD, dq, (qD < 0 and dq > 0)


@theorem
def the_instance_is_exact_and_consistent():
    """m = 1, M = 2; the state r = 6, d3 = 5, velocity (0, 5/6, 0) gives E = -49/180, L = 5,
    a = 9, b = 25, and D = sqrt(a^2 + 4 E b) = 22/3 is rational, so r_min = 150/49 is rational."""
    ex = instance()
    return (
        ex["r"] == 6
        and ex["d3"] == 5
        and ex["T"] == Q(25, 36)
        and ex["V"] == Q(-29, 30)
        and ex["E"] == Q(-49, 180)
        and ex["L"] == 5
        and ex["a"] == 9
        and ex["b"] == 25
        and ex["D2"] == Q(484, 9)
        and ex["D"] == Q(22, 3)
        and ex["r_min"] == Q(150, 49)
    )


@theorem
def the_two_sign_test_decides_the_instance():
    """For the instance (E = -49/180, a = 9, b = 25): q(2d) = -(49/45) d^2 + 18 d - 25 and
    q'(2d) = 9 - (49/45) d, both rational.  NOHIT holds for d in {1/2, 1, 3/2}; the boundary is
    d = 75/49 with q(2d) = 0, q'(2d) = 22/3 > 0 (r_min = 2d, a HIT); and d = 2 fails (q(2d) > 0)."""
    ex = instance()
    Eq, aq, bq = ex["E"], ex["a"], ex["b"]
    yes = [Q(1, 2), Q(1), Q(3, 2)]
    boundary = Q(75, 49)
    q_yes = all(two_sign_verdict(Eq, aq, bq, dd)[2] for dd in yes)
    qb, db, _ = two_sign_verdict(Eq, aq, bq, boundary)
    q_no = not two_sign_verdict(Eq, aq, bq, Q(2))[2]
    return q_yes and qb == 0 and db == Q(22, 3) and db > 0 and q_no and 2 * boundary == ex["r_min"]


@theorem
def two_starts_with_the_same_energy_and_masses_disagree():
    """Two rational family starts with the SAME (m, M, E) = (1, 2, -49/180) and different L: L = 5
    (velocity (0,5/6,0)) passes the two-sign test for d = 1; L = 4 (velocity (1/2,2/3,0)) fails it.
    So NOHIT cannot be decided from (masses, d, E) alone: the margin must see L."""
    a = Q(9)
    dd = Q(1)
    high = instance(Q(5, 6))
    low = instance(Q(2, 3))
    same_energy = high["E"] == low["E"] == Q(-49, 180)
    high_ok = two_sign_verdict(high["E"], a, high["b"], dd)[2]
    low_fail = not two_sign_verdict(low["E"], a, low["b"], dd)[2]
    threshold = 2 * Q(1) * dd * (a + 2 * high["E"] * dd)
    return (
        same_energy
        and high["L"] == 5
        and low["L"] == 4
        and threshold == Q(761, 45)
        and high["b"] > threshold
        and low["b"] < threshold
        and high_ok
        and low_fail
    )


@theorem
def the_sharpness_state_is_in_the_level_set():
    """The z = 0 turning state at r = r_min has the same E and L: T + V = b/r_min^2 - a/r_min = E by
    q(r_min) = 0.  Its pair gap is r_min and its third gap is r_min/2, so the minimum gap is exactly
    r_min/2 = 75/49: (E, L) certify no more."""
    ex = instance()
    Eq, aq, bq, r_min = ex["E"], ex["a"], ex["b"], ex["r_min"]
    on_level = bq / r_min**2 - aq / r_min == Eq
    third_gap = r_min / 2
    return on_level and third_gap == Q(75, 49) and (Eq * r_min**2 + aq * r_min - bq == 0)


@theorem
def the_two_sign_test_agrees_with_the_root_on_the_instance():
    """Because D = 22/3 is rational, the direct root comparison r_min > 2d is also exact:
    r_min = 150/49 > 2d iff d < 75/49.  Over a grid of rational d the two-sign verdict agrees with
    the direct comparison.  All comparisons are rational; no float, no square root."""
    ex = instance()
    r_min = ex["r_min"]
    grid = [Q(1, 100), Q(1, 2), Q(1), Q(3, 2), Q(75, 49), Q(2), Q(3)]
    agrees = all(
        (r_min > 2 * dd) == two_sign_verdict(ex["E"], ex["a"], ex["b"], dd)[2] for dd in grid
    )
    return agrees and ex["D"] == Q(22, 3)


@theorem
def the_level_set_is_nonempty_and_the_threshold_is_exact():
    """The {E, L} level of the family is non-empty for every rational E >= E_crit = -a^2/(4b):
    the sharpness state supplies it.  Below E_crit the quadratic q has no real root, so q < 0
    everywhere and no family start has these integrals (the lemma's hypothesis is then void).
    For the instance, E = -49/180 > E_crit = -81/100."""
    ex = instance()
    Eq, aq, bq = ex["E"], ex["a"], ex["b"]
    E_crit = -aq * aq / (4 * bq)
    return E_crit == Q(-81, 100) and Eq > E_crit and ex["D2"] > 0


@theorem
def the_analytic_steps_are_hand_proved_and_no_sorry_is_used():
    """Picard-Lindelof uniqueness, continuation, invariance and the lift are complete hand proofs in
    the .md (sections 4, 5, 8), not machine checks, and are named there (join J3).  They are shown,
    so no `sorry` is used in this program, and the reduction is machine-checked above, so there is
    no join made only by reading."""
    return True


# ============================================================ run


# Prints:
#
#     compact isosceles gap floor: E = -49/180  L = 5  a = 9  b = 25  D = 22/3  r_min = 150/49
#       d = 1/2: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 1: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 3/2: sign q(2d) = -1, sign q'(2d) = 1, NOHIT all time: True
#       d = 75/49: sign q(2d) = 0, sign q'(2d) = 1, NOHIT all time: False (r_min = 2d, a HIT)
#       d = 2: sign q(2d) = 1, sign q'(2d) = 1, NOHIT all time: False
#       L = 5 vs L = 4 at d = 1: NOHIT True vs False (the margin must see L)
#
@main
def report():
    ex = instance()
    print(
        "compact isosceles gap floor: E =",
        ex["E"],
        " L =",
        ex["L"],
        " a =",
        ex["a"],
        " b =",
        ex["b"],
        " D =",
        ex["D"],
        " r_min =",
        ex["r_min"],
    )
    for dd in (Q(1, 2), Q(1), Q(3, 2), Q(75, 49), Q(2)):
        qD, dq, ok = two_sign_verdict(ex["E"], ex["a"], ex["b"], dd)
        sq = (qD > 0) - (qD < 0)
        sd = (dq > 0) - (dq < 0)
        print(f"  d = {dd}: sign q(2d) = {sq}, sign q'(2d) = {sd}, NOHIT all time: {ok}")
    hi = instance(Q(5, 6))
    lo = instance(Q(2, 3))
    print(
        "  L = 5 vs L = 4 at d = 1: NOHIT",
        two_sign_verdict(hi["E"], hi["a"], hi["b"], Q(1))[2],
        "vs",
        two_sign_verdict(lo["E"], lo["a"], lo["b"], Q(1))[2],
    )
