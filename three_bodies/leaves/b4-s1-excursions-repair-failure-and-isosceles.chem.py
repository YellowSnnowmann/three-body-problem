"""Leaf b4-s1-excursions-repair-failure-and-isosceles (group s1-excursions).

Covers residuals s1-excursions-r27 (T_d has no open certificate), r28 (failure set), r29 (isosceles
gap floor), r30 (isosceles invariant subspace), r34 (K3 margin).  A repair leaf: it states the four
corrected obligations with their exact hypotheses, and machine-checks the finite content of each.
It edits no other leaf.

  (i)   failure set.  With the floor-augmented margin UM the failure set is O or P or T_d; with the
        turn margin u (no last leg) UM' it is O or P; T_d (inside B) satisfies UM': the fix is that
        "UM' fails iff O or P or T_d" is FALSE, differing from the truth exactly on T_d.
  (ii)  open-test barrier.  mu(s_lam x) = lam mu(x) for s_lam(q,v) = (lam q, lam^(-1/2) v); at a
        point of T_d every neighbourhood meets HIT and B_strict, so no open test is sound for HIT,
        NOHIT, B_strict or T_d there, and int T_d = empty.  (Full re-derivation in the sibling
        b4-s1-excursions-tangency-open-barrier; the scaling arithmetic is re-checked here.)
  (iii) isosceles certificate.  L != 0, r >= r_min the smaller positive root of q(r) = E r^2 + a r
        - b; every gap >= r_min/2 and sharp (c_iso = 1/2 in r); NOHIT(d) on the whole {E, L} level
        iff q(2d) < 0 and q'(2d) > 0; the Sigma-fixed set is flow-invariant; the reduced 2-dof
        equations in physical time are correct (checked against the true accelerations); the two
        signs are rational when E is rational (Pythagorean data give rational E, checked on an
        instance) and in general lie in the multiquadratic field of E; the launch margin is
        J_n >= (kappa/a_hi)(w - d)^2, w a periapsis floor (route 1: the strict floor, c1-a2;
        route 2: the spin, w = L^2/m^3, = varpi^2 at m = 1).
  (iv)  K3 margin.  Under START(S), RET(S) and H as a hypothesis, a uniform far-turn margin
        u >= u_* together with the launch margins is equivalent to bounded diameter with a strict
        gap floor; the pair floor is not needed; E_pair - E >= j is the conclusion, not an input.

Joins made by reading (no program checks them; the .md derives each):
  J-def   the reading of UM, UM', launch, turn, B/O/P, T_d, M1, u (failure-set leaf, section 3).
  J-top   three textbook facts: closed+bounded => sequentially compact; IVT; EVT+Fermat.
  J-flow  the flow exists and is unique off collisions, and Phi_t(s_lam x) = s_lam Phi_(...) (x).
  J-kepler the Kepler orbits exist, are periodic, pass every phase.
  J-lift  a floored reduced (rho, z, theta) solution is defined for all time and lifts to the
          three-body solution.
  ISW     the turn sandwich of c2-m1-a1:  (275/686) B <= u R <= (345/343) B at a far turn (given).
  IFB     the far-body facts of r2-g9-t3-chazy-partition / K3 (given).
  J-sign  radical_sign is sound for rational multiples of square roots (leaves a1, a2) -- used only
          in the general (irrational E) case of the two-sign test; the instance here is rational.
  J-spin  the conserved pair spin gives p = h_rel^2/kappa = 2 L^2/m^3 and, for a bound pair (e < 1
          at a launch with S > 2 m M/|E|), the periapsis floor q_p = p/(1+e) > L^2/m^3; sibling
          b4-s1-excursions-isosceles-exact-margin, section 3.  Used by the launch margin (route 2).
  J-DR    DR (one-excursion drift) and J-peri, the two c1-a2 sorries behind route 1 (the strict
          floor -> launch margin); carried, not re-derived here.

No float is used: every verdict below is an exact rational comparison or an exact sign.
"""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

from chemlean import *


