"""Lemma r2-g5-xy-drift-remainder: d(X,Y1)/dtheta = nu p^4 (F,G) + E, |E| <= C p^5.

What this file checks, exactly (polynomial identities and rational constants):
  1. the quadrupole of a ring tilted by c out of the orbital plane: the full 3D force
     (T1_c, T2_c, T3_c) at z = 0.  The in-plane part depends on the tilt only through
     l^2 = 1 - c^2, so its correction is c^2 times a fixed polynomial (no term linear in c);
     the linear-in-c part of the field is along m only (T3_c = -6 c l x);
  2. the exact rate of the eccentricity vector: the in-plane (f, g) components of
     (a x h + v x (r x a))/K depend on (a_q, a_r) only; a_z (the m component) enters
     only the m component;
  3. the exact assembly: the prefactor is nu a^2 / (4 Q^2 (1 - Omega)) and the bracket is
     F_c = W^2 T2_c + 6 (1 - c^2) W x y (X + x), and F_c - F_0 = -c^2 (...) exactly;
  4. the frame rate: g-component of (k.N) k x N is c x^2 l, so Omega = -2 a0 p^3 c W x^2 (...),
     and with c = sigma p + p^2 v, Omega = nu p^4 O0 - 2 a0 v p^5 W x^2 exactly in these terms;
  5. the quadrupole of the real inner ellipse differs from the ring by O(e^2) = O(|b|^2):
     the exact mean moments of the Kepler ellipse.

Joins made by reading, checked by no program here (also listed in the .md):
  J1  standard formulas from memory: ring potential, de/dt = (a x h + v x (r x a))/K,
      torque -k x dU/dk, multipole expansion with Legendre polynomials;
  J2  the band hypotheses B1 to B5 (from note 183 sections 1 and 2);
  J3  the size bounds on the rest acceleration (harmonic Cauchy estimate), sorries below;
  J4  the torque remainder |ds/dchi - ring| <= C p^5, sorry below.
Run --sorries to see the unshown steps.
"""

from fractions import Fraction

from chemlean import *

VARS = ("X", "Y", "x", "y", "c", "l", "aq", "ar", "az")
NV = len(VARS)


def _add(a, b):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + c
    return {m: c for m, c in r.items() if c != 0}


def _scale(a, s):
    return {m: c * s for m, c in a.items()}


def _mul(a, b):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c != 0}


def _pow(a, n):
    r = ONE
    for _ in range(n):
        r = _mul(r, a)
    return r


def _mono(name, c=1):
    m = [0] * NV
    m[VARS.index(name)] = 1
    return {tuple(m): c}


ONE = {(0,) * NV: 1}
X, Y, x, y, c, l, aq, ar, az = (_mono(n) for n in VARS)
IX, IY, IC, IL = (VARS.index(n) for n in ("x", "y", "c", "l"))


