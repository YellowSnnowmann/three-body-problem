"""b4-p-parabolic-a7: the P3 limit binary and its exact rates.

The hand proof is in the .md file. This program checks only exact identities, exact
constants, and exact-rational samples. It carries no sorry.

Joins made by reading (no program checks them). Numbered as in the .md file.
  J1  The inner tide bound |U| <= 2 m3 r/(R-r)^3: the derivative norm ||Dg(x)|| = 2/|x|^3
      for g(x) = x/|x|^3, the segment lies at distance >= R - r from body 3, and the mean
      value form. Written out in the .md (Lemma J1).
  J2  The outer quadrupole bound |Z| <= 3 K nu r^2/(R-r)^4: the second-derivative norm
      ||D^2 g(x)|| <= 6/|x|^4, the dipole cancels, and sum m_i |d_i|^2 = nu m r^2. Written
      out in the .md (Lemma J2).
  J3  Conservation of total energy and angular momentum (textbook). Checked at samples by
      jacobi_energy_splits_at_rational_collinear_states.
  J4  H5: a classical solution on [t_c, inf) exists. A hypothesis, not shown.
  J5  The continuity bootstrap for r <= R/4 is hand (written out in the .md, Section 3.2).
  J6  The oscillating-remainder bound |int_t^inf \tilde F| <= C R^-3 (Lemma J6, Section 3.5)
      is hand; it is the only averaging step, and it is what makes the mean torque dominate.
Nothing here is a float run; every sample is exact rational.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def mul(c, a):
    return tuple(c * x for x in a)


# Pythagorean positions (so r is rational), exact rational velocities and tides.
POS = [(Q(3), Q(4), Q(12)), (Q(2), Q(3), Q(6)), (Q(1), Q(4), Q(8)), (Q(6), Q(2), Q(3))]
RAD = [Q(13), Q(7), Q(9), Q(7)]
VEL = [
    (Q(1, 2), Q(-1), Q(2)),
    (Q(3), Q(1, 3), Q(-1, 5)),
    (Q(-2), Q(5), Q(1, 7)),
    (Q(1), Q(1), Q(1)),
]
PERT = [
    (Q(1, 5), Q(-2), Q(3, 7)),
    (Q(0), Q(1), Q(-1)),
    (Q(2), Q(1, 2), Q(1, 3)),
    (Q(-1), Q(0), Q(4)),
]


@theorem
def runge_lenz_derivative_has_only_the_tide_terms():
    """A = u x s/m - q/r, s = q x u. With q'' = -m q/r^3 + U: A' = U x s/m + u x s'/m,
    s' = q x U. The Kepler part cancels exactly. Checked exactly at four rational states."""
    m = Q(5, 3)
    for q, r, u, U in zip(POS, RAD, VEL, PERT, strict=True):
        s = cross(q, u)
        ddq = add(mul(-m / r**3, q), U)
        sp = cross(q, U)
        if sp != cross(q, ddq):
            return False
        dq_over_r = sub(mul(1 / r, u), mul(dot(q, u) / r**3, q))
        Ap = sub(add(cross(ddq, s), cross(u, sp)), mul(0, q))
        Ap = sub(mul(1 / m, Ap), dq_over_r)
        want = add(mul(1 / m, cross(U, s)), mul(1 / m, cross(u, sp)))
        if Ap != want:
            return False
    return True


@theorem
def eccentricity_identity_e2_equals_one_plus_two_eps_s2_over_m2():
    """|A|^2 = 1 + 2 eps |s|^2/m^2 is an algebraic identity of (q, u), with
    eps = |u|^2/2 - m/r. Checked exactly at four rational states."""
    m = Q(5, 3)
    for q, r, u in zip(POS, RAD, VEL, strict=True):
        s = cross(q, u)
        A = sub(mul(1 / m, cross(u, s)), mul(1 / r, q))
        eps = dot(u, u) / 2 - m / r
        if dot(A, A) != 1 + 2 * eps * dot(s, s) / m**2:
            return False
    return True