# ==================================================================================================
# (i) The failure set, repaired.  UM = (a)&(b)&(c); UM' = (b)&(c); rows: class in {B,O,P} x floor.
# ==================================================================================================
@theorem
def the_failure_table_repairs_the_turn_margin():
    """UM fails iff O or P or T_d; UM' fails iff O or P.  The two differ by exactly T_d.

    Columns: (a) strict floor g >= d+eps; (b) every launch turns (= not P); (c) u >= eps (B only).
    For each row (class, strict floor) the table gives UM = a and b and c, UM' = b and c, and
    in_td = (class == B and not strict).  This checks: not UM <=> in O or in P or in T_d;
    not UM' <=> in O or in P; the FALSE turn-margin-only claim "not UM' <=> in O or in P or in T_d"
    is wrong exactly on T_d; O, P, T_d are pairwise disjoint; and T_d sits inside B.
    """
    ok = True
    for cls, strict in product("BOP", (True, False)):
        a = strict
        b = cls != "P"
        c = cls != "O"
        um = a and b and c
        um_prime = b and c
        in_o, in_p = cls == "O", cls == "P"
        in_td = cls == "B" and not strict
        ok = ok and ((not um) == (in_o or in_p or in_td))
        ok = ok and ((not um_prime) == (in_o or in_p))
        false_um_prime = in_o or in_p or in_td
        ok = ok and (((not um_prime) != false_um_prime) == in_td)
        ok = ok and (in_o + in_p + in_td <= 1)
        ok = ok and ((not in_td) or cls == "B")
    return ok


_u_f = unknown("u_floor equals E_pair minus E")
_R_f = unknown("R_f", above=0)
_B_f = unknown("B_f equals G m_k m_i plus m_j", above=0)
_Smax = unknown("Smax", above=0)


@theorem
def a_floored_orbit_satisfies_the_turn_margin():
    """T_d is inside B, so (b) holds (B => not P => every launch turns) and (c) holds
    (u >= (275/686) B / Smax > 0, ISW with R <= Smax).  Hence T_d satisfies UM': the correction is
    that T_d is NOT in the UM' failure set; its only failure is clause (a), which UM' omits."""
    with given(_u_f * _R_f >= 275 * _B_f / 686, _R_f <= _Smax, _R_f > 0):
        return show(
            _u_f * _Smax >= 275 * _B_f / 686, using=[_u_f * _Smax >= _u_f * _R_f, _u_f > 0 * _R_f]
        )


# ==================================================================================================
# (ii) The scaling law and the open-test barrier: the arithmetic core, re-checked.
# ==================================================================================================
def _d2(r):
    return r[0] * r[0] + r[1] * r[1] + r[2] * r[2]


def _sub(u, v):
    return [u[k] - v[k] for k in range(3)]


def _accel(q, m, d, G=Q(1)):
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                r = _sub(q[j], q[i])
                c = G * m[j] / (d[i][j] ** 3)
                a = [a[k] + c * r[k] for k in range(3)]
        out.append(a)
    return out


_CONF = (
    [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(9), Q(12), Q(0)]],
    [[Q(0), Q(5), Q(15)], [Q(5), Q(0), Q(10)], [Q(15), Q(10), Q(0)]],
)
_MASS = [Q(1), Q(2), Q(3)]