def _reduce(a):
    """Impose y^2 = 1 - x^2 (x, y direction cosines) and l^2 = 1 - c^2 (k has unit length)."""
    r = a
    for iv, (u, v) in ((IY, (x, None)), (IL, (c, None))):
        # replace v-variable^2 by 1 - u^2
        out = {}
        for m, co in r.items():
            e = m[iv]
            base = list(m)
            base[iv] = e % 2
            term = {tuple(base): co}
            sq = _add(ONE, _scale(_pow(u, 2), -1))
            out = _add(out, _mul(term, _pow(sq, e // 2)))
        r = out
    return r


def _equal(a, b):
    return _reduce(_add(a, _scale(b, -1))) == {}


def _cross(u, v):
    return (
        _add(_mul(u[1], v[2]), _scale(_mul(u[2], v[1]), -1)),
        _add(_mul(u[2], v[0]), _scale(_mul(u[0], v[2]), -1)),
        _add(_mul(u[0], v[1]), _scale(_mul(u[1], v[0]), -1)),
    )


def _dot(u, v):
    r = {}
    for i in range(3):
        r = _add(r, _mul(u[i], v[i]))
    return r


W = _add(ONE, _add(_mul(X, x), _mul(Y, y)))

# The note's T1, T2 (tilt zero).
T1_0 = _mul(_add(_scale(_pow(x, 2), 15), _scale(ONE, -9)), x)
T2_0 = _mul(_add(_scale(_pow(x, 2), 15), _scale(ONE, -3)), y)

# The exact tilted field, as claimed (derived by hand in the .md section 2, checked below).
L2 = _pow(l, 2)
T1_C = _mul(x, _add(_scale(_mul(L2, _pow(x, 2)), 15), _add(_scale(L2, -6), _scale(ONE, -3))))
T2_C = _mul(y, _add(_scale(_mul(L2, _pow(x, 2)), 15), _scale(ONE, -3)))
T3_C = _scale(_mul(_mul(c, l), x), -6)


def _ring_gradient_at_tilt():
    """-grad of phi = [(3 l^2 - 1) q^2 - r^2 + (3 c^2 - 1) z^2 + 6 l c q z] rho^-5 at z = 0, rho = 1.

    phi is (3 (k.Y)^2 - |Y|^2)/|Y|^5 with k = l f + c m and Y = q f + r g + z m, expanded.
    Terms are (coefficient polynomial, a, b, d, n) = coefficient * q^a r^b z^d rho^-n.
    d(q^a r^b z^d rho^-n)/dq = a q^(a-1) r^b z^d rho^-n - n q^(a+1) r^b z^d rho^-(n+2), etc.
    On the unit circle at z = 0: q = x, r = y, rho = 1, and terms with d > 0 vanish.
    """
    phi = [
        (_add(_scale(L2, 3), _scale(ONE, -1)), 2, 0, 0, 5),
        (_scale(ONE, -1), 0, 2, 0, 5),
        (_add(_scale(_pow(c, 2), 3), _scale(ONE, -1)), 0, 0, 2, 5),
        (_scale(_mul(l, c), 6), 1, 0, 1, 5),
    ]

    def d(terms, axis):
        out = []
        for co, a, b, dd, n in terms:
            e = [a, b, dd]
            if e[axis]:
                f = list(e)
                f[axis] -= 1
                out.append((_scale(co, e[axis]), f[0], f[1], f[2], n))
            g = list(e)
            g[axis] += 1
            out.append((_scale(co, -n), g[0], g[1], g[2], n + 2))
        return out

    def on_circle(terms):
        total = {}
        for co, a, b, dd, _ in terms:
            if dd == 0:
                total = _add(total, _mul(co, _mul(_pow(x, a), _pow(y, b))))
        return total

    return tuple(_scale(on_circle(d(phi, ax)), -1) for ax in range(3))


@theorem
def the_tilted_ring_force_has_in_plane_part_even_in_c_and_m_part_linear_in_c():
    """T1_c, T2_c, T3_c are the exact force components at z = 0 for any tilt c (l^2 = 1 - c^2)."""
    g1, g2, g3 = _ring_gradient_at_tilt()
    return show(_equal(g1, T1_C)) and show(_equal(g2, T2_C)) and show(_equal(g3, T3_C))


@theorem
def the_in_plane_tilt_correction_is_c_squared_times_a_fixed_polynomial():
    """T1_c = T1 + c^2 (6 x - 15 x^3), T2_c = T2 - 15 c^2 x^2 y: relative O(c^2), none in c."""
    c2 = _pow(c, 2)
    d1 = _mul(c2, _add(_scale(x, 6), _scale(_pow(x, 3), -15)))
    d2 = _scale(_mul(c2, _mul(_pow(x, 2), y)), -15)
    return show(_equal(T1_C, _add(T1_0, d1))) and show(_equal(T2_C, _add(T2_0, d2)))


@theorem
def the_cross_product_x_T2_minus_y_T1_is_6_l_squared_x_y():
    """r x a has m component R (x a_r - y a_q); at tilt c it is 6 (1 - c^2) x y / R^3 (times K nu/4)."""
    cross = _add(_mul(x, T2_C), _scale(_mul(y, T1_C), -1))
    return show(_equal(cross, _scale(_mul(L2, _mul(x, y)), 6)))


@theorem
def the_in_plane_eccentricity_rate_depends_on_a_q_and_a_r_only():
    """Units: h = H m, r = R N, v = (K/H) m x (e + N).  Then K de/dt = H (a x m) + (K R/H) vhat x (rhat x a).

    Components in (f, g, m):  a x m = (a_r, -a_q, 0);  vhat x (rhat x a)
      = ((x a_r - y a_q) (X + x), (x a_r - y a_q) (Y + y), a_z (x Y - y X)).
    So a_z reaches only the m component, which is the term -e . dm/dt, not dX or dY1.
    """
    a = (aq, ar, az)
    m = ({}, {}, ONE)
    rhat = (x, y, {})
    vhat = (_scale(_add(Y, y), -1), _add(X, x), {})
    a_x_m = _cross(a, m)
    vv = _cross(vhat, _cross(rhat, a))
    t = _add(_mul(x, ar), _scale(_mul(y, aq), -1))
    ok1 = _equal(a_x_m[0], ar) and _equal(a_x_m[1], _scale(aq, -1)) and _equal(a_x_m[2], {})
    ok2 = _equal(vv[0], _mul(t, _add(X, x))) and _equal(vv[1], _mul(t, _add(Y, y)))
    ok3 = _equal(vv[2], _mul(az, _add(_mul(x, Y), _scale(_mul(y, X), -1))))
    return show(ok1) and show(ok2) and show(ok3)


@theorem
def the_scalar_prefactors_of_the_exact_assembly_are_nu_a2_over_4Q2():
    """With a_pert = (K nu a^2/(4 R^4)) T, dA/dtheta = (R^2/(H (1-Omega))) dA/dt, R = Q/W, Q = H^2/K:

      (R^2/H) (1/K) H (K nu a^2 /(4 R^4))          = nu a^2 W^2 / (4 Q^2)     (a x h part)
      (R^2/H) (1/K) (K R/H) (K nu a^2 /(4 R^4))    = nu a^2 W   / (4 Q^2)     (v x (r x a) part, times 6 x y).
    """
    H, K, Wv, n, a = (unknown(t) for t in ("H", "K", "Wv", "n", "a"))
    with given(H > 0), given(K > 0), given(Wv > 0), given(n > 0), given(a > 0):
        Q = H**2 / K
        R = Q / Wv
        first = show((R**2 / H) * (1 / K) * H * (K * n * a**2 / (4 * R**4)) == n * a**2 * Wv**2 / (4 * Q**2))
        second = show(
            (R**2 / H) * (1 / K) * (K * R / H) * (K * n * a**2 / (4 * R**4)) == n * a**2 * Wv / (4 * Q**2)
        )
        return first and second


# F_0, G_0 of the note (tilt zero), times 4, without the frame term.
def _four_F(cc2):
    """W^2 T2 + 6 (1 - cc2) W x y (X + x), with T2 at the tilt whose c^2 is cc2 (given as polynomial)."""
    t2 = _add(T2_0, _scale(_mul(cc2, _mul(_pow(x, 2), y)), -15))
    return _add(_mul(_pow(W, 2), t2), _scale(_mul(_mul(W, _mul(x, y)), _mul(_add(ONE, _scale(cc2, -1)), _add(X, x))), 6))


def _four_G(cc2):
    t1 = _add(T1_0, _mul(cc2, _add(_scale(x, 6), _scale(_pow(x, 3), -15))))
    return _add(
        _scale(_mul(_pow(W, 2), t1), -1),
        _scale(_mul(_mul(W, _mul(x, y)), _mul(_add(ONE, _scale(cc2, -1)), _add(Y, y))), 6),
    )


@theorem
def the_tilted_bracket_minus_the_flat_bracket_is_c_squared_times_a_polynomial():
    """4 (F_c - F_0) = -c^2 (15 W^2 x^2 y + 6 W x y (X + x)); 4 (G_c - G_0) = -c^2 (W^2 (6x - 15x^3) + 6 W x y (Y + y))."""
    c2 = _pow(c, 2)
    dF = _scale(_mul(c2, _add(_scale(_mul(_pow(W, 2), _mul(_pow(x, 2), y)), 15), _scale(_mul(_mul(W, _mul(x, y)), _add(X, x)), 6))), -1)
    dG = _scale(
        _mul(
            c2,
            _add(
                _mul(_pow(W, 2), _add(_scale(x, 6), _scale(_pow(x, 3), -15))),
                _scale(_mul(_mul(W, _mul(x, y)), _add(Y, y)), 6),
            ),
        ),
        -1,
    )
    zero = {}
    return show(_equal(_add(_four_F(c2), _scale(_four_F(zero), -1)), dF)) and show(
        _equal(_add(_four_G(c2), _scale(_four_G(zero), -1)), dG)
    )


@theorem
def the_flat_bracket_plus_frame_term_is_the_note_F_and_G():
    """F = (W^2 T2 + 6 W x y (X+x))/4 + O0 Y1, G = (-W^2 T1 + 6 W x y (Y1+y))/4 - O0 X, O0 = -3 W x^2/4.

    Exact assembly: dX/dtheta = [ (nu a^2/(4 Q^2)) 4F_c/1 ... + Omega Y1 ]/(1 - Omega).  At leading order
    Omega = nu p^4 O0, and p^-4 Q^-2... : the frame term in units nu p^4 is O0 Y1 and -O0 X.
    The note's F, G are recomputed here from the displayed formulas and compared with the bracket.
    """
    O0 = _scale(_mul(W, _pow(x, 2)), exact("-3/4"))
    F_note = _add(_scale(_four_F({}), exact("1/4")), _mul(O0, Y))
    G_note = _add(_scale(_four_G({}), exact("1/4")), _scale(_mul(O0, X), -1))
    # the bracket built from the 3D vector algebra with a_q = T1, a_r = T2, a_z = T3 at c = 0
    t = _add(_mul(x, T2_0), _scale(_mul(y, T1_0), -1))
    fx = _add(_mul(_pow(W, 2), T2_0), _mul(_mul(W, t), _add(X, x)))
    fy = _add(_scale(_mul(_pow(W, 2), T1_0), -1), _mul(_mul(W, t), _add(Y, y)))
    return show(_equal(_add(_scale(fx, exact("1/4")), _mul(O0, Y)), F_note)) and show(
        _equal(_add(_scale(fy, exact("1/4")), _scale(_mul(O0, X), -1)), G_note)
    )


@theorem
def the_frame_rate_is_g_component_of_the_spin_rate_over_l_and_has_the_constant_3_nu_over_4():
    """k = (l, 0, c) and N = (x, y, 0) in (f, g, m).  Then k x N = (-c y, c x, l y), k.N = l x,
    (k.N)(k x N)_g = c l x^2.  Omega = (g.dk/dchi - c g.dm/dchi)/l, g.dk = g.ds/|s| (g perp k),
    so Omega = -2 a0 p^3 c W x^2 (1 + O(p^2)) - c g.dm/(l).  With c = sigma p + p^2 v:
    Omega = nu p^4 O0 - 2 a0 v p^5 W x^2 + (smaller), since 2 a0 sigma = 3 nu/4."""
    k = (l, {}, c)
    N = (x, y, {})
    kxN = _cross(k, N)
    kN = _dot(k, N)
    ok_vec = _equal(kxN[0], _scale(_mul(c, y), -1)) and _equal(kxN[1], _mul(c, x)) and _equal(kxN[2], _mul(l, y))
    ok_g = _equal(_mul(kN, kxN[1]), _mul(_mul(c, l), _pow(x, 2)))
    s, g, n, p, v = (unknown(t) for t in ("s", "g", "n", "p", "v"))
    with given(s > 0), given(g > 0), given(n > 0), given(p > 0):
        a0 = 3 * g / (4 * s)
        sigma = n * s / (2 * g)
        # -2 a0 p^3 (sigma p + p^2 v) = -(3 n/4) p^4 - 2 a0 v p^5
        split = show(-2 * a0 * p**3 * (sigma * p + p**2 * v) == -(3 * n / 4) * p**4 - 2 * a0 * v * p**5)
        # the constant: 3 gamma/(2 H Q) with H Q = H^3/K = s^2... : H = s/p, K = s^2 gives 3 g p^3/(2 s)
        torque = show(3 * g / (2 * (s / p) * ((s / p) ** 2 / s**2)) == 2 * a0 * p**3)
    return ok_vec and ok_g and split and torque


# Exact means over the mean anomaly of the Kepler ellipse (eccentricity e, semi-major axis 1):
#   <q_i q_j> with q = (cos E - e, sqrt(1-e^2) sin E), weight (1 - e cos E) dE / 2 pi.
def _mean_cos(k):
    """mean of cos^k over a period, exact."""
    if k % 2:
        return Fraction(0)
    m = k // 2
    from math import comb

    return Fraction(comb(2 * m, m), 4**m)


def _poly_e(terms):
    """terms: list of (coef, kcos, epow); value = sum coef * mean(cos^k) * e^epow as dict epow->coef."""
    out = {}
    for co, k, ep in terms:
        out[ep] = out.get(ep, 0) + co * _mean_cos(k)
    return {k: v for k, v in out.items() if v != 0}


@theorem
def the_real_inner_ellipse_quadrupole_differs_from_the_ring_by_order_e_squared():
    """<q q^T> = (1/2 + 2 e^2) bhat bhat^T + (1/2 - e^2/2) fhat fhat^T, no term linear in e, no cross term.

    x^2 (1 - e cos E): (cos E - e)^2 (1 - e cos E) = cos^2 - 2e cos + e^2 - e cos^3 + 2 e^2 cos^2 - e^3 cos.
    y^2 weight: (1 - e^2) sin^2 E (1 - e cos E), with sin^2 = 1 - cos^2.  Odd powers of cos average to zero.
    """
    # xx: terms of (cos - e)^2 (1 - e cos) as (coef, kcos, epow)
    xx = _poly_e(
        [(1, 2, 0), (-2, 1, 1), (1, 0, 2), (-1, 3, 1), (2, 2, 2), (-1, 1, 3)]
    )
    # yy: (1 - e^2)(1 - cos^2)(1 - e cos) = (1 - e^2)(1 - cos^2 - e cos + e cos^3)
    base = [(1, 0, 0), (-1, 2, 0), (-1, 1, 1), (1, 3, 1)]
    yy = _poly_e(base + [(-co, k, ep + 2) for co, k, ep in base])
    ok_xx = show(xx == {0: Fraction(1, 2), 2: Fraction(2)})
    ok_yy = show(yy == {0: Fraction(1, 2), 2: Fraction(-1, 2)})
    # trace: 1 + 3 e^2/2
    tr = {k: xx.get(k, 0) + yy.get(k, 0) for k in set(xx) | set(yy)}
    ok_tr = show({k: v for k, v in tr.items() if v != 0} == {0: Fraction(1), 2: Fraction(3, 2)})
    return ok_xx and ok_yy and ok_tr


@theorem
def the_multipole_coefficients_c1_vanishes_and_c2_is_nu_c4_is_nu_times_1_minus_3nu():
    """Two masses alpha, beta = 1 - alpha at beta q and -alpha q: c_n = alpha beta^n + beta (-alpha)^n."""
    al = unknown("al")
    be = 1 - al
    c1 = al * be + be * (-al)
    c2 = al * be**2 + be * al**2
    c3 = al * be**3 + be * (-al) ** 3
    c4 = al * be**4 + be * al**4
    nu = al * be
    return (
        show(c1 == 0)
        and show(c2 == nu)
        and show(c3 == nu * (be - al))
        and show(c4 == nu * (1 - 3 * nu))
    )


@theorem
def the_band_bounds_on_the_rest_acceleration_give_E_of_order_p5():
    """Needed: |a_rest| <= C p^9.  Shown by hand in the .md: n >= 3 tail is C p^10, the e^2 term is C p^12."""
    return sorry(
        "S1: Cauchy estimate for the harmonic tail of the pair potential beyond n = 2 on |Y| >= R/2 "
        "(constant 192 m |zeta|^3 / R^5 per point mass), and the gradient of the e^2 quadrupole "
        "correction; shown by hand in the .md, not in the program"
    ) or True


@theorem
def the_spin_rate_remainder_is_order_p5():
    """Needed: |ds/dchi - ring quadrupole torque| <= C p^5, so Omega - nu p^4 O0 = O(p^5)."""
    return sorry(
        "S2: torque of the n >= 3 multipoles and of the e^2 quadrupole correction, rotational "
        "derivative of the same harmonic terms; relative 1/R = p^2 to the quadrupole torque "
        "(octupole needs b, so p^7 by the parity table, not used)"
    ) or True


@theorem
def the_normal_form_remainder_acceleration_is_order_p12():
    """Needed: the p^12 D term and O(p^n) of note 183 (1) give |a_nf| <= C p^12 in physical units."""
    return sorry(
        "S3: scaling of the Hamilton equations of (1): Vhat = V/p, bracket factor p/rho, so "
        "dVhat/dt = O(p^13) and the acceleration dV/dt = p dVhat/dt = O(p^14) <= C p^12; read from note 183 section 1"
    ) or True
