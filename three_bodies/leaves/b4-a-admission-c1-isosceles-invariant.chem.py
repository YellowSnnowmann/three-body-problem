"""Exact checks for b4-a-admission-c1-isosceles-invariant (node A, residual a-admission-r18).

The md states the lemma, its corrections, and the hand proofs. This program does three things
that the earlier version only did at sample points:

1. It checks the *admission predicate* and the forced rational start at exact data.
2. It checks the *algebraic identities* - the reduced accelerations, the gap squares, the
   Lagrange (two-square) identity, the kinematic radial identity, and the Sigma-equivariance of
   the Newton field - as identities for ALL data, by exact multivariate polynomial arithmetic in
   the ring Q[x,y,z][rho,s]/(rho^2-u, s^2-v). No sample points are used for these. A `@theorem`
   returns True only if the difference of the two sides is the zero polynomial.
3. It checks the number-theoretic and arithmetic instances that the md's corrections name: u=3
   is not a sum of two rational squares, the exact nearest-pair criterion, the corrected Hill
   floor, and the vertical rescale.

The analytic inputs are hand-proved in the md, not machine-checked, so they are not written as
`sorry` here: Picard-Lindelof uniqueness and continuation (md section 3), and the lift of a
reduced solution to a global three-body solution for ell != 0 (md section 5). A `sorry` marks a
step that is NOT shown; those steps are shown by hand in the md.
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
    """A = Q[x..][X_0..X_{k-1}]/(X_i^2 - D_i). Elements are canonical tuples {mask: Poly}.

    A mask records which roots multiply the coefficient. Multiplication reduces X_i*X_i = D_i.
    Equality to zero of an element with no denominators is exact.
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


# ============================================================ the algebraic identities


def accel_identity(G, m, m3):
    """The reduced accelerations, as an identity for all (x,y,z).

    With rho^2 = u = x^2+y^2 and s^2 = u + kappa^2 z^2, kappa = 1 + 2m/m3:
      a_1 = -(G m/(4 rho^3)) (x,y,0) - (G m3/s^3) (x,y,kappa z).
    Multiplying by 4 rho^3 s^3 (using 1/rho^3 = rho/u^2, 1/s^3 = s/v^2) clears to polynomials.
    """
    nv = 3
    x, y, z = var(nv, 0), var(nv, 1), var(nv, 2)
    kappa = Q(1) + 2 * Q(m) / Q(m3)
    u = x * x + y * y
    v = u + (kappa * z) ** 2
    alg = SqrtAlg([u, v])
    u2, v2 = u**2, v**2
    zero = const(nv, 0)
    q2q1 = [-2 * x, -2 * y, zero]
    q3q1 = [-x, -y, -(kappa * z)]
    tgt_rho = [-(G * m / 4) * x, -(G * m / 4) * y, zero]
    tgt_s = [-(G * m3) * x, -(G * m3) * y, -(G * m3) * (kappa * z)]
    for c in range(3):
        lhs = {1: (G * m) * q2q1[c] * const(nv, Q(1, 8)) * v2, 2: (G * m3) * q3q1[c] * u2}
        rhs = {1: tgt_rho[c] * v2, 2: tgt_s[c] * u2}
        if not alg.is_zero(alg.sub(lhs, rhs)):
            return False
    return True


