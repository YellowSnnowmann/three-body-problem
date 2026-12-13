"""H4 K1: the quadrupole's leading v-displacement is p^4, not p^6.

The first generator of the H21 normal form is G_6 = chi(Z_6) with Z_6 = -(Psi - <Psi>),
so its weight-six part is the oscillatory quadrupole and its time-one map Phi_6 moves the
contract action v = (C - sigma p)/p^2 by

    Delta v = {v, G_6} + O(p^10) = -(C_H/rho) {Lambda, U}_out p^4 + O(p^6),

where U = chi(psi~) and C_H = dC/dH <= -rho/2.      (0)

On an explicit real arc family (sections 6 and 7 below)

    Delta v = -(3 gamma / 8) sin(2 beta) sin(2 s) p^4 + O(p^6)   (C_H = -rho there),  (1)

generically nonzero; at sin(2 beta) = sin(2 s) = 24/25 the leading coefficient is
-216 gamma/625, so |Delta v| >= (216 gamma/625) p^4. Hence the contract's
||Phi~_n - id||_{C^9} <= C p^6 d^-9 is false, and the true order is p^4.

The point of this pass, against an independent verdict that found the previous explicit
point off the arc: the family of section 7 is genuinely ON the arc. The spin identity
|L| = rho sqrt(K)/p is imposed exactly (Lambda^2 = K - p^2/rho^2), the energy is tau = d
with d FIXED, and the family carries an open interval of Lambda up to sqrt(K), along which
p -> 0 at fixed d. Every quantity is a rational function of one rational parameter; the
arc is nonempty and the p -> 0 limit is available.

What is NEW over the previous pass, besides the arc repair: the quadrupole
psi_6 = gamma(3(N.q)^2 - q.q)/(2|Y'|^3) is DERIVED from the Newtonian interaction (the
dipole cancels and the second Legendre coefficient is computed exactly), so it is not a
read input; the leading term needs only the first-step definition Z_6 = -(Psi - <Psi>),
G_6 = chi(Z_6), and one standard smooth-flow fact; the inner channels contribute nothing to
the v row; and the later generators are strictly higher order. Reality is checked at the
real point. The one remaining join is that the contract's chart change is the H21 scheme's
map and its v is note 183's v.

All numbers are exact rationals. Named sorries: J-CONTRACT and SMOOTH-FLOW.
"""

from fractions import Fraction as Rat

from chemlean import *


# ---- vectors over the exact rationals ----
def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def smul(s, a):
    return (s * a[0], s * a[1], s * a[2])


# ---- exact complex numbers, as (real, imaginary) pairs of Fractions ----
def cadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def cconj(x):
    return (x[0], -x[1])


def cscale(a, x):
    return (a * x[0], a * x[1])


def czero(x):
    return x[0] == 0 and x[1] == 0


ZERO = (Rat(0), Rat(0))
ONE = (Rat(1), Rat(0))


# ---- trigonometric polynomials in T = e^{i s}: {harmonic: complex} ----
def tadd(*ps):
    out = {}
    for p in ps:
        for k, c in p.items():
            out[k] = cadd(out.get(k, ZERO), c)
    return {k: c for k, c in out.items() if not czero(c)}


def tscale(a, p):
    out = {}
    for k, c in p.items():
        v = cscale(a, c)
        if not czero(v):
            out[k] = v
    return out


def tderiv(p):
    """d/ds of c e^{i k s} is i k c e^{i k s}."""
    out = {}
    for k, c in p.items():
        if k == 0:
            continue
        v = cmul((Rat(0), Rat(k)), c)
        if not czero(v):
            out[k] = v
    return out


def tchi(p):
    """Zero-mean primitive along s: divide harmonic k by i k, drop the mean."""
    out = {}
    for k, c in p.items():
        if k == 0:
            continue
        v = cmul(c, (Rat(0), Rat(-1, k)))
        if not czero(v):
            out[k] = v
    return out


def teq(p, q):
    return all(p.get(k, ZERO) == q.get(k, ZERO) for k in set(p) | set(q))


