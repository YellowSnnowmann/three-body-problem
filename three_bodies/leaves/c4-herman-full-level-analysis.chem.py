"""Leaf c4-herman-full-level-analysis: exact checks of the 3-4-5 example start.

Companion to `c4-herman-full-level-analysis.md`. It tests the example route of
`c4-herman-full-level-search.md` section 4.2 against the exact c4 question.

What is checked here, exactly (Fraction arithmetic, no float):

1. The planar equal-mass lifted field conserves the energy H and the angular momentum J.
   These are polynomial identities, checked on the full 15-variable lift (q, v, s), not on a
   sample: D(H) = 0 and D(J) = 0 as polynomials.
2. An explicit lifted-rational start: the 3-4-5 triangle, centre of mass at 0, momentum 0,
   rational positions and velocities, and rational s_ij = 1/r_ij (here 1/3, 1/4, 1/5).
3. Its conserved quantities E0 = H(x0), J0 = J(x0) are rational, E0 < 0, J0 != 0, and
   E0 J0^2 is neither of the equal-mass relative-equilibrium values -9/2 (Lagrange) and
   -25/4 (Euler).
4. The start satisfies the whole level: the three lift equations s_ij^2 |q_i - q_j|^2 = 1, the
   energy, the angular momentum, centre of mass 0 and momentum 0.
5. The gradients of those nine equations at x0 have rank 9 in the 15-dimensional lift, so the
   level M_full(c0) is smooth of dimension 6 at x0 (no collision: s finite forces r != 0).
6. The start is off every known invariant stratum of `c4-t3-s2-l4`: not collinear, not isosceles
   for any pair (equal masses), not Lagrange, not Euler. The tests are the exact membership
   tests of that leaf, evaluated at x0.

What is NOT checked (and cannot be, by a program of this kind): the density statement
V_x0 = M_full(c0). It asks whether the orbit lies on any unknown invariant algebraic subvariety,
which is Chenciner's Problem 3 / O_3b. The program only removes the known strata as obstructions.

Joins by reading (no program checks these):
- J1. The planar equal-mass relative-equilibrium critical values are E J^2 = -9/2 (Lagrange,
  equilateral) and E J^2 = -25/4 (Euler, symmetric collinear). Derived from E J^2 = -U^2 I / 2
  at a central configuration; Lagrange classification is quoted.
- J2. The known invariant strata of the lifted planar equal-mass field are the planar, collinear,
  isosceles (three pairs), Lagrange and Euler strata of `c4-t3-s2-l4`. That list is not claimed
  complete (its own section 10).
- J3. Only the sheet s > 0 is physical (`c4-t3-s2-l4` Correction 2). The start has s > 0.
- J4. The polynomial lift level uses s_ij^2 |q_i - q_j|^2 = 1, not s_ij r_ij = 1: the latter is
  not polynomial in q. The physical sheet s_ij = 1/r_ij > 0 is not an algebraic set, and the
  Zariski closure of a physical orbit lies in the polynomial level. The honest density target is
  the irreducible component of that polynomial level through x0. Irreducibility is not checked
  here; if the level were reducible over R, no orbit could be Zariski dense in all of it.
"""

from fractions import Fraction as Rat

from chemlean import *

# --- exact sparse polynomials in 15 variables -------------------------------------------------
#
# 0..5   places  q1x q1y q2x q2y q3x q3y
# 6..11  velocities v1x v1y v2x v2y v3x v3y
# 12..14 inverse distances s12 s13 s23

NV = 15
QX = (0, 2, 4)
QY = (1, 3, 5)
VX = (6, 8, 10)
VY = (7, 9, 11)
S = (12, 13, 14)
PAIRS = ((0, 1, 12), (0, 2, 13), (1, 2, 14))


def const(c):
    c = Rat(c)
    return {(0,) * NV: c} if c != 0 else {}


def var(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): Rat(1)}


def padd(a, b, c=1):
    r = dict(a)
    for m, v in b.items():
        r[m] = r.get(m, 0) + c * v
        if r[m] == 0:
            del r[m]
    return r


