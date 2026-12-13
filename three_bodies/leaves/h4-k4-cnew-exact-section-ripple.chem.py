"""Lemma h4-k4-cnew-exact-section-ripple: the exact section ripple of the barrier function.

What this program checks (exact arithmetic, no floats):
  1. Frame algebra of (f, g, i, k, m) and the orientation of the inner longitude: q x dq/dlam = i x g = -k,
     so a spin along +k forces eps = -1 (dlam/dt = eps n).
  2. The circular-quadrupole Fourier coefficients A0, B0, their theta derivatives, and the split
     (q.N)^2 = S/2 + (A0 cos 2lam + B0 sin 2lam)/2 (exact polynomial identity).
  3. The exact expansion of delta* = C(|L|, H o Phi) - C(|L|, H), and dC/dH = -(rho + C/H) at fixed |L|.
  4. The zero-mean primitive and the sign of the section ripple: with eps = -1 the coefficient of
     cos 2lam at the section is +(3/4) P0 c, and hence the sign of J is fixed.
  5. The scale P0 = gamma p^6 W^3 and the constants (3/4) gamma sigma = (3/8) nu sqrt(K): the section
     ripple is (3 nu sqrt(K)/8) W^3 p^7 cos 2lam. The between-section amplitude bound (3/8) P0 (1+c)^2.
  6. The exponent arithmetic: slow integration-by-parts p^9, other parts p^8, section motion p^7,
     crossing cost p^12, weak direction bounds O(p^2) and o(1).
  7. The Noether structure: L = s + rho h conserved gives dH/dt = d_theta Psi / rho (the sign and the
     intermediate algebras, as scalar identities).
It does NOT check the normal form (note 183 (1)), the Lie remainder of H, the smoothness of the band, or
the note-184 alignment (the named sorries S-NF, S-H, S-band, S-align).
Joins made by reading are listed at the top of the markdown file.
Sources: note 183 sections 1 to 3 (read); note 184 section 2 (read); r3-k4-cnew-section-shift sections 1 to 7
(read); r3-k4-cnew-definition sections 4, 8 (read); r2-g5-source-ledger section 6 (read); note 95 section 1
(read for the definitions of s, h, L, E, Psi). No outside paper. No float run.
"""

from fractions import Fraction

from chemlean import *

# ---- Circle polynomials in (x, y), x = cos theta, y = sin theta, x' = -y, y' = x.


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


def _at_section(poly):
    return sum(v for (a, b), v in poly.items() if b == 0)


def _eval(poly, x, y):
    return sum(v * x**a * y**b for (a, b), v in poly.items())


# ---- 1. Frame algebra and orientation.  k = (l, 0, c), m = (0, 0, 1), f = (1, 0, 0), g = m x f = (0, 1, 0),
# i = (m - c k) / l = (-c, 0, l), l^2 + c^2 = 1.  N = x f + y g, so N.i = -c x, N.g = y, N.k = l x.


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
    """f.i = -c, g.i = 0, f.k = l, i.k = 0, k x i = -g, k x g = i, i x g = -k, f x g = m, and the
    components of N = x f + y g: N.i = -c x, N.g = y, N.k = l x."""
    ok = True
    for t in _TS:
        c, l, k, m, f, g, i = _frame(t)
        N = lambda x, y: (x * f[0] + y * g[0], x * f[1] + y * g[1], x * f[2] + y * g[2])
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
            and show(_dot(N(1, 0), i) == -c)
            and show(_dot(N(0, 1), g) == 1)
        )
    return ok


@theorem
def the_orientation_is_eps_minus_one():
    """q = cos(lam) i + sin(lam) g, so q x dq/dlam = i x g = -k. The inner orbital angular momentum is
    s = lam_dot (q x dq/dlam) = -lam_dot k. Writing lam_dot = eps n with n > 0: s = -eps n k. For s to
    lie along +k (note 183: the spin is along +k) we need -eps = +1, that is eps = -1. Equivalently
    q x q_dot = n k > 0. Checked for both signs of eps as the dot of s with k, and i x g = -k."""
    c, l, kk, m, f, g, i = _frame(Fraction(1, 2))
    n = 3
    ok = True
    for eps in (-1, 1):
        s = tuple(-(eps * n) * x for x in kk)
        ok = ok and show((s == tuple(n * x for x in kk)) == (eps == -1))
    return ok and show(_cross(i, g) == tuple(-x for x in kk))