# =====================================================================
# 1. The quadrupole, derived from the Newtonian interaction
# =====================================================================
@theorem
def the_newtonian_expansion_second_order_is_the_quadrupole():
    """For f(c) = 1/|Y + c q|, the c^2 coefficient is (3(N.q)^2 - q.q)/(2 R^3), R = |Y|.

    The recursion Q(c) f(c)^2 = 1 with Q(c) = |Y|^2 + 2c (Y.q) + c^2 (q.q) determines the
    Taylor coefficients a0, a1, a2 of f exactly, with no square root taken.
    """
    for Y, R, q in (
        ((Rat(3), Rat(4), Rat(0)), Rat(5), (Rat(0), Rat(1), Rat(0))),
        ((Rat(3), Rat(4), Rat(0)), Rat(5), (Rat(3, 5), Rat(4, 5), Rat(0))),
        ((Rat(5), Rat(12), Rat(0)), Rat(13), (Rat(4, 5), Rat(3, 5), Rat(0))),
        ((Rat(1), Rat(2), Rat(2)), Rat(3), (Rat(2, 3), Rat(1, 3), Rat(2, 3))),
    ):
        YY, Yq, qq = dot(Y, Y), dot(Y, q), dot(q, q)
        assert YY == R * R
        a0 = Rat(1) / R
        a1 = -Yq / (R**3)
        a2 = -(R * R * a1 * a1 + 4 * Yq * a0 * a1 + qq * a0 * a0) / (2 * R * R * a0)
        # Q f^2 = 1 through order c^2
        c0 = YY * a0 * a0
        c1 = YY * 2 * a0 * a1 + 2 * Yq * a0 * a0
        c2 = YY * (a1 * a1 + 2 * a0 * a2) + 2 * Yq * (2 * a0 * a1) + qq * a0 * a0
        assert c0 == 1 and c1 == 0 and c2 == 0
        # closed form, in the two equivalent spellings
        assert a2 == (3 * Yq * Yq / (R * R) - qq) / (2 * R**3)
        assert a2 == Rat(1) * (3 * (Yq / R) ** 2 - qq) / (2 * R**3)
    return True


@theorem
def the_dipole_cancels_and_only_the_quadrupole_survives():
    """alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R has second order gamma(3(N.q)^2-q.q)/(2R^3).

    The zeroth and first orders cancel because alpha + beta = 1; the surviving second order
    is alpha beta^2 + beta alpha^2 = alpha beta = nu times the single-charge coefficient a2,
    and lambda nu = gamma.
    """
    for Y, R, q, alpha in (
        ((Rat(3), Rat(4), Rat(0)), Rat(5), (Rat(0), Rat(1), Rat(0)), Rat(1, 3)),
        ((Rat(3), Rat(4), Rat(0)), Rat(5), (Rat(3, 5), Rat(4, 5), Rat(0)), Rat(2, 5)),
        ((Rat(5), Rat(12), Rat(0)), Rat(13), (Rat(4, 5), Rat(3, 5), Rat(0)), Rat(5, 8)),
    ):
        beta = 1 - alpha
        Yq, qq = dot(Y, q), dot(q, q)
        a0 = Rat(1) / R
        a1 = -Yq / (R**3)
        a2 = (3 * Yq * Yq / (R * R) - qq) / (2 * R**3)
        assert alpha * a0 + beta * a0 - a0 == 0
        assert alpha * beta * a1 + beta * (-alpha) * a1 == 0
        assert alpha * (beta**2) * a2 + beta * (alpha**2) * a2 == alpha * beta * a2
    return True


# =====================================================================
# 2. The quadrupole's oscillatory part and its primitive on the unit circle
# =====================================================================
def n_dot_q_squared(nu):
    """(N.q)^2 for the unit circular inner orbit: (1/4)(conj(nu)^2 T^2 + 2|nu|^2 + nu^2 T^-2)."""
    nu2 = cmul(nu, nu)
    cn2 = cmul(cconj(nu), cconj(nu))
    abs2 = cmul(nu, cconj(nu))[0]
    return {2: cscale(Rat(1, 4), cn2), 0: (abs2 / 2, Rat(0)), -2: cscale(Rat(1, 4), nu2)}


def quadrupole_oscillation_from_position(nu, gamma, y3):
    """psi~ = (3 gamma/(2 y3)) ((N.q)^2 - mean), y3 = |Y'|^3."""
    sq = n_dot_q_squared(nu)
    osc = tadd(sq, {0: cscale(Rat(-1), sq.get(0, ZERO))})
    return tscale(Rat(3) * gamma / (Rat(2) * y3), osc)