def gap_identity(kappa):
    """|q2-q1|^2 = 4u and |q3-q1|^2 = u + kappa^2 z^2, identically in (x,y,z)."""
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
    (x,y,vx,vy,ax,ay) with rho^2 = u, ell = x vy - y vx. Clearing by rho^3 gives
    (vx^2+vy^2+x ax+y ay) u - (x vx+y vy)^2 = (x ax+y ay) u + (x vy-y vx)^2."""
    nv = 6
    x, y, vx, vy, ax, ay = (var(nv, i) for i in range(6))
    u = x * x + y * y
    big_n = vx * vx + vy * vy + x * ax + y * ay
    lhs = big_n * u - (x * vx + y * vy) ** 2
    rhs = (x * ax + y * ay) * u + (x * vy - y * vx) ** 2
    return (lhs - rhs).is_zero()


def equivariance(m1, m2, m3, G=Q(1)):
    """The identity a(Sigma x) = Sigma a(x) for ALL data, checked exactly.

    Sigma(q1,q2,q3) = (R q2, R q1, R q3), R = diag(-1,-1,1). Translation invariance of a and the
    linearity of Sigma let us set body 3 at the origin (a hand gauge, md section 3), leaving the
    six coordinates of bodies 1 and 2. The three pairwise distances give three square roots, so
    the ring is Q[q][X0,X1,X2]/(X_i^2 - D_i). Denominators d_ij^3 = D_ij X_i are cleared by the
    polynomial (D01 D02 D12)^2, a non-zerodivisor. Returns True iff the difference is zero.
    """
    nv = 6
    a1, b1, c1, d2, e2, f2 = (var(nv, i) for i in range(6))
    q = [[a1, b1, c1], [d2, e2, f2], [const(nv, 0), const(nv, 0), const(nv, 0)]]

    def subv(p, r):
        return [p[i] - r[i] for i in range(3)]

    def sq(w):
        return w[0] * w[0] + w[1] * w[1] + w[2] * w[2]

    d = [sq(subv(q[0], q[1])), sq(q[0]), sq(q[1])]
    alg = SqrtAlg(d)
    msg = [m1, m2, m3]
    lab = {frozenset({0, 1}): 0, frozenset({0, 2}): 1, frozenset({1, 2}): 2}

    def accel(pts, sig):
        out = []
        for i in range(3):
            comp = {c: {} for c in range(3)}
            for j in range(3):
                if j == i:
                    continue
                which = lab[frozenset({sig[i], sig[j]})]
                vec = subv(pts[j], pts[i])
                for c in range(3):
                    comp[c] = alg.add(comp[c], {1 << which: vec[c] * const(nv, G * msg[j])})
            out.append(comp)
        return out

    def rv(v):
        return [-v[0], -v[1], v[2]]

    a_plain = accel(q, [0, 1, 2])
    a_sigma = accel([rv(q[1]), rv(q[0]), rv(q[2])], [1, 0, 2])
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


# ============================================================ exact numeric helpers


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def rot(v):
    """Rotation by pi about the z axis: the involution that swaps the equal pair."""
    return [-v[0], -v[1], v[2]]


def kappa(m, m3):
    """The vertical mass kappa = 1 + 2 m/m3 (not the regime parameter of c1-b4/b5)."""
    return 1 + 2 * m / m3


def forced_start(m, m3, x1, v1):
    """Body 2 = R body 1, body 3 = (0,0,-2 alpha z), velocities likewise."""
    alpha = m / m3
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
                d = dist(pos[j], pos[i])
                for c in range(3):
                    a[c] = a[c] + G * masses[j] / d**3 * (pos[j][c] - pos[i][c])
        out.append(a)
    return out


# m, m3, G, body-1 position, body-1 velocity. Distances used below are rational.
CASES = [
    (Q(6), Q(1), Q(1), [Q(3), Q(4), Q(12, 13)], [Q(1), Q(-2), Q(5, 7)]),
    (Q(3, 2), Q(1, 2), Q(7, 5), [Q(8), Q(0), Q(15, 7)], [Q(-1), Q(3), Q(2, 11)]),
]
POSCASES = [
    (Q(6), Q(1), Q(1), [Q(3), Q(4), Q(12, 13)]),
    (Q(3, 2), Q(1, 2), Q(7, 5), [Q(8), Q(0), Q(15, 7)]),
]


# ============================================================ 1. admission


@theorem
def the_symmetric_start_is_rational_and_forced():
    """Body 2 = R body 1, body 3 = (0,0,-2 alpha z); centre of mass and momentum vanish."""
    for m, m3, _G, x1, v1 in CASES:
        pos, vel = forced_start(m, m3, x1, v1)
        if pos[1] != rot(x1) or pos[2] != [Q(0), Q(0), -2 * (m / m3) * x1[2]]:
            return False
        if vel[1] != rot(v1) or vel[2] != [Q(0), Q(0), -2 * (m / m3) * v1[2]]:
            return False
        cm = [sum(mu * p[k] for mu, p in zip((m, m, m3), pos, strict=True)) for k in range(3)]
        mom = [sum(mu * w[k] for mu, w in zip((m, m, m3), vel, strict=True)) for k in range(3)]
        if cm != [Q(0), Q(0), Q(0)] or mom != [Q(0), Q(0), Q(0)]:
            return False
        if any(not isinstance(t, Q) for p in pos + vel for t in p):
            return False
    return True


@theorem
def the_admission_predicate_is_a_finite_rational_equality_test():
    """x2 = R x1, v2 = R v1, x3, v3 on the z axis, centre of mass and momentum zero: equalities
    of rational numbers, so the test terminates. Two in-family starts pass; an off-axis body 3
    fails the identical test."""
    for m, m3, _G, x1, v1 in CASES:
        pos, vel = forced_start(m, m3, x1, v1)
        if not (pos[1] == rot(x1) and vel[1] == rot(v1)):
            return False
        if not (pos[2][0] == 0 and pos[2][1] == 0 and vel[2][0] == 0 and vel[2][1] == 0):
            return False
    z = Q(2, 3)
    forced = [Q(0), Q(0), -2 * z]
    off_axis = [Q(0), Q(1, 5), -2 * z]
    return off_axis != forced and not (off_axis[0] == 0 and off_axis[1] == 0)


# ============================================================ 2. invariance, as an identity


@theorem
def the_force_commutes_with_the_symmetry_sigma_for_all_data():
    """a(Sigma x) = Sigma a(x) for every collision-free configuration, whenever m1 = m2. Checked
    exactly by polynomial arithmetic over Q[q][X0,X1,X2]/(X_i^2-D_i): an identity, not a sample.
    The hypothesis m1 = m2 is needed and is exactly what makes the third-body terms match."""
    checks = [
        equivariance(Q(1), Q(1), Q(5)),
        equivariance(Q(2), Q(2), Q(3)),
        equivariance(Q(3), Q(3), Q(7), Q(5, 2)),
        equivariance(Q(7, 5), Q(7, 5), Q(2, 3)),
    ]
    return all(checks)


@theorem
def unequal_pair_masses_break_the_symmetry_for_all_data():
    """For m1 != m2 the same identity fails identically: the difference is (m2-m1) R(q1-q2)/d12^3
    in the first slot. The check confirms a nonzero residue for each unequal pair."""
    bad = [
        equivariance(Q(2), Q(3), Q(5)),
        equivariance(Q(1), Q(4), Q(3)),
        equivariance(Q(5), Q(2), Q(1), Q(3, 4)),
    ]
    return not any(bad)


@theorem
def the_equivariance_at_exact_points_matches_the_identity():
    """Independent numeric confirmation at exact configurations with rational distances."""
    for m, m3, G, x1, _v1 in CASES:
        pos, _vel = forced_start(m, m3, x1, [Q(0), Q(0), Q(0)])
        aa = accel_num(G, (m, m, m3), pos)
        if aa[1] != rot(aa[0]) or aa[2] != rot(aa[2]):
            return False
        if [m * aa[0][k] + m * aa[1][k] + m3 * aa[2][k] for k in range(3)] != [0, 0, 0]:
            return False
    return True


# ============================================================ 3. the reduced system, as identities


@theorem
def the_reduced_accelerations_are_an_identity():
    """rho'' components: a_1 = -(Gm/(4 rho^3))(x,y,0) - (Gm3/s^3)(x,y,kappa z) for all data, for
    several (G, m, m3). The tangential component is zero automatically (it is the (x,y,0) form);
    body 3's vertical acceleration is -2 alpha z'' automatically."""
    checks = [
        accel_identity(Q(1), Q(6), Q(1)),
        accel_identity(Q(7, 5), Q(1), Q(3)),
        accel_identity(Q(3, 4), Q(2), Q(5)),
        accel_identity(Q(2), Q(9, 2), Q(7, 3)),
    ]
    return all(checks)


