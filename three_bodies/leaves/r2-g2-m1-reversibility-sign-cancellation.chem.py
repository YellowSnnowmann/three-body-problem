"""Exact checks for the lemma r2-g2-m1-reversibility-sign-cancellation (serves g2-m1).

Joins by reading (no program checks them; the proofs are in r2-g2-m1-reversibility-sign-cancellation.md):
  1. That the exact three-body flow has the form q'' = f(positions), so time reversal and every
     orthogonal map of the plane act on solutions (md section 1). Here only the field is checked
     on rational points, not the flow.
  2. That a trip is a first return to R = S with R' < 0, that the compact phase is a first outward
     crossing, and that the reversal maps one such segment to the other (md section 2). No tangential
     crossings of R = S are assumed.
  3. The leading rate of the spin change (md section 6) is read from the leaf
     m1o-reentry-same-pair-gap-floor and is not re-derived here.
  4. Round 2 (md sections 8-10): the Delaunay step ds/dt = d<U>/dpsi and the Kepler averaging (leg leaf
     C3); the leg turning angle 2 phi = B h (leg leaf C1); the reduction of the trip map to the frozen-axis
     flow and to the pendulum. The Kepler means are checked at 7 values of e and are polynomials of degree
     at most 3 in e (hand step: 7 values fix them).
No float is used. The float runs of the md are evidence only and are not checked here.
"""

from fractions import Fraction
from itertools import product

from chemlean import *