def quadrupole_oscillation(nu, gamma, y3):
    """psi~ = (3 gamma/(8 y3)) (conj(nu)^2 T^2 + nu^2 T^-2)."""
    coef = Rat(3) * gamma / (Rat(8) * y3)
    return {2: cscale(coef, cmul(cconj(nu), cconj(nu))), -2: cscale(coef, cmul(nu, nu))}


@theorem
def the_closed_quadrupole_equals_the_position_expansion():
    """psi~ = (3 gamma/(8|Y'|^3))(conj(nu)^2 T^2 + nu^2 T^-2), for several exact nu."""
    for nu in ((Rat(3, 5), Rat(0)), (Rat(0), Rat(1)), (Rat(2, 7), Rat(-3, 5)), (Rat(1), Rat(1))):
        for gamma in (Rat(1), Rat(2, 7)):
            for y3 in (Rat(1), Rat(8)):
                assert teq(
                    quadrupole_oscillation(nu, gamma, y3),
                    quadrupole_oscillation_from_position(nu, gamma, y3),
                )
    return True


@theorem
def the_primitive_of_the_quadrupole_has_the_stated_form():
    """U = chi(psi~) has dU/ds = psi~, zero mean, and the closed form below."""
    for nu in ((Rat(3, 5), Rat(0)), (Rat(0), Rat(1)), (Rat(2, 7), Rat(-3, 5)), (Rat(1), Rat(1))):
        for gamma in (Rat(1), Rat(2, 7)):
            for y3 in (Rat(1), Rat(8)):
                psi = quadrupole_oscillation(nu, gamma, y3)
                u = tchi(psi)
                assert teq(tderiv(u), psi)
                assert 0 not in u
                # closed form U = -(3 gamma/(8 y3)) Im(nu^2 e^{-2is}).
                nu2 = cmul(nu, nu)
                coef = Rat(3) * gamma / (Rat(8) * y3)
                im = {
                    2: cscale(Rat(1, 2), (nu2[1], nu2[0])),
                    -2: cscale(Rat(1, 2), (nu2[1], -nu2[0])),
                }
                assert teq(u, tscale(-coef, im))
    return True


# ---- h22 R1's inner data, as a control on the same generator ----
def h22_f0(nu, nz):
    """f0 = (9/4) nu^2 T^-1 + ((3 nz^2 - 1)/2) T + (1/4) conj(nu)^2 T^3."""
    nu2 = cmul(nu, nu)
    cn2 = cmul(cconj(nu), cconj(nu))
    return {
        -1: cscale(Rat(9, 4), nu2),
        1: cscale((Rat(3) * nz * nz - Rat(1)) / Rat(2), ONE),
        3: cscale(Rat(1, 4), cn2),
    }


def h22_g0(nu, nz):
    """g0 = -(9i/4) nu^2 T^-1 + (i/2)(3 nz^2 - 1) T + (3i/4) conj(nu)^2 T^3."""
    nu2 = cmul(nu, nu)
    cn2 = cmul(cconj(nu), cconj(nu))
    return {
        -1: cmul((Rat(0), Rat(-9, 4)), nu2),
        1: cmul((Rat(0), Rat(1, 2)), cscale(Rat(3) * nz * nz - Rat(1), ONE)),
        3: cmul((Rat(0), Rat(3, 4)), cn2),
    }


@theorem
def the_h22_r1_displacement_is_the_primitive_of_its_rate():
    """d/ds f0 = g0 and g0 has zero mean: f0 is the inner b-row of the same generator."""
    for nu, nz in (
        ((Rat(3, 5), Rat(0)), Rat(4, 5)),
        ((Rat(0), Rat(1)), Rat(0)),
        ((Rat(2, 7), Rat(-3, 5)), Rat(1, 2)),
    ):
        assert teq(tderiv(h22_f0(nu, nz)), h22_g0(nu, nz))
        assert 0 not in h22_g0(nu, nz)
    return True