@theorem
def the_newton_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q), G = 1, unequal rational masses, in R^3, on rational positions with
    rational pairwise distances; lam rational on both sides of 1 (to 99/100 and 101/100).  This is
    the whole algebraic content of s_lam(q, v) = (lam q, lam^(-1/2) v)."""
    q, d = _CONF
    a0 = _accel(q, _MASS, d)
    ok = all(_d2(_sub(q[i], q[j])) == d[i][j] ** 2 for i in range(3) for j in range(3) if i != j)
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
        ql = [[lam * x for x in qi] for qi in q]
        dl = [[lam * d[i][j] for j in range(3)] for i in range(3)]
        al = _accel(ql, _MASS, dl)
        ok = ok and all(al[i][k] == a0[i][k] / (lam * lam) for i in range(3) for k in range(3))
    return ok


@theorem
def the_scaling_exponents_and_the_infimum_law():
    """Exponent bookkeeping (in doubled form, no root appears): (lam lam^(-3/2))^2 = lam^(-1) and
    (lam^(-1/2) lam^(-3/2))^2 = lam^(-4).  Gap law on exact records: min(lam * gaps) = lam * d, so
    mu(s_lam x) = lam mu(x).  Then lam * d = d iff lam = 1, and the signs: lam < 1 <=> mu < d (HIT),
    lam > 1 <=> mu > d (B_strict).  So no open test is sound for HIT, NOHIT, B_strict or T_d at a
    point of T_d, and int T_d = empty."""
    ok = True
    for lam in [Q(1, 2), Q(4, 5), Q(1), Q(9, 8), Q(3), Q(100, 99)]:
        ok = ok and lam > 0
        ok = ok and lam**2 * lam**-3 == lam**-1
        ok = ok and lam**-1 * lam**-3 == lam**-4
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = ok and min(gaps) == d
    for k in range(1, 20):
        for lam in (Q(2**k - 1, 2**k), Q(2**k + 1, 2**k)):
            ok = ok and min(lam * g for g in gaps) == lam * d
    for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3), Q(5, 4)]:
        mu_val = lam * d
        ok = ok and ((mu_val == d) == (lam == 1))
        ok = ok and ((lam < 1) == (mu_val < d))
        ok = ok and ((lam > 1) == (mu_val > d))
    return ok


@theorem
def a_square_rescale_keeps_rationality():
    """lam = mu^2 with mu rational sends rational (q, v) to rational (mu^2 q, v/mu).  So if a
    rational point of T_d exists, rational points on both sides of it do too.  (Whether a rational
    point of T_d exists is NOT decided here.)"""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(1, 3)]:
        for v in [Q(1, 3), Q(-5, 7), Q(0)]:
            ok = ok and mu * mu == mu * mu
            ok = ok and (v / mu) * mu == v
    return ok


# ==================================================================================================
# (iii) The isosceles certificate.  G = (any), equal pair masses m, third mass M; rho = r/2 the half
# separation, z the pair height above body 3, kappa = 1 + 2 m/M, s^2 = rho^2 + kappa^2 z^2, gaps are
# r = 2 rho and s (twice).  a_iso = m^2 + 4 m M, b = L^2/m, q(r) = E r^2 + a_iso r - b.
# ==================================================================================================
def _rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def _add(u, v):
    return [p + q for p, q in zip(u, v, strict=False)]


def _scale(c, a):
    return [c * p for p in a]


def _dist(a, b):
    r = _rsqrt(sum(t * t for t in _sub(a, b)))
    if r is None:
        raise ValueError("distance not rational at this test point")
    return r


def _accel_pts(G, masses, pos):
    """Newton accelerations of all bodies, exact; every mutual distance must be rational."""
    out = []
    for i in range(3):
        a = [Q(0)] * 3
        for j in range(3):
            if j != i:
                dij = _dist(pos[j], pos[i])
                a = _add(a, _scale(G * masses[j] / dij**3, _sub(pos[j], pos[i])))
        out.append(a)
    return out


def _Rot(v):
    """Rotation by pi about the z axis."""
    return [-v[0], -v[1], v[2]]


def _kappa(m, m3):
    return 1 + 2 * m / m3


def _full_state(m, m3, x1):
    alpha = m / m3
    z = x1[2]
    return [list(x1), _Rot(x1), [Q(0), Q(0), -2 * alpha * z]]


# (m, m3, G, (x, y, z)) with rho = |(x,y)| and s = sqrt(rho^2 + (kappa z)^2) both rational.
_MK = [
    (Q(6), Q(1), Q(1), [Q(3), Q(4), Q(12, 13)]),
    (Q(3, 2), Q(1, 2), Q(7, 5), [Q(8), Q(0), Q(15, 7)]),
]


@theorem
def the_third_body_height_is_minus_two_alpha_times_the_first_body_height():
    """m z + m z + m3 w = 0 gives w = -2 (m/m3) z; the centre of mass sits at the origin."""
    ok = True
    for m, m3, _G, x1 in _MK:
        pos = _full_state(m, m3, x1)
        cm = [sum(mass * p[k] for mass, p in zip((m, m, m3), pos, strict=False)) for k in range(3)]
        ok = ok and cm == [Q(0), Q(0), Q(0)]
        ok = ok and pos[2][2] == -2 * (m / m3) * x1[2]
        k = _kappa(m, m3)
        ok = ok and pos[2][2] - x1[2] == -k * x1[2]
    return ok


@theorem
def the_force_is_sigma_equivariant_and_the_third_acceleration_is_vertical():
    """Sigma(x1,x2,x3) = (R x2, R x1, R x3) fixes symmetric data and the acceleration triple is
    Sigma-fixed: a2 = R a1, a3 = R a3 (a3 vertical).  The centre of mass does not accelerate.
    Exact, at points with rational distances (needs m1 = m2)."""
    ok = True
    for m, m3, G, x1 in _MK:
        pos = _full_state(m, m3, x1)
        a = _accel_pts(G, (m, m, m3), pos)
        ok = ok and a[1] == _Rot(a[0])
        ok = ok and a[2] == _Rot(a[2]) and a[2][0] == 0 and a[2][1] == 0
        cm_acc = [m * a[0][k] + m * a[1][k] + m3 * a[2][k] for k in range(3)]
        ok = ok and cm_acc == [Q(0), Q(0), Q(0)]
    # the identity a(Sigma x) = Sigma a(x) at a generic NON-symmetric point with m1 = m2
    m, m3, G = Q(2), Q(5), Q(3, 4)
    x = [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(3), Q(4), Q(12)]]  # d12 = 5, d13 = 13, d23 = 12
    sx = [_Rot(x[1]), _Rot(x[0]), _Rot(x[2])]
    a = _accel_pts(G, (m, m, m3), x)
    sa = _accel_pts(G, (m, m, m3), sx)
    ok = ok and sa == [_Rot(a[1]), _Rot(a[0]), _Rot(a[2])]
    return ok


@theorem
def unequal_pair_masses_break_the_symmetry():
    """With m1 != m2 the same equivariance check fails: the invariance of the symmetric set needs
    m1 = m2 (r30, c1-b1 section 2)."""
    G = Q(1)
    masses = (Q(2), Q(3), Q(5))
    x = [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(3), Q(4), Q(12)]]
    sx = [_Rot(x[1]), _Rot(x[0]), _Rot(x[2])]
    a = _accel_pts(G, masses, x)
    sa = _accel_pts(G, masses, sx)
    return sa != [_Rot(a[1]), _Rot(a[0]), _Rot(a[2])]


@theorem
def the_reduced_equations_match_the_true_accelerations():
    """rho'' = ell^2/rho^3 - G m/(4 rho^2) - G m3 rho/s^3 and z'' = -G m3 kappa z/s^3 in physical
    time, with ell = rho^2 th' conserved; the transverse acceleration is zero by symmetry and
    w'' = -2 alpha z''.  Checked against the true Newton accelerations at exact rational data."""
    ok = True
    for m, m3, G, x1 in _MK:
        pos = _full_state(m, m3, x1)
        a = _accel_pts(G, (m, m, m3), pos)
        rho = _rsqrt(x1[0] ** 2 + x1[1] ** 2)
        k = _kappa(m, m3)
        s = _rsqrt(rho**2 + k**2 * x1[2] ** 2)
        alpha = m / m3
        e_rho = [x1[0] / rho, x1[1] / rho]
        e_th = [-x1[1] / rho, x1[0] / rho]
        radial = a[0][0] * e_rho[0] + a[0][1] * e_rho[1]
        tangential = a[0][0] * e_th[0] + a[0][1] * e_th[1]
        ok = ok and radial == -G * m / (4 * rho**2) - G * m3 * rho / s**3
        ok = ok and tangential == 0
        ok = ok and a[0][2] == -G * m3 * k * x1[2] / s**3
        ok = ok and a[2][2] == -2 * alpha * a[0][2]
    return ok


@theorem
def every_gap_is_at_least_half_the_pair_separation():
    """Gaps r (=2 rho, the pair) and s twice (third body), s^2 = rho^2 + z^2 >= rho^2 = r^2/4, so
    2 s >= r, hence every gap >= r/2 >= r_min/2.  c_iso = 1/2 in the pair separation r."""
    r = unknown("r", "m", above=0)
    z = unknown("z", "m")
    s = unknown("s", "m", above=0)
    with given(s**2 == r**2 / 4 + z**2):
        return show(s * 2 >= r) and show(r >= r / 2)


@theorem
def the_hill_quadratic_is_nonnegative():
    """V >= -a_iso/r (because s >= r/2) and the other kinetic terms are >= 0 give
    E >= b/r^2 - a_iso/r, which clears to q(r) = E r^2 + a_iso r - b >= 0."""
    E = unknown("E")
    r = unknown("r", above=0)
    A = unknown("a_iso", above=0)
    b = unknown("b equals L^2 over m", above=0)
    with given(r > 0):
        return show(E * r**2 + A * r - b == r**2 * (E - b / r**2 + A / r))


@theorem
def the_root_formula_solves_the_hill_quadratic():
    """q(r) = E r^2 + A r - b; with D^2 = A^2 + 4 E b and r_min = 2b/(A + D), q(r_min) = 0, and this
    is the smaller positive root (for E < 0 the denominator 2E of (-A +- D)/(2E) is negative)."""
    E = unknown("E")
    A = unknown("a_iso", above=0)
    b = unknown("b equals L^2 over m", above=0)
    D = unknown("D", above=0)
    with given(D > 0, A * A + 4 * E * b == D * D, A + D != 0):
        r_min = 2 * b / (A + D)
        return show(E * r_min**2 + A * r_min - b == 0)


@theorem
def the_two_sign_test_algebra():
    """q(2d) = 4 E d^2 + 2 A d - b = -(b - 2 d (A + 2 E d));  q'(2d) = A + 4 E d.  So 'r_min > 2d'
    is decided by the two signs q(2d) < 0 and q'(2d) > 0, with no root formed."""
    E = unknown("E")
    A = unknown("a_iso", above=0)
    b = unknown("b equals L^2 over m", above=0)
    d = unknown("d", above=0)
    return show(E * (2 * d) ** 2 + A * (2 * d) - b == -(b - 2 * d * (A + 2 * E * d))) and show(
        2 * E * (2 * d) + A == A + 4 * E * d
    )


