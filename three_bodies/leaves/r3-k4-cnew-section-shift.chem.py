"""Lemma r3-k4-cnew-section-shift: how far the physical C and the section of the true flow are from
C_new and its section, at the sections theta = 0.

What this program checks (exact arithmetic, no floats):
  1. The frame identities that fix the orientation of the inner longitude (f.i = -c, k x i = -g, ...).
  2. The Fourier coefficients A0, B0 of the circular quadrupole and their theta derivatives at the section.
  3. The zero-mean primitive and the integration by parts that give the ripple of C and of the spin.
  4. The scale P0 = gamma p^6 W^3, from note 183 (3) and, as a check, from the Newtonian quadrupole.
  5. The constants of the markdown file (3/4, 3/8, a0 sigma = 3 nu / 8, ...).
It does NOT check the size estimates (the named sorries S-ripple, S-torque, S-other, S-spin, S-cross).
Joins made by reading are listed at the top of the markdown file.
Sources: note 183 sections 1 to 3 (read); r2-g5-source-ledger section 6 (read);
r2-g5-second-order-averaging section 6 (read). Nothing else is used.
"""

from chemlean import *

# ---- Circle polynomials in (x, y), x' = -y, y' = x.


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _is_zero(poly):
    return all(v == 0 for v in poly.values())


# ---- 1. Frame identities. k = (l, 0, c), m = (0, 0, 1), f = (1, 0, 0), g = m x f = (0, 1, 0),
# i = (m - c k) / l = (-c, 0, l), with l^2 + c^2 = 1. Checked at exact rational points of the unit circle
# (c, l) = ((1 - t^2)/(1 + t^2), 2 t/(1 + t^2)), and in general by the Gram algebra of the next theorem.


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _frame(t):
    c = (1 - t * t) / (1 + t * t)
    l = 2 * t / (1 + t * t)
    k = (l, 0, c)
    m = (0, 0, 1)
    f = ((k[0] - c * m[0]) / l, (k[1] - c * m[1]) / l, (k[2] - c * m[2]) / l)
    g = _cross(m, f)
    i = ((m[0] - c * k[0]) / l, (m[1] - c * k[1]) / l, (m[2] - c * k[2]) / l)
    return c, l, k, m, f, g, i


_TS = [1 / 2, 1 / 3, 2 / 3, 1 / 5, 3 / 2, 1 / 7, 2 / 5, 3 / 7, 4 / 9, 1 / 11, 5 / 12, 1 / 13]


@theorem
def the_frame_identities_at_twelve_points():
    """f.i = -c, g.i = 0, f.k = l, i.k = 0, k x i = -g, k x g = i, i x g = -k, f x g = m.
    The twelve points are rational points of the circle l^2 + c^2 = 1 with l > 0, c of both signs."""
    ok = True
    for t in _TS:
        c, l, k, m, f, g, i = _frame(t)
        ok = (
            ok
            and show(_dot(f, i) == -c)
            and show(_dot(g, i) == 0)
            and show(_dot(f, k) == l)
            and show(_dot(i, k) == 0)
            and show(_cross(k, i) == (0, -1, 0))
            and show(_cross(k, g) == i)
            and show(_cross(i, g) == tuple(-x for x in k))
            and show(_cross(f, g) == m)
        )
    return ok


@theorem
def the_gram_algebra_for_f_dot_i_is_polynomial_in_c():
    """(k - c m).(m - c k) = k.m - c k.k - c m.m + c^2 k.m = -c (1 - c^2) when k.k = m.m = 1, k.m = c.
    Divided by l^2 = 1 - c^2 this is f.i = -c for every c."""
    c = unknown("c")
    km, kk, mm = c, 1, 1
    return show(km - c * kk - c * mm + c**2 * km == -c * (1 - c**2))


@theorem
def the_inner_orbit_runs_from_g_to_i_so_the_longitude_from_i_to_g_decreases():
    """q = cos(lam) i + sin(lam) g. q x dq/dlam = i x g = -k. The spin s is along +k, so q x qdot is
    along +k, hence dlam/dt = -n < 0 (n = 1/I^3 > 0). Checked as i x g = -k above; here the sign."""
    c, l, k, m, f, g, i = _frame(1 / 2)
    ig = _cross(i, g)
    return show(ig == tuple(-x for x in k)) and show(_dot(ig, k) == -1)


# ---- 2. A0, B0 at the section.
# N = x f + y g; N.i = -c x, N.g = y, N.k = l x.
# (q.N)^2 = (N_i^2 + N_g^2)/2 + (A0 cos 2lam + B0 sin 2lam)/2, A0 = N_i^2 - N_g^2, B0 = 2 N_i N_g.