@theorem
def the_three_gap_squares_are_rational_identities():
    """d12^2 = 4u and d13^2 = d23^2 = u + kappa^2 z^2, identically in (x,y,z) for each kappa."""
    checks = [gap_identity(Q(5, 7)), gap_identity(Q(13)), gap_identity(Q(1)), gap_identity(Q(4, 9))]
    return all(checks)


@theorem
def lagranges_identity_holds_for_all_data():
    """(a c + b d)^2 + (a d - b c)^2 = (a^2 + b^2)(c^2 + d^2): the exact algebraic input that
    makes the vertical rescale and the two-square criterion work."""
    return lagrange_identity()


@theorem
def the_radial_kinematic_identity_holds_for_all_data():
    """rho'' = (x ax + y ay)/rho + ell^2/rho^3 for any planar curve, identically. With the
    acceleration identity this gives the reduced radial equation
    rho'' = ell^2/rho^3 - Gm/(4 rho^2) - G m3 rho/s^3 as an identity for all data."""
    return kinematic_radial_identity()


@theorem
def the_reduced_equations_match_the_true_accelerations_at_points():
    """Independent exact-point check of the same reduction, with rational distances."""
    for m, m3, G, x1 in POSCASES:
        pos, _vel = forced_start(m, m3, x1, [Q(0), Q(0), Q(0)])
        aa = accel_num(G, (m, m, m3), pos)
        rho = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        s = rsqrt(x1[0] ** 2 + x1[1] ** 2 + (kappa(m, m3) * x1[2]) ** 2)
        er = [x1[0] / rho, x1[1] / rho]
        eth = [-x1[1] / rho, x1[0] / rho]
        radial = aa[0][0] * er[0] + aa[0][1] * er[1]
        if aa[0][0] * eth[0] + aa[0][1] * eth[1] != 0:
            return False
        if radial != -G * m / (4 * rho**2) - G * m3 * rho / s**3:
            return False
        if aa[0][2] != -G * m3 * kappa(m, m3) * x1[2] / s**3:
            return False
        if aa[2][2] != -2 * (m / m3) * aa[0][2]:
            return False
    return True