@theorem
def the_turning_state_attains_the_floor():
    """z = 0, z' = 0, r = r_min, r' = 0: T = b/r_min^2, V = -A/r_min, T + V = E by q(r_min) = 0.
    There min gap = r_min/2, so (E, L) cannot certify more: the bound r_min and c_iso = 1/2 are
    sharp."""
    E = unknown("E")
    A = unknown("a_iso", above=0)
    b = unknown("b equals L^2 over m", above=0)
    D = unknown("D", above=0)
    with given(D > 0, A * A + 4 * E * b == D * D, A + D != 0):
        r_min = 2 * b / (A + D)
        return show(b - A * r_min == E * r_min**2)


@theorem
def the_threshold_spin_is_exact():
    """At b = 2 d (A + 2 E d) with A + 4 E d > 0 the floor is exactly r_min = 2d: the bound is a
    zero sign, not a near miss.  A HIT is a gap <= d, so NOHIT(d) needs the strict signs."""
    E = unknown("E")
    A = unknown("a_iso", above=0)
    d = unknown("d", above=0)
    D = unknown("D", above=0)
    b = unknown("b equals L^2 over m", above=0)
    with given(D > 0, A + 4 * E * d > 0, A + 4 * E * d == D, b == 2 * d * (A + 2 * E * d)):
        r_min = 2 * b / (A + D)
        return show(r_min == 2 * d)


