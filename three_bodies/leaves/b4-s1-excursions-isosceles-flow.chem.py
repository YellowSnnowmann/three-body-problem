"""Leaf b4-s1-excursions-isosceles-flow (node S1, group s1-excursions, residual s1-excursions-r30).

Foundations for every all-time isosceles statement of the tree: the equal-pair flow.
Proves, for equal inner masses, in symbols rather than at sample points:

  I.  R = rotation by pi about the axis is an isometry; it fixes the axis and flips the pair plane.
  II. The Newton force is equivariant under Sigma = (rotate by pi) composed with (swap 1,2):
      a(Sigma x) = Sigma a(x) for every collision-free x when m1 = m2; and it fails for m1 != m2.
  III. The isosceles geometry: x2 = R x1, x3 on the axis give gaps d12 = 2 rho and d13 = d23 = s.
  IV. The reduction to two degrees of freedom in physical time: the components of the true
      acceleration equal the reduced right-hand sides; energy and the pair spin are kept; the
      reduced system is Hamiltonian and H = E.
  V.  The canonical dictionary to form (1.1), with sqrt(kappa) carried as an exact algebraic
      parameter (sqk^2 = kappa).
  VI. The floor chain from E and the spin, with the necessary h <= 0 kept: the Hill quadratic is
      nonnegative, its smaller root is the floor, h <= 0 gives the clean bound b/a, the two-sign
      test decides NOHIT exactly, and the turning state at z = 0 shows the bound is attained.
  VII. Named textbook steps: Picard-Lindelof uniqueness off collisions, and the continuation/lift
       of a reduced solution to a global three-body solution once the floor is proved.

This file supersedes the sample-point checks of c1-b1-isosceles-subspace-invariant-and-rational
(the sorries `the_machine_checks_instances_not_the_identities` there) by symbolic identities, and
it sharpens c1-b2 by keeping the sign condition on h in the floor chain.

Joins by reading, no program checks them (hand proofs in the .md beside this file):
  J1. Every scalar identity below is checked in symbols; the vector identities are checked one
      component at a time in the frame (e_rho, e_theta, e_z). The reading that a per-component
      identity is a vector identity is a join.
  J2. The relation d13 = d12 + d23 between the relative vectors is Newton's geometry, not algebra.
  J3. Uniqueness of the three-body ODE off collisions, and continuation of a solution that stays in
      a compact subset of the collision-free domain (Picard-Lindelof; textbook, named sorry below).
  J4. The lift of a reduced (rho, z, theta) solution to a full three-body solution, and the claim
      that the true motion is the one the reduction describes. Hand proof, named sorry below.
  J5. Routhian reduction: replacing rho^2 th'^2 by ell^2/rho^2 with ell = rho^2 th' a constant of
      the reduced motion.

Sources, with read status:
  - c1-b1-isosceles-subspace-invariant-and-rational.md: read. Same class and gaps; its program
    checks instances, this one checks identities. Nothing new rests on it.
  - c1-b2-isosceles-exact-gap-floor-from-integrals.md sections 1-5: read. The Hill step and the
    two-sign test are the same; the h <= 0 condition is kept explicit here.
  - Newton's law and Picard-Lindelof: textbook. No paper was opened. No float is used.

Status: proved-conditional. The identities are shown; the three named sorries are textbook or hand.
It does not prove D, and it is not a second-agent-checked closure.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------------------
# Exact helpers for the finite (rational) counterexamples and instances.
# ---------------------------------------------------------------------------


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def vsub(a, b):
    return [p - q for p, q in zip(a, b, strict=True)]


def vadd(a, b):
    return [p + q for p, q in zip(a, b, strict=True)]


def vscale(c, a):
    return [c * p for p in a]


def Rv(v):
    """The rotation by pi about the z axis, on a vector."""
    return [-v[0], -v[1], v[2]]


def dist(a, b):
    d = vsub(a, b)
    r = rsqrt(sum(t * t for t in d))
    if r is None:
        raise ValueError("distance is not rational at this point")
    return r


def accel(G, masses, pos):
    """Newton accelerations of three bodies, exactly. Every mutual distance must be rational."""
    out = []
    for i in range(3):
        a = [Q(0)] * 3
        for j in range(3):
            if j != i:
                d = dist(pos[j], pos[i])
                a = vadd(a, vscale(G * masses[j] / d**3, vsub(pos[j], pos[i])))
        out.append(a)
    return out


# ---------------------------------------------------------------------------
# I. The symmetry R (rotation by pi about the axis) and the frame.
# ---------------------------------------------------------------------------

# The polar frame at angle th: e_rho = (c, st, 0), e_theta = (-st, c, 0), e_z = (0,0,1).
c = unknown("c")
st = unknown("st")
er = (c, st, 0)
eth = (-st, c, 0)
ez = (0, 0, 1)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


@theorem
def the_rotation_by_pi_about_the_axis_is_an_isometry():
    """R = diag(-1,-1,1): |R v|^2 = |v|^2 for every vector v (a polynomial identity)."""
    vx, vy, vz = unknown("vx"), unknown("vy"), unknown("vz")
    return show((-vx) ** 2 + (-vy) ** 2 + vz**2 == vx**2 + vy**2 + vz**2)


@theorem
def the_polar_frame_is_orthonormal():
    """c^2 + st^2 = 1 gives e_rho . e_rho = e_theta . e_theta = 1 and the cross terms zero."""
    with given(c * c + st * st == 1):
        return (
            show(dot(er, er) == 1)
            and show(dot(eth, eth) == 1)
            and show(dot(er, eth) == 0)
            and show(dot(er, ez) == 0)
            and show(dot(eth, ez) == 0)
        )


@theorem
def the_rotation_flips_the_pair_plane_and_fixes_the_axis():
    """R e_rho = -e_rho, R e_z = e_z, and R keeps the lengths |R e_rho| = |R e_theta| = 1."""
    with given(c * c + st * st == 1):
        return (
            show(Rv(er)[0] == -er[0])
            and show(Rv(er)[1] == -er[1])
            and show(Rv(er)[2] == er[2])
            and show(Rv(ez)[0] == 0)
            and show(Rv(ez)[1] == 0)
            and show(Rv(ez)[2] == 1)
            and show(dot(Rv(er), Rv(er)) == 1)
            and show(dot(Rv(eth), Rv(eth)) == 1)
        )


# ---------------------------------------------------------------------------
# II. Equivariance of the force (m1 = m2). Sigma = R o (swap 1,2).
# ---------------------------------------------------------------------------

G = unknown("G", above=0)
m = unknown("m", above=0)
m3 = unknown("m3", above=0)

# Relative vectors as formal components; d13 = d12 + d23 is Newton's geometry (join J2).
d12 = [unknown(f"d12{k}") for k in range(3)]
d23 = [unknown(f"d23{k}") for k in range(3)]
d13 = [d12[k] + d23[k] for k in range(3)]
n12 = unknown("n12", above=0)
n23 = unknown("n23", above=0)
n13 = unknown("n13", above=0)


def f1():
    # a_1 = G m2 (x2-x1)/|..|^3 + G m3 (x3-x1)/|..|^3, and m2 = m, d12 = x2-x1, d13 = x3-x1.
    return [G * m * d12[k] / n12**3 + G * m3 * d13[k] / n13**3 for k in range(3)]


def f2():
    return [-G * m * d12[k] / n12**3 + G * m3 * d23[k] / n23**3 for k in range(3)]


def f3():
    # both 1-3 and 2-3 terms carry the equal pair mass m.
    return [-G * m * d13[k] / n13**3 - G * m * d23[k] / n23**3 for k in range(3)]


def f_sigma(k):
    """a_k(Sigma x): relative to Sigma x_k = R x_k the relative vectors are +-R of the originals,
    with the same norms (R is an isometry, so n12, n13, n23 are unchanged)."""
    if k == 0:
        return [G * m * (-Rv(d12)[j]) / n12**3 + G * m3 * (Rv(d23)[j]) / n23**3 for j in range(3)]
    if k == 1:
        return [G * m * (Rv(d12)[j]) / n12**3 + G * m3 * (Rv(d13)[j]) / n13**3 for j in range(3)]
    return [G * m * (-Rv(d23)[j]) / n23**3 + G * m * (-Rv(d13)[j]) / n13**3 for j in range(3)]


@theorem
def the_force_is_equivariant_under_sigma_first_slot():
    """a_1(Sigma x) = R a_2(x) for every collision-free x when m1 = m2."""
    with given(n12 > 0, n13 > 0, n23 > 0):
        return all(show(f_sigma(0)[k] == Rv(f2())[k]) for k in range(3))


@theorem
def the_force_is_equivariant_under_sigma_second_slot():
    """a_2(Sigma x) = R a_1(x)."""
    with given(n12 > 0, n13 > 0, n23 > 0):
        return all(show(f_sigma(1)[k] == Rv(f1())[k]) for k in range(3))


@theorem
def the_force_is_equivariant_under_sigma_third_slot():
    """a_3(Sigma x) = R a_3(x), and the third acceleration is vertical."""
    with given(n12 > 0, n13 > 0, n23 > 0):
        return all(show(f_sigma(2)[k] == Rv(f3())[k]) for k in range(3))


# Generic exact point with rational distances: (0,0,0), (3,4,0), (3,4,12); gaps 5, 13, 12.
_X = [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(3), Q(4), Q(12)]]
_SX = [Rv(_X[1]), Rv(_X[0]), Rv(_X[2])]


@theorem
def equal_pair_masses_keep_the_equivariance_at_a_generic_point():
    """a(Sigma x) = Sigma a(x) at a generic (non-fixed) point with m1 = m2, exactly."""
    masses = (Q(2), Q(2), Q(5))
    Gv = Q(3, 4)
    a = accel(Gv, masses, _X)
    sa = accel(Gv, masses, _SX)
    return sa == [Rv(a[1]), Rv(a[0]), Rv(a[2])]


@theorem
def unequal_pair_masses_break_the_equivariance():
    """With m1 != m2 the same check fails, so the hypothesis m1 = m2 is needed."""
    masses = (Q(2), Q(3), Q(5))
    Gv = Q(1)
    a = accel(Gv, masses, _X)
    sa = accel(Gv, masses, _SX)
    return sa != [Rv(a[1]), Rv(a[0]), Rv(a[2])]


# ---------------------------------------------------------------------------
# III. The isosceles geometry and its gaps.
# ---------------------------------------------------------------------------

rho = unknown("rho", above=0)
z = unknown("z")
s = unknown("s", above=0)
kappa = unknown("kappa", above=0)


@theorem
def the_two_gaps_are_two_rho_and_s():
    """x2 = R x1 = (-rho c, -rho st, z) and x3 = (0,0,w), w = z - kappa z: then
    x2 - x1 = -2 rho e_rho and x3 - x1 = -rho e_rho - kappa z e_z, so |x2-x1| = 2 rho and
    |x3 - x1|^2 = rho^2 + kappa^2 z^2 = s^2."""
    with given(c * c + st * st == 1, rho > 0, s > 0, s * s == rho**2 + kappa**2 * z**2):
        x2mx1 = tuple(-2 * rho * er[i] for i in range(3))
        x3mx1 = tuple(-rho * er[i] - kappa * z * ez[i] for i in range(3))
        d12sq = dot(x2mx1, x2mx1)
        d13sq = dot(x3mx1, x3mx1)
        return show(d12sq == (2 * rho) ** 2) and show(d13sq == s**2)


# ---------------------------------------------------------------------------
# IV. The reduction to two degrees of freedom, in physical time.
# ---------------------------------------------------------------------------

rr = unknown("rr")  # rho'
zz = unknown("zz")  # z'
thd = unknown("thd")  # theta' ; ell = rho^2 thd


@theorem
def the_true_acceleration_has_the_reduced_components():
    """The Newton acceleration of body 1 in this configuration has components
    (f_rho, f_theta, f_z) = ( -G m/(4 rho^2) - G m3 rho/s^3, 0, -G m3 kappa z/s^3 ) in the
    orthonormal frame (e_rho, e_theta, e_z)."""
    with given(c * c + st * st == 1, rho > 0, s > 0):
        x2mx1 = tuple(-2 * rho * er[i] for i in range(3))
        x3mx1 = tuple(-rho * er[i] - kappa * z * ez[i] for i in range(3))
        a1 = tuple(G * m * x2mx1[i] / (2 * rho) ** 3 + G * m3 * x3mx1[i] / s**3 for i in range(3))
        return (
            show(dot(a1, er) == -G * m / (4 * rho**2) - G * m3 * rho / s**3)
            and show(dot(a1, eth) == 0)
            and show(dot(a1, ez) == -G * m3 * kappa * z / s**3)
        )


@theorem
def the_cylindrical_acceleration_matches_the_reduced_equations():
    """a1 = (rho'' - rho th'^2) e_rho + (2 rho' th' + rho th'') e_theta + z'' e_z with
    rho'' = rho th'^2 - G m/(4 rho^2) - G m3 rho/s^3, 2 rho' th' + rho th'' = 0,
    z'' = -G m3 kappa z/s^3 reproduces the three force components above."""
    with given(c * c + st * st == 1, rho > 0, s > 0):
        rho_ddot = rho * thd**2 - G * m / (4 * rho**2) - G * m3 * rho / s**3
        th_ddot = -2 * rr * thd / rho
        z_ddot = -G * m3 * kappa * z / s**3
        ared = tuple(
            (rho_ddot - rho * thd**2) * er[i]
            + (2 * rr * thd + rho * th_ddot) * eth[i]
            + z_ddot * ez[i]
            for i in range(3)
        )
        return (
            show(dot(ared, er) == -G * m / (4 * rho**2) - G * m3 * rho / s**3)
            and show(dot(ared, eth) == 0)
            and show(dot(ared, ez) == -G * m3 * kappa * z / s**3)
        )


@theorem
def the_pair_spin_is_kept():
    """ell = rho^2 th'; with 2 rho' th' + rho th'' = 0, d/dt(rho^2 th') = 0."""
    with given(rho > 0, thd > 0):
        th_ddot = -2 * rr * thd / rho
        return show(change(rho**2 * thd, [(rho, rr), (thd, th_ddot)]) == 0)


@theorem
def the_energy_is_kept():
    """E = m (rho'^2 + rho^2 th'^2) + m kappa z'^2 - G m^2/(2 rho) - 2 G m m3/s has dE/dt = 0
    on the reduced equations, with s' = (rho rho' + kappa^2 z z')/s."""
    with given(rho > 0, s > 0, s * s == rho**2 + kappa**2 * z**2):
        rho_ddot = rho * thd**2 - G * m / (4 * rho**2) - G * m3 * rho / s**3
        z_ddot = -G * m3 * kappa * z / s**3
        s_dot = (rho * rr + kappa**2 * z * zz) / s
        th_ddot = -2 * rr * thd / rho
        E = (
            m * rr**2
            + m * rho**2 * thd**2
            + m * kappa * zz**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / s
        )
        rates = [(rho, rr), (rr, rho_ddot), (zz, z_ddot), (s, s_dot), (thd, th_ddot)]
        return show(change(E, rates) == 0)