# ------------------------------------------------------------ plane vectors, exact


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def cr(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return [a[0] - b[0], a[1] - b[1]]


def mul(c, a):
    return [c * a[0], c * a[1]]


def mat(M, a):
    return [M[0][0] * a[0] + M[0][1] * a[1], M[1][0] * a[0] + M[1][1] * a[1]]


# Reflections of the plane with rational entries (det = -1): about the x axis, about y = x,
# about the line with direction (3, 4)/5.
REFLECTIONS = [
    [[1, 0], [0, -1]],
    [[0, 1], [1, 0]],
    [[Fraction(-7, 25), Fraction(24, 25)], [Fraction(24, 25), Fraction(7, 25)]],
]


def det(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


# Three bodies with all three distances rational (3-4-5 triangle and a 5-12-13 triangle).
TRIPLES = [
    ([[0, 0], [3, 0], [0, 4]], [1, 2, 3]),
    ([[0, 0], [5, 0], [0, 12]], [Fraction(1, 2), 1, Fraction(3, 2)]),
]


def dist_rational(a, b):
    d2 = dot(sub(a, b), sub(a, b))
    for n in range(0, 30):
        if n * n == d2:
            return Fraction(n)
    return None


def accel(xs, ms):
    out = []
    for i in range(3):
        a = [Fraction(0), Fraction(0)]
        for j in range(3):
            if i != j:
                d = sub(xs[j], xs[i])
                r = dist_rational(xs[j], xs[i])
                a = [a[0] + ms[j] * d[0] / r**3, a[1] + ms[j] * d[1] / r**3]
        out.append(a)
    return out


@theorem
def acceleration_commutes_with_every_reflection():
    """a(M x) = M a(x) for the Newton field, M a reflection of the plane. The field depends on
    positions only, so a state (x, v) and the state (x, -v) have the same acceleration
    (md section 1, the two facts behind reversibility). Checked on two exact triples.
    Only M with rational entries that keep every distance rational are used, and a rotation
    preserving a 3-4-5 triangle is not needed: |M x_i - M x_j| = |x_i - x_j| exactly."""
    for xs, ms in TRIPLES:
        base = accel(xs, ms)
        for M in REFLECTIONS:
            mxs = [mat(M, x) for x in xs]
            d2_ok = all(
                dot(sub(mxs[i], mxs[j]), sub(mxs[i], mxs[j])) == dot(sub(xs[i], xs[j]), sub(xs[i], xs[j]))
                for i in range(3)
                for j in range(3)
            )
            if not d2_ok:
                return False
            acc_m = [[Fraction(0), Fraction(0)] for _ in range(3)]
            for i in range(3):
                for j in range(3):
                    if i != j:
                        d = sub(mxs[j], mxs[i])
                        r = dist_rational(xs[j], xs[i])
                        acc_m[i] = [acc_m[i][0] + ms[j] * d[0] / r**3, acc_m[i][1] + ms[j] * d[1] / r**3]
            if acc_m != [mat(M, a) for a in base]:
                return False
    return True


# Pair states (q, u) with rational |q|.
PAIRS = [
    ([3, 4], [Fraction(1, 2), Fraction(-1, 3)], 5),
    ([5, 12], [Fraction(-1, 5), Fraction(1, 2)], 13),
    ([8, 15], [Fraction(1, 4), Fraction(1, 7)], 17),
]


def elements(q, u, r, kap):
    s = cr(q, u)  # signed planar spin
    sig = s * s
    I = dot(u, u) / 2 - kap / r
    # A = u x (s n)/kap - q/r, with u x (s n) = s (u_y, -u_x)
    A = [s * u[1] / kap - Fraction(q[0]) / r, -s * u[0] / kap - Fraction(q[1]) / r]
    return s, sig, I, A


@theorem
def orientation_keeping_reversal_fixes_every_pair_element_and_maps_A_by_M():
    """rho = M o T on pair states: (q, u) -> (M q, -M u), with det M = -1. Then
    s (signed, = q x u) is unchanged, I is unchanged, A -> M A, hence e, a, p are unchanged
    (md section 3). Plain T gives (q, -u): s -> -s, I unchanged, A -> A. Exact on rational points."""
    for q, u, r in PAIRS:
        for kap in (Fraction(1), Fraction(3, 2), Fraction(5)):
            s, sig, I, A = elements(q, u, r, kap)
            for M in REFLECTIONS:
                if det(M) != -1:
                    return False
                q2, u2 = mat(M, q), mul(-1, mat(M, u))
                s2, sig2, I2, A2 = elements(q2, u2, r, kap)
                if s2 != s or I2 != I or A2 != mat(M, A):
                    return False
            # plain time reversal
            sT, _, IT, AT = elements(q, mul(-1, u), r, kap)
            if sT != -s or IT != I or AT != A:
                return False
    return True


@theorem
def mirror_of_the_leaf_orientation_constant():
    """The leaf gives Delta s = (15/2) mu a^2 e^2 (P.N0)(Q.N0) L at leading order. For (P.N0, Q.N0) =
    (3/5, -4/5) the product is -12/25, so (15/2)(-12/25) = -18/5. Mirroring N0 about the P axis flips
    the sign of Q.N0 only, so the constant is +18/5. Only the sign flip is claimed, and it is exact in
    the trip map (md section 3), so this is a consistency check of the leaf."""
    c = Fraction(15, 2)
    a, b = Fraction(3, 5), Fraction(-4, 5)
    return a * a + b * b == 1 and c * a * b == Fraction(-18, 5) and c * a * (-b) == Fraction(18, 5)


# --------------------------------------------- the maps as bijections of a finite model (md section 2)
#
# L = launch states (R' > 0), E = reentry states (R' < 0). rho: L <-> E is an involution.
# Phi: L -> E and Psi: E -> L are bijections. Reversibility says
#   Phi^-1 = rho Phi rho  and  Psi^-1 = rho Psi rho.
# Put sigma = rho Phi (L -> L) and tau = Psi rho (L -> L). Then both reversibility laws say that
# sigma and tau are involutions. The model has L = {0..n-1}, E = {0..n-1}, rho = identity on indices.
# Every Phi and Psi that is reversible is of this form, so the model covers all reversible pairs.


def involutions(n):
    """All involutions on range(n) as tuples."""
    out = []

    def rec(i, cur, used):
        if i == n:
            out.append(tuple(cur))
            return
        if i in used:
            rec(i + 1, cur, used)
            return
        cur[i] = i
        rec(i + 1, cur, used)
        for j in range(i + 1, n):
            if j not in used:
                cur[i], cur[j] = j, i
                rec(i + 1, cur, used | {j})
        cur[i] = i

    rec(0, [0] * n, frozenset())
    return out


def compose(f, g):
    """f after g, on tuples."""
    return tuple(f[g[i]] for i in range(len(g)))


def inverse(f):
    inv = [0] * len(f)
    for i, v in enumerate(f):
        inv[v] = i
    return tuple(inv)


@theorem
def reversible_trip_maps_are_products_of_two_involutions():
    """With sigma = rho Phi and tau = Psi rho involutions on L (the model of md section 2), the full
    return map P = Psi Phi = tau sigma satisfies P^-1 = sigma P sigma, and so P^n has inverse
    sigma P^n sigma for every n. Exhaustive over all pairs of involutions on up to 6 points."""
    for n in range(1, 7):
        invs = involutions(n)
        ident = tuple(range(n))
        for sg, ta in product(invs, invs):
            P = compose(ta, sg)
            if inverse(P) != compose(sg, compose(P, sg)):
                return False
            Pn = ident
            for _ in range(4):
                Pn = compose(P, Pn)
                if inverse(Pn) != compose(sg, compose(Pn, sg)):
                    return False
    return True


@theorem
def odd_drift_under_the_orbit_reversal():
    """Let g be a function with g(rho z) = g(z) (the signed spin, I, |A|, e, p are such). Put
    D(x) = g(Phi x) - g(x) on L. Then D(sigma x) = -D(x), with sigma = rho Phi (md section 3).
    In the model: g is any function on L, and on E it is g_E = g_L (since rho = identity on indices).
    Phi = sigma as an index map. D(x) = g(sigma x) - g(x), so D(sigma x) = g(x) - g(sigma x) = -D(x).
    Exhaustive over involutions on up to 6 points and 3 values of g."""
    for n in range(1, 7):
        for sg in involutions(n):
            for g in product([0, 1, 3], repeat=min(n, 4)):
                gg = list(g) + [5] * (n - len(g))
                for x in range(n):
                    d = gg[sg[x]] - gg[x]
                    d2 = gg[sg[sg[x]]] - gg[sg[x]]
                    if d2 != -d:
                        return False
    return True


@theorem
def a_symmetric_trip_has_no_drift_and_period_two():
    """If Phi x = rho x (a fixed point of sigma = rho Phi), then D(x) = g(rho x) - g(x) = 0 for
    every g with g(rho z) = g(z). If in addition Psi(Phi x) = rho(Phi x) = x... that is, tau(sigma x)
    = x with tau x = x, the orbit is periodic. The model: sigma x = x gives D = 0 exactly (md section 4)."""
    for n in range(1, 7):
        for sg in involutions(n):
            for x in range(n):
                if sg[x] == x:
                    for g in product([0, 2, 7], repeat=min(n, 3)):
                        gg = list(g) + [1] * (n - len(g))
                        if gg[sg[x]] - gg[x] != 0:
                            return False
    return True


@theorem
def psi_equals_rho_phi_inverse_rho_is_a_type_error_and_needs_a_symmetric_orbit():
    """In the model Phi^-1 : E -> L, so rho Phi^-1 rho is the map L -> E ... equal to Phi, not Psi. The
    statement 'Psi = rho Phi^-1 rho' of the task is therefore ill-typed (Psi : E -> L). The nearest
    well-typed statement is Psi rho = tau = sigma, i.e. P = sigma^2 = id: every orbit is periodic of
    period one return. Check: the model has pairs (sigma, tau) with tau != sigma, so it is not implied by
    reversibility (md section 2)."""
    invs = involutions(4)
    exists_different = any(sg != ta for sg in invs for ta in invs)
    # and when tau = sigma, P is the identity
    all_identity = all(compose(sg, sg) == tuple(range(4)) for sg in invs)
    return exists_different and all_identity


@theorem
def reversibility_alone_gives_no_better_than_linear_drift_bound():
    """In the model: a reversible P = tau sigma on a line of points can drift. Take the integers
    -N..N with sigma(k) = -k and tau(k) = 1 - k (both involutions, as maps of Z). Then P(k) = tau(sigma k)
    = 1 + k: a pure translation, so the observable g(k) = k changes by exactly 1 each return, with the
    same sign every time. Reversibility holds (P^-1 = sigma P sigma), and the sum of n changes is n
    (md section 5). This is a model of the maps, not of the three-body flow."""
    for k in range(-10, 11):
        sg = -k
        ta = 1 - sg
        if ta != 1 + k:  # P(k) = tau(sigma(k)) = 1 + k
            return False
        # P^-1 = sigma P sigma: sigma(P(sigma k)) = -(1 - k) = k - 1
        if -(1 + (-k)) != k - 1:
            return False
    return True


# ------------------------------------------- round 2: leading order, many trips, the pendulum (md 8-10)


class Poly:
    """Polynomials in one variable t with Fraction coefficients (exact)."""

    def __init__(self, c):
        c = [Fraction(x) for x in c]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    def __sub__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        return self + o * (-1)

    def __mul__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        out = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, x in enumerate(self.c):
            for j, y in enumerate(o.c):
                out[i + j] += x * y
        return Poly(out)

    def d(self):
        return Poly([i * self.c[i] for i in range(1, len(self.c))] or [0])

    def __eq__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        return self.c == o.c


def trig_mean(m, n):
    """Exact mean over one turn of cos(E)^m sin(E)^n: (m-1)!!(n-1)!!/(m+n)!! if both even, else 0."""
    if m % 2 or n % 2:
        return Fraction(0)

    def dfact(k):
        r = 1
        while k > 1:
            r *= k
            k -= 2
        return r

    return Fraction(dfact(m - 1) * dfact(n - 1), dfact(m + n))


def kepler_mean(coeffs, e):
    """Time mean over a Kepler orbit of sum c[m][n] cos^m E sin^n E, with dt proportional to
    (1 - e cos E) dE (Kepler's equation). coeffs: dict (m, n) -> c."""
    tot = Fraction(0)
    for (m, n), c in coeffs.items():
        tot += c * (trig_mean(m, n) - e * trig_mean(m + 1, n))
    return tot


@theorem
def kepler_time_means_of_the_quadratic_moments():
    """For the Kepler ellipse with pericentre on the x axis, x = a(cos E - e), y = b sin E,
    b^2 = a^2 (1 - e^2): <x^2> = a^2 (1 + 4 e^2)/2, <y^2> = a^2 (1 - e^2)/2, <x y> = 0 (md section 8).
    Exact for a = 1 and e in {0, 1/5, 1/3, 1/2, 3/5, 4/5, 9/10}. The mean of a trig polynomial is its
    constant term, so each check is the exact identity at that e; the formulas are polynomials of degree
    2 in e and are fixed by 3 values, so 7 values check them for every e (hand join: a polynomial
    of degree at most 3 in e, here, that vanishes at 7 points is zero)."""
    for e in [Fraction(0), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5), Fraction(9, 10)]:
        b2 = 1 - e * e
        # x^2 = cos^2 - 2 e cos + e^2
        x2 = kepler_mean({(2, 0): 1, (1, 0): -2 * e, (0, 0): e * e}, e)
        # y^2 = b^2 sin^2
        y2 = kepler_mean({(0, 2): b2}, e)
        # x y = b (cos sin - e sin): odd in sin, mean 0
        xy = kepler_mean({(1, 1): 1, (0, 1): -e}, e)
        if x2 != (1 + 4 * e * e) / 2 or y2 != (1 - e * e) / 2 or xy != 0:
            return False
    return True


def unit(t):
    """Rational point of the unit circle: (cos psi, sin psi) with t = tan(psi/2)."""
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)


