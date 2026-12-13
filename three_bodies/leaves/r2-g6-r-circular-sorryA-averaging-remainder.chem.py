"""Exact algebra behind r2-g6-r-circular-sorryA-averaging-remainder.md.

Scaled so that kappa = G m = 1 and the inner semi-major axis is 1 (see the .md file).

Checked here, exactly (rational and Gaussian-rational arithmetic, no floats):
  1. The exact kinematics of an osculating orbit in the variables (h, E, phi):
     q = r e^(i phi), v = (kappa/h) i (e^(i phi) + E), r = h^2/(kappa (1 + E.qhat)).
     They give q x v = h, return E, and give phi' = h/r^2 = kappa^2 (1 + E.qhat)^2/h^3.
  2. The first antiderivative Z0 of the quadrupole series (3.1) of r6, and the exact
     second-step term Z1 that removes the slow-time derivative of Z0.
  3. The sharp range of the forced oscillation: |Z0|^2 = (17/4 - (5/2) x + (9/4) x^2) (mu3 R^-3)^2,
     x = cos 2u, so the minimum is 4 sqrt2/3 (not 3/2) and the maximum is 3.
  4. Sizes: the octupole oscillation constant 111/64, the Z1 constants 17/6 and 14/3,
     the tail exponents that decide which rates are small enough, the Lipschitz constants.
  5. The phase-error constant 4H/(9K) of the tail integral.

Joins by reading, checked by no program here (all listed again in the .md file):
  J1  r6's identities (3.1), (3.2), degree-3 zero mean, and E' formula (1.1).
  J2  The outer-orbit inputs (O1)-(O6), from r1 and the sorry-B leaf.
  J3  Every inequality and integral: integration by parts, the Gronwall closure, the
      Taylor remainder bound |D^k F| <= sqrt2 (k+1)! |x|^(-k-2).
  J4  Units: kappa = a_inf = 1 and the passage back.
No float run in this file. The float evidence is in the .md file (section 8), not kept as code.
"""

from fractions import Fraction as Frac

from chemlean import *