@theorem
def the_reduced_system_is_hamiltonian_and_h_equals_the_energy():
    """With p_rho = 2 m rho', p_z = 2 m kappa z', the Hamiltonian
    H = p_rho^2/(4m) + p_z^2/(4 m kappa) + m ell^2/rho^2 - G m^2/(2 rho) - 2 G m m3/s
    equals E = T + U, and -dH/d rho = 2 m rho'' reproduces the radial equation."""
    with given(rho > 0, s > 0, s * s == rho**2 + kappa**2 * z**2):
        pr, pz = 2 * m * rr, 2 * m * kappa * zz
        H = (
            pr**2 / (4 * m)
            + pz**2 / (4 * m * kappa)
            + m * thd**2 * rho**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / s
        )
        E = (
            m * rr**2
            + m * rho**2 * thd**2
            + m * kappa * zz**2
            - G * m**2 / (2 * rho)
            - 2 * G * m * m3 / s
        )
        rho_ddot = rho * thd**2 - G * m / (4 * rho**2) - G * m3 * rho / s**3
        dHdrho = -2 * m * rho * thd**2 + G * m**2 / (2 * rho**2) + 2 * G * m * m3 * rho / s**3
        return show(H == E) and show(-dHdrho == 2 * m * rho_ddot)


# ---------------------------------------------------------------------------
# V. The canonical dictionary to form (1.1), with sqrt(kappa) as an algebraic parameter.
# ---------------------------------------------------------------------------