@theorem
def jacobi_energy_splits_at_rational_collinear_states():
    """E = M_in eps + (M_out/2)|V|^2 - m3 (m1/rho1 + m2/rho2) exactly, in the centre frame,
    with M_in = m1 m2/m, M_out = m m3/K, q = x2 - x1, Y = x3 - (m1 x1 + m2 x2)/m.
    Checked exactly at rational collinear states (all distances rational)."""
    for m1, m2, m3, x1, x2, v1, v2 in (
        (Q(1), Q(1), Q(2), Q(4), Q(-2), Q(1), Q(2)),
        (Q(2), Q(1), Q(3), Q(3), Q(-3), Q(1, 2), Q(-1)),
    ):
        x3 = -(m1 * x1 + m2 * x2) / m3
        v3 = -(m1 * v1 + m2 * v2) / m3
        if m1 * x1 + m2 * x2 + m3 * x3 != 0 or m1 * v1 + m2 * v2 + m3 * v3 != 0:
            return False
        m = m1 + m2
        kin = (m1 * v1**2 + m2 * v2**2 + m3 * v3**2) / 2
        pot = m1 * m2 / abs(x1 - x2) + m1 * m3 / abs(x1 - x3) + m2 * m3 / abs(x2 - x3)
        e_tot = kin - pot
        q = x2 - x1
        u = v2 - v1
        r = abs(q)
        eps = u**2 / 2 - m / r
        big_v = v3 - (m1 * v1 + m2 * v2) / m
        m_in = m1 * m2 / m
        m_out = m * m3 / (m + m3)
        rhs = m_in * eps + m_out * big_v**2 / 2
        rhs = rhs - m3 * (m1 / abs(x3 - x1) + m2 / abs(x3 - x2))
        if e_tot != rhs:
            return False
    return True


@theorem
def the_constant_arithmetic_of_the_bounds():
    """128/27 <= 19/4 (inner tide, r <= R/4); 64/27 <= 12/5 (outer quadrupole, nu <= 1/4);
    (19/4)*4 = 19 (spin rate); (19/4)*8 = 38 (Runge-Lenz rate); the tail-integral exponents:
    for p, the integral of R^-p dt is R^(3/2-p), so (3/2)*(2/3) = 1, and the N case
    3/2 - 3/2 = 0, 3/2 - 1/2 = 1."""
    return (
        2 * Q(4, 3) ** 3 == Q(128, 27)
        and Q(128, 27) <= Q(19, 4)
        and Q(3 * 256, 4 * 81) == Q(64, 27)
        and Q(64, 27) <= Q(12, 5)
        and Q(19, 4) * 4 == 19
        and Q(19, 4) * 8 == 38
        and Q(3, 2) * Q(2, 3) == 1
        and Q(3, 2) - Q(3, 2) == 0
        and Q(3, 2) - Q(1, 2) == 1
    )


@theorem
def energy_step_keeps_the_binary_bound():
    """If R |E| >= (8/3) m3 m then (4/3) m3 m / R <= |E|/2, hence M_in eps <= E/2 < 0
    and a <= m1 m2/|E| = a_max. The bootstrap of Section 3.2."""
    rr, e, mm = unknown("R", above=0), unknown("E", above=0), unknown("mm", above=0)
    with given(rr * e >= 8 * mm / 3):
        return show(4 * mm / (3 * rr) <= e / 2)


@theorem
def the_radial_error_terms_are_below_a_quarter_of_the_kepler_term():
    """R >= 8 H^2/K and R >= 16 a_max give H^2/R^3 + (256/27) a_max^2/R^4 <= K/(4 R^2).
    The bound -5K/(4R^2) <= R'' <= -3K/(4R^2) of Section 3.3."""
    big_k, h2, amax, rr = (unknown(n) for n in ("K", "H2", "amax", "R"))
    with given(big_k > 0, h2 >= 0, amax >= 0, rr > 0, rr * big_k >= 8 * h2, rr >= 16 * amax):
        first = show(h2 / rr**3 <= big_k / (8 * rr**2), using=[8 * h2 <= rr * big_k])
        second = show(
            (256 * big_k * amax**2) / (27 * rr**4) <= big_k / (8 * rr**2),
            using=[rr * rr >= 256 * amax * amax],
        )
        return first and second