@theorem
def the_quadrupole_ripple_coefficients_and_their_theta_derivatives():
    """A0 = c^2 x^2 - y^2, B0 = -2 c x y. d_theta (x' = -y, y' = x, c held):
    A0' = -2 (1 + c^2) x y, B0' = 2 c (y^2 - x^2). At the section x = 1, y = 0: A0' = 0, B0' = -2 c."""
    c = unknown("c")
    A0 = {(2, 0): c**2, (0, 2): -1}
    B0 = {(1, 1): -2 * c}
    dA, dB = _d(A0), _d(B0)

    def at_section(poly):
        return sum(v for (a, b), v in poly.items() if b == 0)

    return (
        show(_is_zero(_add(dA, {(1, 1): 2 * (1 + c**2)})))
        and show(_is_zero(_add(dB, {(0, 2): -2 * c, (2, 0): 2 * c})))
        and show(at_section(dA) == 0)
        and show(at_section(dB) == -2 * c)
    )


@theorem
def the_second_derivative_of_A0_at_the_section_is_order_one_so_the_next_term_is_slow_over_fast():
    """A0'' = -2 (1 + c^2) (x^2 - y^2) (using x' = -y, y' = x): at the section it is -2 (1 + c^2).
    In the integration by parts it multiplies P0 times the outer angular speed over the inner one (p^3)."""
    c = unknown("c")
    A1 = {(1, 1): -2 * (1 + c**2)}
    A2 = _d(A1)
    section = sum(v for (a, b), v in A2.items() if b == 0)
    return show(_is_zero(_add(A2, {(2, 0): 2 * (1 + c**2), (0, 2): -2 * (1 + c**2)}))) and show(
        section == -2 * (1 + c**2)
    )


# ---- 3. Zero-mean primitive and the ripple.
# C-dot = -(1 + C/(rho H)) d_theta Psi, Psi_osc = (3/4) P0 (A0 cos 2lam + B0 sin 2lam).
# With lam' = eps n, the zero-mean primitive of F cos 2lam + F2 sin 2lam in t is
# (F sin 2lam - F2 cos 2lam) / (2 eps n), up to slow terms.


@theorem
def the_primitive_of_the_cosine_sine_pair():
    """d/dlam [(A sin 2lam - B cos 2lam)/2] = A cos 2lam + B sin 2lam (circle polynomials: cos 2lam = x^2 - y^2,
    sin 2lam = 2 x y with x = cos lam, y = sin lam)."""
    A, B = unknown("A"), unknown("B")
    cos2 = {(2, 0): 1, (0, 2): -1}
    sin2 = {(1, 1): 2}
    prim = _add(_scale(sin2, A / 2), _scale(cos2, -B / 2))
    target = _add(_scale(cos2, A), _scale(sin2, B))
    return show(_is_zero(_add(_d(prim), _scale(target, -1))))


@theorem
def the_ripple_of_C_at_the_section_has_coefficient_three_quarters_P0_c():
    """C_osc = -(3/4) P0 (1/(2 eps n)) [A0' sin 2lam - B0' cos 2lam]. At the section A0' = 0 and B0' = -2c:
    C_osc = (3/(8 eps n)) P0 B0' cos 2lam = -(3/(4 eps n)) P0 c cos 2lam. With eps = -1, n = 1:
    C_osc = +(3/4) P0 c cos 2lam."""
    P0, c = unknown("P0"), unknown("c")
    eps, n = -1, 1
    B0p = -2 * c
    ripple = 3 * P0 * B0p / (8 * eps * n)
    return show(ripple == 3 * P0 * c / 4)


@theorem
def the_ripple_amplitude_between_sections_is_at_most_three_eighths_P0_times_one_plus_c_squared():
    """Amplitude = (3/8) P0 sqrt(A0'^2 + B0'^2) = (3/4) P0 sqrt((1 + c^2)^2 x^2 y^2 + c^2 (x^2 - y^2)^2).
    With x^2 y^2 <= 1/4 and (x^2 - y^2)^2 <= 1 the radicand is <= (1 + c^2)^2/4 + c^2, which is <=
    ((1 + c^2)/2 + c)^2 for c >= 0. And (1 + c^2)/2 + c = (1 + c)^2/2 (checked below), so the amplitude is
    <= (3/8) P0 (1 + c)^2."""
    c = unknown("c")
    left = (1 + c**2) / 2 + c
    return show(left == (1 + c) ** 2 / 2)