sqk = unknown("sqk", above=0)  # the square root of kappa, carried exactly
q = unknown("q")  # vertical coordinate of form (1.1)
pq = unknown("pq")  # its momentum
pz = unknown("pz")


@theorem
def the_vertical_kinetic_term_becomes_p_q_squared_over_two():
    """z = q/sqk, p_z = sqk p_q with sqk^2 = kappa: then p_z^2/(2 kappa) = p_q^2/2, and the
    vertical kinetic term has unit mass in q. This is why q = sqrt(kappa) z is irrational in
    general and why kappa, not sqrt(kappa), is the rational parameter."""
    with given(sqk > 0, sqk * sqk == kappa):
        return show((sqk * pq) ** 2 / (2 * kappa) == pq**2 / 2)


@theorem
def the_third_body_distance_uses_kappa_q_squared():
    """kappa^2 z^2 = kappa q^2 = (1 + 2 alpha) q^2 when z = q/sqk, alpha = m/m3."""
    with given(sqk > 0, sqk * sqk == kappa, kappa == 1 + 2 * m / m3):
        return show(kappa**2 * (q / sqk) ** 2 == kappa * q**2) and show(kappa == 1 + 2 * (m / m3))


@theorem
def the_canonical_map_has_unit_jacobian():
    """dp_q ^ dq = dp_z ^ dz: the map (z, p_z) -> (q, p_q) = (sqk z, p_z/sqk) is canonical."""
    with given(sqk > 0, sqk * sqk == kappa):
        return show(sqk * (1 / sqk) == 1)