@theorem
def planar_averaged_tide_is_even_in_psi_and_its_slope_is_the_leaf_rate():
    """N = cos(psi) P + sin(psi) Q. Then 3 <(q.N)^2> - <r^2> = a^2 (1/2 + (3/4) e^2 (1 + 5 cos 2 psi)),
    which is even in psi (md section 8). With <U> = -(mu/(2R^3)) (3<(q.N)^2> - <r^2>) and
    ds/dt = d<U>/d psi (psi = theta_N - g, so d/dg = -d/dpsi), the rate is
    (15/2) mu a^2 e^2 (P.N)(Q.N)/R^3, the rate of the reentry leaf, Theorem B.
    Checks: the identity on rational points of the circle; the derivative as an exact identity of
    polynomials in t = tan(psi/2), with dpsi/dt = 2/(1+t^2)."""
    for e in [Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)]:
        for t in [Fraction(k, 7) for k in range(-20, 21)]:
            c, s = unit(t)
            qN2 = ((1 + 4 * e * e) * c * c + (1 - e * e) * s * s) / 2
            r2 = 1 + Fraction(3, 2) * e * e
            lhs = 3 * qN2 - r2
            rhs = Fraction(1, 2) + Fraction(3, 4) * e * e * (1 + 5 * (c * c - s * s))
            c2, s2 = unit(-t)
            qN2m = ((1 + 4 * e * e) * c2 * c2 + (1 - e * e) * s2 * s2) / 2
            if lhs != rhs or 3 * qN2m - r2 != lhs:
                return False
    # derivative: write W(t) = (3/4)(1 + 5 (c^2 - s^2)) with c = (1-t^2)/D, s = 2t/D, D = 1+t^2.
    # c^2 - s^2 = A/D^2, A = (1-t^2)^2 - 4t^2. d/dpsi = (D/2) d/dt.
    # Claim: (D/2) d/dt (A/D^2) = -4 c s = -8 t (1-t^2)/D^2, i.e. D (A' D - 2 A D') = -16 t (1 - t^2) D,
    # i.e. A' D - 2 A D' = -16 t (1 - t^2).
    t = Poly([0, 1])
    D = Poly([1, 0, 1])
    one_m = Poly([1, 0, -1])
    A = one_m * one_m - t * t * 4
    if not (A.d() * D - A * D.d() * 2 == t * one_m * (-16)):
        return False
    # so d<U>/dpsi = -(mu a^2/(2R^3)) (3/4) e^2 5 (-4 c s) = (15/2) mu a^2 e^2 c s / R^3
    return Fraction(1, 2) * Fraction(3, 4) * 5 * 4 == Fraction(15, 2)