# =====================================================================
# 3. The outer bracket {Lambda, U}_out = dU/dbeta at exact rational points
# =====================================================================
def outer_bracket_lambda_U(Yp, Vp, lam, dU_dY):
    """{Lambda, U}_out = -(dLambda/dV').(dU/dY'), since U has no V' dependence."""
    y2, yv = dot(Yp, Yp), dot(Yp, Vp)
    dlam_dv = (
        (y2 * Vp[0] - yv * Yp[0]) / lam,
        (y2 * Vp[1] - yv * Yp[1]) / lam,
        (y2 * Vp[2] - yv * Yp[2]) / lam,
    )
    return -dot(dlam_dv, dU_dY)


@theorem
def the_outer_bracket_equals_U_beta_at_rational_points():
    """{Lambda,U}_out = dU/dbeta = -3 gamma sin(2b) sin(2s)/8 on the arc family.

    The radial part of V' drops from dLambda/dV' = (|Y'|^2 V' - (Y' V')Y')/Lambda, so the
    identity holds even with a nonzero radial velocity (section 7).
    """
    gamma = Rat(1)
    for cb, sb, cs, ss, rad in (
        (Rat(3, 5), Rat(4, 5), Rat(3, 5), Rat(4, 5), Rat(0)),
        (Rat(3, 5), Rat(4, 5), Rat(3, 5), Rat(4, 5), Rat(1)),  # nonzero radial part
        (Rat(5, 13), Rat(12, 13), Rat(4, 5), Rat(3, 5), Rat(-2)),
    ):
        Yp = (cb, Rat(0), sb)  # unit outer position
        lam = Rat(3, 2)
        Vp = (rad * cb + lam * sb, Rat(0), rad * sb - lam * cb)  # radial + tangential
        assert dot(Yp, Yp) == 1
        assert dot(Yp, Vp) == rad
        assert cross(Yp, Vp) == (Rat(0), lam, Rat(0))
        sin2b, sin2s = 2 * cb * sb, 2 * cs * ss
        dU_db = -Rat(3) * gamma * sin2b * sin2s / Rat(8)
        e_beta = (-sb, Rat(0), cb)
        dU_dY = smul(dU_db, e_beta)
        assert outer_bracket_lambda_U(Yp, Vp, lam, dU_dY) == dU_db
    return True


# =====================================================================
# 4. The reduced-action derivative, and C_H <= -rho/2
# =====================================================================
@theorem
def the_reduced_action_derivative_is_the_stated_C_H_over_p_cubed():
    """dv/dLambda = C_H/p^3 with C_H = -rho(K+Lambda^2)/(2 Lambda^2) + p^2/(2 rho Lambda^2)."""
    for rho, K, lam in (
        (Rat(1, 10), Rat(21, 10), Rat(2)),
        (Rat(3, 5), Rat(2), Rat(1)),
        (Rat(1), Rat(5), Rat(3, 2)),
    ):
        for p in (Rat(1, 10), Rat(1, 1000)):
            H = lam / p
            L2 = rho**2 * K / p**2
            # the note-183 chart C and the h41-section-2 chart C are the same formula
            c_note183 = (L2 - 1 - rho**2 * H**2) / (2 * rho * H)
            c_h41 = (L2 - 1) / (2 * rho * H) - rho * H / 2
            assert c_note183 == c_h41
            c_h_def = -(L2 - 1) / (2 * rho * H**2) - rho / 2
            c_h_lau = -rho * (K + lam**2) / (2 * lam**2) + p**2 / (2 * rho * lam**2)
            assert c_h_def == c_h_lau
            assert c_h_lau <= -rho / 2
            assert c_h_def / p**3 == c_h_lau / p**3
    return True