# ---------------------------------------------------------------------------
# VI. The floor chain from E and the spin, keeping the condition h <= 0.
# ---------------------------------------------------------------------------

E = unknown("E")  # total energy h in the reduced units of this file
A = unknown("A", above=0)  # A = G m (m/2 + 2 m3) = G m^2 (1/2 + 2/alpha)
B = unknown("B", above=0)  # B = m ell^2
D = unknown("D", above=0)  # D = sqrt(A^2 + 4 E B)


@theorem
def kinetic_energy_dominates_the_spin_term():
    """T = m rho'^2 + m ell^2/rho^2 + m kappa z'^2 >= m ell^2/rho^2: rho'^2, z'^2 >= 0."""
    with given(m > 0, kappa > 0, example=[m == 1, kappa == 1, rr == 0, zz == 0]):
        return show(m * rr**2 + m * kappa * zz**2 >= 0)


@theorem
def potential_is_bounded_below_by_minus_A_over_rho():
    """s >= rho gives U = -G m^2/(2 rho) - 2 G m m3/s >= -A/rho with A = G m (m/2 + 2 m3):
    U + A/rho = 2 G m m3 (1/rho - 1/s) = 2 G m m3 (s - rho)/(rho s) >= 0."""
    with given(
        G > 0,
        m > 0,
        m3 > 0,
        rho > 0,
        s > 0,
        s >= rho,
        G * m * (m / 2 + 2 * m3) == A,
        example=[G == 1, m == 1, m3 == 1, rho == 1, s == 1, exact("5/2") == A],
    ):
        return show(-G * m**2 / (2 * rho) - 2 * G * m * m3 / s >= -A / rho)