@theorem
def the_theta_of_the_radial_law_is_of_order_R_to_minus_two():
    """theta = -2 int_R^inf (h^2/rho^3 + Z.N) d rho, so |theta| <= H^2/R^2 + (512/81) K a_max^2/R^3
    with 512/81 = 2 (256/27)/3 (the integral of rho^-3 gives 1/(2R^2), of rho^-4 gives 1/(3R^3)).
    For R >= 1 this is <= b/R^2 with b = H^2 + (512/81) K a_max^2, so R' = sqrt(2K/R)(1+O(1/R))."""
    return 2 * Q(256, 27) / 3 == Q(512, 81)


@theorem
def the_spin_bound_makes_the_limit_eccentricity_less_than_one():
    """e^2 = 1 - 2 |eps| s^2/m^2. With |eps| >= x > 0 and s^2 >= y > 0, e^2 <= 1 - 2xy/m^2 < 1."""
    p, w, m, x, y = (unknown(n, above=0) for n in ("p", "w", "m", "x", "y"))
    with given(m > 0, p >= x, w >= y):
        return show(1 - 2 * p * w / m**2 <= 1 - 2 * x * y / m**2)


@theorem
def the_time_law_constant_is_nine_halves_K():
    """With A0 = (3/2) sqrt(2K): A0^2 = 9K/2, so (A0 t)^(2/3) = (9K/2)^(1/3) t^(2/3)."""
    big_k, w = unknown("K"), unknown("w")
    with given(big_k > 0, w > 0, w * w == 2 * big_k):
        a = Q(3, 2) * w
        return show(a * a == 9 * big_k / 2)


def avg_cos_pow(k):
    """Mean of cos^k over a circle."""
    return Q(0) if k % 2 else Q(comb(k, k // 2), 2**k)


@theorem
def kepler_second_moments_are_the_stated_ones():
    """<x^2> = a^2 (1+4e^2)/2 and <y^2> = a^2 (1-e^2)/2, with x = a(cosE - e), y = a g sinE,
    weight dM = (1 - e cosE) dE. Computed exactly from the moments of cos."""
    for e in (Q(1, 3), Q(1, 2), Q(4, 5)):
        poly = {0: e * e, 1: -2 * e - e**3, 2: 1 + 2 * e * e, 3: -e}
        ax2 = sum(cf * avg_cos_pow(k) for k, cf in poly.items())
        poly_y = {0: Q(1), 1: -e, 2: Q(-1), 3: e}
        ay2 = (1 - e * e) * sum(cf * avg_cos_pow(k) for k, cf in poly_y.items())
        if ax2 != (1 + 4 * e * e) / 2 or ay2 != (1 - e * e) / 2:
            return False
    return True


@theorem
def the_second_moment_difference_is_five_halves_a_squared_e_squared():
    """T_x - T_y = a^2 (1+4e^2)/2 - a^2 (1-e^2)/2 = (5/2) a^2 e^2, the tension that drives the
    secular torque. Checked as an identity in e."""
    e = unknown("e")
    return show((1 + 4 * e**2) / 2 - (1 - e**2) / 2 == Q(5, 2) * e**2)


@theorem
def the_mean_quadrupole_torque_has_the_stated_components():
    """For T = diag(Tx, Ty, 0) in the orbit axes and N = (nx, ny, nz) with |N| = 1,
    (T N) x N = (Ty ny nz, - Tx nx nz, (Tx - Ty) nx ny). Checked exactly at samples."""
    for tx, ty in ((Q(3), Q(1)), (Q(5, 2), Q(1, 2)), (Q(2), Q(2))):
        for nx, ny, nz in (
            (Q(3, 5), Q(0), Q(4, 5)),
            (Q(1, 2), Q(1, 2), Q(0)),
            (Q(1, 3), Q(2, 3), Q(2, 3)),
        ):
            tn = (tx * nx, ty * ny, Q(0))
            tau = cross(tn, (nx, ny, nz))
            want = (ty * ny * nz, -tx * nx * nz, (tx - ty) * nx * ny)
            if tau != want:
                return False
    return True


@theorem
def the_mean_quadrupole_torque_vanishes_only_on_the_axes():
    """With T = diag(Tx, Ty, 0), Tx != Ty: (T N) x N = 0 exactly when N is (up to sign) an
    orbit axis e_x, e_y, e_z. Checked: zero on the axes, nonzero at (3/5, 0, 4/5), (1/2, 1/2, 0)
    and (1/3, 2/3, 2/3)."""
    tx, ty = Q(5, 2), Q(1, 2)

    def tau(n):
        return cross((tx * n[0], ty * n[1], Q(0)), n)

    axes = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)))
    if any(tau(n) != (Q(0), Q(0), Q(0)) for n in axes):
        return False
    off = (
        (Q(3, 5), Q(0), Q(4, 5)),
        (Q(1, 2), Q(1, 2), Q(0)),
        (Q(1, 3), Q(2, 3), Q(2, 3)),
    )
    return not any(tau(n) == (Q(0), Q(0), Q(0)) for n in off)


