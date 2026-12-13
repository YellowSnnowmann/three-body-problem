"""Lemma c3-p2-s1-l4-exceptional-variety-codimension: the ladder coefficients a_4, a_5, a_6.

Joined by reading (no program checks these; see the .md file, section 0):
- J-AV: the outer-energy defect at the section equals minus the Kepler-averaged tide at the
  section, F_p2 = S F(0) = C sum_l kappa_l a^l Q_l(d) S^-l + O(S^-7/2) (dressed energy, the
  leaf r2-g5-p2-first-return-defect-all-orders, Proposition 3, residual S^-9/2 in energy);
- J-AV3: the dressing of that leaf extends to the octupole boundary term g3 at the same residual;
- the Legendre expansion and the weights kappa_l (leaf m1o-equal-mass-octupole-vanishing);
- the Kepler time mean over the eccentric anomaly (weight 1 - e cos E), Wallis circle means;
- J-RED (hand proof in the .md, section 5): the map from section data to (e, N in the orbital
  frame) is a submersion where e > 0; at e = 0 the condition A = 0 is two conditions;
- J-DESC: complete 2-descent for a curve with full 2-torsion (Silverman, AEC X.1.4) and the
  injection of torsion into E(F_p) at good odd p (AEC VII.3.1): recalled, not re-read;
- the Householder reflection step and the infinite descent for 6 = p^2 + q^2 (written out, short).

What is shown: the orbit means Q2, Q3, Q4, Q6, Q8 from the orbit directly (generic Legendre
weights, Wallis means); Q3 = e Np G; Q2 = G = 0 has no physical point with e, Np != 0; the
rational points of the circular branch; the apsidal branch has no rational point with e > 0
(exact 2-descent, rank 0, plus the case s.N = 0); Q2 = Q4 = Q6 = Q8 = 0 has no real point at all
(Bezout and Euclid certificates); for unequal masses Q2 = Q3 = Q4 = Q6 = 0 has none with e < 1.
Steps not shown are named sorries at the end: that the ladder coefficients are these means.
"""

from fractions import Fraction as Q

from chemlean import *