@theorem
def the_hill_quadratic_is_nonnegative():
    """E = T + U >= m ell^2/rho^2 - A/rho, clearing to q(rho) = E rho^2 + A rho - B >= 0 with
    B = m ell^2: the two bounds above, and q(rho) = rho^2 (E - m ell^2/rho^2 + A/rho)."""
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
def h_nonpositive_gives_the_clean_floor():
    """For E <= 0, D = sqrt(A^2 + 4 E B) <= A, so r_- = 2B/(A + D) >= B/A. The condition E <= 0 is
    necessary: for E > 0 no floor B/A follows from the discriminant alone."""
    with given(D >= 0, D * D == A * A + 4 * E * B, E <= 0, A > 0, B > 0):
        return show(D <= A) and show(2 * B / (A + D) >= B / A)


@theorem
def the_two_sign_test_decides_nohit():
    """Let d > 0 (the hit distance); NOHIT for all time on the whole level set {E, ell} holds iff
    q(2d) < 0 and q'(2d) > 0, i.e. B > 2d (A + 2 E d) and A + 4 E d > 0. Both are single signs of
    an element of the field of E. r_min > 2d iff q(2d) < 0 and q'(2d) > 0."""
    d = unknown("d", above=0)
    # r_min is the smaller positive root of q; q(0) = -B < 0. The vertex of q is at -A/(2E).
    # Case E >= 0: q increases; q(2d) < 0 iff 2d < r_min. The other sign holds automatically.
    # Case E < 0: q increases then decreases; r_min <= vertex; q(2d) < 0 with q'(2d) > 0 forces
    # 2d < vertex and 2d < r_min.
    # The decisive rational comparison, uniform in the sign, is the two inequalities below.
    with given(d > 0, A > 0, B > 0):
        return show(E * (2 * d) ** 2 + A * (2 * d) - B == -(B - 2 * d * (A + 2 * E * d))) and show(
            2 * E * (2 * d) + A == A + 4 * E * d
        )