@theorem
def the_gradient_of_the_quadrupole_potential_is_the_compact_tide():
    """V = (m3/(2 R^3)) (3 (q.N)^2 - |q|^2). With M = (m3/R^3)(3 N N^T - I): M q =
    (m3/R^3)(3 (q.N) N - q), and (1/2) q . M q = V. Checked exactly at samples."""
    m3, rr = Q(7, 3), Q(5)
    for q in POS[:3]:
        for big_n in ((Q(3, 5), Q(0), Q(4, 5)), (Q(0), Q(1), Q(0))):
            qn = dot(q, big_n)
            qq = dot(q, q)
            mq = tuple(m3 / rr**3 * (3 * qn * big_n[i] - q[i]) for i in range(3))
            v_half = Q(1, 2) * sum(q[i] * mq[i] for i in range(3))
            v_direct = m3 / (2 * rr**3) * (3 * qn**2 - qq)
            if v_half != v_direct:
                return False
    return True


@theorem
def the_outer_direction_drift_identity():
    """N = Y/R, h = Y x Y'. Then N' = (h x N)/R^2 exactly, with R = |Y| and R' = (Y.Y')/R.
    Checked exactly at rational (Pythagorean) samples. This is what makes N's rate exact."""
    for Y, Vp, rr in (
        ((Q(3), Q(4), Q(0)), (Q(1), Q(1), Q(1)), Q(5)),
        ((Q(2), Q(-1), Q(2)), (Q(1), Q(3), Q(-1)), Q(3)),
        ((Q(1), Q(2), Q(2)), (Q(2), Q(1), Q(0)), Q(3)),
    ):
        if dot(Y, Y) != rr * rr:
            return False
        h = cross(Y, Vp)
        n = mul(1 / rr, Y)
        rp = dot(Y, Vp) / rr
        np_ = sub(mul(1 / rr, Vp), mul(rp / rr**2, Y))
        if np_ != mul(1 / rr**2, cross(h, n)):
            return False
    return True


@theorem
def a_perpendicular_pair_has_cross_norm_equal_to_its_norm():
    """If h . N = 0 and |N| = 1 then |h x N| = |h|. With h = Y x Y' one has h . N = 0
    identically (a triple product with a repeated Y). Checked exactly at samples."""
    for Y, Vp, rr in (
        ((Q(3), Q(4), Q(0)), (Q(1), Q(1), Q(1)), Q(5)),
        ((Q(2), Q(-1), Q(2)), (Q(1), Q(3), Q(-1)), Q(3)),
    ):
        h = cross(Y, Vp)
        n = mul(1 / rr, Y)
        if dot(h, n) != 0:
            return False
        if dot(cross(h, n), cross(h, n)) != dot(h, h) * dot(n, n) - dot(h, n) ** 2:
            return False
        if dot(h, h) * dot(n, n) - dot(h, n) ** 2 != dot(h, h):
            return False
    return True


