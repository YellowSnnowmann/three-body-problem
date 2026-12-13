"""Exact checks for the lemma c1-b1-isosceles-subspace-invariant-and-rational (core c1-drift, strategy B).

Joins by reading (no program checks them; they are in the md):
  1. Picard-Lindelof uniqueness and continuation for the 3-body ODE off collisions (textbook, used by hand).
  2. The Lagrangian/Hamiltonian derivation of the md (sections 3 and 4) is a hand proof; here only its
     rational arithmetic is checked, at exact points where every distance is itself rational
     (Pythagorean triples), so no square root is ever taken.
  3. Global existence and the Hill barrier (md section 6): the algebra of the floor is checked on one
     exact instance; the analytic steps are hand joins and named sorries.
  4. Hu, Liu, Ou, Salomao, Yu (JEMS 2023, form (1.1)): the md says what was seen. Nothing here rests on it.
  5. The repo's definition of launch and far body was not re-read: md section 7 states the exact
     inequality instead.
No float is used.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def sub(a, b):
    return [p - q for p, q in zip(a, b)]


def add(a, b):
    return [p + q for p, q in zip(a, b)]


def scale(c, a):
    return [c * p for p in a]


def dist(a, b):
    d = sub(a, b)
    r = rsqrt(sum(t * t for t in d))
    if r is None:
        raise ValueError("distance is not rational at this test point")
    return r


def accel(G, masses, pos):
    """Newton accelerations of all bodies, exact. All mutual distances must be rational."""
    out = []
    for i in range(3):
        a = [Q(0)] * 3
        for j in range(3):
            if j != i:
                d = dist(pos[j], pos[i])
                a = add(a, scale(G * masses[j] / d**3, sub(pos[j], pos[i])))
        out.append(a)
    return out


def R(v):
    """Rotation by pi about the z axis."""
    return [-v[0], -v[1], v[2]]


# (m, m3, G, (x, y, z)) with rho = |(x,y)| and s = sqrt(rho^2 + (kappa z)^2) both rational.
# kappa = 1 + 2 m / m3. Test 1: rho = 5, kappa z = 12, s = 13. Test 2: rho = 8, kappa z = 15, s = 17.
CASES = [
    (Q(6), Q(1), Q(1), [Q(3), Q(4), Q(12, 13)]),
    (Q(3, 2), Q(1, 2), Q(7, 5), [Q(8), Q(0), Q(15, 7)]),
]


def kappa(m, m3):
    return 1 + 2 * m / m3


def full_state(m, m3, x1):
    alpha = m / m3
    z = x1[2]
    return [x1, R(x1), [Q(0), Q(0), -2 * alpha * z]]


# ------------------------------------------------------------------ the data and the centre of mass


@theorem
def the_third_body_height_is_minus_two_alpha_z():
    """m z + m z + m3 w = 0 gives w = -2 (m/m3) z, rational when m, m3, z are."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        cm = [sum(mass * p[k] for mass, p in zip((m, m, m3), pos)) for k in range(3)]
        if cm != [0, 0, 0]:
            return False
        if pos[2][2] != -2 * (m / m3) * x1[2]:
            return False
    return True


@theorem
def kappa_is_one_plus_two_alpha():
    """kappa = 1 + 2 m/m3 = 1 + 2 alpha, the coefficient in the potential of form (1.1)."""
    m, m3 = Q(6), Q(1)
    return kappa(m, m3) == 1 + 2 * (m / m3) == 13


@theorem
def third_body_is_kappa_z_from_each_of_the_pair_vertically():
    """w - z = -kappa z, so d13^2 = rho^2 + kappa^2 z^2 exactly."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        k = kappa(m, m3)
        if pos[2][2] - x1[2] != -k * x1[2]:
            return False
        d2 = sum(t * t for t in sub(pos[2], pos[0]))
        if d2 != x1[0] ** 2 + x1[1] ** 2 + (k * x1[2]) ** 2:
            return False
    return True


# ------------------------------------------------------------------ equivariance of the force


@theorem
def the_force_commutes_with_the_symmetry_sigma():
    """Sigma(x1,x2,x3) = (R x2, R x1, R x3). At symmetric data Sigma fixes x, and the acceleration
    triple is Sigma-fixed: a2 = R a1, a3 = R a3 (so a3 is vertical). Exact, at points with rational distances."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        a = accel(G, (m, m, m3), pos)
        if a[1] != R(a[0]):
            return False
        if a[2] != R(a[2]) or a[2][0] != 0 or a[2][1] != 0:
            return False
        # centre of mass does not accelerate
        if [m * a[0][k] + m * a[1][k] + m3 * a[2][k] for k in range(3)] != [0, 0, 0]:
            return False
    return True