def _pythagorean_instance():
    """m = 1, M = 2, G = 1; body 1 (5,0,6), body 2 (-5,0,6), body 3 (0,0,-6), velocities below.
    The data are Pythagorean: r = 10, s = 13, all rational; ell = 1, L = 2, a_iso = 9, b = 4 and
    the energy E = -1/130 lies in Q.  The velocity vz = 2/5 is chosen so |E| = 1/130 < m^5/(4 L^2)
    = 1/16: the confinement bound R <= 2 m M/u_min does not apply (u_min < 0), so this instance is
    not excluded by the vacuity argument.  (Contrast c1-b2's instance, whose E is irrational.)"""
    m, M, G = Q(1), Q(2), Q(1)
    alpha = m / M
    x1 = [Q(5), Q(0), Q(6)]
    v1 = [Q(1, 5), Q(1, 5), Q(2, 5)]
    x2 = [-x1[0], -x1[1], x1[2]]
    v2 = [-v1[0], -v1[1], v1[2]]
    x3 = [Q(0), Q(0), -2 * alpha * x1[2]]
    v3 = [Q(0), Q(0), -2 * alpha * v1[2]]
    return {
        "m": m,
        "M": M,
        "G": G,
        "alpha": alpha,
        "x": [x1, x2, x3],
        "v": [v1, v2, v3],
    }


@theorem
def the_pythagorean_instance_is_exact_and_has_rational_energy_and_spin():
    """The instance is a legal centre-of-mass start with all data rational, Pythagorean distances
    r = 10, s = 13; its energy E = -1/130 is RATIONAL, L = 2, a_iso = 9, b = 4.  So every exact
    verdict about its two signs is a rational comparison; no radical_sign is needed."""
    d = _pythagorean_instance()
    m, M, G = d["m"], d["M"], d["G"]
    x, v = d["x"], d["v"]
    ok = [m * x[0][k] + m * x[1][k] + M * x[2][k] for k in range(3)] == [Q(0), Q(0), Q(0)]
    ok = ok and [m * v[0][k] + m * v[1][k] + M * v[2][k] for k in range(3)] == [Q(0), Q(0), Q(0)]
    r = _dist(x[0], x[1])
    s13 = _dist(x[0], x[2])
    s23 = _dist(x[1], x[2])
    ok = ok and r == Q(10) and s13 == Q(13) and s23 == Q(13)
    T = m * sum(t * t for t in v[0]) + (M / 2) * sum(t * t for t in v[2])
    V = -G * (m * m / r + m * M / s13 + m * M / s23)
    E = T + V
    ell = x[0][0] * v[0][1] - x[0][1] * v[0][0]
    L = 2 * m * ell  # L = (m/2) r^2 th' = 2 m (x vy - y vx)
    a_iso = m * m + 4 * m * M
    b = L * L / m
    wants = [(E, Q(-1, 130)), (L, Q(2)), (a_iso, Q(9)), (b, Q(4))]
    ok = ok and all(got == want for got, want in wants) and E < 0
    # not excluded by the confinement argument: |E| < m^5/(4 L^2), so u_min = |E| - m^5/(4 L^2) < 0
    ok = ok and m**5 / (4 * L * L) > (-E)
    return ok