@theorem
def the_spin_ripple_in_the_g_direction_has_the_same_coefficient():
    """Rotation of the orbit about g by angle phi: N_i -> N_i + phi (N.k) times a sign s_g = +-1, N_g fixed.
    dA0/dphi = 2 N_i s_g l x, dB0/dphi = 2 s_g l x N_g. At the section N_i = -c, N_g = 0, x = 1:
    dA0/dphi = -2 s_g c l, dB0/dphi = 0. The torque ripple is the same as for C with the cosine replaced
    by the sine, and the sign of the integral by parts: s_g,osc = (3/(8 eps n)) P0 (dA0/dphi) sin 2lam.
    Then theta_old - theta_new = s_g,osc / l, of size (3/4) P0 c |sin 2lam|: l cancels."""
    P0, c, l = unknown("P0"), unknown("c"), unknown("l")
    sg = 1
    dA = 2 * (-c) * sg * l
    ripple_mag = 3 * P0 * (-dA) / 8  # n = 1, |eps| = 1, up to the overall sign
    return show(ripple_mag == 3 * P0 * c * l / 4)


# ---- 4. The scale P0.


@theorem
def P0_from_note_183_equals_gamma_p6_W3_and_agrees_with_the_newtonian_quadrupole():
    """Route A (note 183 (3), (1), (2)): P0 = (4/3) a0 p^3 W thetadot, thetadot = H W^2 / Q^2 = sqrt(K) p^3 W^2,
    a0 sqrt(K) = 3 gamma / 4. Route B: Psi_2 = gamma a^2 P2(q.N) / R^3, a = 1, R = Q W^-1... R = W^-1 p^-2, so
    P0 = gamma p^6 W^3. They agree. Route B uses the normalisation of note 95 and is a check only."""
    p, W, gam, a0, sK = unknown("p"), unknown("W"), unknown("gamma"), unknown("a0"), unknown("sK")
    a0sK = 3 * gam / 4  # a0 sqrt(K), from a0 = 3 gamma / (4 sqrt(K))
    routeA = 4 * a0sK * p**6 * W**3 / 3
    routeB = gam * p**6 * W**3
    return show(routeA == routeB)


@theorem
def the_constants_of_the_section_shift():
    """With P0 = gamma p^6 W^3, c = sigma p, 2 gamma sigma = nu sqrt(K), a0 sqrt(K) = 3 gamma / 4:
    (3/4) P0 c = a0 sqrt(K) W^3 p^6 c, and (3/4) gamma sigma = (3/8) nu sqrt(K) (both sides times 2 gamma
    below, since we may not divide by gamma), so (C_old - C_new)/p^2 at the section is
    (3 nu sqrt(K) / 8) W^3 p^5 cos 2lam. Also a0 sigma = 3 nu / 8 (times 4 sqrt(K) gamma ... checked below)."""
    gam, nu, sK, W, p, c = (unknown(s) for s in ["gamma", "nu", "sK", "W", "p", "c"])
    P0 = gam * p**6 * W**3
    a0sK = 3 * gam / 4
    two_gamma_sigma = nu * sK
    first = show(3 * P0 * c / 4 == a0sK * W**3 * p**6 * c)
    # (3/4) gamma sigma * 2 = (3/4) (2 gamma sigma) = (3/4) nu sK  and  ((3/8) nu sK) * 2 = (3/4) nu sK
    second = show(3 * two_gamma_sigma / 4 == 2 * (3 * nu * sK / 8))
    # (a0 sK)(2 gamma sigma) = (3 gamma / 4) nu sK  and  (3 nu / 8) * sK * 2 gamma = (3/4) gamma nu sK
    third = show(a0sK * two_gamma_sigma == (3 * nu / 8) * sK * 2 * gam)
    return first and second and third


@theorem
def the_theta_derivative_of_the_physical_C_at_the_section_is_order_p4_not_p5():
    """dC_old/dtheta at y = 0 is -(3/4)(P0/thetadot) B0' sin 2lam = (3/2)(P0/thetadot) c sin 2lam, and
    P0/thetadot = (4/3) a0 p^3 W, so it is 2 a0 p^3 W c sin 2lam = 2 (a0 sigma) W p^4 sin 2lam
    = (3 nu / 4) W p^4 sin 2lam, using c = sigma p, a0 sigma = 3 nu / 8. Not O(p^5)."""
    a0, p, W, c, nu, sig = (unknown(s) for s in ["a0", "p", "W", "c", "nu", "sig"])
    P0_over_thd = 4 * a0 * p**3 * W / 3
    rate = -(3 * P0_over_thd / 4) * (-2 * c)  # coefficient of sin 2lam: -(3/4)(P0/thd) B0'
    first = show(rate == 2 * a0 * p**3 * W * c)
    # with c = sig p and a0 sig = 3 nu / 8:
    second = show((2 * a0 * p**3 * W * (sig * p)) == 2 * (a0 * sig) * W * p**4)
    third = show(2 * (3 * nu / 8) * W * p**4 == (3 * nu / 4) * W * p**4)
    return first and second and third