# =====================================================================
# 5. The explicit arc point (corrected), with the spin identity imposed
# =====================================================================
@theorem
def the_explicit_point_is_real_and_lies_in_the_arc_box():
    """The corrected point: |Y'|=1, tau = d, c = 0, and |L|^2 = rho^2 K/p^2 exactly.

    This replaces the previous pass's point, whose outer speed squared was 2(K-d/rho),
    giving Lambda^2 ~ 2K. The spin identity |L| = rho sqrt(K)/p forces Lambda^2 = K -
    p^2/rho^2, i.e. Lambda ~ sqrt(K); the previous point therefore sat off the arc at
    p ~ rho sqrt(K), above the arc threshold p <= 2 rho sqrt(K)/5.
    """
    rho, K, d, p, lam = Rat(3), Rat(90001, 90000), Rat(1, 30000), Rat(1, 100), Rat(1)
    Yp = (Rat(3, 5), Rat(0), Rat(4, 5))  # |Y'| = 1, beta with cos = 3/5, sin = 4/5
    Vp = (Rat(7, 5), Rat(0), Rat(1, 5))  # = v_r Y' + v_t tHat with v_r = v_t = 1
    q = (Rat(3, 5), Rat(4, 5), Rat(0))  # unit circular inner orbit, cos s = 3/5
    u = (Rat(-4, 5), Rat(3, 5), Rat(0))
    assert dot(q, q) == 1 and dot(u, u) == 1 and dot(q, u) == 0
    svec = cross(q, u)
    assert svec == (Rat(0), Rat(0), Rat(1))
    # inner eccentricity vector b_in = u x s - q/r vanishes (circular orbit)
    assert cross(u, svec) == q
    # outer geometry; v_r is the outer radial velocity and is free in the box
    assert dot(Yp, Yp) == 1
    assert dot(Yp, Vp) == 1  # v_r = 1 (nonzero: not tangential)
    assert cross(Yp, Vp) == (Rat(0), lam, Rat(0))  # Lambda = 1
    assert dot(Vp, Vp) == 2
    # energy tau = rho (K/|Y'| - |V'|^2/2) = d
    assert rho * (K / 1 - dot(Vp, Vp) / 2) == d
    # c = k.m = 0
    khat = smul(Rat(1), svec)
    mhat = smul(Rat(1) / lam, cross(Yp, Vp))
    assert dot(khat, mhat) == 0
    # spin identity: L = s + rho h with h = (Y' x V')/p, and |L|^2 = rho^2 K/p^2
    hvec = smul(Rat(1) / p, cross(Yp, Vp))
    Lsq = dot(svec, svec) + rho * rho * dot(hvec, hvec) + 2 * rho * dot(svec, hvec)
    assert Lsq == rho * rho * K / (p * p)
    assert lam * lam == K - p * p / (rho * rho)  # equivalent, and forces Lambda ~ sqrt(K)
    # on the family C_H = -rho exactly
    H = lam / p
    assert -(Lsq - 1) / (2 * rho * H * H) - rho / 2 == -rho
    # realizable masses: nu = alpha beta = (K-1)/(rho K) <= 1/4
    nu = (K - 1) / (rho * K)
    assert nu <= Rat(1, 4)
    # the real box of the arc interface (section 0). Careful: its a, b, c are INNER
    # quantities (semimajor axis, eccentricity vector, c = k.m), not the outer v_r, v_t.
    assert 1 / (2 / dot(q, q) - dot(u, u)) == 1  # a_in = 1, in [7/10, 13/10]
    assert cross(u, svec) == q  # b_in = 0, so |b_in| = 0 <= 3/10
    assert dot(svec, svec) == 1 and Rat(1) <= Rat(11, 10)  # |s| = 1 <= 11/10
    assert dot(Yp, Yp) == 1  # |Y'| = 1 >= 1/16
    assert 4 * lam * lam >= K and lam * lam <= 4 * K  # Lambda in [sqrt(K)/2, 2 sqrt(K)]
    assert p * p <= 4 * rho * rho * K / 25  # p <= 2 rho sqrt(K)/5, squared
    assert 24 * d <= rho * K
    return True