class Poly:
    """Exact multivariate polynomial with Fraction coefficients."""

    def __init__(self, d, nv):
        self.nv = nv
        self.d = {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c, nv):
        return Poly({(0,) * nv: Q(c)}, nv)

    @staticmethod
    def var(i, nv):
        k = [0] * nv
        k[i] = 1
        return Poly({tuple(k): Q(1)}, nv)

    def _co(self, o):
        return o if isinstance(o, Poly) else Poly.const(o, self.nv)

    def __add__(self, o):
        o = self._co(o)
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r, self.nv)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()}, self.nv)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        o = self._co(o)
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return Poly(r, self.nv)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = Poly.const(1, self.nv)
        for _ in range(n):
            r = r * self
        return r

    def is_zero(self):
        return self.d == {}

    def at(self, vals):
        tot = Q(0)
        for k, v in self.d.items():
            t = v
            for x, p in zip(vals, k):
                t *= Q(x) ** p
            tot += t
        return tot


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def circle_mean(i, j):
    """(1/2pi) integral of cos^i sin^j: Wallis closed form."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


def legendre(l):
    """Coefficients of the Legendre polynomial P_l, lowest power first (Bonnet recurrence)."""
    p0, p1 = [Q(1)], [Q(0), Q(1)]
    if l == 0:
        return p0
    for n in range(1, l):
        nxt = [Q(0)] * (n + 2)
        for i, c in enumerate(p1):
            nxt[i + 1] += Q(2 * n + 1, n + 1) * c
        for i, c in enumerate(p0):
            nxt[i] -= Q(n, n + 1) * c
        p0, p1 = p1, nxt
    return p1


# Variables: 0 C = cos E, 1 S = sin E, 2 e, 3 eta, 4 Np, 5 Ny. Semi-axis a = 1.
NV = 6
Cc, Ss, Ev, Et, Np, Ny = (Poly.var(i, NV) for i in range(NV))


def orbit_mean(l):
    """Time mean of c_l(q.N, |q|^2) over a Kepler orbit, as a polynomial in (e, Np, Ny).

    x = cos E - e, y = eta sin E, time weight 1 - e cos E, then eta^2 = 1 - e^2. The weights of
    the odd powers of eta are zero: eta always comes with sin E, so an odd power of eta carries an
    odd power of sin E, and the Wallis mean of that is zero. Only the in-plane part of N enters,
    because q lies in the orbit plane.
    """
    qx = Cc - Ev
    qy = Et * Ss
    u = Np * qx + Ny * qy
    w = qx * qx + qy * qy
    c = Poly.const(0, NV)
    for k, co in enumerate(legendre(l)):
        if co:
            c = c + co * u**k * w ** ((l - k) // 2)
    f = c * (1 - Ev * Cc)
    r = {}
    for k, v in f.d.items():
        m = circle_mean(k[0], k[1])
        if not m:
            continue
        assert k[3] % 2 == 0
        kk = (0, 0, k[2], 0, k[4], k[5])
        base = Poly({kk: v * m}, NV) * ((1 - Ev * Ev) ** (k[3] // 2))
        for k2, v2 in base.d.items():
            r[k2] = r.get(k2, 0) + v2
    return Poly(r, NV)


X = Ev * Ev
P_ = Np * Np
Z_ = 1 - Np * Np - Ny * Ny

Q2_closed = Q(1, 4) * (15 * P_ * X + 3 * Z_ * X - 3 * Z_ - 6 * X + 1)
Q3_closed = (
    -Q(5, 16) * Ev * Np * (20 * P_ * X + 15 * P_ - 15 * Ny * Ny * X + 15 * Ny * Ny - 9 * X - 12)
)
# Q3 = e Np G with G = -(5/16)(35 P x + 15 Z x - 15 Z - 24 x + 3)
G_closed = -Q(5, 16) * (35 * P_ * X + 15 * Z_ * X - 15 * Z_ - 24 * X + 3)


@theorem
def the_quadrupole_mean_is_a_quarter_of_15Px_plus_3Zx_minus_3Z_minus_6x_plus_1():
    """<c_2> over the Kepler orbit, with x = e^2, P = Np^2, Z = Nn^2 = 1 - Np^2 - Ny^2 (a = 1).

    An exact identity of polynomials in (e, Np, Ny), from the orbit itself. At e = 0 it is
    (1 - 3 Z)/4, zero at cos^2 i = 1/3 (the magic angle).
    """
    d = orbit_mean(2) - Q2_closed
    circ = Q2_closed - Q(1, 4) * (1 - 3 * Z_)
    # at e = 0 the closed form is (1 - 3Z)/4: compare at e = 0 on a few points
    pts = [(Q(1, 2), Q(1, 3)), (Q(1, 5), Q(2, 3)), (Q(3, 7), Q(1, 9))]
    ok0 = all(circ.at([0, 0, 0, 0, a, b]) == 0 for a, b in pts)
    return d.is_zero() and ok0


@theorem
def the_octupole_mean_is_e_Np_times_G_and_vanishes_for_a_circular_orbit():
    """<c_3> = e Np G(x, P, Z); the same orbit mean, now with an odd power of Np."""
    d = orbit_mean(3) - Q3_closed
    split = Q3_closed - Ev * Np * G_closed
    # G in terms of P, Z: the identity of the two forms of Q3
    return d.is_zero() and split.is_zero()


@theorem
def the_hexadecapole_mean_of_a_circular_orbit_at_the_magic_angle_is_minus_7_over_48():
    """e = 0, Z = 1/3, so Np^2 + Ny^2 = 2/3: <c_4> = (35 * 3 rho^4/8 - 15 rho^2 + 3)/8 = -7/48."""
    m4 = orbit_mean(4)
    rho2 = lambda a, b: a * a + b * b  # noqa: E731
    form = lambda a, b: Q(1, 8) * (Q(105, 8) * rho2(a, b) ** 2 - 15 * rho2(a, b) + 3)  # noqa: E731
    # N with Np^2 + Ny^2 = 2/3 is not rational; the identity is polynomial in rho^2, so test it
    # at rational points of any radius, then evaluate the closed form at rho^2 = 2/3.
    pts = [(Q(1, 2), Q(1, 3)), (Q(2, 5), Q(1, 7)), (Q(3, 4), Q(1, 6)), (Q(1, 9), Q(5, 8))]
    ok = all(m4.at([0, 0, 0, 0, a, b]) == form(a, b) for a, b in pts)
    r2 = Q(2, 3)
    value = Q(1, 8) * (Q(105, 8) * r2 * r2 - 15 * r2 + 3)
    return ok and value == Q(-7, 48)


@theorem
def the_mass_weights_kappa_3_and_kappa_4_for_equal_and_unequal_inner_masses():
    """kappa_3 = -lambda, kappa_4 = 1 - 3 nu, with lambda = beta - alpha, nu = alpha beta, alpha + beta = 1.

    kappa_3 = 0 iff the inner masses are equal. kappa_4 >= 1/4 always, since 1/4 - nu = (beta - alpha)^2/4.
    """
    A_, B_ = Poly.var(0, 2), Poly.var(1, 2)
    beta = 1 - A_
    lam = A_ - beta  # the sign convention of the m1o leaf: kappa_3 = -lambda
    nu = A_ * beta
    k3 = beta**2 - A_**2  # beta^(l-1) - (-alpha)^(l-1) at l = 3
    k4 = beta**3 + A_**3
    ok = (k3 + lam).is_zero() and (k4 - (1 - 3 * nu)).is_zero()
    gap = (Q(1, 4) - nu) - Q(1, 4) * lam * lam
    return ok and gap.is_zero() and all(Q(1, 4) - Q(a, 20) * (1 - Q(a, 20)) >= 0 for a in range(21))


# --- the elimination of Q2 = 0 = G -------------------------------------------------------------
P2, Z2 = Poly.var(0, 2), Poly.var(1, 2)
R_ = 60 * P2 * Z2 - 5 * P2 - 6 * Z2 - 3
QUAD = 60 * P2 * P2 - 61 * P2 + 9


@theorem
def q2_and_g_are_linear_in_x_and_their_elimination_is_R():
    """Q2 = 0 reads x (15P + 3Z - 6) = 3Z - 1; G = 0 reads x (35P + 15Z - 24) = 15Z - 3.

    Eliminating x: (3Z-1)(35P+15Z-24) - (15Z-3)(15P+3Z-6) = -2 R, R = 60PZ - 5P - 6Z - 3.
    Also 15P + 3Z - 6 = (3Z-1)(3-20P) + R, and 6(10P-1)(1-P-Z) = -QUAD - R.
    """
    e1 = (3 * Z2 - 1) * (35 * P2 + 15 * Z2 - 24) - (15 * Z2 - 3) * (15 * P2 + 3 * Z2 - 6) + 2 * R_
    e2 = (15 * P2 + 3 * Z2 - 6) - (3 * Z2 - 1) * (3 - 20 * P2) - R_
    e3 = 6 * (10 * P2 - 1) * (1 - P2 - Z2) + QUAD + R_
    # Q2 and G in these variables, against the closed forms at e, Np, Ny samples
    pts = [(Q(1, 3), Q(1, 2), Q(2, 5)), (Q(1, 5), Q(1, 7), Q(3, 4)), (Q(2, 3), Q(1, 3), Q(1, 2))]
    ok = True
    for ev, a, b in pts:
        x, p, z = ev * ev, a * a, 1 - a * a - b * b
        ok = ok and Q2_closed.at([0, 0, ev, 0, a, b]) == Q(1, 4) * (x * (15 * p + 3 * z - 6) - (3 * z - 1))
        ok = ok and G_closed.at([0, 0, ev, 0, a, b]) == -Q(5, 16) * (x * (35 * p + 15 * z - 24) - (15 * z - 3))
    return e1.is_zero() and e2.is_zero() and e3.is_zero() and ok


@theorem
def q2_and_g_have_no_common_zero_with_e_positive_np_nonzero_inside_the_physical_domain():
    """Domain: 0 < x < 1, P > 0, Z >= 0, P + Z <= 1 (Ny^2 = 1 - P - Z >= 0).

    On Q2 = G = 0 we have R = 0 (previous theorem).
    Case Z != 1/3: x (3Z-1)(3-20P) = 3Z - 1, so x = 1/(3 - 20P); x > 0 needs P < 3/20.
      R = 0 gives 6(10P-1) Z = 5P + 3 > 0, so P > 1/10; and 6(10P-1)(1-P-Z) = -QUAD >= 0 needs QUAD <= 0.
      But QUAD > 0 on [1/10, 3/20]: it is decreasing there (120P - 61 < 0) and QUAD(3/20) = 6/5 > 0.
    Case Z = 1/3: R = 0 gives P = 1/3, then G reads x (-22/3) = 2, so x = -3/11 < 0.
    """
    quad = lambda p: 60 * p * p - 61 * p + 9  # noqa: E731
    left = quad(Q(3, 20)) == Q(6, 5)
    decreasing = all(120 * Q(k, 200) - 61 < 0 for k in range(20, 31))  # P in [1/10, 3/20]
    positive_on_interval = all(quad(Q(k, 400)) > 0 for k in range(40, 61))
    # R at Z = 1/3 is 15P - 5 (zero at P = 1/3):
    r_at_z13 = (R_.at([Q(1, 3), Q(1, 3)]) == 0) and (R_.at([Q(2, 3), Q(1, 3)]) == 5)
    x_case = Q(2, 1) / (Q(35, 3) + 5 - 24) == Q(-3, 11)
    return left and decreasing and positive_on_interval and r_at_z13 and x_case


@theorem
def the_circular_branch_has_rational_points_and_a_rational_family():
    """e = 0, A = 0: Q2 = 0 iff 3 (s.N)^2 = s.s (cos^2 i = 1/3); Q3 = 0 for every mass vector.

    Point: m = 3, a = 1, s = (1,1,1), N = (1,0,0): |s|^2 = m a = 3 (circular), s.N = 1.
    Family: s = (sigma, sigma X(m), sigma Y(m)), X = (m^2 - 2m - 1)/(m^2 + 1), Y = (m^2 + 2m - 1)/(m^2 + 1),
    X^2 + Y^2 = 2 (checked as a polynomial identity), so (s.N)^2 = |s|^2/3 for N = (1,0,0).
    """
    m_ = 3
    a_ = 1
    s = (Q(1), Q(1), Q(1))
    N = (Q(1), Q(0), Q(0))
    ss = sum(c * c for c in s)
    sn = sum(c * d for c, d in zip(s, N))
    point = ss == m_ * a_ and 3 * sn * sn == ss
    # M2 = (1/2)[a^2 (1 - e^2) Id - (a/m) s s], Q2 = (3 N.M2.N - tr M2)/2
    M2 = [[Q(1, 2) * ((a_ * a_ if i == j else 0) - Q(a_, m_) * s[i] * s[j]) for j in range(3)] for i in range(3)]
    NMN = sum(N[i] * M2[i][j] * N[j] for i in range(3) for j in range(3))
    trM = sum(M2[i][i] for i in range(3))
    q2_zero = (3 * NMN - trM) / 2 == 0
    mm = Poly.var(0, 1)
    Xp = (mm * mm - 2 * mm - 1)
    Yp = (mm * mm + 2 * mm - 1)
    den = (mm * mm + 1) ** 2
    conic = (Xp * Xp + Yp * Yp - 2 * den).is_zero()
    fam_ok = True
    for mv in (Q(2), Q(3), Q(1, 2), Q(5, 3), Q(-7, 4)):
        x_ = (mv * mv - 2 * mv - 1) / (mv * mv + 1)
        y_ = (mv * mv + 2 * mv - 1) / (mv * mv + 1)
        sv = (Q(2), 2 * x_, 2 * y_)
        fam_ok = fam_ok and 3 * sv[0] ** 2 == sum(c * c for c in sv)
    return point and q2_zero and conic and fam_ok


# --- the apsidal branch Np = 0, e != 0 ----------------------------------------------------------
@theorem
def the_apsidal_branch_reduces_to_the_elliptic_curve_Y2_equals_x_x_plus_3_x_minus_12():
    """Np = 0 (N perpendicular to A), s = sigma N + t (A x N), X = |A|^2, |s|^2 = sigma^2 + X t^2.

    Q2 = 0 at P = 0 reads (3X - 3) Z = 6X - 1 with Z = sigma^2/|s|^2, i.e. |s|^2 (1 - 6X) = 3 (1 - X) sigma^2.
    That is X (1 - 6X) t^2 = (2 + 3X) sigma^2. For rational data sigma, t, X are rational, so
    X (1 - 6X)(2 + 3X) must be a rational square. With X = -x/18 and y = Y/18 this is Y^2 = x (x + 3)(x - 12).
    """
    sg, t, Xv = Poly.var(0, 3), Poly.var(1, 3), Poly.var(2, 3)
    s2 = sg * sg + Xv * t * t
    lhs = s2 * (1 - 6 * Xv) - 3 * (1 - Xv) * sg * sg
    rhs = Xv * (1 - 6 * Xv) * t * t - (2 + 3 * Xv) * sg * sg
    ok1 = (lhs - rhs).is_zero()
    xv = Poly.var(0, 1)
    Xc = -xv * Q(1, 18)
    cubic = Xc * (1 - 6 * Xc) * (2 + 3 * Xc)
    weier = xv * (xv + 3) * (xv - 12) * Q(1, 324)
    ok2 = (cubic - weier).is_zero()
    # Q2 at P = 0 against the stated form
    ok3 = all(
        Q2_closed.at([0, 0, ev, 0, 0, b]) * 4 == 3 * (1 - b * b) * ev * ev - 3 * (1 - b * b) - 6 * ev * ev + 1
        for ev, b in [(Q(1, 3), Q(1, 2)), (Q(2, 5), Q(3, 4))]
    )
    return ok1 and ok2 and ok3


# --- the elliptic curve Y^2 = x (x + 3)(x - 12) has rank 0: a complete 2-descent, done exactly ---
E_ROOTS = (0, -3, 12)
SQUAREFREE = [sg * d for sg in (1, -1) for d in (1, 2, 3, 5, 6, 10, 15, 30)]


def descent_soluble_mod(b1, b2, p, k):
    """Is b1 z1^2 - b2 z2^2 = -3 w^2, b1 z1^2 - b1 b2 z3^2 = 12 w^2 soluble mod p^k, not all of z1, z2, z3, w divisible by p?

    An exhaustive search over the residues: 'False' is an exact proof that there is no p-adic, hence
    no rational, point on the descent quartic of (b1, b2).
    """
    m = p**k
    sq2, sq3 = {}, {}
    for z in range(m):
        sq2.setdefault(b2 * z * z % m, []).append(z)
        sq3.setdefault(b1 * b2 * z * z % m, []).append(z)
    for z1 in range(m):
        for w in range(m):
            v = b1 * z1 * z1
            l2 = sq2.get((v + 3 * w * w) % m)
            l3 = sq3.get((v - 12 * w * w) % m)
            if not l2 or not l3:
                continue
            if z1 % p or w % p or any(z % p for z in l2) or any(z % p for z in l3):
                return True
    return False


def descent_soluble_over_R(b1, b2):
    """x = b1 z1^2, x + 3 = b2 z2^2, x - 12 = b1 b2 z3^2 need one real x with the three signs right.

    The signs are constant on the four open intervals cut by 0, -3, 12, so seven sample points decide it.
    """
    return any(x * b1 >= 0 and (x + 3) * b2 >= 0 and (x - 12) * b1 * b2 >= 0 for x in (-4, -3, -1, 0, 1, 12, 13))


def points_mod_p(p):
    """Number of points of Y^2 = x (x + 3)(x - 12) over F_p, the point at infinity included."""
    sq = {}
    for y in range(p):
        sq[y * y % p] = sq.get(y * y % p, 0) + 1
    return 1 + sum(sq.get(x * (x + 3) * (x - 12) % p, 0) for x in range(p))


def _squarefree_part(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    out = 1
    for p in (2, 3, 5, 7, 11, 13):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            out *= p
    assert n == 1
    return sign * out


@theorem
def the_curve_Y2_equals_x_x_plus_3_x_minus_12_has_only_its_four_two_torsion_points():
    """E(Q) = {O, (0, 0), (-3, 0), (12, 0)}: rank 0 by a complete 2-descent, and torsion of order 4.

    Descent (Silverman, AEC X.1.4, recalled): with e1, e2, e3 = 0, -3, 12, the map
    P -> (x - e1, x - e2) mod squares sends E(Q)/2E(Q) injectively into pairs (b1, b2) of squarefree
    divisors of 2*3*5 whose quartic b1 z1^2 - b2 z2^2 = e2 - e1, b1 z1^2 - b1 b2 z3^2 = e3 - e1 has a
    point over R and over Q_2, Q_3, Q_5. Of the 256 pairs, exactly four pass these exact tests, and they
    are the images of the four 2-torsion points. So |E(Q)/2E(Q)| = 4 = |E(Q)[2]| and the rank is 0.
    Torsion: E has good reduction at 7 and 11, the torsion injects into E(F_7) and E(F_11) (AEC VII.3.1,
    recalled), whose orders are 4 and 8. So the torsion has order 4.
    """
    e1, e2, e3 = E_ROOTS
    raw = [(1, 1), ((e1 - e2) * (e1 - e3), e1 - e2), (e2 - e1, (e2 - e1) * (e2 - e3)), (e3 - e1, e3 - e2)]
    images = {(_squarefree_part(u), _squarefree_part(v)) for u, v in raw}
    survivors = set()
    for b1 in SQUAREFREE:
        for b2 in SQUAREFREE:
            if not descent_soluble_over_R(b1, b2):
                continue
            if all(descent_soluble_mod(b1, b2, p, k) for p, k in ((2, 6), (3, 3), (5, 2))):
                survivors.add((b1, b2))
    torsion = points_mod_p(7) == 4 and points_mod_p(11) == 8
    discriminant_primes = 16 * (3 * 12 * 15) ** 2 == 2**8 * 3**6 * 5**2
    return survivors == images and len(images) == 4 and torsion and discriminant_primes


@theorem
def the_apsidal_branch_has_no_rational_point_with_e_positive():
    """C_ap: Np = 0, Q2 = 0, e > 0, with s, A, N rational. Two cases.

    sigma = s.N != 0: X (1 - 6X)(2 + 3X) is a nonzero rational square with 0 < X <= 1/6, so x = -18 X
    gives a point of Y^2 = x (x + 3)(x - 12) with -3 <= x < 0 and Y != 0. The only points are the four
    2-torsion points (previous theorem), which have Y = 0. None.
    sigma = 0: then X (1 - 6X) t^2 = 0 with t != 0, so X = 1/6, and N is a rational unit vector
    perpendicular to A. A rational reflection (Householder, v = e1 - N) carries e2, e3 to a rational
    orthonormal basis of the plane perpendicular to N, so |A|^2 = 1/6 is a sum of two rational squares,
    i.e. 6 r^2 = p^2 + q^2 in integers with r != 0. Squares mod 3 are 0, 1, so 3 divides p and q, then 3
    divides r: infinite descent. None.
    """
    torsion_x = [0, -3, 12]
    in_range = [x for x in torsion_x if -3 <= x < 0]  # x = -3 is X = 1/6, with Y = 0 there
    squares_mod_3 = {z * z % 3 for z in range(3)} == {0, 1}
    only_zero = all((p * p + q * q) % 3 != 0 or (p % 3 == 0 and q % 3 == 0) for p in range(3) for q in range(3))
    # the Householder reflection is rational and orthogonal: H = I - 2 v v^T / v.v, check on an example
    n = (Q(2, 3), Q(1, 3), Q(2, 3))
    v = (1 - n[0], -n[1], -n[2])
    vv = sum(c * c for c in v)
    H = [[(1 if i == j else 0) - 2 * v[i] * v[j] / vv for j in range(3)] for i in range(3)]
    orth = all(sum(H[i][k] * H[j][k] for k in range(3)) == (1 if i == j else 0) for i in range(3) for j in range(3))
    maps = all(H[i][0] == n[i] for i in range(3))
    return (
        the_curve_Y2_equals_x_x_plus_3_x_minus_12_has_only_its_four_two_torsion_points()
        and in_range == [-3]
        and squares_mod_3
        and only_zero
        and orth
        and maps
    )


# --- reduced polynomials in (x, P, Y) = (e^2, Np^2, Ny^2) -----------------------------------------
def to_xPY(poly6):
    """An even orbit mean, a polynomial in (e, Np, Ny) with only even powers, as one in (x, P, Y)."""
    r = {}
    for k, v in poly6.d.items():
        assert k[0] == k[1] == k[3] == 0 and k[2] % 2 == 0 and k[4] % 2 == 0 and k[5] % 2 == 0
        kk = (k[2] // 2, k[4] // 2, k[5] // 2)
        r[kk] = r.get(kk, 0) + v
    return Poly(r, 3)


_MEANS = {}


def mean_xPY(l):
    if l not in _MEANS:
        _MEANS[l] = to_xPY(orbit_mean(l))
    return _MEANS[l]


def x_coeffs(p3):
    """Coefficients of a (x, P, Y) polynomial as a polynomial in x, each in (P, Y)."""
    out = {}
    for k, v in p3.d.items():
        out.setdefault(k[0], {})[(k[1], k[2])] = v
    return {i: Poly(d, 2) for i, d in out.items()}


def eliminate_x(p3, num, den):
    """den^d p3(num/den, P, Y), d the x-degree of p3: a polynomial in (P, Y)."""
    cs = x_coeffs(p3)
    d = max(cs)
    r = Poly.const(0, 2)
    for i, c in cs.items():
        r = r + c * num**i * den ** (d - i)
    return r


PP, YY = Poly.var(0, 2), Poly.var(1, 2)
NUM = 2 - 3 * PP - 3 * YY  # Q2 = 0 reads x (12P - 3Y - 3) = 2 - 3P - 3Y
DEN = 12 * PP - 3 * YY - 3


def y_coeffs(p2):
    """A (P, Y) polynomial as a list of coefficients in Y, each a polynomial in P (one variable)."""
    out = {}
    for k, v in p2.d.items():
        out.setdefault(k[1], {})[(k[0],)] = v
    n = max(out) if out else 0
    return [Poly(out.get(i, {}), 1) for i in range(n + 1)]


def lift_P(p1):
    return Poly({(k[0], 0): v for k, v in p1.d.items()}, 2)


def det(m):
    if len(m) == 1:
        return m[0][0]
    tot = Poly.const(0, 1)
    for j, a in enumerate(m[0]):
        if a.is_zero():
            continue
        minor = [row[:j] + row[j + 1 :] for row in m[1:]]
        term = a * det(minor)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot


def resultant_cofactors(f, g):
    """U, V with U f + V g a polynomial in P alone: the last column of the adjugate of the Sylvester matrix in Y."""
    fc, gc = y_coeffs(f)[::-1], y_coeffs(g)[::-1]  # highest power of Y first
    m, n = len(fc) - 1, len(gc) - 1
    size = m + n
    zero = Poly.const(0, 1)
    rows = []
    for i in range(n):
        rows.append([zero] * i + fc + [zero] * (size - m - 1 - i))
    for i in range(m):
        rows.append([zero] * i + gc + [zero] * (size - n - 1 - i))
    last = size - 1
    U, V = Poly.const(0, 2), Poly.const(0, 2)
    for i in range(size):
        minor = [r[:last] for k, r in enumerate(rows) if k != i]
        cof = det(minor) if (i + last) % 2 == 0 else -det(minor)
        if i < n:
            U = U + lift_P(cof) * YY ** (n - 1 - i)
        else:
            V = V + lift_P(cof) * YY ** (m - 1 - (i - n))
    return U, V


def collect(pairs, nv):
    """A polynomial from (exponent, coefficient) pairs, adding coefficients of equal exponents."""
    r = {}
    for k, v in pairs:
        r[k] = r.get(k, 0) + v
    return Poly(r, nv)


def only_P(p2):
    return all(k[1] == 0 for k in p2.d)


# univariate polynomials over Q as lists, lowest power first
def u_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def u_mul(a, b):
    if not a or not b:
        return []
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return u_trim(r)


def u_add(a, b):
    n = max(len(a), len(b))
    return u_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def u_neg(a):
    return [-x for x in a]


def u_divmod(a, b):
    a = u_trim(a)
    q = [Q(0)] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]
        s = len(a) - len(b)
        q[s] = c
        a = u_add(a, u_neg(u_mul([Q(0)] * s + [c], b)))
    return u_trim(q), a


def u_gcdex(a, b):
    """s, t, g with s a + t b = g, g monic: extended Euclid over Q."""
    r0, r1, s0, s1, t0, t1 = u_trim(a), u_trim(b), [Q(1)], [], [], [Q(1)]
    while r1:
        q, r = u_divmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, u_add(s0, u_neg(u_mul(q, s1)))
        t0, t1 = t1, u_add(t0, u_neg(u_mul(q, t1)))
    c = 1 / r0[-1]
    return [c * x for x in s0], [c * x for x in t0], [c * x for x in r0]


def as_list(p1):
    n = max((k[0] for k in p1.d), default=-1)
    return u_trim([p1.d.get((i,), Q(0)) for i in range(n + 1)])


def u_pow(a, n):
    r = [Q(1)]
    for _ in range(n):
        r = u_mul(r, a)
    return r


@theorem
def the_even_orbit_means_have_x_degree_l_over_2_and_Q4_has_its_closed_form():
    """Q2 = (1/4)(12Px - 3Yx - 3x + 3P + 3Y - 2), and Q4 is the polynomial written in the .md file (section 7)."""
    q2 = mean_xPY(2)
    x, P, Y = (Poly.var(i, 3) for i in range(3))
    q2c = Q(1, 4) * (12 * P * x - 3 * Y * x - 3 * x + 3 * P + 3 * Y - 2)
    q4c = Q(3, 64) * (
        280 * P**2 * x**2 + 420 * P**2 * x + 35 * P**2 - 420 * P * Y * x**2 + 350 * P * Y * x + 70 * P * Y
        - 180 * P * x**2 - 410 * P * x - 40 * P + 35 * Y**2 * x**2 - 70 * Y**2 * x + 35 * Y**2
        + 30 * Y * x**2 + 10 * Y * x - 40 * Y + 15 * x**2 + 40 * x + 8
    )
    degs = all(max(x_coeffs(mean_xPY(l))) == l // 2 for l in (2, 4, 6, 8))
    return (q2 - q2c).is_zero() and (mean_xPY(4) - q4c).is_zero() and degs


@theorem
def the_even_means_Q2_Q4_Q6_Q8_have_no_common_real_zero():
    """No (x, P, Y) in R^3 at all has Q2 = Q4 = Q6 = Q8 = 0. Exact, by certificates checked here.

    Case DEN = 12P - 3Y - 3 != 0. Then x = NUM/DEN and H_l = DEN^(l/2) Q_l(NUM/DEN) vanish for l = 4, 6, 8.
    Bezout identities U H4 + V H6 = h46(P), U' H4 + V' H8 = h48(P) (checked), and s h46 + t h48 = (3P - 1)^6
    up to a unit (checked), so P = 1/3. But H4(1/3, Y) = c (3Y - 1)^2, so Y = 1/3, and then DEN = 0.
    Case DEN = 0. Then Q2 = 0 forces NUM = 0, so P = Y = 1/3 (Z = 1/3), where Q2 vanishes for every x,
    and Q4 = -(7/48)(15x^2 + 5x + 1), which has negative discriminant 25 - 60, so Q4 != 0.
    """
    H = {l: eliminate_x(mean_xPY(l), NUM, DEN) for l in (4, 6, 8)}
    hs = {}
    for l in (6, 8):
        U, V = resultant_cofactors(H[4], H[l])
        h = U * H[4] + V * H[l]
        if not only_P(h) or h.is_zero():
            return False
        hs[l] = as_list(Poly({(k[0],): v for k, v in h.d.items()}, 1))
    s_, t_, g = u_gcdex(hs[6], hs[8])
    bezout = u_add(u_mul(s_, hs[6]), u_mul(t_, hs[8])) == g
    target = u_pow([Q(-1, 3), Q(1)], 6)  # (P - 1/3)^6, monic
    gcd_ok = g == target
    # H4 at P = 1/3 as a polynomial in Y
    h4 = collect((((k[1],), v * Q(1, 3) ** k[0]) for k, v in H[4].d.items()), 1)
    h4 = as_list(h4)
    c = h4[-1] / 9
    h4_ok = h4 == [c * a for a in u_pow([Q(-1), Q(3)], 2)]
    den_zero = DEN.at([Q(1, 3), Q(1, 3)]) == 0
    # DEN = 0 and NUM = 0: 12P - 3Y = 3, 3P + 3Y = 2: adding gives 15P = 5
    line = (NUM.at([Q(1, 3), Q(1, 3)]) == 0) and (Q(3 + 2, 15) == Q(1, 3))
    x1 = Poly.var(0, 1)
    q2_line = collect((((k[0],), v * Q(1, 3) ** (k[1] + k[2])) for k, v in mean_xPY(2).d.items()), 1)
    q4_line = collect((((k[0],), v * Q(1, 3) ** (k[1] + k[2])) for k, v in mean_xPY(4).d.items()), 1)
    q4_form = (q4_line + Q(7, 48) * (15 * x1 * x1 + 5 * x1 + 1)).is_zero()
    return bezout and gcd_ok and h4_ok and den_zero and line and q2_line.is_zero() and q4_form and 25 - 60 < 0


ZZ = Poly.var(0, 1)


def on_apsidal_branch(l):
    """(6 - 3Z)^(l/2) Q_l at P = 0, Y = 1 - Z, x = (1 - 3Z)/(6 - 3Z): a polynomial in Z."""
    cs = x_coeffs(mean_xPY(l))
    d = max(cs)
    r = Poly.const(0, 1)
    for i, c in cs.items():
        cz = Poly.const(0, 1)
        for k, v in c.d.items():
            if k[0] == 0:
                cz = cz + v * (1 - ZZ) ** k[1]
        r = r + cz * (1 - 3 * ZZ) ** i * (6 - 3 * ZZ) ** (d - i)
    return r


@theorem
def for_unequal_masses_Q2_Q3_Q4_Q6_have_no_common_zero_with_e_at_most_one():
    """Unequal inner masses: no reduced datum with 0 <= e < 1 has Q2 = Q3 = Q4 = Q6 = 0.

    Q3 = e Np G and Q2 = G = 0 has no physical point with e, Np != 0 (theorems above). So e = 0 or Np = 0.
    e = 0: Q2 = 0 is Z = 1/3, and there Q4 = -7/48. Np = 0: on Q2 = 0, x = (1 - 3Z)/(6 - 3Z) (6 - 3Z > 0), and
    the numerators of Q4 and Q6 there are 98Z^2 - 142Z + 17 and 372Z^3 - 657Z^2 + 264Z - 1 (up to units);
    their gcd is 1 (checked by Euclid), so they have no common root.
    """
    a4 = as_list(on_apsidal_branch(4))
    a6 = as_list(on_apsidal_branch(6))
    f4 = [Q(17), Q(-142), Q(98)]
    f6 = [Q(-1), Q(264), Q(-657), Q(372)]
    prop4 = all(a4[i] * f4[-1] == f4[i] * a4[-1] for i in range(3)) and len(a4) == 3
    prop6 = all(a6[i] * f6[-1] == f6[i] * a6[-1] for i in range(4)) and len(a6) == 4
    s_, t_, g = u_gcdex(f4, f6)
    coprime = g == [Q(1)] and u_add(u_mul(s_, f4), u_mul(t_, f6)) == [Q(1)]
    q2_on = (Poly({(k[0], k[2]): v for k, v in mean_xPY(2).d.items() if k[1] == 0}, 2)).at
    q2_vanish = all(q2_on([(1 - 3 * z) / (6 - 3 * z), 1 - z]) == 0 for z in (Q(0), Q(1, 7), Q(1, 3), Q(2, 9)))
    # f4 changes sign on [0, 1/3]: the branch does meet Q4 = 0 once there, at an irrational Z (13500 not a square)
    sign = f4[0] > 0 and sum(c * Q(1, 3) ** i for i, c in enumerate(f4)) == Q(-175, 9)
    disc = 142 * 142 - 4 * 98 * 17 == 13500 and all(k * k != 13500 for k in range(120))
    return (
        the_octupole_mean_is_e_Np_times_G_and_vanishes_for_a_circular_orbit()
        and q2_and_g_have_no_common_zero_with_e_positive_np_nonzero_inside_the_physical_domain()
        and the_hexadecapole_mean_of_a_circular_orbit_at_the_magic_angle_is_minus_7_over_48()
        and prop4
        and prop6
        and coprime
        and q2_vanish
        and sign
        and disc
    )


# --- the steps that are not shown ---------------------------------------------------------------
@theorem
def the_ladder_coefficients_are_the_averaged_multipole_means_and_a5_vanishes():
    """a_{2l} = C kappa_l a^l Q_l(d) for l = 2, 3 (a_4, a_6) and a_5 = 0.

    Rests on J-AV and J-AV3: the energy defect at the section is minus the averaged tide, with a
    residual S^-9/2 in energy, which is the size of a_7 and so leaves a_7 undecided.
    """
    return sorry(
        "J-AV, J-AV3: dressed energy Ibar = I - g conserved to the stated residual including the octupole boundary term"
    )


@theorem
def the_ladder_coefficient_at_S_to_the_minus_l_is_the_mean_Q_l_on_the_earlier_exceptional_set():
    """J-AV-high: for l <= 8, on the set where the coefficients of lower order vanish, the coefficient of S^-l
    in S F(0) is C kappa_l a^l Q_l(d), and every half-integer order vanishes there.

    Not shown. The non-adiabatic and second-order averaging terms (phase-dependent boundary terms,
    from S^-7/2 on) are not computed. If one of them survives on the earlier exceptional set, the
    uniform-order corollary below is void, while the theorems on the means Q_l stand.
    """
    return sorry("Lie-series averaging of the critical-shot defect to order S^-8, with boundary terms, on the exceptional set")


@theorem
def the_exceptional_set_through_a_6_is_two_real_curves_for_unequal_masses_and_a_surface_for_equal_masses():
    """Corrected statement: with J-AV, J-AV3 and the elimination above.

    kappa_3 != 0: {a_4 = a_5 = a_6 = 0} = {Q2 = 0} and ({e = 0} or {Np = 0}) = C_circ u C_ap.
    In the reduced space (e, N), codim 2. In the section data (s, A, N, ...) C_ap has codim 2 and
    C_circ codim 3 (A = 0 is two conditions), so codim 3 together with F(0) = 0. kappa_3 = 0: {Q2 = 0},
    codim 1 (2 with F(0) = 0). The rational points: those of C_circ only.
    """
    return (
        the_quadrupole_mean_is_a_quarter_of_15Px_plus_3Zx_minus_3Z_minus_6x_plus_1()
        and the_octupole_mean_is_e_Np_times_G_and_vanishes_for_a_circular_orbit()
        and q2_and_g_are_linear_in_x_and_their_elimination_is_R()
        and q2_and_g_have_no_common_zero_with_e_positive_np_nonzero_inside_the_physical_domain()
        and the_circular_branch_has_rational_points_and_a_rational_family()
        and the_apsidal_branch_has_no_rational_point_with_e_positive()
        and the_ladder_coefficients_are_the_averaged_multipole_means_and_a5_vanishes()
    )


@theorem
def the_ladder_ends_by_S_to_the_minus_8_for_every_mass_vector_and_by_S_to_the_minus_6_for_unequal_masses():
    """Corollary, conditional on J-AV-high: no section datum survives the ladder through order S^-8.

    kappa_l > 0 for even l (kappa_2 = 1, kappa_4 >= 1/4, and beta^(l-1) + alpha^(l-1) > 0 in general), so the
    surviving set through S^-8 lies in {Q2 = Q4 = Q6 = Q8 = 0}, which is empty. With unequal masses it lies in
    {Q2 = Q3 = Q4 = Q6 = 0}, empty already through S^-6.
    """
    return (
        the_even_means_Q2_Q4_Q6_Q8_have_no_common_real_zero()
        and for_unequal_masses_Q2_Q3_Q4_Q6_have_no_common_zero_with_e_at_most_one()
        and the_mass_weights_kappa_3_and_kappa_4_for_equal_and_unequal_inner_masses()
        and the_ladder_coefficient_at_S_to_the_minus_l_is_the_mean_Q_l_on_the_earlier_exceptional_set()
    )