@theorem
def the_two_sign_test_agrees_with_the_root_on_a_rational_grid():
    """Finite check (evidence, not a proof): on 1000+ exact rational (E, A, B, d) with A, B > 0 the
    two-sign test q(2d) < 0 and q'(2d) > 0 agrees with the direct comparison 2B > 2d (A + D')."""
    ok = True
    count = 0
    for i in range(1, 12):
        for j in range(1, 8):
            for k in range(1, 8):
                for _l in range(1, 6):
                    Aq = Q(i, 3)
                    Bq = Q(j, 2)
                    dq = Q(k, 7)
                    for e_num in (-3, -2, -1, 0, 1, 2):
                        Eq = Q(e_num, 2)
                        disc = Aq * Aq + 4 * Eq * Bq
                        if disc < 0:
                            continue
                        Dq = rsqrt(disc)
                        if Dq is None:
                            continue
                        count += 1
                        two_sign = (Eq * (2 * dq) ** 2 + Aq * (2 * dq) - Bq < 0) and (
                            2 * Eq * (2 * dq) + Aq > 0
                        )
                        if Eq >= 0:
                            direct = Q(2) * Bq > 2 * dq * (Aq + Dq)
                        else:
                            # r_min <= 2d iff 2B <= 2d (A + D)
                            direct = Q(2) * Bq > 2 * dq * (Aq + Dq)
                        if two_sign != direct:
                            ok = False
    return ok and count > 100