class Zc:
    """Gaussian rational."""

    def __init__(self, re=0, im=0):
        self.re, self.im = Frac(re), Frac(im)

    def __add__(self, o):
        return Zc(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Zc(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return Zc(self.re, -self.im)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


I = Zc(0, 1)  # noqa: E741


def zc(x):
    return x if isinstance(x, Zc) else Zc(x)


# A Laurent series in z = e^(i phi): dict {k: Zc}.
def dphi(s):
    return {k: Zc(0, k) * c for k, c in s.items() if k != 0}


def lsum(a, b):
    out = dict(a)
    for k, c in b.items():
        out[k] = out[k] + c if k in out else c
    return {k: c for k, c in out.items() if not (c.re == 0 and c.im == 0)}


def lscale(s, c):
    return {k: zc(c) * v for k, v in s.items()}


def lmul(a, b):
    out = {}
    for k1, c1 in a.items():
        for k2, c2 in b.items():
            out[k1 + k2] = out[k1 + k2] + c1 * c2 if (k1 + k2) in out else c1 * c2
    return {k: c for k, c in out.items() if not (c.re == 0 and c.im == 0)}


def lconj(s):
    return {-k: c.conj() for k, c in s.items()}


def leq(a, b):
    return lsum(a, lscale(b, -1)) == {}


# ----------------------------------------------------------------------------------------
# 1. Kinematics of an osculating orbit in (h, E, phi).


@theorem
def the_osculating_state_has_angular_momentum_h():
    """q = r (c, s), v = (kappa/h)(-(s+ey), c+ex), r kappa (1 + c ex + s ey) = h^2, c^2+s^2 = 1:
    q x v = q1 v2 - q2 v1 = h."""
    c, s, ex, ey, r, kap, h = (unknown(n) for n in ("c", "s", "ex", "ey", "r", "kap", "h"))
    with given(h > 0, kap > 0, c * c + s * s == 1, r * kap * (1 + c * ex + s * ey) == h**2,
               example=[c == 1, s == 0, ex == 0, ey == 0, r == 1, kap == 1, h == 1]):
        q1, q2 = r * c, r * s
        v1, v2 = -(kap / h) * (s + ey), (kap / h) * (c + ex)
        return show(q1 * v2 - q2 * v1 == h)


@theorem
def the_osculating_state_returns_the_eccentricity_vector():
    """E = -i h v/kappa - q/r in components: (h v2/kappa - q1/r, -h v1/kappa - q2/r) = (ex, ey)."""
    c, s, ex, ey, r, kap, h = (unknown(n) for n in ("c", "s", "ex", "ey", "r", "kap", "h"))
    with given(h > 0, kap > 0, r > 0, example=[c == 1, s == 0, ex == 0, ey == 0, r == 1, kap == 1, h == 1]):
        v1, v2 = -(kap / h) * (s + ey), (kap / h) * (c + ex)
        first = h * v2 / kap - r * c / r
        second = -h * v1 / kap - r * s / r
        return show(first == ex) and show(second == ey)


@theorem
def the_phase_runs_at_h_over_r_squared_which_is_a_function_of_h_E_phi():
    """h/r^2 with r = h^2/(kappa(1+x)), x = E.qhat: h/r^2 = kappa^2 (1+x)^2/h^3."""
    x, kap, h = unknown("x"), unknown("kap"), unknown("h")
    with given(h > 0, kap > 0, 1 + x > 0, example=[x == 0, kap == 1, h == 1]):
        r = h**2 / (kap * (1 + x))
        return show(h / r**2 == kap**2 * (1 + x) ** 2 / h**3)


# ----------------------------------------------------------------------------------------
# 2. Z0 and Z1.

# (3.1): the quadrupole series, sigma = +1, in units mu3 R^-3, z = e^(i phi), w = e^(i theta).
# Coefficients are kept with the w-power: key (k, m) means z^k w^m.
Q1 = {(1, 0): Zc(0, Frac(-1, 2)), (-1, 2): Zc(0, Frac(-9, 4)), (3, -2): Zc(0, Frac(3, 4))}
Z0 = {(1, 0): Zc(Frac(-1, 2)), (-1, 2): Zc(Frac(9, 4)), (3, -2): Zc(Frac(1, 4))}


def dphi2(s):
    return {(k, m): Zc(0, k) * c for (k, m), c in s.items() if k != 0}


def same2(a, b):
    keys = set(a) | set(b)
    zero = Zc(0)
    return all(a.get(k, zero) == b.get(k, zero) for k in keys)


@theorem
def z0_is_the_zero_mean_antiderivative_of_the_quadrupole_series():
    """d Z0/d phi = (3.1), and Z0 has no z^0 term (so the antiderivative is the zero-mean one)."""
    return same2(dphi2(Z0), Q1) and all(k != 0 for (k, m) in Z0)


def dt_z0(nu, omega):
    """Slow-time derivative of Z0 at fixed phi: c'/c = nu, w'/w = i m Omega."""
    out = {}
    for (k, m), c in Z0.items():
        out[(k, m)] = c * Zc(nu, m * omega)
    return out


def z1(nu, omega):
    """Z1 with d Z1/d phi = - d Z0/dt: coefficient b_k = i a_k / k."""
    return {(k, m): Zc(0, Frac(1, k)) * a for (k, m), a in dt_z0(nu, omega).items()}


@theorem
def z1_removes_the_slow_time_derivative_of_z0_exactly():
    """The identity d Z1/d phi + d Z0/dt = 0 is linear in (nu, Omega) and holds for the two
    basis vectors, hence for all; it is also checked at a third sample."""
    cases = [(1, 0), (0, 1), (Frac(3, 7), Frac(-5, 11))]
    for nu, om in cases:
        lhs = dphi2(z1(nu, om))
        rhs = {k: Zc(0) + c * Zc(-1) for k, c in dt_z0(nu, om).items()}
        if not same2(lhs, rhs):
            return False
    return True


@theorem
def the_z1_coefficient_sums_are_17_over_6_and_14_over_3():
    """|Z1| <= c (|nu| (1/2 + 9/4 + 1/12) + |Omega| (9/2 + 1/6)): both constants."""
    return Frac(1, 2) + Frac(9, 4) + Frac(1, 12) == Frac(17, 6) and Frac(9, 2) + Frac(
        1, 6
    ) == Frac(14, 3)


# ----------------------------------------------------------------------------------------
# 3. Sharp range of the forced oscillation (r6 gave [3/2, 3], with 3/2 not sharp).


@theorem
def the_forced_oscillation_modulus_squared_is_quadratic_in_cos_2u():
    """With w = e^(i theta) and phi - theta = u, Z0 e^(i theta)-free is g(u) = -(1/2)e^(iu)
    + (9/4)e^(-iu) + (1/4)e^(3iu). Then |g|^2 = 17/4 - (5/2) x + (9/4) x^2, x = cos 2u.
    Laurent check in z = e^(iu): x = (z^2 + z^-2)/2, x^2 = (1/4)(z^4 + 2 + z^-4)."""
    g = {1: Zc(Frac(-1, 2)), -1: Zc(Frac(9, 4)), 3: Zc(Frac(1, 4))}
    lhs = lmul(g, lconj(g))
    half = Frac(1, 2)
    x = {2: Zc(half), -2: Zc(half)}
    x2 = lmul(x, x)
    rhs = lsum(lsum({0: Zc(Frac(17, 4))}, lscale(x, Frac(-5, 2))), lscale(x2, Frac(9, 4)))
    return leq(lhs, rhs)


@theorem
def the_minimum_is_32_over_9_and_the_maximum_is_9():
    """On x in [-1, 1]: the vertex x = 5/9 gives 32/9 = (4 sqrt2/3)^2, the end x = -1 gives 9."""

    def value(x):
        return Frac(17, 4) - Frac(5, 2) * x + Frac(9, 4) * x * x

    vertex = Frac(5, 9)
    ok_vertex = value(vertex) == Frac(32, 9) and Frac(5, 2) / (2 * Frac(9, 4)) == vertex
    ends = value(Frac(-1)) == 9 and value(Frac(1)) == Frac(17, 4) - Frac(5, 2) + Frac(9, 4)
    # (9/4)(x - 5/9)^2 + 32/9 is the completed square:
    sq = all(
        value(t) == Frac(9, 4) * (t - vertex) ** 2 + Frac(32, 9)
        for t in (Frac(-1), Frac(0), Frac(1, 3), Frac(1))
    )
    return ok_vertex and ends and sq and Frac(32, 9) > Frac(9, 4)  # (3/2)^2 = 9/4 < 32/9


# ----------------------------------------------------------------------------------------
# 4. Sizes.


@theorem
def the_octupole_oscillation_antiderivative_constant_is_111_over_64():
    """(15/16)(3/2 + 1/10 + 1/4) = 111/64, from (3.2) with the z^0 term removed."""
    return Frac(15, 16) * (Frac(3, 2) + Frac(1, 10) + Frac(1, 4)) == Frac(111, 64)


@theorem
def the_tail_exponent_of_a_rate_r_to_the_minus_m_is_m_minus_three_halves():
    """int_t^inf R^-m ds <= sqrt(2/(3K)) R^-(m - 3/2)/(m - 3/2). Which rates give <= R^-4?
    Only m >= 11/2. The quadrupole boundary term has m = 3 (tail 3/2), the slow-time term
    after one integration by parts m = 9/2 (tail 3, NOT enough), after two m = 6 (tail 9/2)."""
    tail = lambda m: m - Frac(3, 2)  # noqa: E731
    return (
        tail(Frac(3)) == Frac(3, 2)
        and tail(Frac(9, 2)) == 3
        and tail(Frac(9, 2)) < 4
        and tail(Frac(11, 2)) == 4
        and tail(Frac(6)) == Frac(9, 2)
        and tail(Frac(4)) == Frac(5, 2)
        and tail(Frac(5)) == Frac(7, 2)
    )


@theorem
def the_slow_time_rates_are_r_to_the_minus_three_halves_relative():
    """c = R^-3: c'/c = -3 R'/R = O(R^-1/2 / R) = O(R^-3/2). The angle rate is
    Omega = h/R^2 = O(R^-2) (smaller). So the relative slow rate is R^-3/2 and
    R^-3 * R^-3/2 = R^-9/2 = rate m = 9/2 in the previous theorem."""
    return Frac(3) + Frac(3, 2) == Frac(9, 2) and Frac(4) + Frac(3, 2) == Frac(11, 2)


def lipschitz_constant(j):
    """Coefficient of phi_j (|E| + |eta|) in |Phi_j(X) - Phi_j(X0)|, |E|,|eta| <= 1/4:
    4 (5/3)^j [ (j+1) (3/2) (20/9) + (5/3)(6/5) ]."""
    return 4 * Frac(5, 3) ** j * ((j + 1) * Frac(3, 2) * Frac(20, 9) + Frac(5, 3) * Frac(6, 5))


@theorem
def the_lipschitz_constants_of_the_multipole_rates():
    """4 (5/3)^j [(10/3)(j+1) + 2]: j = 1 gives 4 (5/3)(26/3) = 520/9; with phi_1 = 2 mu3 R^-3
    the quadrupole constant is (1040/9) mu3 R^-3 < 116 mu3 R^-3."""
    ok1 = lipschitz_constant(1) == Frac(520, 9)
    ok2 = Frac(3, 2) * Frac(20, 9) == Frac(10, 3)
    return ok1 and ok2 and 2 * lipschitz_constant(1) < 116 and lipschitz_constant(2) > 0


@theorem
def the_omega_bound_for_the_phase_speed():
    """omega = (1 + x)^2/p^(3/2): d/dE <= 2 (5/4)/(3/4)^(3/2) < 4, d/d eta <= (3/2)(25/16)/(3/4)^(5/2) < 5.
    So |omega - 1| <= 5 (|E| + |eta|) on |E|, |eta| <= 1/4. Squares: (3/4)^3 = 27/64, (3/4)^5 = 243/1024."""
    d_e_sq = (Frac(5, 2)) ** 2 / Frac(27, 64)  # (2 (5/4))^2 / (3/4)^3
    d_eta_sq = (Frac(3, 2) * Frac(25, 16)) ** 2 / Frac(243, 1024)  # ((3/2)(25/16))^2/(3/4)^5
    return d_e_sq < 16 and d_eta_sq < 25


# ----------------------------------------------------------------------------------------
# 5. The tail integral.


@theorem
def the_phase_error_of_the_tail_integral_has_constant_4H_over_9K():
    """|theta - theta_inf| <= 2 H sqrt(2/(3K)) rho^(-1/2); with 1/v <= sqrt(2 rho/(3K)) the error
    is 2H (2/(3K)) int_R^inf rho^-4 = 2H (2/(3K)) R^-3/3 = (4H/(9K)) R^-3."""
    big_h, big_k = unknown("H"), unknown("K")
    with given(big_k > 0, big_h > 0):
        return show(2 * big_h * (2 / (3 * big_k)) / 3 == 4 * big_h / (9 * big_k))


@theorem
def the_radial_error_of_the_tail_integral_has_constant_c2_over_7K_sqrt_2K():
    """(c2/(2K sqrt(2K))) int_R^inf rho^(-9/2) = (c2/(2K sqrt(2K)))(2/7) R^(-7/2): squares of
    the constants: (1/(2K))^2/(2K) * (2/7)^2 = (1/(7K))^2 / (2K)."""
    big_k = unknown("K")
    with given(big_k > 0):
        lhs = (1 / (2 * big_k)) ** 2 / (2 * big_k) * (Frac(2, 7)) ** 2
        rhs = (1 / (7 * big_k)) ** 2 / (2 * big_k)
        return show(lhs == rhs)


@theorem
def the_leading_constants_multiply_to_three_sqrt_two_over_sixteen():
    """(15/16)(sqrt2/5) = 3 sqrt2/16, squares 9/128 (also in r6)."""
    return Frac(225, 256) * Frac(2, 25) == Frac(9, 128)


# ----------------------------------------------------------------------------------------
# 6. Unshown steps.


@theorem
def the_value_of_the_remainder_constant_is_not_evaluated():
    """sorry: C_A in |E - T - Z0| <= C_A R^-4 is a finite sum of the pieces listed in
    section 6 of the .md file, each given by a formula in the constants H, c2, C_W, c_A, c_a, K.
    The sum is not evaluated here."""
    return sorry("numerical value of C_A: sum of the explicit pieces of section 6")


@theorem
def the_spatial_case_is_not_treated():
    """sorry: in space the plane of the inner orbit moves (secular quadrupole torque is not zero)
    and the variables (h, E, phi) are replaced by (h vector, E vector, phase). Not done."""
    return sorry("spatial inner orbit: moving plane, and the cos^2 iota = 1/5 case")


@main
def show_the_result():
    print("Z0 sharp range: |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3; min^2 = 32/9, max^2 = 9")
    print("Z0 min^2 vs the old bound (3/2)^2:", Frac(32, 9), ">", Frac(9, 4))
    print("Lipschitz constants 4(5/3)^j[(10/3)(j+1)+2]:", [lipschitz_constant(j) for j in (1, 2, 3)])