def pmul(a, b):
    r = {}
    for m1, v1 in a.items():
        for m2, v2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2, strict=False))
            r[m] = r.get(m, 0) + v1 * v2
    return {m: v for m, v in r.items() if v != 0}


def pmuls(*ps):
    r = ps[0]
    for p in ps[1:]:
        r = pmul(r, p)
    return r


def ppow(a, k):
    r = const(1)
    for _ in range(k):
        r = pmul(r, a)
    return r


def pscale(a, c):
    c = Rat(c)
    return {m: v * c for m, v in a.items() if v * c != 0}


def pdiff(a, i):
    r = {}
    for m, v in a.items():
        if m[i] == 0:
            continue
        m2 = list(m)
        m2[i] -= 1
        r = padd(r, {tuple(m2): v * m[i]})
    return r


def peval(p, vals):
    total = Rat(0)
    for m, c in p.items():
        t = c
        for i, e in enumerate(m):
            if e:
                t *= vals[i] ** e
        total += t
    return total


# --- the planar equal-mass lifted field --------------------------------------------------------


def build_field():
    """The 15 components of D in the lift, with masses 1 and G = 1."""
    f = [None] * NV
    for i in range(3):
        f[QX[i]] = var(VX[i])
        f[QY[i]] = var(VY[i])
        f[VX[i]] = const(0)
        f[VY[i]] = const(0)
    for k in S:
        f[k] = const(0)
    for i, j, k in PAIRS:
        s3 = ppow(var(k), 3)
        for d in range(2):  # two spatial dimensions
            qi = QX[i] if d == 0 else QY[i]
            qj = QX[j] if d == 0 else QY[j]
            vi = VX[i] if d == 0 else VY[i]
            vj = VX[j] if d == 0 else VY[j]
            acc_i = pmul(s3, padd(var(qj), var(qi), -1))  # s^3 (q_j - q_i)
            acc_j = pmul(s3, padd(var(qi), var(qj), -1))  # s^3 (q_i - q_j)
            f[vi] = padd(f[vi], acc_i)
            f[vj] = padd(f[vj], acc_j)
            # s_k' = -s_k^3 (q_i - q_j) . (v_i - v_j)
            term = pmul(s3, padd(var(qi), var(qj), -1))
            term = pmul(term, padd(var(vi), var(vj), -1))
            f[k] = padd(f[k], term, -1)
    return f


def lie(field, p):
    r = {}
    for i in range(NV):
        if field[i]:
            r = padd(r, pmul(field[i], pdiff(p, i)))
    return r


def energy():
    h = const(0)
    for i in range(3):
        h = padd(h, pscale(ppow(var(VX[i]), 2), Rat(1, 2)))
        h = padd(h, pscale(ppow(var(VY[i]), 2), Rat(1, 2)))
    for k in S:
        h = padd(h, var(k), -1)
    return h


def angular_momentum():
    j = const(0)
    for i in range(3):
        j = padd(j, pmul(var(QX[i]), var(VY[i])))
        j = padd(j, pmul(var(QY[i]), var(VX[i])), -1)
    return j


FIELD = build_field()
HAM = energy()
ANG = angular_momentum()


@theorem
def the_lifted_field_conserves_the_energy():
    """D(H) = 0 as a polynomial identity on the 15-variable lift."""
    return lie(FIELD, HAM) == {}


@theorem
def the_lifted_field_conserves_the_angular_momentum():
    """D(J) = 0 as a polynomial identity on the 15-variable lift."""
    return lie(FIELD, ANG) == {}


# --- the explicit 3-4-5 start -----------------------------------------------------------------

Q1 = (Rat(-1), Rat(-4, 3))
Q2 = (Rat(2), Rat(-4, 3))
Q3 = (Rat(-1), Rat(8, 3))
V1 = (Rat(1, 10), Rat(1, 7))
V2 = (Rat(1, 11), Rat(-1, 13))
V3 = (-(V1[0] + V2[0]), -(V1[1] + V2[1]))  # momentum 0 by construction