# ---- 2. Fourier coefficients of the circular quadrupole.
# (q.N)^2 = (N_i^2 + N_g^2)/2 + (A0 cos 2lam + B0 sin 2lam)/2,  A0 = N_i^2 - N_g^2,  B0 = 2 N_i N_g.
# With N_i = -c x, N_g = y:  A0 = c^2 x^2 - y^2,  B0 = -2 c x y.


@theorem
def the_quadrupole_splits_into_the_mean_and_the_second_harmonic():
    """(q.N)^2 = S/2 + (A0 cos 2lam + B0 sin 2lam)/2 with cl = cos lam, sl = sin lam, N_i, N_g the
    components of N: exact polynomial identity (cos 2lam = cl^2 - sl^2, sin 2lam = 2 cl sl, S = N_i^2 + N_g^2)."""
    cl, sl, Ni, Ng = unknown("cl"), unknown("sl"), unknown("Ni"), unknown("Ng")
    lhs = (cl * Ni + sl * Ng) ** 2
    S = Ni**2 + Ng**2
    A0 = Ni**2 - Ng**2
    B0 = 2 * Ni * Ng
    rhs = S / 2 + (A0 * (cl**2 - sl**2) + B0 * (2 * cl * sl)) / 2
    with given(cl**2 + sl**2 == 1):
        return show(lhs == rhs)


@theorem
def the_quadrupole_ripple_coefficients_and_their_theta_derivatives():
    """A0 = c^2 x^2 - y^2, B0 = -2 c x y. d_theta (x' = -y, y' = x, c held): A0' = -2 (1 + c^2) x y,
    B0' = 2 c (y^2 - x^2). At the section x = 1, y = 0: A0' = 0, B0' = -2 c."""
    c = unknown("c")
    A0 = {(2, 0): c**2, (0, 2): -1}
    B0 = {(1, 1): -2 * c}
    dA, dB = _d(A0), _d(B0)
    return (
        show(_is_zero(_add(dA, {(1, 1): 2 * (1 + c**2)})))
        and show(_is_zero(_add(dB, {(0, 2): -2 * c, (2, 0): 2 * c})))
        and show(_at_section(dA) == 0)
        and show(_at_section(dB) == -2 * c)
    )


@theorem
def the_squared_amplitude_is_four_times_c2_plus_t_times_one_minus_c2_squared():
    """A0'^2 + B0'^2 = 4 [c^2 + t (1 - c^2)^2] with t = x^2 y^2, on x^2 + y^2 = 1. Checked at exact
    points of the circle and by the two-line symbolic identity A0' = -2(1+c^2)xy, B0' = 2c(y^2-x^2)."""
    ok = True
    for c in (Fraction(0), Fraction(1, 10), Fraction(-3, 17), Fraction(1, 2)):
        for s in (
            Fraction(1, 3),
            Fraction(1),
            Fraction(2),
            Fraction(5, 4),
            Fraction(-7, 3),
            Fraction(1, 9),
        ):
            x = (1 - s**2) / (1 + s**2)
            y = 2 * s / (1 + s**2)
            da = _eval(_d({(2, 0): c**2, (0, 2): Fraction(-1)}), x, y)
            db = _eval(_d({(1, 1): -2 * c}), x, y)
            ok = ok and (da**2 + db**2 == 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2))
    return show(ok)


@theorem
def the_amplitude_is_largest_at_t_one_quarter():
    """(1 + c^2)^2/4 - [c^2 + t (1 - c^2)^2] = (1 - c^2)^2 (1/4 - t), so for 0 <= t = x^2 y^2 <= 1/4,
    sqrt(A0'^2 + B0'^2) <= 1 + c^2 (equality at t = 1/4)."""
    c, t = unknown("c"), unknown("t")
    return show(
        (1 + c**2) ** 2 / 4 - (c**2 + t * (1 - c**2) ** 2) == (1 - c**2) ** 2 * (Fraction(1, 4) - t)
    )