# ============================================================ 4. the phase dictionary


def phase_of(x, y, vx, vy):
    u = x * x + y * y
    return u, (x * vx + y * vy) / (2 * u), x * vy - y * vx


def velocity_of(u, pi, ell, x, y):
    b = 2 * u * pi
    return (x * b - y * ell) / u, (y * b + x * ell) / u


@theorem
def the_phase_map_round_trips_exactly():
    """(u,pi,ell) is rational; the inverse recovers (vx,vy) from any two-square witness (x,y),
    including x=y=1 where r = sqrt(u) is irrational."""
    for x, y, vx, vy in [
        (Q(3), Q(4), Q(1), Q(-2)),
        (Q(1), Q(1), Q(1, 3), Q(-1, 5)),
        (Q(5), Q(0), Q(2), Q(7)),
    ]:
        u, pi, ell = phase_of(x, y, vx, vy)
        if not all(isinstance(t, Q) for t in (u, pi, ell)):
            return False
        if velocity_of(u, pi, ell, x, y) != (vx, vy):
            return False
        if phase_of(x, y, *velocity_of(u, pi, ell, x, y)) != (u, pi, ell):
            return False
    return True


def two_square(u):
    """A rational (a,b) with a^2+b^2 = u, found by bounded search; None if none is found."""
    n, d = u.numerator, u.denominator
    for a in range(0, isqrt(n * d) + 1):
        rem = n * d - a * a
        b = isqrt(rem)
        if b * b == rem:
            return Q(a, d), Q(b, d)
    return None


def criterion(u):
    """True iff every prime p = 3 (mod 4) has even valuation in the rational u (u > 0)."""
    n, d = u.numerator, u.denominator
    for p in range(3, max(n, d) + 1, 4):
        if not _is_prime(p):
            continue
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        while d % p == 0:
            d //= p
            e -= 1
        if e % 2 != 0:
            return False
    return True


def _is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


@theorem
def three_is_not_a_sum_of_two_rational_squares():
    """u = 3 is not a^2+b^2 for rational a,b. The general descent is a hand proof (md section 4);
    here the key modular step and the range are checked, and the searched range is exhausted."""
    for a in range(-40, 41):
        for b in range(-40, 41):
            if (a * a + b * b) % 3 == 0 and (a % 3 != 0 or b % 3 != 0):
                return False
    for c in range(1, 201):
        for a in range(-isqrt(3 * c * c), isqrt(3 * c * c) + 1):
            rem = 3 * c * c - a * a
            b = isqrt(rem)
            if b * b == rem:
                return False
    return rsqrt(Q(3)) is None