X0 = [
    Q1[0],
    Q1[1],
    Q2[0],
    Q2[1],
    Q3[0],
    Q3[1],
    V1[0],
    V1[1],
    V2[0],
    V2[1],
    V3[0],
    V3[1],
    Rat(1, 3),
    Rat(1, 4),
    Rat(1, 5),
]  # s12, s13, s23


def sqdist(i, j):
    return (X0[QX[i]] - X0[QX[j]]) ** 2 + (X0[QY[i]] - X0[QY[j]]) ** 2


@theorem
def the_start_is_lifted_rational_on_the_distance_sheets():
    """Distances are 3, 4, 5; s_ij = 1/r_ij is rational; s_ij^2 r_ij^2 = 1; s_ij > 0."""
    return (
        sqdist(0, 1) == 9
        and sqdist(0, 2) == 16
        and sqdist(1, 2) == 25
        and all(X0[k] > 0 for k in S)
        and all(X0[k] ** 2 * sqdist(i, j) == 1 for i, j, k in PAIRS)
    )


@theorem
def the_start_has_centre_of_mass_at_rest_at_zero():
    return (
        Q1[0] + Q2[0] + Q3[0] == 0
        and Q1[1] + Q2[1] + Q3[1] == 0
        and V1[0] + V2[0] + V3[0] == 0
        and V1[1] + V2[1] + V3[1] == 0
    )


ENERGY0 = peval(HAM, X0)
MOMENTUM0 = peval(ANG, X0)
CRIT_LAGRANGE = Rat(-9, 2)
CRIT_EULER = Rat(-25, 4)


@theorem
def the_start_has_negative_energy_and_nonzero_angular_momentum():
    return (
        ENERGY0 < 0 and MOMENTUM0 != 0 and ENERGY0 * MOMENTUM0**2 not in (CRIT_LAGRANGE, CRIT_EULER)
    )


@theorem
def the_start_lies_on_the_whole_level():
    """All nine level equations vanish at x0: lift (3), energy, J, COM (2), momentum (2)."""
    lift = all(X0[k] ** 2 * sqdist(i, j) == 1 for i, j, k in PAIRS)
    com = Q1[0] + Q2[0] + Q3[0] == 0 and Q1[1] + Q2[1] + Q3[1] == 0
    mom = V1[0] + V2[0] + V3[0] == 0 and V1[1] + V2[1] + V3[1] == 0
    return lift and com and mom and peval(HAM, X0) == ENERGY0 and peval(ANG, X0) == MOMENTUM0


# --- the nine level equations and their rank at x0 ---------------------------------------------


def level_gradients():
    """Gradients at x0 of the nine equations defining M_full(c0) near x0."""
    gs = []

    def grad(p):
        return [peval(pdiff(p, i), X0) for i in range(NV)]

    gs.append(grad(padd(padd(var(QX[0]), var(QX[1])), var(QX[2]))))  # COM x
    gs.append(grad(padd(padd(var(QY[0]), var(QY[1])), var(QY[2]))))  # COM y
    gs.append(grad(padd(padd(var(VX[0]), var(VX[1])), var(VX[2]))))  # P x
    gs.append(grad(padd(padd(var(VY[0]), var(VY[1])), var(VY[2]))))  # P y
    gs.append(grad(HAM))
    gs.append(grad(ANG))
    for i, j, k in PAIRS:
        dx = padd(var(QX[i]), var(QX[j]), -1)
        dy = padd(var(QY[i]), var(QY[j]), -1)
        d = padd(pmul(ppow(var(k), 2), padd(ppow(dx, 2), ppow(dy, 2))), const(-1))
        gs.append(grad(d))
    return gs


def rank(rows):
    m = [list(map(Rat, row)) for row in rows]
    r = 0
    ncols = len(m[0])
    for c in range(ncols):
        piv = None
        for i in range(r, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r], strict=False)]
        r += 1
    return r


RANK = rank(level_gradients())


@theorem
def the_whole_level_is_smooth_at_the_start():
    """Rank 9 in 15 variables: M_full(c0) is a smooth 6-manifold at x0. No collision (s finite)."""
    return RANK == 9


# --- off the known invariant strata (exact tests of c4-t3-s2-l4 section 7) ----------------------


def cross2(u, w):
    return u[0] * w[1] - u[1] * w[0]