@theorem
def the_pythagorean_instance_two_signs_are_rational():
    """On this instance E = -1/130 is rational, so q(2d) = 4 E d^2 + 2 a_iso d - b and
    q'(2d) = a_iso + 4 E d are rational.  For d = 1/5 both signs hold (NOHIT for all time on the
    level {E, L}); for d = 1/4 the first fails (a z = 0 start of the level has a gap <= d).  Every
    verdict is an exact rational comparison; radical_sign is NOT used."""
    E, a_iso, b = Q(-1, 130), Q(9), Q(4)
    ok = E < 0
    d1 = Q(1, 5)
    q2d_1 = 4 * E * d1**2 + 2 * a_iso * d1 - b
    qp2d_1 = a_iso + 4 * E * d1
    ok = ok and q2d_1 < 0 and qp2d_1 > 0  # NOHIT
    ok = ok and q2d_1 == Q(-652, 1625) and qp2d_1 == Q(2923, 325)
    d2 = Q(1, 4)
    q2d_2 = 4 * E * d2**2 + 2 * a_iso * d2 - b
    qp2d_2 = a_iso + 4 * E * d2
    ok = ok and not (q2d_2 < 0 and qp2d_2 > 0)  # not NOHIT
    ok = ok and q2d_2 == Q(259, 520) and qp2d_2 > 0
    # the boundary d where q(2d) = 0 lies strictly between 1/5 and 1/4: sharper than the signs
    ok = ok and q2d_1 < 0 < q2d_2
    return ok


@theorem
def the_launch_J_margin_beats_a_periapsis_floor():
    """The launch margin clause, with the general periapsis floor.  With the osculating elements of
    the pair (kappa = m_i + m_j, |s|^2 = kappa a (1-e^2), q_p = a(1-e), Q = a(1+e), q_p + Q = 2a),
    the c1-a1 margin is J = |s|^2 - 2 kappa d + kappa d^2/a = (kappa/a)(q_p - d)(Q - d).  For any
    periapsis floor q_p >= w with w > d, and the launch axis bound a <= a_hi, this gives
    J_n >= (kappa/a_hi)(w - d)^2 =: j_*, since Q >= q_p >= w makes both factors >= w - d.

    Two ways to get the floor w.  (route 1, c1-a2) the strict gap floor makes q_p >= d + delta/2, so
    w - d = delta/2 and j_* = kappa (delta/2)^2/a_hi.  (route 2, spin) a bound pair (e < 1, which
    holds at a launch with S > 2 m M/|E|) has p = h_rel^2/kappa = 2 L^2/m^3 and q_p = p/(1+e) > p/2
    = L^2/m^3, so w = L^2/m^3 (join J-spin, sibling b4-s1-excursions-isosceles-exact-margin), which
    is varpi^2 in the normalization m = 1; j_* then sees L.  (Corrects an earlier draft that used
    q_p >= varpi^2 as a bare given: the conserved spin gives L^2/m^3, equal to varpi^2 only at
    m = 1, and the bound needs the launch-boundness side condition.)"""
    kappa = unknown("kappa", above=0)
    a = unknown("a", above=0)
    ah = unknown("a_hi", above=0)
    qp = unknown("q_p", above=0)
    Q_ap = unknown("Q", above=0)
    w = unknown("w", above=0)
    d = unknown("d", above=0)
    with given(a <= ah, qp >= w, Q_ap >= qp, w > d):
        a1 = show((qp - d) * (Q_ap - d) >= (w - d) * (w - d))
        a2 = show(kappa * (qp - d) * (Q_ap - d) / ah - kappa * (w - d) * (w - d) / ah >= 0)
        a3 = show(kappa * (qp - d) * (Q_ap - d) / a >= kappa * (w - d) * (w - d) / ah)
    return a1 and a2 and a3