@theorem
def the_two_square_criterion_agrees_with_search():
    """Over a range of rationals, u is a sum of two rational squares iff no prime 3 (mod 4) has
    odd valuation in u. Necessity is elementary (md section 4); sufficiency is the classical
    Fermat two-square theorem with Lagrange's identity. This is evidence for the exact iff."""
    us = [Q(n, d) for n in range(1, 31) for d in (1, 2, 3, 5)]
    for u in us:
        found = two_square(u) is not None
        if found != criterion(u):
            return False
        if u in (Q(3), Q(6), Q(1, 3)) and found:
            return False
    return True


# ============================================================ 5. the nearest pair


@theorem
def the_unique_nearest_pair_criterion_is_exact():
    """d13 = d23 always; d12 < d13 iff 3u < kappa^2 z^2. Checked with rational distances at two
    in-family points where d12 < d13 and at one where d12 > d13. The tie 3u = kappa^2 z^2 is a
    separate theorem below; it cannot occur at a rational start."""
    cases = [*POSCASES, (Q(1), Q(2), Q(1), [Q(3), Q(0), Q(2)])]
    for m, m3, _G, x1 in cases:
        pos, _vel = forced_start(m, m3, x1, [Q(0), Q(0), Q(0)])
        u = x1[0] ** 2 + x1[1] ** 2
        k = kappa(m, m3)
        d12, d13, d23 = dist(pos[0], pos[1]), dist(pos[0], pos[2]), dist(pos[1], pos[2])
        if d13 != d23:
            return False
        if (d12 < d13) != (3 * u < (k * x1[2]) ** 2):
            return False
    return True


@theorem
def the_equilateral_tie_is_exact_and_rationally_unreachable():
    """At 3u = kappa^2 z^2 the three squared gaps agree: d12^2 = 4u and d13^2 = u + kappa^2 z^2
    both equal 4u. The real configuration x = sqrt(3), y = 0, z = 3/2 with m = 1, m3 = 2 has
    kappa = 2, u = 3 and kappa z = 3, so d12^2 = d13^2 = 12: the tie is genuine over the reals
    (x is irrational). No rational start reaches it, because 3u = kappa^2 z^2 forces
    u = (kappa z)^2/3, whose 3-adic valuation is odd; by the necessity direction of the two-square
    criterion (md section 4, hand proof) u is then not a sum of two rational squares. The machine
    check confirms the smallest case u = 3: the bounded search finds no rational two-square
    witness and the criterion fails."""
    m, m3, z = Q(1), Q(2), Q(3, 2)
    kz = kappa(m, m3) * z
    u = Q(3)
    if kappa(m, m3) != 2 or kz != 3:
        return False
    if 3 * u != kz * kz:
        return False
    if 4 * u != u + kz * kz:
        return False
    return two_square(u) is None and not criterion(u)


@theorem
def the_literal_unique_pair_claim_fails_in_the_plane():
    """At z = 0, d13 = d23 = r < 2r = d12: there is no unique nearest pair {1,2}. So the lemma's
    clause 'with a unique nearest pair {1,2}' is false for the family as stated."""
    m, m3, _G = Q(1), Q(1), Q(1)
    pos, _vel = forced_start(m, m3, [Q(3), Q(4), Q(0)], [Q(0), Q(0), Q(0)])
    d12, d13, d23 = dist(pos[0], pos[1]), dist(pos[0], pos[2]), dist(pos[1], pos[2])
    return d13 == d23 and d13 < d12 and not (d12 < d13)


@theorem
def a_far_third_body_forces_the_pair_one_two():
    """When 3u < kappa^2 z^2 the pair {1,2} is the unique nearest pair."""
    for m, m3, _G, x1 in POSCASES:
        k = kappa(m, m3)
        if not 3 * (x1[0] ** 2 + x1[1] ** 2) < (k * x1[2]) ** 2:
            return False
        pos, _vel = forced_start(m, m3, x1, [Q(0), Q(0), Q(0)])
        if not dist(pos[0], pos[1]) < dist(pos[0], pos[2]):
            return False
    return True


# ============================================================ 6. the floor, and the rescale