@theorem
def planar_frozen_axis_flow_has_no_equilibrium_with_0_lt_e_lt_1():
    """The frozen-axis planar flow (md section 9): ds/dtau = 15 e^2 sin 2psi (times kappa),
    dpsi/dtau proportional to s (1 + 5 cos 2psi). An equilibrium with 0 < e < 1 (so s != 0) needs
    sin 2psi = 0 and 1 + 5 cos 2psi = 0, i.e. cos 2psi in {1, -1} and cos 2psi = -1/5. Impossible.
    Also on a level F = e^2 (1 + 5 cos 2psi) with -4 < F < 6, the point where e = 1 has
    cos 2psi* = (F - 1)/5, strictly inside (-1, 1), so sin 2psi* != 0 there and s crosses 0 with
    nonzero speed. (F - 1)/5 is increasing in F, so the endpoint values -1 at F = -4 and 1 at F = 6
    give the strict bound for every F in between.)"""
    no_eq = all(cv != Fraction(-1, 5) for cv in (Fraction(1), Fraction(-1)))
    ends = (Fraction(-4) - 1) / 5 == -1 and (Fraction(6) - 1) / 5 == 1
    # the range of F for 0 < e < 1: e^2 (1 + 5 cos 2psi) lies in (-4, 6)
    rng = (1 + 5 * Fraction(-1)) == -4 and (1 + 5 * Fraction(1)) == 6
    return no_eq and ends and rng