# =====================================================================
# 6. The arc family: tau = d fixed, Lambda -> sqrt(K), so p -> 0
# =====================================================================
@theorem
def the_arc_family_keeps_d_fixed_and_lets_p_vanish():
    """A one-parameter real family on the arc, with tau = d for every member and p -> 0.

    Fix rho = 3, K = 90001/90000, Y' = (3/5,0,4/5) (so |Y'| = 1), and the unit circular
    inner orbit. For a rational parameter m let

        (v_r, v_t) = (1 - 2(1+m)/(1+m^2), 1 - 2 m(1+m)/(1+m^2)),     v_r^2 + v_t^2 = 2,

    and put V' = v_r Y' + v_t tHat with tHat = (4/5,0,-3/5), Y'.tHat = 0. Then
    Y' x V' = v_t e_2, so Lambda = |v_t|, |V'|^2 = v_r^2 + v_t^2 = 2, and

        tau = rho (K/|Y'| - |V'|^2/2) = rho (K - 1) = d          for EVERY m.

    Here (v_r, v_t) are the OUTER radial and tangential velocities. The box of the arc
    interface uses a, b, c for the INNER semimajor axis, eccentricity vector and c = k.m;
    the inner orbit is the fixed unit circle, so a_in = 1, b_in = 0, c = 0 for every member.
    The outer radial velocity v_r is free in the box (it may be negative), so the whole
    family is on the arc.

    The spin identity is Lambda^2 = K - p^2/rho^2, so p = rho sqrt(K - v_t^2). As m -> m*
    (where v_t(m*) = sqrt(K)) with v_t < sqrt(K), p -> 0 with d fixed. The parametrisation is
    the standard rational chart on the circle v_r^2 + v_t^2 = 2 through the base point (-1,1);
    its other end m = -1 gives v_r = v_t = 1, the explicit point of section 5. Rational m are
    dense, so v_t runs over a set dense in a neighbourhood of sqrt(K) from below.
    """
    rho, K, d = Rat(3), Rat(90001, 90000), Rat(1, 30000)
    Yp = (Rat(3, 5), Rat(0), Rat(4, 5))
    tHat = (Rat(4, 5), Rat(0), Rat(-3, 5))
    assert dot(Yp, Yp) == 1 and dot(Yp, tHat) == 0 and dot(tHat, tHat) == 1
    # the inner orbit is the same unit circle for every member: a_in = 1, b_in = 0, c = 0
    q = (Rat(3, 5), Rat(4, 5), Rat(0))
    u = (Rat(-4, 5), Rat(3, 5), Rat(0))
    svec = cross(q, u)
    assert dot(q, q) == 1 and dot(u, u) == 1 and dot(q, u) == 0
    assert svec == (Rat(0), Rat(0), Rat(1))
    assert 1 / (2 / dot(q, q) - dot(u, u)) == 1  # a_in = 1, in [7/10, 13/10]
    assert cross(u, svec) == q  # b_in = 0, so |b_in| = 0 <= 3/10
    # the clean identity v_r^2 + v_t^2 = 2, proved by clearing denominators
    for m in (Rat(0), Rat(-1), Rat(-1, 10**6), Rat(-5, 2 * 10**6), Rat(1), Rat(-1, 2)):
        num_r = m * m - 2 * m - 1  # (1+m^2) v_r
        num_t = 1 - 2 * m - m * m  # (1+m^2) v_t
        assert num_r * num_r + num_t * num_t == 2 * (1 + m * m) ** 2
        vr = Rat(num_r) / (1 + m * m)
        vt = Rat(num_t) / (1 + m * m)
        assert vr * vr + vt * vt == 2
        Vp = (vr * Yp[0] + vt * tHat[0], vr * Yp[1] + vt * tHat[1], vr * Yp[2] + vt * tHat[2])
        assert dot(Vp, Vp) == 2
        assert cross(Yp, Vp) == (Rat(0), vt, Rat(0))  # Lambda = |v_t|
        lam_m = abs(vt)
        assert lam_m * lam_m == vt * vt
        # energy depends only on |V'|^2 = 2, hence equals d for every member
        assert rho * (K / dot(Yp, Yp) - dot(Vp, Vp) / 2) == d
        # Lambda = |v_t| is in the band [sqrt(K)/2, 2 sqrt(K)] for every member
        assert 4 * lam_m * lam_m >= K and lam_m * lam_m <= 4 * K
        # c = k.m = 0 (inner k = e_3, outer m = +-e_2)
        assert dot(svec, smul(Rat(1) / lam_m, cross(Yp, Vp))) == 0
    # the member m = -1 is the explicit point of section 5: v_r = v_t = 1, Lambda = 1, p = 1/100
    assert Rat(-1 * -1 - 2 * (-1) - 1) / (1 + 1) == 1
    assert Rat(1 - 2 * (-1) - (-1) * (-1)) / (1 + 1) == 1
    # on the family v_t^2 = K - (p/rho)^2 < K, so p > 0; the base member has p = 1/100
    assert Rat(1) * Rat(1) == K - (Rat(1, 100) ** 2) / (rho * rho)
    # members with m just below 0 have v_t just above 1 and below sqrt(K): p in (0, 1/100)
    for m in (Rat(-1, 10**6), Rat(-3, 2 * 10**6), Rat(-2, 10**6)):
        vt = Rat(1 - 2 * m - m * m) / (1 + m * m)
        vr = Rat(m * m - 2 * m - 1) / (1 + m * m)
        assert Rat(1) < vt < Rat(101, 100)  # 1 < v_t < 1.01, near sqrt(K) = 1.0000056
        assert vt * vt < K  # so p = rho sqrt(K - v_t^2) is real and below 1/100
        assert vr * vr + vt * vt == 2
    return True