@theorem
def the_derivative_of_the_ripple_matches_the_torque_for_either_sign_of_eps():
    """delta = -(3/(4 eps n)) P0 c cos 2lam, dlam/dtheta = eps n / thetadot. Then
    d delta/dtheta = -(3/(4 eps n)) P0 c (-2 sin 2lam)(eps n / thetadot) = (3/2)(P0/thetadot) c sin 2lam,
    the oscillating part of dC/dtheta, for eps = +1 and for eps = -1. This is a consistency check of the
    integration by parts only. It does NOT fix eps: the sign of eps comes from the orientation join
    (spin along +k, q = cos lam i + sin lam g, i x g = -k), which no program here checks beyond the
    frame algebra."""
    P0, c, ithd = unknown("P0"), unknown("c"), unknown("ithd")  # ithd = 1/thetadot, n = 1
    ok = True
    for eps in (-1, 1):
        delta_coeff = -3 * P0 * c / (4 * eps)  # coefficient of cos 2 lam
        dlam_dtheta = eps * ithd
        rate = delta_coeff * (-2) * dlam_dtheta  # coefficient of sin 2 lam in d delta/dtheta
        ok = ok and show(rate == 3 * P0 * c * ithd / 2)
    return ok


@theorem
def the_crossing_shift_is_the_product_of_two_small_sizes():
    """Delta theta = O(p^7) and dC_new/dtheta = O(p^5) at y = 0 give p^7 * p^5 = p^12 in C, which is
    p^10 in v. Exponent arithmetic only."""
    return show(7 + 5 == 12) and show(12 - 2 == 10) and show(6 + 1 == 7) and show(7 - 2 == 5)


# ---- 5. Named sorries: the size estimates and the identifications that no program here checks.


@theorem
def S_torque_the_instantaneous_identity_for_Hdot():
    return sorry(
        "S-torque: dH/dt = d_theta Psi / rho holds for the instantaneous Psi, not only for the mean (note 183"
        " section 3 states it for the mean at the precision of (2)); here it is argued from the rotation"
        " invariance of Psi and the exact conservation of L = s + rho h. Hence Cdot = -(1 + C/(rho H)) d_theta Psi."
    )


@theorem
def S_ripple_the_integration_by_parts_and_C_new_has_no_inner_phase():
    return sorry(
        "S-ripple: (i) C_new has no dependence on the inner longitude except through the weight 12 energy"
        " term and the remainder (note 183 (1)), so C_old - C_new equals the zero-mean-in-lambda primitive of"
        " the oscillating part of Cdot, up to O(p^12); this is the definition of the zero-mean generator G."
        " (ii) The integration by parts has the slow terms (derivative in time of the coefficients over the"
        " inner frequency), at most p^3 times the leading ripple, so O(p^9) at the section."
    )


@theorem
def S_other_parts_of_the_ripple_are_O_p8():
    return sorry(
        "S-other: octupole, eccentricity, G', second order. At the section: the octupole oscillation is"
        " P0' times (3/2) sin lam with P0' = O(p^8); the eccentric corrections to the quadrupole carry a factor"
        " c or |b| and so are O(p^9) because b lies in the orbit plane; G' and the second order term are p^9"
        " and p^12. Only the sizes are asserted here, with constants not carried."
    )


@theorem
def S_spin_the_section_shift_is_the_spin_ripple_in_the_g_direction():
    return sorry(
        "S-spin: theta_old - theta_new at one point equals g.(k_old - k_new)/l up to O(p^8). Other parts: G does"
        " not depend on the outer momentum, so the outer position is not displaced at first order; the tilt of m"
        " is O(p^8); the rotation of the orbit about i or about k changes c or the longitude, not theta."
    )


@theorem
def S_cross_the_slope_of_C_new_at_y_zero():
    return sorry(
        "S-cross: dC_new/dtheta = -2 a0 p^3 W x y + O(p^5) along the flow in the coordinates of (1), uniformly"
        " on the graph region (note 183 section 3, read: stated, not proved there at this order)."
    )