def wall(Y, Yp):
    return Y, mul(-1, Yp)


def radial_mirror(Y, Yp):
    """Y' -> Y' - 2 (Y'.n) n with n = Y/|Y|, written without the root: Y' - 2 (Y'.Y) Y/|Y|^2."""
    k = 2 * dot(Yp, Y) / dot(Y, Y)
    return Y, sub(Yp, mul(k, Y))


@theorem
def wall_and_radial_mirror_are_reversible_compact_phases():
    """Two model compact phases Psi : E -> L acting on the third body only (md section 9):
    the wall (Y' -> -Y') and the radial mirror (radial part of Y' flipped). Both are involutions and
    satisfy rho Psi rho = Psi = Psi^-1 for every reflection M, so both satisfy every hypothesis of
    part (a). The radial mirror keeps |Y'| and Y x Y' (so energy and total angular momentum); the wall
    keeps |Y'| and flips Y x Y'. Exact on rational vectors."""
    vecs = [([3, 4], [Fraction(-1, 2), Fraction(1, 3)]), ([5, -12], [Fraction(2, 7), Fraction(-1, 5)]), ([1, 1], [Fraction(-3, 4), 2])]
    for Y, Yp in vecs:
        for P in (wall, radial_mirror):
            Y1, Yp1 = P(Y, Yp)
            if list(P(Y1, Yp1)) != [Y, Yp]:
                return False
            for M in REFLECTIONS:
                # rho on the third body: (Y, Y') -> (M Y, -M Y')
                rY, rYp = mat(M, Y), mul(-1, mat(M, Yp))
                aY, aYp = P(rY, rYp)
                bY, bYp = mat(M, aY), mul(-1, mat(M, aYp))
                if [bY, bYp] != [Y1, Yp1]:
                    return False
        Yr, Ypr = radial_mirror(Y, Yp)
        if dot(Ypr, Ypr) != dot(Yp, Yp) or cr(Yr, Ypr) != cr(Y, Yp):
            return False
        Yw, Ypw = wall(Y, Yp)
        if cr(Yw, Ypw) != -cr(Y, Yp):
            return False
    return True