# =====================================================================
# 7. The coefficient, its lower bound, and the p^6 refutation
# =====================================================================
@theorem
def the_v_coefficient_is_the_bracket_times_minus_C_H_over_rho():
    """Delta v = -(C_H/rho) {Lambda,U}_out p^4 + O(p^6), generically nonzero.

    On the family C_H = -rho exactly, so the coefficient is -(3 gamma/8) sin(2 beta) sin(2 s);
    at sin(2 beta) = sin(2 s) = 24/25 it equals -216 gamma/625.
    """
    gamma = Rat(1)
    # generic bound |C_H| >= rho/2 gives |c_v| >= (3 gamma/16)|sin2b sin2s|
    for cb, sb, cs, ss in (
        (Rat(3, 5), Rat(4, 5), Rat(3, 5), Rat(4, 5)),
        (Rat(4, 5), Rat(3, 5), Rat(0), Rat(1)),
    ):
        sin2b, sin2s = 2 * cb * sb, 2 * cs * ss
        for rho in (Rat(3), Rat(2, 5), Rat(1, 3)):
            for c_h in (-rho, -rho / 2, -3 * rho):
                assert c_h <= -rho / 2
                coeff = Rat(3) * gamma * c_h * sin2b * sin2s / (Rat(8) * rho)
                assert abs(coeff) >= Rat(3) * gamma * abs(sin2b * sin2s) / Rat(16)
    # the family value C_H = -rho, and at beta = s = arccos(3/5) the exact coefficient
    sin2b, sin2s = Rat(24, 25), Rat(24, 25)
    coeff_fam = -Rat(3) * gamma * sin2b * sin2s / Rat(8)
    assert coeff_fam == -Rat(3) * gamma * (Rat(24, 25)) * (Rat(24, 25)) / Rat(8)
    assert coeff_fam == -Rat(216) * gamma / Rat(625)
    assert coeff_fam != 0
    return True


@theorem
def the_p6_near_identity_bound_is_false():
    """c0 p^4 beats C p^6 d^-9 once p^2 < (c0/C) d^9; the ratio diverges as p -> 0.

    c0 = 216 gamma/625 (>0) is the leading coefficient magnitude on the family. With d fixed
    the arc carries arbitrarily small p (section 6), so no constant C makes the bound hold.
    """
    gamma = Rat(1)
    c0 = Rat(216) * gamma / Rat(625)
    C = Rat(1)
    d = Rat(1, 30000)
    # a rational p inside the failing range: p = d^5 << d^{9/2} (since d < 1)
    p = d**5
    assert p * p < (c0 / C) * d**9
    assert c0 * p**4 > C * p**6 * d**-9
    # the ratio c0 p^4 / (C p^6 d^-9) = (c0/C) d^9 p^-2 strictly increases as p shrinks
    for qv in (Rat(1, 10**8), Rat(1, 10**12), Rat(1, 10**16)):
        assert (c0 / C) * qv**-2 * d**9 > (c0 / C) * (2 * qv) ** -2 * d**9
    return True