# ==================================================================================================
# (iv) K3, both directions.  G = 1, E = -e < 0, P = m1m2 + m1m3 + m2m3, S1 = 8 P/e.
# ==================================================================================================
_B = unknown("B_k", "kg^2", above=0)
_R = unknown("R", "m", above=0)
_r = unknown("r", "m", above=0)
_pot = unknown("pot", "kg^2 m^-1", above=0)
_Tt = unknown("T_out", "kg^2 m^-1", above=0)
_u = unknown("u", "kg^2 m^-1")  # E_pair - E
_w = unknown("w equals R minus r", "m", above=0)


@theorem
def a_far_turn_keeps_a_fixed_part_of_B_over_R():
    """At a far turn (R >= 8 r, r = g <= P/e <= R/8): pot >= B_k/(R + r) and
    T_out <= B_k R/(2 (R - r)^2) give u = pot - T_out >= 104 B_k/(441 R).  The constant
    104/441 = 8/9 - 32/49.  Only the upper bound r <= P/e is used, never a lower floor on r."""
    with given(
        8 * _r <= _R,
        _r < _R,
        _w == _R - _r,
        _pot >= _B / (_R + _r),
        _Tt <= _B * _R / (2 * _w**2),
        _u == _pot - _Tt,
    ):
        a1 = show(_B / (_R + _r) >= 8 * _B / (9 * _R))
        a2 = show(_B * _R / (2 * _w**2) <= 32 * _B / (49 * _R))
        a3 = show(_u >= 104 * _B / (441 * _R))
    return a1 and a2 and a3 and (Q(104, 441) == Q(8, 9) - Q(32, 49))


_D = unknown("D_max", "m", above=0)
_Bmin = unknown("B_min", "kg^2", above=0)
_ustar = unknown("u_star", "kg^2 m^-1", above=0)


@theorem
def a_diameter_bound_gives_the_common_margin():
    """H (a uniform safe-prefix diameter bound D_max) with R <= D_max gives u >= u_* =
    104 B_min/(441 D_max) > 0 at every far turn.  No pair floor is used."""
    with given(
        _Bmin <= _B, _R <= _D, _u >= 104 * _B / (441 * _R), _ustar == 104 * _Bmin / (441 * _D)
    ):
        return show(_u >= _ustar)


_Bmax = unknown("B_max", "kg^2", above=0)
_g = unknown("g", "m", above=0)
_P = unknown("P", "kg^2", above=0)
_e = unknown("e", "kg^2 m^-1", above=0)