def dot2(u, w):
    return u[0] * w[0] + u[1] * w[1]


A_REL = (Q2[0] - Q1[0], Q2[1] - Q1[1])
B_REL = (Q3[0] - Q1[0], Q3[1] - Q1[1])
VA_REL = (V2[0] - V1[0], V2[1] - V1[1])
VB_REL = (V3[0] - V1[0], V3[1] - V1[1])


def start_off_collinear():
    """Not collinear: a x b = 12 != 0."""
    return cross2(A_REL, B_REL) != 0


@theorem
def the_start_is_off_the_collinear_stratum():
    return start_off_collinear()


def isosceles_test(i, j, k, s_ij, s_ik, s_jk):
    q = (Q1, Q2, Q3)
    v = (V1, V2, V3)
    d = (q[i][0] - q[j][0], q[i][1] - q[j][1])
    mid_q = ((q[i][0] + q[j][0]) / 2, (q[i][1] + q[j][1]) / 2)
    r = (q[k][0] - mid_q[0], q[k][1] - mid_q[1])
    P = (v[i][0] - v[j][0], v[i][1] - v[j][1])
    mid_v = ((v[i][0] + v[j][0]) / 2, (v[i][1] + v[j][1]) / 2)
    V = (v[k][0] - mid_v[0], v[k][1] - mid_v[1])
    return (
        dot2(d, r) == 0
        and dot2(P, r) == 0
        and dot2(d, V) == 0
        and dot2(P, V) == 0
        and cross2(r, V) == 0
        and s_ik == s_jk
    )


def start_off_isosceles():
    return not (
        isosceles_test(0, 1, 2, X0[12], X0[13], X0[14])
        or isosceles_test(0, 2, 1, X0[13], X0[12], X0[14])
        or isosceles_test(1, 2, 0, X0[14], X0[12], X0[13])
    )


@theorem
def the_start_is_off_every_isosceles_stratum():
    return start_off_isosceles()


def gram_data():
    A = dot2(A_REL, A_REL)
    B = dot2(B_REL, B_REL)
    C = dot2(A_REL, B_REL)
    p = dot2(A_REL, VA_REL)
    q = dot2(A_REL, VB_REL)
    r = dot2(B_REL, VA_REL)
    u = dot2(B_REL, VB_REL)
    X = dot2(VA_REL, VA_REL)
    Y = dot2(VA_REL, VB_REL)
    Z = dot2(VB_REL, VB_REL)
    return A, B, C, p, q, r, u, X, Y, Z


def start_off_lagrange():
    A, B, C, p, q, r, u, X, Y, Z = gram_data()
    return not (
        B == A
        and C == A / 2
        and u == p
        and q + r == p
        and Z == X
        and Y == X / 2
        and 3 * p * p + (q - r) ** 2 == 3 * A * X
    )


@theorem
def the_start_is_off_the_lagrange_stratum():
    return start_off_lagrange()


def start_off_euler():
    """Euler needs collinear places (a x b = 0) and vb = k va; a x b != 0 already fails."""
    if cross2(A_REL, B_REL) != 0:
        return True
    k = dot2(A_REL, B_REL) / dot2(A_REL, A_REL)
    return (k * VA_REL[0], k * VA_REL[1]) != VB_REL


@theorem
def the_start_is_off_the_euler_stratum():
    return start_off_euler()


def start_off_all_known():
    return (
        start_off_collinear()
        and start_off_isosceles()
        and start_off_lagrange()
        and start_off_euler()
    )


@theorem
def the_start_is_off_all_known_strata():
    return start_off_all_known()


# Prints:
#
#     E0 = -111318551/150300150
#     J0 = 381/715
#     E0 * J0^2 = -5386370727237/25612398061250
#     rank of the nine level equations at x0 = 9
#     off all known strata = True
#
@main
def report():
    print("E0 =", ENERGY0)
    print("J0 =", MOMENTUM0)
    print("E0 * J0^2 =", ENERGY0 * MOMENTUM0**2)
    print("rank of the nine level equations at x0 =", RANK)
    print("off all known strata =", start_off_all_known())