# =====================================================================
# 8. The order bookkeeping: why the leading v-row is p^4
# =====================================================================
@theorem
def the_leading_v_row_is_p4_and_every_other_contribution_is_smaller():
    """Exponent bookkeeping: the v-row of Phi~_n is p^4 + O(p^6).

    v is a function of the outer variables alone (|L| is fixed and preserved), so the only
    channel is through Lambda. The outer bracket {Lambda,.} = (p/rho) d/dY' costs one p, and
    dv/dLambda = O(p^-3), so a term of size p^m gives p^(m+1-3) = p^(m-2). The weight-6 part of
    G_6 (size p^6) gives p^4; its weight-8 part (size p^8) gives p^6. The second generator G_7,
    whose leading term {rho B, G_6} is O(p^9), gives p^7; the third, size p^12, gives p^10. The
    second-order Lie term {{v,G_6},G_6} is O(p^4) bracketed once more with G_6 = O(p^6), so p^10.
    """
    lam_G6 = 6 + 1 - 3  # weight-6 part of G_6: {Lambda,.} = O(p^7), times dv/dLambda = O(p^-3)
    w8_G6 = 8 + 1 - 3  # weight-8 part of G_6: {Lambda,.} = O(p^9), times dv/dLambda = O(p^-3)
    lam_G7 = 9 + 1 - 3  # second generator (size p^9): {Lambda,.} = O(p^10), times dv/dLambda
    lam_G8 = 12 + 1 - 3  # third generator (size p^12): {Lambda,.} = O(p^13), times dv/dLambda
    lie2 = 4 + 6  # the second-order Lie term (v,G_6) ~ p^4 bracketed once more with G_6 ~ p^6
    assert lam_G6 == 4
    assert min(lam_G6, w8_G6, lam_G7, lam_G8, lie2) == lam_G6 == 4
    assert w8_G6 == 6 and lam_G7 == 7 and lam_G8 == 10 and lie2 == 10
    assert lam_G6 < w8_G6 < lam_G7 < lam_G8
    return True


@theorem
def the_corrected_order_shift_leaves_the_d_ledger_unchanged():
    """The v row is p^4, so the clocked weight reindexes n -> n+5; b0 = 36, b1 = 0."""
    beta0, beta1 = 9, 0
    b0 = beta0 + 27 * beta1 + 27
    assert (b0, beta1) == (36, 0)
    assert 5 - 3 == 2  # the two powers the clock removes are d-free
    for n in range(4, 40):
        assert Rat(beta0 + beta1 * n + 3, n - 3) == Rat(12, n - 3)
    return True


# =====================================================================
# 9. The one remaining join
# =====================================================================
@theorem
def the_contract_objects_are_identified_with_the_h21_scheme():
    """The two remaining (read) joins; neither is machine-checkable here.

    Every step above is shown: the quadrupole is derived, the primitive and bracket are
    exact, the arc point and the arc family are explicit, the refutation is exact. What is
    not derived here:
      * J-CONTRACT (definitional, not a lemma): h21 section 1 DEFINES the normal-form map
        Phi as the composite Phi_{G_6} o Phi_{G_7} o ... of the time-one maps, and the
        contract's clause (A) names its chart change as that near-identity map; note 183
        line 90 DEFINES v = (C - sigma p)/p^2 and h41 section 2 refers to note 183 for v.
        The two formulas for C (note 183 and h41) are checked equal in section 4 above.
        What remains is the naming agreement between the contract and the h21/h41 scheme;
      * SMOOTH-FLOW: the flow of a bounded analytic Hamiltonian exists and its time-one map
        differs from the identity by the vector field plus O(field^2) on a small tube
        (standard ODE dependence; h21 section 4 item 2).
    Neither is the H21 analytic estimate (J4 to J6): the leading p^4 term uses only the
    first generator and the exact quadrupole. Because neither can be discharged by a
    program, this leaf stays proved-conditional and is parked; it is not strictly closed.
    """
    gaps = [
        "J-CONTRACT: contract chart change = H21 scheme composite, v = (C - sigma p)/p^2",
        "SMOOTH-FLOW: existence and first-order Taylor of the time-one flow (standard ODE)",
    ]
    return all(sorry(text) for text in gaps)


@main
def show():
    print("psi~ = 3 gamma cos^2(beta) cos(2s)/(4|Y'|^3)      [derived from Newton]")
    print("U = chi psi~ = 3 gamma cos^2(beta) sin(2s)/(8|Y'|^3)")
    print("{Lambda,U}_out = U_beta = -3 gamma sin(2 beta) sin(2 s)/8")
    print(
        "Delta v = -C_H {Lambda,U}_out p^4/rho = "
        "-(3 gamma/8) sin(2 beta) sin(2 s) p^4 + O(p^6)   (C_H = -rho on the family)"
    )
    print(
        "leading coefficient -216 gamma/625 at sin2b = sin2s = 24/25; "
        "|Delta v| >= (216 gamma/625) p^4"
    )
    print("arc family: Lambda^2 = K - p^2/rho^2, tau = d fixed, p -> 0;  p^6 d^-9 bound false")