@theorem
def pendulum_first_integral():
    """Reduced trip-to-trip model with the radial mirror (md section 10), n the trip count:
    ds/dn = K e(s)^2 sin 2psi,  dpsi/dn = B h(s),  h(s) = (J - mu_in s)/mu_out,  e(s)^2 = 1 - s^2/(kappa a).
    E = (B/K) H(s) + cos(2 psi)/2 with H' = h/e^2 is constant: dE/dn = (B/K)(h/e^2) K e^2 sin 2psi
    + (1/2)(-2 sin 2psi) B h = 0. Checked as an exact identity at rational points, with sin 2psi and
    cos 2psi from rational points of the circle (the identity is linear in sin 2psi)."""
    for K in (Fraction(1, 40), Fraction(3, 7)):
        for B in (Fraction(1, 5), Fraction(2, 3)):
            for s in (Fraction(1, 2), Fraction(9, 10), Fraction(6, 5)):
                for t in (Fraction(1, 3), Fraction(-2, 5), Fraction(3)):
                    c2, s2 = unit(t)
                    J, mi, mo, ka = Fraction(3, 5), Fraction(1, 2), Fraction(2, 3), Fraction(2)
                    h = (J - mi * s) / mo
                    e2 = 1 - s * s / ka
                    ds = K * e2 * s2
                    dpsi = B * h
                    dE = (B / K) * (h / e2) * ds + Fraction(1, 2) * (-2 * s2) * dpsi
                    if dE != 0:
                        return False
    return True


@theorem
def pendulum_amplitude_and_period_scale_as_S_minus_half_and_S():
    """Small-spin-change form (e frozen): dpsi/dn = B h, dh/dn = -D sin 2psi, D = (mu_in/mu_out) K e^2.
    Energy B h^2/2 - (D/2) cos 2psi. From h = 0 at psi0: h_max^2 = (D/B)(1 - cos 2 psi0) = 2 (D/B) sin^2 psi0,
    and the linear frequency is sqrt(2 B D). With K ~ S^-3/2 (the leaf's L) and B ~ S^-1/2 (the leg turning
    angle, leg leaf C1): h_max ~ S^((-3/2 + 1/2)/2) = S^-1/2 and the period ~ S^((3/2 + 1/2)/2) = S^1.
    Checks the energy identity on rational points and the exponent arithmetic."""
    for B in (Fraction(1, 5), Fraction(3)):
        for D in (Fraction(1, 100), Fraction(2, 9)):
            for t in (Fraction(1, 2), Fraction(-3, 4)):
                c2, s2 = unit(t)
                h = Fraction(5, 11)
                dE = B * h * (-D * s2) + (D / 2) * (2 * s2) * (B * h)
                if dE != 0:
                    return False
    kK, kB = Fraction(-3, 2), Fraction(-1, 2)
    return (kK - kB) / 2 == Fraction(-1, 2) and -(kK + kB) / 2 == 1


# ------------------------------------------------------------------ the unshown steps


@theorem
def flow_level_reversal_of_trips_and_compact_phases():
    """Phi^-1 = rho Phi rho and Psi^-1 = rho Psi rho for the true flow, with the domains and the
    first-return conventions of md section 2. Needs: the three-body field is smooth along the segment
    (no collision), crossings of R = S in the segment are transversal, and rho L = E."""
    return sorry(
        "the reversal of the first-return segments for the true flow: transversal crossings, "
        "no collision, and that the first outward crossing after a reentry corresponds to the last "
        "inward crossing before the reversed launch"
    )


@theorem
def symmetric_trips_exist_in_the_radial_family():
    """A trip with Phi x = rho x needs the midpoint state to be rho-fixed: the pair at an apsis on the
    mirror line when the third body is at its turning point. md section 4 counts the conditions
    and does not show a solution."""
    return sorry("existence of at least one symmetric trip with S as large as wanted; a two-parameter shooting count")


@theorem
def section_average_of_the_drift_is_zero():
    """Liouville average of D over a sigma-invariant finite-measure set of launches is zero, if sigma
    preserves the flux measure (md section 5). Not used for any claim about a single orbit."""
    return sorry("sigma preserves the flux measure on the launch section; a hand argument about Liouville measure")


