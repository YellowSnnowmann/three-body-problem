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
No float is used. The float run of the md is evidence only and is not checked here.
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
    )