@theorem
def the_force_commutes_with_sigma_at_a_generic_nonsymmetric_point():
    """a(Sigma x) = Sigma a(x) holds for every x when m1 = m2, not only at fixed points.
    The point has rational pairwise distances: (0,0,0), (3,4,0), (3,4,12)... chosen with m1 = m2 = 2."""
    m, m3, G = Q(2), Q(5), Q(3, 4)
    x = [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(3), Q(4), Q(12)]]  # d12 = 5, d13 = sqrt(9+16+144) = 13, d23 = 12
    sx = [R(x[1]), R(x[0]), R(x[2])]
    a = accel(G, (m, m, m3), x)
    sa = accel(G, (m, m, m3), sx)
    img = [R(a[1]), R(a[0]), R(a[2])]
    return sa == img


@theorem
def unequal_pair_masses_break_the_symmetry():
    """With m1 != m2 the same check fails: the symmetry needs m1 = m2 (md section 2)."""
    G = Q(1)
    masses = (Q(2), Q(3), Q(5))
    x = [[Q(0), Q(0), Q(0)], [Q(3), Q(4), Q(0)], [Q(3), Q(4), Q(12)]]
    sx = [R(x[1]), R(x[0]), R(x[2])]
    a = accel(G, masses, x)
    sa = accel(G, masses, sx)
    img = [R(a[1]), R(a[0]), R(a[2])]
    return sa != img


# ------------------------------------------------------------------ the reduced equations in physical time


def reduced_rho_ddot(G, m, m3, rho, z, ell):
    s3 = (rho**2 + kappa(m, m3) ** 2 * z**2)
    s = rsqrt(s3)
    return ell**2 / rho**3 - G * m / (4 * rho**2) - G * m3 * rho / s**3


def reduced_z_ddot(G, m, m3, rho, z):
    s = rsqrt(rho**2 + kappa(m, m3) ** 2 * z**2)
    return -G * m3 * kappa(m, m3) * z / s**3


