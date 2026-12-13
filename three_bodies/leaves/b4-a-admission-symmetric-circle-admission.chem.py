"""Exact checks for the lemma b4-a-admission-symmetric-circle-admission (node A, core c1-drift).

Admission-side decision for the equal-mass isosceles family, plus the vacuity arithmetic of the
c1-b5 circle format. The program checks arithmetic and exact inequalities at rational points only.
No float is used. It never proves an identity for all data, and it checks no dynamics.

Joins made by reading (no program checks them; they are written out in the md):
  J1. Picard-Lindelof uniqueness and continuation for the three-body ODE off collisions
      (textbook; used by hand). Same join as c1-b1.
  J2. The reduced-equation derivation is the hand proof of c1-b1 sections 3 and 4. Here only its
      rational arithmetic is checked, at points where every distance is rational.
  J3. The O-P-B turn trichotomy of c1-b3 section 4 (Lemma T) and the turn facts of K3. Used as the
      named sorry `the_total_M1_trichotomy`; the threshold arithmetic is checked here.
  J4. c1-b5 Theorem V (Jordan-Brouwer separation in M = S^2 x R, the swept torus, the two escape
      witnesses). Used as the named sorry `the_circle_format_traps_or_separates`.
  J5. Subtree H owns the polar-band (Sitnikov-type) invariant dynamics of this family. It is an
      external interface only; nothing from H is assumed.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def rsqrt(x):
    """Exact square root of a non-negative Fraction that is a perfect square; None otherwise."""
    if x < 0:
        return None
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Q(a, b) if a * a == n and b * b == d else None


def R(v):
    """Rotation by pi about the z axis: the involution that swaps the equal pair."""
    return [-v[0], -v[1], v[2]]


def kappa1(m, m3):
    """The vertical mass kappa_1 = 1 + 2 m/m3 of c1-b1 (not the c1-b4 regime parameter)."""
    return 1 + 2 * m / m3


def full_state(m, m3, x1, v1):
    """Rational isosceles start: pair swapped by R, third body forced on the axis."""
    alpha = m / m3
    return (
        [x1, R(x1), [Q(0), Q(0), -2 * alpha * x1[2]]],
        [v1, R(v1), [Q(0), Q(0), -2 * alpha * v1[2]]],
    )


# ------------------------------------------------------------------ 1. exact start-side admission

# (m, m3, G, body-1 position, velocity). Every distance needed below is rational at these points.
PYTHAGOREAN = (Q(1), Q(1), Q(1), [Q(3), Q(4), Q(4)], [Q(1), Q(0), Q(1)])  # r = 5, s = 13
NONPYTHAGOREAN = (Q(1), Q(1), Q(1), [Q(1), Q(1), Q(0)], [Q(1, 3), Q(-1, 5), Q(2)])


@theorem
def the_symmetric_start_is_rational_with_zero_centre_of_mass_and_momentum():
    """From rational m = m1 = m2, m3 and rational body-1 data the whole isosceles start is
    rational: body 2 = R body 1, body 3 = (0,0,-2 alpha z), centre of mass and momentum vanish."""
    for m, m3, _G, x1, v1 in (PYTHAGOREAN, NONPYTHAGOREAN):
        pos, vel = full_state(m, m3, x1, v1)
        alpha = m / m3
        if pos[1] != R(x1) or pos[2] != [Q(0), Q(0), -2 * alpha * x1[2]]:
            return False
        cm = [sum(mass * p[k] for mass, p in zip((m, m, m3), pos, strict=True)) for k in range(3)]
        mom = [sum(mass * w[k] for mass, w in zip((m, m, m3), vel, strict=True)) for k in range(3)]
        if cm != [Q(0), Q(0), Q(0)] or mom != [Q(0), Q(0), Q(0)]:
            return False
        if any(not isinstance(t, Q) for p in pos + vel for t in p):
            return False
    return True


@theorem
def the_reduced_canonical_phase_point_is_rational_when_r_is_not():
    """u = x^2+y^2, pi = (x vx + y vy)/(2u), z, p_z = kappa_1 vz are rational, and varpi^2 =
    4 ell^2/(G m) with ell = x vy - y vx is rational, even at x = y = 1 where r = sqrt(2) is not."""
    m, _m3, G, x1, v1 = NONPYTHAGOREAN
    x, y, z = x1
    vx, vy, vz = v1
    u = x * x + y * y
    pi = (x * vx + y * vy) / (2 * u)
    p_z = kappa1(m, NONPYTHAGOREAN[1]) * vz
    ell = x * vy - y * vx
    varpi2 = 4 * ell * ell / (G * m)
    rational = all(isinstance(t, Q) for t in (u, pi, z, p_z, ell, varpi2))
    return rational and u == 2 and rsqrt(u) is None and ell == Q(-8, 15)


@theorem
def the_reduced_energy_is_rational_exactly_for_pythagorean_data():
    """E = T + U with T = m(rho'^2 + rho^2 th'^2) + m kappa_1 z'^2 and U = -G[m^2/(2 rho) +
    2 m m3/s]. It lies in Q + Q/r + Q/s. At (3,4,4), m = m3 = 1: rho = 5, s = 13, E = 487/130
    rational; at x = y = 1 it is not (1/rho and 1/s are irrational)."""
    m, m3, G, x1, v1 = PYTHAGOREAN
    x, y, z = x1
    vx, vy, vz = v1
    rho = rsqrt(x * x + y * y)
    k = kappa1(m, m3)
    s = rsqrt(x * x + y * y + (k * z) ** 2)
    rho_dot = (x * vx + y * vy) / rho
    th_dot = (x * vy - y * vx) / (rho * rho)
    T = m * (rho_dot * rho_dot + rho * rho * th_dot * th_dot) + m * k * vz * vz
    U = -G * (m * m / (2 * rho) + 2 * m * m3 / s)
    E = T + U
    if not (rho == 5 and s == 13 and Q(487, 130) == E and isinstance(E, Q)):
        return False
    m2, m32, _G2, x12, _v12 = NONPYTHAGOREAN
    rho2 = rsqrt(x12[0] ** 2 + x12[1] ** 2)
    s2 = rsqrt(x12[0] ** 2 + x12[1] ** 2 + (kappa1(m2, m32) * x12[2]) ** 2)
    return rho2 is None and s2 is None


@theorem
def kappa_one_is_a_square_exactly_for_the_special_mass_ratio():
    """q = sqrt(kappa_1) z is rational iff kappa_1 = 1 + 2 m/m3 is a rational square.
    m3 = 2m/(n^2 - 1) gives kappa_1 = n^2; n = 2 gives m3 = 2m/3, kappa_1 = 4, and q = 2z."""
    m = Q(1)
    n = Q(2)
    m3 = 2 * m / (n * n - 1)
    k = kappa1(m, m3)
    z = Q(3, 7)
    q = rsqrt(k) * z
    return k == n * n == 4 and q == 2 * z and rsqrt(kappa1(Q(1), Q(1))) is None


@theorem
def the_time_scale_is_rational_exactly_when_G_times_m_is_a_square():
    """c = sqrt(G m)/2 is rational iff G m is a rational square: G m = 1 gives c = 1/2, G m = 2
    gives c = sqrt(2)/2, irrational."""
    return rsqrt(Q(1)) == 1 and rsqrt(Q(2)) is None and rsqrt(Q(1)) / 2 == Q(1, 2)


@theorem
def the_nearest_pair_inequality_is_decidable_exactly():
    """d13 = d23 always, so a strict nearest pair can only be {1,2}: d12 < d13 iff
    3 u < kappa_1^2 z^2, a rational inequality on the rational phase point (c1-b1 section 7)."""
    m, m3, _G, x1, _v1 = PYTHAGOREAN
    x, y, z = x1
    u = x * x + y * y
    k = kappa1(m, m3)
    lhs = 3 * u  # 75
    rhs = (k * z) ** 2  # 144
    rho = rsqrt(x * x + y * y)
    d12 = 2 * rho
    d13 = rsqrt(x * x + y * y + (k * z) ** 2)
    return lhs < rhs and d12 == 10 and d13 == 13 and d12 < d13


# ----------------------------------------------------- 2. far section and the launch threshold


def far_section_threshold(alpha, E):
    """c1-b3 section 3a: S1 = 8 P_K3/|E| with P_K3 = 1 + 2 alpha (m1 = m2 = 1, m3 = alpha)."""
    return 8 * (1 + 2 * alpha) / abs(E)


@theorem
def the_launch_threshold_is_the_c1_b3_far_section():
    """With m1 = m2 = 1, m3 = alpha: P_K3 = m^2 + 2 m m3 = 1 + 2 alpha and S1 = 8 P_K3/|E|.
    A launch is an outward crossing of R = |zeta| = S1; type-B orbits have sup|zeta| finite, so
    they can launch only if their bound reaches S1."""
    alpha = Q(1)
    E = Q(-4, 5)
    return 1 + 2 * alpha == 3 and far_section_threshold(alpha, E) == 30


@theorem
def the_regime_parameter_of_the_exact_instance_is_below_one_quarter():
    """The instance alpha = 1, varpi = 1/2, E = -4/5 is regime B: kappa = varpi^2 |E| = 1/5."""
    varpi = Q(1, 2)
    E = Q(-4, 5)
    kappa = varpi * varpi * abs(E)
    return kappa == Q(1, 5) and kappa < Q(1, 4)


# ------------------------------------------------------------------ 3. the vacuity arithmetic


@theorem
def the_collar_trap_bound_is_below_the_launch_threshold():
    """b5 section 7 (float, evidence): the Euler-collar circles near dD have max|zeta| of order 0.8.
    Take the rational stand-in Z_T = 4/5. Against S1 = 30 (the exact instance) Z_T < S1, so no orbit
    trapped at |zeta| <= Z_T crosses R = S1: it has no launch and is not M1."""
    Z_T = Q(4, 5)
    S1 = far_section_threshold(Q(1), Q(-4, 5))
    return Z_T < S1 and Q(146, 5) == S1 - Z_T


@theorem
def a_bound_below_the_threshold_forbids_every_crossing():
    """Order arithmetic: if sup|zeta| <= Z_T < S1 then |zeta(t)| < S1 for all t, so the far section
    {R = S1} is never met. Checked on the exact instance."""
    Z_T = Q(4, 5)
    S1 = Q(30)
    samples = [Q(0), Z_T, -Z_T, Z_T / 2, -Z_T / 2]
    return all(abs(v) <= Z_T and Z_T < S1 for v in samples)


# ------------------------------------------------------------------ 4. the exact Hill decision


@theorem
def the_hill_threshold_and_bound_are_exact():
    """c1-b6 section 4 (set H): E*(L) = -G^2 m^5/(4 L^2) is the minimum of the pair-alone potential
    V_p(rho) = L^2/(4 m rho^2) - G m^2/(2 rho); reached at rho* = L^2/(G m^3). If E < E*(L) then
    |zeta| <= 2 G m M/(E* - E)."""
    G, m, M, L = Q(1), Q(1), Q(3), Q(1)
    Estar = -G * G * m**5 / (4 * L * L)
    rho_star = L * L / (G * m**3)

    def Vp(rho):
        return L * L / (4 * m * rho * rho) - G * m * m / (2 * rho)

    E = Q(-1, 2)
    bound = 2 * G * m * M / (Estar - E)
    return Estar == Q(-1, 4) and rho_star == 1 and Vp(rho_star) == Estar and bound == Q(24)


# -------------------------------------------------------------- 5. not shown by the program


@theorem
def picard_lindelof_uniqueness_for_the_three_body_ode():
    """Two solutions with equal data at one time agree on the common interval of existence."""
    return sorry("textbook ODE uniqueness, C^1 field off collisions; join J1 (md section 2)")


@theorem
def the_total_M1_trichotomy():
    """Every isosceles orbit at E < 0, L != 0 is type B, P or O (c1-b3 section 4, Lemma T):
    bounded, a last outward leg, or oscillatory with turns of arbitrarily large height."""
    return sorry("c1-b3 Lemma T and K3 turn facts; join J3, a read dependency")


@theorem
def the_circle_format_traps_or_separates():
    """c1-b5 Theorem V: an invariant circle of P plus two escape witnesses traps its near side at
    |zeta| <= Z_T. Rests on Jordan-Brouwer separation in M = S^2 x R and on a-posteriori KAM."""
    return sorry("c1-b5 Theorem V + FHL n=1 KAM + Jordan-Brouwer; join J4, a read dependency")


@theorem
def rational_oscillatory_starts_exist_in_the_family():
    """Whether the family has a rational start of type O with the far-pair conditions (an M1 start)
    is open; quoted partial results (Alekseev, Moeckel) are for special mass ratios and are not read
    here. Not used. Join J5 is the H-owned polar-band interface."""
    return sorry("O-existence in the family is open; quoted results not read (H interface unused)")


@main
def show():
    m, m3, _G, x1, v1 = PYTHAGOREAN
    pos, _vel = full_state(m, m3, x1, v1)
    print("masses", m, m, m3, "kappa_1", kappa1(m, m3))
    print("positions", pos)
    print("S1", far_section_threshold(Q(1), Q(-4, 5)), "collar Z_T", Q(4, 5))