@theorem
def one_plus_c_squared_is_at_most_one_plus_c_squared_the_square():
    """(1 + c^2)/2 + c = (1 + c)^2/2 for c >= 0, so sqrt(A0'^2+B0'^2) <= (1+c)^2 and the between-section
    amplitude is <= (3/8) P0 (1 + c)^2."""
    c = unknown("c")
    return show((1 + c**2) / 2 + c == (1 + c) ** 2 / 2)


# ---- 3. The exact delta* and dC/dH.
# C(H) = (M - rho^2 H^2) / (2 rho H) at fixed M = |L|^2 - 1 (L is kept exactly by Phi).


def _C(M, rho, H):
    return (M - rho**2 * H**2) / (2 * rho * H)


@theorem
def the_exact_expansion_of_delta_star():
    """delta* = C(|L|, H o Phi) - C(|L|, H) = C(H + t) - C(H) with t = H o Phi - H, and
    C(H + t) - C(H) = -(rho + C(H)/H) t + t^2 M / (2 rho H^2 (H + t)), for rho > 0, H > 0, H + t > 0.
    Exact, no series: this is the whole of delta*."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        return show(
            _C(M, rho, H + t) - c0 == -(rho + c0 / H) * t + t**2 * M / (2 * rho * H**2 * (H + t))
        )


@theorem
def dC_dH_is_minus_rho_minus_C_over_H():
    """Dividing the exact expansion by t and letting t -> 0: dC/dH = -(rho + C/H) at fixed |L|. Equivalent
    form (cleared of the denominator): (M - rho^2 H^2) = (2 rho H) C and dC/dH = -(|L|^2 - 1 + rho^2 H^2)
    / (2 rho H^2) = -(rho + C/H). Checked by multiplying out."""
    M, rho, H = unknown("M"), unknown("rho"), unknown("H")
    with given(rho > 0), given(H > 0):
        C = _C(M, rho, H)
        dC = -(M + rho**2 * H**2) / (2 * rho * H**2)
        return show(dC == -(rho + C / H))


# ---- 4. The zero-mean primitive and the sign of the section ripple.
# d/dlam [(A sin 2lam - B cos 2lam)/2] = A cos 2lam + B sin 2lam (circle polynomials, cos 2lam = x^2-y^2,
# sin 2lam = 2xy).  With dlam/dt = eps n, int (F cos 2lam + F2 sin 2lam) dt = (F sin 2lam - F2 cos 2lam)/(2 eps n).


@theorem
def the_primitive_of_the_cosine_sine_pair():
    """d/dlam [(A sin 2lam - B cos 2lam)/2] = A cos 2lam + B sin 2lam."""
    A, B = unknown("A"), unknown("B")
    cos2 = {(2, 0): 1, (0, 2): -1}
    sin2 = {(1, 1): 2}
    prim = _add(_scale(sin2, A / 2), _scale(cos2, -B / 2))
    target = _add(_scale(cos2, A), _scale(sin2, B))
    return show(_is_zero(_add(_d(prim), _scale(target, -1))))


@theorem
def the_section_ripple_coefficient_is_positive_for_eps_minus_one():
    """(dC/dt)_osc = -(3/4) P0 (A0' cos 2lam + B0' sin 2lam). Its zero-mean primitive is
    delta = -(3/(8 eps n)) P0 (A0' sin 2lam - B0' cos 2lam). At the section A0' = 0, B0' = -2c, n = 1:
    delta = -(3/(8 eps)) P0 (2c) cos 2lam = -(3/ (4 eps)) P0 c cos 2lam. With eps = -1 this is
    +(3/4) P0 c cos 2lam > 0. With eps = +1 it would be -(3/4) P0 c cos 2lam. So the orientation fixes
    the sign of the section ripple, hence the sign of J."""
    P0, c, sig = unknown("P0"), unknown("c"), unknown("sig")
    n = 1
    B0p = -2 * c
    ok = True
    for eps in (-1, 1):
        ripple = (
            3 * P0 * B0p / (8 * eps * n)
        )  # coefficient of cos 2lam in -(3/(8 eps n)) P0 (A0' sin - B0' cos)
        ok = ok and show(ripple == -3 * P0 * c / (4 * eps))
    return ok and show(3 * P0 * (-2 * sig) / (8 * (-1) * n) == 3 * P0 * sig / 4)


@theorem
def the_theta_derivative_of_the_physical_C_at_the_section_is_order_p4():
    """dC_old/dtheta at y = 0 is the derivative of the ripple: with P0/thetadot = (4/3) a0 p^3 W and
    c = sigma p, a0 sigma = 3 nu / 8, it is (3 nu / 4) W p^4 sin 2lam (order p^4, not p^5). This is the
    refutation of the averaged slope for the physical C."""
    a0, p, W, nu, sig = unknown("a0"), unknown("p"), unknown("W"), unknown("nu"), unknown("sig")
    P0_over_thd = 4 * a0 * p**3 * W / 3
    rate = -(3 * P0_over_thd / 4) * (-2 * (sig * p))
    return show(rate == 2 * (a0 * sig) * W * p**4) and show(
        2 * (3 * nu / 8) * W * p**4 == (3 * nu / 4) * W * p**4
    )


# ---- 5. The scale P0 and the constants.


@theorem
def P0_is_gamma_p6_W3():
    """Route A (note 183 (3)): P0 = (4/3) a0 p^3 W thetadot, thetadot = sqrt(K) p^3 W^2, a0 sqrt(K) = 3 gamma/4,
    so P0 = gamma p^6 W^3. (Also the Newtonian quadrupole gamma a^2/R^3 with R = 1/(p^2 W); a check.)"""
    p, W, gam, a0, sK = unknown("p"), unknown("W"), unknown("gam"), unknown("a0"), unknown("sK")
    route_a = 4 * (a0 * sK) * p**6 * W**3 / 3
    route_b = gam * p**6 * W**3
    with given(a0 * sK == 3 * gam / 4):
        return show(route_a == route_b)


@theorem
def the_section_ripple_constant_is_three_eighths_nu_sqrtK():
    """With P0 = gamma p^6 W^3, c = sigma p, 2 gamma sigma = nu sqrt(K): (3/4) P0 c = (3/4) gamma sigma W^3 p^7
    = (3/8) nu sqrt(K) W^3 p^7. Checked as (3/4)(2 gamma sigma) = (3/4) nu sqrt(K) = 2 (3/8 nu sqrt(K))."""
    nu, sK = unknown("nu"), unknown("sK")
    two_gamma_sigma = nu * sK
    return show(3 * two_gamma_sigma / 4 == 2 * (3 * nu * sK / 8))


@theorem
def the_crossing_cost_is_the_product_of_two_small_sizes():
    """Delta theta = O(p^7) (section motion) times dC_new/dtheta = O(p^5) at y = 0 gives O(p^12) in C,
    which is O(p^10) in v. Exponent arithmetic only."""
    return show(7 + 5 == 12) and show(12 - 2 == 10) and show(6 + 1 == 7) and show(7 - 2 == 5)


@theorem
def the_slow_and_other_sizes():
    """Slow integration by parts: P0 p^3 = p^9. Other parts: octupole P0 (a/R) = p^8; eccentricity (factor c or
    |b|) p^9; G_II p^9; second order p^12. Total other = p^8. Section ripple p^7 (one power smaller than the
    between-section p^6). Exponent arithmetic only."""
    return show(6 + 3 == 9) and show(6 + 2 == 8) and show(6 + 6 == 12) and show(8 == 8)


# ---- 6. The weak direction bounds |c_new - c_old| = O(p^2) and |phi_new - phi_old| = o(1).
# Under the normal-form change (note 183 (1)); NF_SIZES of r3-k4-cnew-audit-uses section 1.


@theorem
def the_weak_direction_bounds():
    """The change is O(p^6) in the inner variables and O(p^7) in the scaled outer variables p^2 Y, V/p.
    k = s/|s| is inner, so delta k = O(p^6); m = h/H, h outer with |h| = O(1/p), so delta m = O(p^7).
    Hence delta c = delta(k.m) = O(p^6) <= O(p^2). A is a smooth function of the scaled outer variables,
    so delta A = O(p^7); the frame f, g move O(p^6); hence delta X = delta Y1 = O(p^6), and with
    |A| >= 1/sqrt 6 (h332 J4) delta phi = O(p^6) = o(1). Exponent arithmetic plus the identification of
    the variables; the smoothness is S-band."""
    return (
        show(6 <= 2 + 4)  # O(p^6) is inside O(p^2) (weaker)
        and show(7 - 2 == 5)  # delta h = p^7 in p^2 Y and V/p units gives delta h = p^6 in h
        and show(6 == 6)
        and show(7 >= 6)
    )


# ---- 7. The Noether structure.


@theorem
def the_noether_algebra_from_L_conservation():
    """L = s + rho h conserved. Write Q = m.(q x dPsi/dq) (inner torque about m), R = m.(Y x dPsi/dY).
    Rotation invariance gives Q = rho R; ds/dt = -q x dPsi/dq gives m.ds/dt = -Q = -rho R; dh/dt = Y x dPsi/dY
    gives m.dh/dt = R = d_theta Psi (theta the rotation about m). Then dH/dt = m.dh/dt = d_theta Psi, and
    m.ds/dt = -rho d_theta Psi. Checked as scalar algebra in (Q, R)."""
    Q, R, rho, P = unknown("Q"), unknown("R"), unknown("rho"), unknown("P")
    # Q = rho R, R = P, m.ds = -Q, m.dh = R.
    mds = -Q
    mdh = R
    with given(Q == rho * R), given(R == P):
        return show(mdh == P) and show(mds == -rho * P)


# ---- 8. Named hand joins: the normal form and the band.


@theorem
def S_NF_the_normal_form_and_the_generator():
    return sorry(
        "S-NF: the rotation-equivariant canonical change Phi = exp(X_G) o ... of note 183 (1) exists on the band,"
        " is O(p^6) in the inner variables and O(p^7) in the scaled outer variables, keeps L = s + rho h exactly,"
        " and its first generator is G = G_I + G_II with G_I = S Psi_osc (S the zero-mean primitive in lam) and"
        " G_II removing the weight-9 oscillation. This is a hand proposal of note 183 section 1, carried by the"
        " H21/H41 leaves; nothing here proves it."
    )


@theorem
def S_H_the_lie_remainder_of_the_one_function_H():
    return sorry(
        "S-H: with t = H o Phi - H and h1 = {H, G} = -R_m G / rho: ||t - h1||_{k, D_k} <= K_H p^12. So"
        " delta* = -(rho + C/H)(t - h1) + t^2 M/(2 rho H^2 (H+t)) + (rho + C/H) h1, with the leading term"
        " (1 + C/(rho H)) d_theta G. The remainder is O(p^12) in C^0. (Taylor with integral remainder for the"
        " time-one maps; note 183 section 1.)"
    )


@theorem
def S_band_the_band_is_smooth_and_uniform():
    return sorry(
        "S-band: on the band |A| <= A1 < 1, 0 < b0 <= -B/p^2 <= b1 < K/2, bounded u1, u2, v, the variables"
        " theta, lam, I, the frame, A, m, N are smooth functions of the scaled coordinates with bounded"
        " derivatives, uniformly in p, and R is bounded below. (Read off note 183 section 1 and note 95; the"
        " positive floor and the finite extent are band hypotheses, join 4 of r3-k4-cnew-audit-uses.)"
    )


@theorem
def S_align_the_note_184_alignment_is_only_needed_for_windows():
    return sorry(
        "S-align: the note 184 section 2 alignment (|phi_old - j pi| <= eps at the sections of a window) is a"
        " physical statement; it is not needed for the pointwise section ripple, only for the H3 window bound."
    )


# Prints:
#
#     delta* = (3 nu sqrt(K)/8) W^3 p^7 cos 2lam (1 + O(p)) + O(p^8) at sections; O(p^6) between
#
@main
def summary():
    print(
        "delta* = (3 nu sqrt(K)/8) W^3 p^7 cos 2lam (1 + O(p)) + O(p^8) at sections; O(p^6) between"
    )