@theorem
def the_reduced_equations_match_the_true_accelerations():
    """rho'' = ell^2/rho^3 - G m/(4 rho^2) - G m3 rho/s^3 and z'' = -G m3 kappa z/s^3, where
    rho'' = a1.e_rho + ell^2/rho^3 and z'' = a1_z. The tangential acceleration is zero (ell conserved)."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        a = accel(G, (m, m, m3), pos)
        rho = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        e_rho = [x1[0] / rho, x1[1] / rho]
        e_th = [-x1[1] / rho, x1[0] / rho]
        for ell in (Q(0), Q(1, 3), Q(-2)):
            radial = a[0][0] * e_rho[0] + a[0][1] * e_rho[1]
            if radial + ell**2 / rho**3 != reduced_rho_ddot(G, m, m3, rho, x1[2], ell):
                return False
        if a[0][0] * e_th[0] + a[0][1] * e_th[1] != 0:
            return False
        if a[0][2] != reduced_z_ddot(G, m, m3, rho, x1[2]):
            return False
        # the third body: w'' = -2 alpha z''
        if a[2][2] != -2 * (m / m3) * a[0][2]:
            return False
    return True


@theorem
def the_scaled_hamiltonian_equations_are_the_same_up_to_the_time_scale_c_squared():
    """Form (1.1) with the vertical mass kappa: pr' = w2/r^3 - 1/r^2 - 4/alpha r/s^3, (kappa z')' = -4/alpha kappa^2 z/s^3
    in time tau = c t, c^2 = G m/4, varpi^2 = 4 ell^2/(G m). Then c^2 times these equal the physical ones."""
    for m, m3, G, x1 in CASES:
        rho = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        k = kappa(m, m3)
        alpha = m / m3
        s = rsqrt(rho**2 + k**2 * x1[2] ** 2)
        c2 = G * m / 4
        for ell in (Q(0), Q(1, 3), Q(-2)):
            w2 = 4 * ell**2 / (G * m)
            pr_dot = w2 / rho**3 - 1 / rho**2 - 4 / alpha * rho / s**3
            if c2 * pr_dot != reduced_rho_ddot(G, m, m3, rho, x1[2], ell):
                return False
        z_dd = -(4 / alpha) * k * x1[2] / s**3  # (kappa z')'/kappa
        if c2 * z_dd != reduced_z_ddot(G, m, m3, rho, x1[2]):
            return False
    return True


@theorem
def varpi_squared_and_the_scaled_phase_point_are_rational_for_rational_data():
    """varpi^2 = 4 (x vy - y vx)^2/(G m) is rational, and so are u = r^2, pi = p_r/(2r) = (x vx + y vy)/(2 u), z, p_z.
    r itself is not rational in general (here x = y = 1)."""
    G, m = Q(1), Q(1)
    x, y, vx, vy = Q(1), Q(1), Q(1, 3), Q(-1, 5)
    ell = x * vy - y * vx
    u = x * x + y * y
    pi = (x * vx + y * vy) / (2 * u)
    return ell == Q(-8, 15) and 4 * ell**2 / (G * m) == Q(256, 225) and u == 2 and pi == Q(1, 30) and rsqrt(u) is None


@theorem
def the_conserved_energy_is_not_rational_in_general():
    """E contains 1/rho and 1/s; with x = y = 1 and a rational z these are not rational, so h = 2E/(G m^2) is in
    a quadratic extension. (The sign of E is the repo's F1 problem, not touched here.)"""
    m, m3, z = Q(1), Q(1), Q(1, 7)
    rho2 = Q(2)
    s2 = rho2 + kappa(m, m3) ** 2 * z**2
    return rsqrt(rho2) is None and rsqrt(s2) is None


# ------------------------------------------------------------------ the three gaps


@theorem
def the_three_gaps_in_terms_of_r_and_z():
    """d12 = 2r, d13 = d23 = sqrt(r^2 + kappa^2 z^2) = sqrt(r^2 + (1+2 alpha) q^2) with q^2 = kappa z^2."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        rho = rsqrt(x1[0] ** 2 + x1[1] ** 2)
        k = kappa(m, m3)
        alpha = m / m3
        q2 = k * x1[2] ** 2
        if dist(pos[0], pos[1]) != 2 * rho:
            return False
        if dist(pos[0], pos[2]) != dist(pos[1], pos[2]):
            return False
        if dist(pos[0], pos[2]) ** 2 != rho**2 + (1 + 2 * alpha) * q2:
            return False
        if rsqrt(rho**2 + (1 + 2 * alpha) * q2) != dist(pos[0], pos[2]):
            return False
    return True


@theorem
def a_unique_nearest_pair_is_the_pair_one_two():
    """d13 = d23 always, so a strict minimum among the three gaps can only be d12.
    d12 < d13 iff 4 r^2 < r^2 + kappa^2 z^2 iff 3 r^2 < kappa^2 z^2. Checked at both test points."""
    for m, m3, G, x1 in CASES:
        pos = full_state(m, m3, x1)
        d = [dist(pos[0], pos[1]), dist(pos[0], pos[2]), dist(pos[1], pos[2])]
        rho2 = x1[0] ** 2 + x1[1] ** 2
        k = kappa(m, m3)
        if d[1] != d[2]:
            return False
        if (d[0] < d[1]) != (3 * rho2 < (k * x1[2]) ** 2):
            return False
    return True


# ------------------------------------------------------------------ the Hill floor (algebra only)


@theorem
def the_floor_root_formula_on_an_exact_instance():
    """f(r) = w2/(2 r^2) - A/r. With A = 5, w2 = 2, r0 = 1/2: h = f(r0) = -6. The roots of f = h are 1/2 and 1/3,
    the smaller is w2/(A + sqrt(A^2 + 2 h w2)) = 2/(5 + 1) = 1/3, and 1/3 >= w2/(2A) = 1/5."""
    A, w2 = Q(5), Q(2)
    f = lambda r: w2 / (2 * r * r) - A / r  # noqa: E731
    h = f(Q(1, 2))
    disc = A * A + 2 * h * w2
    root = w2 / (A + rsqrt(disc))
    return h == -6 and f(Q(1, 3)) == h and root == Q(1, 3) and root >= w2 / (2 * A)


@theorem
def the_hill_region_is_empty_above_the_critical_value():
    """f has minimum -A^2/(2 w2) at r = w2/A. At A = 5, w2 = 2: -25/4 at r = 2/5."""
    A, w2 = Q(5), Q(2)
    f = lambda r: w2 / (2 * r * r) - A / r  # noqa: E731
    rmin = w2 / A
    return f(rmin) == -A * A / (2 * w2) and f(rmin) == Q(-25, 4)


# ------------------------------------------------------------------ not shown by the program


@theorem
def picard_lindelof_uniqueness_for_the_three_body_ode():
    """Two solutions of the Newton equations with equal data at one time agree on the common interval of existence."""
    return sorry("textbook ODE uniqueness (the field is C^1 off collisions); used by hand in md sections 2 and 5")


@theorem
def the_lift_of_a_reduced_solution_is_a_three_body_solution_for_all_time():
    """For ell != 0 the reduced solution is global: r >= r_- > 0 and |p|^2 <= 2(h + A^2/(2 w2)), so no finite-time blow-up."""
    return sorry("continuation argument of md section 6, hand join: bounded momenta, r bounded below, linear growth")


@theorem
def the_machine_checks_instances_not_the_identities():
    """The equations of motion of section 4 are proved by hand for all data. The program checks them at exact points."""
    return sorry("a symbolic identity prover for the reduction is not used; instances at md section 4 only")


@main
def show():
    m, m3, G, x1 = CASES[0]
    pos = full_state(m, m3, x1)
    print("masses", m, m, m3, "kappa", kappa(m, m3), "alpha", m / m3)
    print("positions", pos)
    print("gaps", dist(pos[0], pos[1]), dist(pos[0], pos[2]), dist(pos[1], pos[2]))