@theorem
def the_sharp_rate_constants():
    """The mean-torque integral: 3 * (2/(3 sqrt(2K))) = 2/sqrt(2K), the coefficient of the exact
    s rate; and the N coefficient (2/sqrt(2K)). Checked with w = sqrt(2K)."""
    big_k, w = unknown("K"), unknown("w")
    with given(big_k > 0, w > 0, w * w == 2 * big_k):
        return show(3 * (2 / (3 * w)) == 2 / w)


@theorem
def the_secular_torque_is_not_zero_so_the_averaged_rate_is_R_to_minus_3_halves():
    """Quadrupole torque, Kepler mean: <q x 3 (q.N) N-part> = 3 (T N) x N, T = <q q^T> =
    diag(Tx, Ty, 0) in orbit axes. For N = (n1, 0, n3) the y-component of (T N) x N is
    -Tx n1 n3 != 0 when n1 n3 != 0, Tx = a^2(1+4e^2)/2 > 0. So s' has a nonzero mean of size R^-3
    and integral of R^-3 dt is of size R^(-3/2). The R^-3 claim for the averaged elements is
    false (remainders not carried)."""
    ok = True
    for e in (Q(0), Q(1, 3), Q(4, 5)):
        tx, ty = (1 + 4 * e * e) / 2, (1 - e * e) / 2
        for n1, n3 in ((Q(3, 5), Q(4, 5)), (Q(1, 2), Q(1, 2)), (Q(5, 13), Q(12, 13))):
            big_n = (n1, Q(0), n3)
            tn = (tx * n1, Q(0), Q(0))
            tau = cross(tn, big_n)
            ok = ok and tau[1] == -tx * n1 * n3 and tau[1] != 0
    return ok and ty > 0


@theorem
def the_limit_semi_major_axis_is_fixed_by_the_total_energy():
    """Under H1 to H5 and the Jacobi split, eps_inf = E/M_in, and then
    a_inf = m/(2|eps_inf|) = m1 m2/(2|E|). Proposition A."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    n_e = unknown("nE", above=0)
    eps, a, m = unknown("eps"), unknown("a", above=0), unknown("m", above=0)
    with (
        given(m1 > 0, m2 > 0, n_e > 0, eps < 0),
        given(m == m1 + m2, eps * m1 * m2 == -n_e * m, a == m / (2 * -eps)),
    ):
        return show(a == m1 * m2 / (2 * n_e))


@theorem
def equality_fixes_the_limit_eccentricity():
    """Under rho_inf = d, with rho_inf = a_inf(1 - e_inf) and a_inf = m1 m2/(2|E|),
    e_inf = 1 - d/a_inf = 1 - 2 d |E|/(m1 m2). Proposition B."""
    a, e = unknown("a", above=0), unknown("e")
    d, m1m2, n_e = unknown("d", above=0), unknown("m1m2", above=0), unknown("nE", above=0)
    with given(a > 0, d > 0, m1m2 > 0, n_e > 0), given(a == m1m2 / (2 * n_e), a * (1 - e) == d):
        return show(e == 1 - 2 * d * n_e / m1m2)


@theorem
def the_note_132_distance_is_below_the_known_element_error():
    """Note 132 uses the distance R^(-C) with C >= 3. The elements are known to R^(-3/2) (at best;
    for the energy R^-3). With x = R^(-1/2) in (0,1), R^(-C) = x^(2C) <= x^6 < x^3 = R^(-3/2). The
    algebraic limit is farther than R^(-C) from the element at radius R, so the route has no
    premise."""
    x = unknown("x", above=0)
    with given(x < 1):
        return show(x**6 < x**3)


@theorem
def the_phase_condition_is_one_real_equation_in_the_limit_elements():
    """The equality rho_inf = d is the single scalar equation
    eps_inf d^2 + m d - |s_inf|^2/2 = 0, with d < a_inf = m/(2|eps_inf|) the near radial
    turning point. It constrains only (eps_inf, |s_inf|), not the crossing phase."""
    eps, m, s2, d = (unknown(n) for n in ("eps", "m", "s2", "d"))
    with given(eps * d**2 + m * d - s2 / 2 == 0):
        return show(s2 == 2 * (eps * d**2 + m * d))