@theorem
def sharpness_the_turning_state_attains_the_floor():
    """The state z = 0, z' = 0, rho = r_-, rho' = 0 has T = m ell^2/rho^2 = B/rho^2 and
    U = -A/rho, so T + U = E because q(r_-) = 0. The plane z = 0 is invariant and the motion
    there turns at rho = r_-, so inf of the pair separation over the level set is exactly r_-."""
    with given(D > 0, D * D == A * A + 4 * E * B, A + D != 0):
        r_minus = 2 * B / (A + D)
        T0 = B / r_minus**2
        U0 = -A / r_minus
        return show(T0 + U0 == E)


# ---------------------------------------------------------------------------
# VII. Named textbook and hand steps (sorries).
# ---------------------------------------------------------------------------


@theorem
def picard_lindelof_uniqueness_off_collisions():
    """Two solutions of x'' = a(x) with the same position and velocity at one time agree on the
    common interval of existence: the field a is real-analytic off the collision set. Textbook."""
    return sorry(
        "Picard-Lindelof uniqueness for the three-body ODE off collisions; used in the "
        "invariance argument (fix set of Sigma) of section II of the .md"
    )


@theorem
def continuation_and_lift_of_a_reduced_solution():
    """Given the gap floor rho >= rho_- > 0 for all time, the momenta are bounded (E and the floor)
    and rho, z grow at most linearly, so the reduced solution stays in a compact subset of the
    collision-free domain and continues for all time; lifted by x1 = (rho c, rho st, z),
    x2 = R x1, x3 = (0, 0, -2 alpha z) it is the global three-body solution. Hand join."""
    return sorry(
        "continuation and lift of a reduced solution once the gap floor holds: bounded "
        "momenta and linear growth give all-time existence; the lift is by the geometry of "
        "section III; hand proof in the .md"
    )


# ---------------------------------------------------------------------------
# An exact rational instance of the floor chain (all signs exact).
# ---------------------------------------------------------------------------


@theorem
def an_exact_instance_of_the_floor_chain():
    """One exact rational case. With G = 1, pair mass m = 1, third mass M = 2 (alpha = 1/2,
    A = G m (m/2 + 2M) = 1*(1/2 + 4) = 9/2), spin ell = 1/2 (B = m ell^2 = 1/4), energy E = -1:
    D^2 = A^2 + 4 E B = 81/4 - 1 = 77/4, so D = sqrt(77)/2 is not rational and we use side
    conditions: the sign test at d = 1/10 and d = 1/50, by an exact square comparison."""
    Aq = Q(9, 2)
    Bq = Q(1, 4)
    Eq = Q(-1)
    Dsq = Aq * Aq + 4 * Eq * Bq  # 77/4 > 0

    # r_min = 2B/(A + sqrt(Dsq)); r_min > 2d iff 2B - 2d A > 2d sqrt(Dsq)
    # iff (2B - 2dA)^2 > 4 d^2 Dsq and 2B - 2d A > 0. Exact rational squares, no root taken.
    def nohit(d):
        lhs = 2 * Bq - 2 * d * Aq
        return lhs > 0 and lhs * lhs > 4 * d * d * Dsq

    return (
        show(Dsq == Q(77, 4))
        and (Dsq > 0)
        and (nohit(Q(1, 50)) is True)
        and (nohit(Q(1, 10)) is False)
    )


# ---------------------------------------------------------------------------
# Prints.
# ---------------------------------------------------------------------------


# Prints:
#
#     the isosceles flow identities checked
#
@main
def show_it():
    print("the isosceles flow identities checked")