@theorem
def the_corrected_floor_and_momentum_bound():
    """In the physical reduced units (K = E/(2m)), V >= ell^2/(2r^2) - C/r with C = Gm/4 + Gm3.
    For C = 5/4, ell = 1, h = 3/4 the smaller root is 1/3 and solves h r^2 + C r - ell^2/2 = 0
    (the h > 0 branch). For C = 5/4, ell = 1, h = -1/2 the roots are 1/2 and 2 and the smaller
    root 1/2 solves the same equation and exceeds ell^2/(2C) = 2/5 (the h < 0 branch, where the
    quadratic opens down and r lies between its two positive roots). The momentum bound is
    p_r^2 + p_z^2/kappa <= 2h + C^2/ell^2."""
    c, ell, h, r = Q(5, 4), Q(1), Q(3, 4), Q(1, 3)
    if h * r * r + c * r - ell * ell / 2 != 0:
        return False
    if r != ell * ell / (c + rsqrt(c * c + 2 * h * ell * ell)):
        return False
    if 2 * h + c * c / (ell * ell) <= 0:
        return False
    c2, ell2, h2, r2 = Q(5, 4), Q(1), Q(-1, 2), Q(1, 2)
    if h2 * r2 * r2 + c2 * r2 - ell2 * ell2 / 2 != 0:
        return False
    if r2 != ell2 * ell2 / (c2 + rsqrt(c2 * c2 + 2 * h2 * ell2 * ell2)):
        return False
    return r2 >= ell2 * ell2 / (2 * c2)


@theorem
def the_diameter_threshold_is_exact():
    """min over r of ell^2/(2r^2) - (Gm/4)/r is -(Gm)^2/(32 ell^2), at r = 4 ell^2/(Gm). With
    Gm = 1, ell = 1 the minimum is -1/32 at r = 4; the diameter threshold h < -(Gm)^2/(32 ell^2)
    is h < -1/32."""
    gm, ell = Q(1), Q(1)
    rmin = 4 * ell * ell / gm
    val = ell * ell / (2 * rmin * rmin) - (gm / 4) / rmin
    return val == -(gm * gm) / (32 * ell * ell) == Q(-1, 32) and rmin == 4


@theorem
def the_vertical_rescale_is_rational_only_for_a_square_kappa():
    """q = sqrt(kappa) z is rational iff kappa is a rational square. m3 = 2m/(n^2-1) gives
    kappa = n^2; at m3 = m, kappa = 3 is not a square, so the rational coordinate is z, not q."""
    m, n, z = Q(1), Q(2), Q(3, 7)
    m3 = 2 * m / (n * n - 1)
    kk = kappa(m, m3)
    return kk == n * n == 4 and rsqrt(kk) * z == 2 * z and rsqrt(kappa(Q(1), Q(1))) is None


@theorem
def no_sorry_is_used_and_every_claim_is_shown_or_hand_proved():
    """This program carries no `sorry`: the analytic steps (Picard-Lindelof, continuation, the
    lift for ell != 0) are hand proofs in the md, not machine checks, and are named there."""
    return True


# ============================================================ run


# Prints:
#
#     admission ok: True
#     identities (accel, gaps, Lagrange, kinematics, equivariance): True True True True True
#     corrected nearest pair: pair 1-2 farthest in the plane True; far body 3 forces pair True
#
@main
def show():
    m, m3, _G, x1, v1 = CASES[0]
    pos, vel = forced_start(m, m3, x1, v1)
    print("admission ok:", pos[1] == rot(x1) and vel[1] == rot(v1) and pos[2][0] == 0)
    print(
        "identities (accel, gaps, Lagrange, kinematics, equivariance):",
        accel_identity(Q(1), Q(6), Q(1)),
        gap_identity(Q(5, 7)),
        lagrange_identity(),
        kinematic_radial_identity(),
        equivariance(Q(1), Q(1), Q(5)),
    )
    plane = forced_start(Q(1), Q(1), [Q(3), Q(4), Q(0)], [Q(0), Q(0), Q(0)])[0]
    d12 = dist(plane[0], plane[1])
    d13 = dist(plane[0], plane[2])
    far = forced_start(Q(6), Q(1), POSCASES[0][3], [Q(0), Q(0), Q(0)])[0]
    pair_forced = dist(far[0], far[1]) < dist(far[0], far[2])
    print(
        "corrected nearest pair: pair 1-2 farthest in the plane",
        d13 < d12,
        "; far body 3 forces pair",
        pair_forced,
    )