@theorem
def non_radial_leading_coefficient():
    """Delta s = (15/2) mu a^2 e^2 (P.N0)(Q.N0) L (1 + O(S^-1/2)) for launches with Y x Y' not zero but
    bounded by H_B. The leaf proves the radial family only (md section 6)."""
    return sorry("extend step 3 of Theorem B of the reentry leaf to launches with h nonzero")


@theorem
def next_order_remainder_when_the_quadrupole_coefficient_vanishes():
    """If (P.N0)(Q.N0) e0 = 0 then Delta s = O(S^-5/2) in general, O(S^-3) for equal masses, with an
    O(S^-3) boundary term that is not zero in general (md section 6). The octupole term is not computed."""
    return sorry("the octupole averaged rate and the boundary term wG of the averaging lemma")


@theorem
def frozen_axis_trip_map_is_the_secular_flow():
    """Equal masses: with the axis N carried unchanged from trip to trip (the wall), the slow part of
    the trip map is the time-K flow of the planar averaged tide, up to O(S^-3) per trip, uniformly
    for e <= e_max < 1 (md section 9). This is (C3)-(C4) of r2-g2-m1-leg-is-secular-flow, not shown there."""
    return sorry("second-order averaging of the leg map with explicit constants, uniform up to e_max < 1")


@theorem
def no_periodic_orbit_in_the_open_strip():
    """A periodic orbit of the frozen-axis planar flow in 0 < e < 1 would either bound a disc (and enclose an
    equilibrium, none exists) or go round the psi circle (impossible on a level F != 0, since 1 + 5 cos 2psi
    changes sign). Poincare-Bendixson on the cylinder then sends every orbit to e = 1 (md section 9)."""
    return sorry("Poincare-Bendixson on the cylinder and the index of a disc-bounding orbit (textbook, recalled, not read)")


@theorem
def compact_phase_is_a_radial_mirror_up_to_small_errors():
    """The real compact phase (node S2) acts on (s, h, psi) as the radial mirror does, up to errors whose sum
    over S trips is o(S^-1/2) in s and o(1) in psi (md section 10). Not shown; this is where the real flow differs."""
    return sorry("the compact phase transports the outer axis and keeps the pair's spin and apse, to small error")


@theorem
def pendulum_reduction_error_over_S_trips():
    """Replacing the trip map by the time-one map of the pendulum (md section 10) costs, per trip, O(S^-2)
    in s and O(S^-3/2) in psi (the neglected apse precession); over the period of order S trips the
    errors are O(S^-1) and O(S^-1/2). A Gronwall bound on the pendulum near its separatrix is not given."""
    return sorry("Gronwall bound for the pendulum reduction over a period, away from the separatrix")


@theorem
def verdict():
    """What is proved: the exact reversibility algebra and the exact antisymmetry of the drifts. What is
    not: that the effective per-trip drift is smaller than S^-3/2 (it is not, in general)."""
    return (
        acceleration_commutes_with_every_reflection()
        and orientation_keeping_reversal_fixes_every_pair_element_and_maps_A_by_M()
        and mirror_of_the_leaf_orientation_constant()
        and reversible_trip_maps_are_products_of_two_involutions()
        and odd_drift_under_the_orbit_reversal()
        and a_symmetric_trip_has_no_drift_and_period_two()
        and psi_equals_rho_phi_inverse_rho_is_a_type_error_and_needs_a_symmetric_orbit()
        and reversibility_alone_gives_no_better_than_linear_drift_bound()
        and flow_level_reversal_of_trips_and_compact_phases()
        and symmetric_trips_exist_in_the_radial_family()
        and section_average_of_the_drift_is_zero()
        and non_radial_leading_coefficient()
        and next_order_remainder_when_the_quadrupole_coefficient_vanishes()
        and kepler_time_means_of_the_quadratic_moments()
        and planar_averaged_tide_is_even_in_psi_and_its_slope_is_the_leaf_rate()
        and planar_frozen_axis_flow_has_no_equilibrium_with_0_lt_e_lt_1()
        and wall_and_radial_mirror_are_reversible_compact_phases()
        and pendulum_first_integral()
        and pendulum_amplitude_and_period_scale_as_S_minus_half_and_S()
        and frozen_axis_trip_map_is_the_secular_flow()
        and no_periodic_orbit_in_the_open_strip()
        and compact_phase_is_a_radial_mirror_up_to_small_errors()
        and pendulum_reduction_error_over_S_trips()
    )