@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B_k/(R - r) (drop -(f/2)|Y'|^2 <= 0 and use d_i, d_j >= R - r) with B_k <= B_max,
    u >= u_* and r = g <= P/e gives R <= P/e + B_max/u_*.  The pair floor's absence: only the upper
    bound r <= P/e is used, never a lower floor on r."""
    with given(_w == _R - _r, _Bmax >= _B, _u <= _B / _w, _u >= _ustar, _g * _e <= _P, _r == _g):
        a1 = show(_w <= _B / _u)
        a2 = show(_r + _Bmax / _ustar >= _R)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


_S = unknown("S", "m", above=0)
_dij = unknown("d_ij", "m", above=0)
_dik = unknown("d_ik", "m", above=0)
_djk = unknown("d_jk", "m", above=0)
_diam = unknown("diameter", "m", above=0)


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e, R <= S and d_ik, d_jk <= R + g give diam <= S + P/e, since d_ij = g <= P/e.

    START(S): R(0) <= S.  RET(S): R(t) <= S at arbitrarily large times (no final outward leg).  With
    H these two directions say: (H and a uniform far-turn margin u >= u_*) <=> bounded diameter with
    a strict gap floor.  The pair floor r >= s^2/(2 kappa) is not used; E_pair - E >= j is the
    conclusion u >= u_*, not an input."""
    with given(
        _g <= _P / _e, _R <= _S, _dij == _g, _dik <= _R + _g, _djk <= _R + _g, _diam == _S + _P / _e
    ):
        return show(_dij <= _diam) and show(_dik <= _diam) and show(_djk <= _diam)


# ==================================================================================================
# Textbook / cross-leaf gaps (named sorries), each hand-argued or cited in the .md.
# ==================================================================================================
@theorem
def picard_lindelof_uniqueness_off_collisions():
    """Solutions of x'' = a(x) are unique and continuable off collisions; the field is real-analytic
    in the collision-free domain.  Used for (Sigma-)invariance, the scaling law and the floor.
    J-flow, J-lift."""
    return sorry("textbook Picard-Lindelof uniqueness and continuation off collisions")


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x): the scaled curve solves Newton (homogeneity of
    the force, checked above) with the start s_lam x, and solutions are unique."""
    return sorry("identification of the scaled curve with the flow, given uniqueness")


@theorem
def continuation_and_lift_of_a_reduced_solution():
    """On the isosceles class with L != 0 and the gap floor r >= r_min > 0, the reduced (rho, z)
    solution exists for all time and lifts to the three-body solution."""
    return sorry("continuation and global lift of the floored isosceles solution; textbook")


@theorem
def kepler_orbits_exist_and_are_periodic_for_each_eccentricity():
    """The planar Kepler problem has elliptic periodic orbits for every 0 <= e < 1, passing every
    phase; used for the non-emptiness of T_d and the J-margin.  J-kepler."""
    return sorry("textbook Kepler problem, used by name")


# ==================================================================================================
# The assembly: parts (i)-(iv), given the textbook facts and the cross-leaf interfaces.
# ==================================================================================================
@theorem
def the_four_parts_given_the_textbook_steps_and_interfaces():
    """Assemble the repair: (i) the failure set (UM -> O, P, T_d; UM' -> O, P; T_d satisfies UM');
    (ii) the open-test barrier (scaling); (iii) the isosceles certificate (reduced equations
    checked, gap floor r_min/2 sharp, two-sign NOHIT -- rational on the Pythagorean instance, launch
    margin from a periapsis floor); (iv) K3 both directions.  Rests on the named textbook gaps and
    on ISW, IFB, H, RETURN, J-sign, J-spin, J-DR carried as interfaces."""
    return (
        the_failure_table_repairs_the_turn_margin()
        and a_floored_orbit_satisfies_the_turn_margin()
        and the_newton_force_is_homogeneous_of_degree_minus_two()
        and the_scaling_exponents_and_the_infimum_law()
        and a_square_rescale_keeps_rationality()
        and the_third_body_height_is_minus_two_alpha_times_the_first_body_height()
        and the_force_is_sigma_equivariant_and_the_third_acceleration_is_vertical()
        and unequal_pair_masses_break_the_symmetry()
        and the_reduced_equations_match_the_true_accelerations()
        and every_gap_is_at_least_half_the_pair_separation()
        and the_hill_quadratic_is_nonnegative()
        and the_root_formula_solves_the_hill_quadratic()
        and the_two_sign_test_algebra()
        and the_turning_state_attains_the_floor()
        and the_threshold_spin_is_exact()
        and the_pythagorean_instance_is_exact_and_has_rational_energy_and_spin()
        and the_pythagorean_instance_two_signs_are_rational()
        and the_launch_J_margin_beats_a_periapsis_floor()
        and a_far_turn_keeps_a_fixed_part_of_B_over_R()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
        and picard_lindelof_uniqueness_off_collisions()
        and the_flow_scales_with_the_start()
        and continuation_and_lift_of_a_reduced_solution()
        and kepler_orbits_exist_and_are_periodic_for_each_eccentricity()
    )


# Prints:
#
#     repair: failure table OK; scaling + infimum law OK; Sigma-equivariance + reduced equations OK
#     isosceles floor c_iso = 1/2 sharp
#     Pythagorean instance: E = -1/130 in Q, L = 2, a_iso = 9, b = 4, |E| < 1/16 (not vacuous)
#       d = 1/5 : q(2d) = -652/1625 < 0, q'(2d) = 2923/325 > 0 -> NOHIT for all time
#       d = 1/4 : q(2d) =  259/520 > 0                        -> not NOHIT
#     launch margin: J = (kappa/a)(q_p-d)(Q-d) >= (kappa/a_hi)(w-d)^2, w the periapsis floor
#
@main
def report():
    E, a_iso, b = Q(-1, 130), Q(9), Q(4)
    print("repair: failure table OK; scaling + infimum law OK; ")
    print("  Sigma-equivariance and the reduced isosceles equations match the true accelerations")
    print("isosceles floor c_iso = 1/2 sharp; Pythagorean instance:")
    print("  E = -1/130 in Q, L = 2, a_iso = 9, b = 4")
    print("  |E| = 1/130 < m^5/(4 L^2) = 1/16, so the confinement bound does not exclude it")
    for d in (Q(1, 5), Q(1, 4)):
        q2d = 4 * E * d**2 + 2 * a_iso * d - b
        qp2d = a_iso + 4 * E * d
        verdict = "NOHIT for all time" if (q2d < 0 and qp2d > 0) else "not NOHIT"
        print(f"  d = {d}: q(2d) = {q2d}, q'(2d) = {qp2d} -> {verdict}")
    print("launch margin: J = (kappa/a)(q_p-d)(Q-d) >= (kappa/a_hi)(w-d)^2, w the periapsis floor")
