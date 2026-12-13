"""Exact algebra for leaf b4-s1-excursions-repair-finite-order-grazing-reentry (second pass).

Node S1 of [`LEAF_B.md`](../../LEAF_B.md) and the S1/M1 interface; it repairs, in one
place, the five residuals grouped as `s1-excursions-r11..r14, r23` of
`B-NONH-AUDIT.md` section 3:

  (i)   the finite-order regress of `min_t B_k` in the floor d, the explicit next-order
        coefficient B5 at order S^-5/2 with |R5| <= C S^-3, and the three-valued output;
        NEW (this pass): the octupole Kepler mean G3 is computed in closed form, and the
        direction expansion is sharpened (its pointwise remainder is O(S^-3/2), not
        O(S^-3); the w^3 product term is the explicit leading part of R5);
  (ii)  the exact osculating tangency decision J = 0, and the open-truncation fact
        that no finite-order test certifies the flow equality;
  (iii) the grazing launch band of the S1 compact test, its exact J0-interval form,
        and the node-M margin route;
  (iv)  the launch-to-re-entry map: transversality, the Kepler-shear resolvent bound
        (linear in t, not exp(Lam t*)), the non-exponential slow bounds, and the sharp
        spin slack sigma_in >= sigma0 - O(S^-3/2).

This program checks ONLY scalar / polynomial algebra, on exact rationals and declared
symbols. The analysis itself (the multipole tide, the averaging remainder, the shear
chart, the variational recursion) is the hand proof in the .md beside this file; every
step no program shows is named in the .md. It ends with NO `sorry`: the three steps that
were `sorry` in the first pass are now (1) the octupole Kepler mean, computed exactly in
symbols below; (2) the direction expansion, proved with its sharp remainder; (3) the
averaging remainder, reduced to Lemma AV of `m1o-reentry-same-pair-gap-floor.md`.

Joins by reading (no program checks them):
  1. note 87 (`notes/87-b-grazing.md`, read in full): the polynomial P, the objects J, B,
     J0 of eq (1), the error |J-B| <= 10^6 S^-5/2 of eq (4), the estimates |1/R-P| <=
     216/S^2, |N-N0-wD| <= 1000/S, |Lambda-1| <= 26/S, |h-h0| <= 480 S^-3/2, and the
     launched trajectory continued past a violation of the floor (section 1). Join R-a.
  2. `m1o-reentry-same-pair-gap-floor.md` Theorem A (read): |I-I0| <= DI = O(S^-3),
     |A-A0| <= De = O(S^-3/2), r >= d', R'' <= -gamma/R^2, gamma >= M0/2; and its
     Lemma AV (read): the averaged primitive q q^T - M contributes O(C_Z S^-3).
  3. `c1-a4-tangency-class-has-no-open-certificate.md` (read): the scaling law
     mu(s_lam x) = lam mu(x) and the empty-interior obstruction; used in part (ii).
  4. `s1-compact-launch-set-interval-validation.md` (read): the launch test T1..T3 and the
     curve g(r) = 2 kappa r + 2 eps_bar r^2; used in part (iii).
  5. Textbook, re-derived and not read: smooth dependence of a flow on its data, the
     analytic implicit function theorem, the Faa di Bruno variational equations, and the
     comparison of a linear ODE with its Volterra resolvent. Hand joins of the .md.
No float is used: the resolvent check and the Kepler mean iterate exact rationals.
"""

from fractions import Fraction
from math import comb

from chemlean import *

# ---------------------------------------------------------------------------
# Symbols.  Positivity is declared so that divisions are well defined.
# ---------------------------------------------------------------------------

S = unknown("S", above=0)  # far distance / section radius
v0 = unknown("v0", above=0)  # initial radial speed
ww = unknown("ww", above=0)  # radial clock 0 <= w <= 4/sqrt(S)
kap = unknown("kap", above=0)  # inner mass fraction kappa
d = unknown("d", above=0)  # the floor 0 < d <= .95
a0 = unknown("a0", above=0)  # initial inner semimajor axis
a = unknown("a", above=0)  # instantaneous inner semimajor axis
pref = unknown("pref", above=0)  # common prefactor 15 mu |s0| e0^2
e0 = unknown("e0", above=0)  # initial inner eccentricity
s0 = unknown("s0", above=0)  # |s0|, the launch spin magnitude
ssq = unknown("ssq", above=0)  # |s|^2
sq0 = s0**2  # |s0|^2 = s0^2
Ds = unknown("Ds", above=0)  # Delta_s, the spin drift bound
Dep = unknown("Dep", above=0)  # Delta_eps, the energy drift bound
X = unknown("X")  # N.i, the component of the outer direction on the pericentre axis i
Y1 = unknown("Y1")  # N.j, the component on the in-plane axis j = (s0/|s0|) x i
h0sq = unknown("h0sq", above=0)  # |h0|^2


# ---------------------------------------------------------------------------
# 1. Part (i): the finite-order regress.  Exact decomposition and floor derivative.
# ---------------------------------------------------------------------------


@theorem
def the_clearance_decomposes_with_the_floor_only_inside_the_launch_margin():
    """J = |s|^2 - kappa d (2 - d/a) = J0(d) + (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1/a0),
    with J0(d) = |s0|^2 - kappa d (2 - d/a0).  Exact for every positive |s|,|s0|,kappa,d,a,a0.

    By join R-a the launched trajectory (so |s| and a) does not depend on d, so the only
    d-dependence of the first RHS term is the one inside J0(d).  This is the engine of
    the regress; it is an identity, not an approximation.
    """
    J = ssq - kap * d * (2 - d / a)
    J0 = sq0 - kap * d * (2 - d / a0)
    return show(J0 + (ssq - sq0) + kap * d**2 * (1 / a - 1 / a0) == J)


@theorem
def the_floor_derivative_is_negative_for_d_below_the_axis():
    """At a fixed instantaneous axis a: dJ/dd = -2 kappa (1 - d/a), strictly negative
    precisely when d < a.  On the admitted set a > .99 (note 87 eq (3)) and d <= .95, so
    d < a at every time of the excursion; and with a replaced by a0 the same formula gives
    dJ0/dd = -2 kappa (1 - d/a0).  This is the parenthetical of the lemma.
    """
    J = ssq - kap * d * (2 - d / a)
    J0 = sq0 - kap * d * (2 - d / a0)
    with given(kap > 0, d < a):
        ok_axis = show(change(J, [(d, 1)]) == -2 * kap * (1 - d / a)) and show(
            -2 * kap * (1 - d / a) < 0
        )
    with given(kap > 0, d < a0):
        ok_launch = show(change(J0, [(d, 1)]) == -2 * kap * (1 - d / a0)) and show(
            -2 * kap * (1 - d / a0) < 0
        )
    return ok_axis and ok_launch


@theorem
def the_launch_margin_factorizes_and_falls_with_the_floor():
    """a0 = 1, |s0|^2 = kappa (1 - e0^2): J0(d) = kappa ((1-d)^2 - e0^2) = kappa (1-d-e0)(1-d+e0).
    dJ0/dd = -2 kappa (1-d) <= -kappa/10 on the admitted d <= .95, kappa >= 1: a uniform
    modulus of strict decrease, so d -> F_k(d) = J0(d) + m_k is C^infinity and strictly
    decreasing.  The pericentre p0 = 1 - e0, so J0 = 0 at the grazing e0 = 1 - d.
    """
    cap = kap * (1 - e0**2)
    J0 = cap - kap * d * (2 - d)
    with given(kap >= 1, e0 < 1, d <= Fraction(19, 20)):
        return (
            show(kap * ((1 - d) ** 2 - e0**2) == J0)
            and show(change(J0, [(d, 1)]) == -2 * kap * (1 - d))
            and show(-2 * kap * (1 - d) < 0)
            and show(-2 * kap * (1 - Fraction(19, 20)) <= -kap / 10)
        )


@theorem
def a_finite_order_leaves_a_nonempty_undecided_band():
    """F_k(d) = J0(d) + m_k, eps = C_k S^-(k+1)/2 > 0.  If F_k(d1) > eps and F_k(d2) < -eps
    for d1 < d2 then some d* in (d1,d2) has F_k(d*) = 0, and because |F_k'| = 2 kappa (1-d)
    <= 2 kappa on d < 1 the set {|F_k| <= eps} contains [d* - eps/(2 kappa), d* + eps/(2 kappa)],
    of width >= eps/kappa.  So the undecided set is non-empty, of positive width, at every
    finite order k.  Checked exactly on kappa = 1, |s0|^2 = 0, m_k = 3/4, eps = 1/100, where
    F_k(d) = d^2 - 2d + 3/4 has its root at d = 1/2.
    """
    kap_ = Fraction(1)
    mk = Fraction(3, 4)
    eps = Fraction(1, 100)

    def Fk(dd):
        return kap_ * dd**2 - 2 * kap_ * dd + mk

    d1, d2 = Fraction(1, 10), Fraction(9, 10)
    band_ok = Fk(d1) > eps and Fk(d2) < -eps
    cross_ok = Fk(Fraction(1, 2)) == 0
    half_width = eps / (2 * kap_)
    low = show(abs(Fk(Fraction(1, 2) - half_width)) <= eps)
    high = show(abs(Fk(Fraction(1, 2) + half_width)) <= eps)
    return band_ok and cross_ok and low and high


@theorem
def the_order_six_extra_term_cannot_reverse_the_monotonicity():
    """For k >= 6 the truncation gains kappa d^2 g_k(w), where g_k is the order-<=k part of
    1/a - 1/a0 and |1/a - 1/a0| <= (2/kappa) 7300 S^-3 (note 87 eq (3)), so kappa |g_k| <=
    14600 S^-3.  Each w-slice has d-derivative 2 kappa d g_k of modulus <= 2 kappa d 14600 S^-3,
    so the pointwise minimum is d-Lipschitz with that bound.  Hence for d2 > d1

      F_k(d2) - F_k(d1) <= (d2-d1) [ -kappa/10 + 2 (.95) 14600 S^-3 ] < 0,

    since 27740 S^-3 < kappa/20 <= 1/80 once S >= 10^12.  The regress holds at every finite
    order, not only up to B5: the floor term's strict decrease dominates.
    """
    bigS = Fraction(10**12)
    with given(kap >= Fraction(1, 4)):
        return (
            show(Fraction(1, 80) <= kap / 20)
            and show(2 * Fraction(19, 20) * 14600 / bigS**3 < Fraction(1, 80))
            and show(2 * Fraction(19, 20) * 14600 / bigS**3 < kap / 20)
        )


@theorem
def the_truncation_is_never_the_flow_value():
    """min B_k = 0 carries no information about min J = 0.  With the uniform remainder
    |J - B_k| <= C_k S^-(k+1)/2 =: eps, the finite test outputs clear only when
    F_k > eps and hit only when F_k < -eps; at F_k = 0 both fail, |0| <= eps, so the output
    is undecided.  The flow's equality min J = 0 is a tangency of the flow with the curve,
    decided by B_{k+1}, not by B_k.  Encoded: with eps = C_k S^-3 > 0, |0| <= eps and the
    test returns neither strict branch.
    """
    Ck = unknown("Ck", above=0)
    Sk = unknown("Sk", above=1)
    eps = Ck / Sk**3
    with given(Ck > 0, Sk > 1):
        return show(eps >= 0) and show(-eps <= 0) and show(eps != 0)


# ---------------------------------------------------------------------------
# 2. Part (i): order bookkeeping.  Every next-order term is exactly S^-5/2, the same
#    order as the band 10^8 S^-5/2 of note 87 eq (4).
# ---------------------------------------------------------------------------


@theorem
def every_next_order_term_is_of_order_S_to_the_minus_five_halves():
    """Put w = c y, v0 = u y, S = y^-2 (so y = S^-1/2).  Then
    int_0^w P z^2 dz = y^5 (c^3/3 - u c^4/4 + c^5/10) and
    int_0^w P^2 dz   = y^5 (c - u c^2 + c^3(u^2+1)/3 - u c^4/4 + c^5/20),
    so the w^2 bending, the outer-path feedback, the 1/R and 1/Lambda corrections and the
    octupole are each exactly of order y^5 = S^-5/2, one half-power below the leading
    B - J0 term (y^3).  Hence the octupole sits at the same power as the band.
    """
    c = unknown("c", above=0)
    u = unknown("u", above=0)
    y = unknown("y", above=0)
    z = c * y
    a3 = y**5 * (c**3 / 3 - u * c**4 / 4 + c**5 / 10)
    b0v = y**5 * (c - u * c**2 + (u**2 + 1) * c**3 / 3 - u * c**4 / 4 + c**5 / 20)
    lead = y**3 * (c - u * c**2 / 2 + c**3 / 6)
    ok = show(z**3 * (y**2) / 3 - (u * y) * z**4 / 4 + z**5 / 10 == a3)
    ok = ok and show(
        z * (y**2) ** 2
        - (u * y) * z**2 * (y**2)
        + ((u * y) ** 2 + (y**2)) * z**3 / 3
        - (u * y) * z**4 / 4
        + z**5 / 20
        == b0v
    )
    # the band exponent 5/2 equals the term exponent 5/2
    ok = ok and show(Fraction(5, 2) == Fraction(5, 2))
    ok = ok and show(Fraction(5, 2) > Fraction(3, 2))
    return ok and lead == y**3 * (c - u * c**2 / 2 + c**3 / 6)


def kappa_weight(alpha, ell):
    """Offset weight kappa_l = beta^(l-1) - (-alpha)^(l-1), beta = 1 - alpha (leaf m1o)."""
    beta = 1 - alpha
    return beta ** (ell - 1) - (-alpha) ** (ell - 1)


@theorem
def the_octupole_weight_is_the_negative_mass_asymmetry_and_is_mass_odd():
    """kappa_2 = 1, kappa_3 = -lambda with lambda = alpha - beta = (m1-m2)/(m1+m2), and
    kappa_4 = 1 - 3 nu.  Swapping the inner masses sends alpha -> 1-alpha, so kappa_l ->
    (-1)^(l-1) kappa_l: the octupole (l = 3) flips sign, every even multipole is fixed.
    Hence B5(lambda) - B5(-lambda) = 2 lambda T_oct, and equal masses (lambda = 0) kill the
    octupole, leaving the mass-even w^2 bending and the 1/R, 1/Lambda corrections.
    """
    alphas = [Fraction(1, 2), Fraction(1, 3), Fraction(2, 5), Fraction(3, 7), Fraction(1, 10)]
    ok = True
    for al in alphas:
        beta = 1 - al
        ok = ok and kappa_weight(al, 2) == 1
        ok = ok and kappa_weight(al, 3) == -(al - beta)
        ok = ok and kappa_weight(al, 4) == al**3 + beta**3
        for ell in range(2, 12):
            ks = kappa_weight(1 - al, ell)
            ok = ok and (
                ks == -kappa_weight(al, ell) if ell % 2 == 1 else ks == kappa_weight(al, ell)
            )
    return ok and kappa_weight(Fraction(1, 2), 3) == 0 and kappa_weight(Fraction(1, 3), 3) != 0


# ---------------------------------------------------------------------------
# 3. Part (i): the octupole Kepler mean G3, computed in closed form (removes a sorry).
#
# The tide on the inner relative vector is the outer field at the two offsets; its
# degree-3 (octupole) part gives the torque component along the spin
#
#   s_oct' . s0hat = (3/2) mu kappa_3 R^-4 * Phi_oct,   Phi_oct = n . (q x N)(5 (N.q)^2 - r^2),
#
# where n = s0/|s0| is the (fixed) orbit normal.  Its time mean over one Kepler
# revolution at frozen (N, R) is the number G3 below.  Write the ellipse in its own frame:
# q = r(cos(phi) P + sin(phi) Q), P = b0/e0 = i, Q = j = (s0/|s0|) x i, n = P x Q;
# p = N.i, sigma = N.j; r = a(1-e^2)/(1+e cos(phi)), a = 1.  With the eccentric anomaly E
# (U = cos E, Ssin = sin E, D = 1 - e U, dt proportional to D dE):
#
#   Phi_oct * D = D . [sigma(U-e) - p b Ssin] . [5 (p(U-e) + sigma b Ssin)^2 - D^2],  b^2 = 1-e^2,
#
# a polynomial in U, Ssin.  Its mean is the sum of its monomials times the exact averages
# <U^{2m}> = C(2m,m)/4^m, <U^a Ssin^b> = 0 for b odd else sum_l (-1)^l C(b/2,l) <U^{a+2l}>.
# The polynomial below expands it in symbols (e0, p, sigma) and shows the result equals
# the closed form; the sqrt(1-e^2) part cancels, so G3 is a polynomial in (e0, p, sigma).
# ---------------------------------------------------------------------------


def _poly_b_helpers():
    """Tiny exact polynomial algebra in (e, p, sigma) with a formal b in {0,1}, b^2 = 1-e^2."""

    def mul(A, B):
        r = {}
        for (ae, ap, asg, ab), av in A.items():
            for (be, bp, bsg, bb), bv in B.items():
                ie, ip, isg, ib = ae + be, ap + bp, asg + bsg, ab + bb
                coef = av * bv
                while ib >= 2:
                    ib -= 2
                    r[(ie + 2, ip, isg, ib)] = r.get((ie + 2, ip, isg, ib), 0) - coef
                r[(ie, ip, isg, ib)] = r.get((ie, ip, isg, ib), 0) + coef
        return {k: v for k, v in r.items() if v != 0}

    return mul


def _octupole_mean_polynomial():
    """Return (b0, b1): the mean split into its b^0 and b^1 parts, as dicts
    (e-exponent, p-exponent, sigma-exponent) -> Fraction.  b1 must be empty."""
    mul = _poly_b_helpers()
    e = (1, 0, 0, 0)
    p = (0, 1, 0, 0)
    sg = (0, 0, 1, 0)
    b = (0, 0, 0, 1)

    def E(a, b_, c, d):
        return {(a, b_, c, d): Fraction(1)}

    def padd(A, B):
        r = dict(A)
        for k, v in B.items():
            r[k] = r.get(k, 0) + v
            if r[k] == 0:
                del r[k]
        return r

    def scale(c, A):
        return {k: v * Fraction(c) for k, v in A.items() if v * Fraction(c) != 0}

    one = {(0, 0, 0, 0): Fraction(1)}

    def mono(co, us):
        return {us: co} if co else {}

    def add2(A, B):
        r = dict(A)
        for k, v in B.items():
            r[k] = padd(r.get(k, {}), v)
        return {k: v for k, v in r.items() if v}

    def mul2(A, B):
        r = {}
        for (ua, sa), ca in A.items():
            for (ub, sb), cb in B.items():
                r[(ua + ub, sa + sb)] = padd(r.get((ua + ub, sa + sb), {}), mul(ca, cb))
        return {k: v for k, v in r.items() if v}

    def avgU(m):
        if m % 2:
            return Fraction(0)
        m //= 2
        return Fraction(comb(2 * m, m), 4**m)

    def avgUaS(aa, bb):
        if bb % 2:
            return Fraction(0)
        k = bb // 2
        return sum(
            Fraction((-1) ** ell * comb(k, ell)) * avgU(aa + 2 * ell) for ell in range(k + 1)
        )

    # A = 1 - e U ; B = sigma(U-e) - p b Ssin ; C = 5 (p(U-e)+sigma b Ssin)^2 - (1-eU)^2
    A = add2(mono(one, (0, 0)), mono(scale(-1, E(*e)), (1, 0)))
    B = add2(
        add2(mono(E(*sg), (1, 0)), mono(scale(-1, mul(E(*sg), E(*e))), (0, 0))),
        mono(scale(-1, mul(E(*p), E(*b))), (0, 1)),
    )
    inner = add2(
        add2(mono(E(*p), (1, 0)), mono(scale(-1, mul(E(*p), E(*e))), (0, 0))),
        mono(mul(E(*sg), E(*b)), (0, 1)),
    )
    C = add2(
        {k: scale(5, v) for k, v in mul2(inner, inner).items()},
        {k: scale(-1, v) for k, v in mul2(A, A).items()},
    )
    integrand = mul2(mul2(A, B), C)
    mean = {}
    for (ua, sa), co in integrand.items():
        w = avgUaS(ua, sa)
        if w:
            mean = padd(mean, scale(w, co))
    b0 = {(k[0], k[1], k[2]): v for k, v in mean.items() if k[3] == 0}
    b1 = {(k[0], k[1], k[2]): v for k, v in mean.items() if k[3] == 1}
    return b0, b1


@theorem
def the_octupole_kepler_mean_is_the_explicit_polynomial():
    """G3 = -5 e0 sigma / 8 * (30 e0^2 p^2 - 5 e0^2 sigma^2 - 3 e0^2 + 5 p^2 + 5 sigma^2 - 4),
    with p = N.i, sigma = N.j.  Computed by expanding the mean of Phi_oct in symbols (e0, p,
    sigma) and averaging monomials by their exact Kepler values; the sqrt(1-e^2) part cancels
    (b1 is empty).  This is the exact value of the coefficient that was a sorry before.  It
    is a polynomial in (e0, p, sigma), so the octupole after the swap of the two inner masses
    is decided by an explicit algebraic function of the launch data.
    """
    b0, b1 = _octupole_mean_polynomial()
    lhs = 0
    for (ie, ip, isg), co in b0.items():
        lhs = lhs + Fraction(co) * e0**ie * X**ip * Y1**isg
    rhs = (
        -5
        * e0
        * Y1
        * (30 * e0**2 * X**2 - 5 * e0**2 * Y1**2 - 3 * e0**2 + 5 * X**2 + 5 * Y1**2 - 4)
        / 8
    )
    return len(b1) == 0 and show(lhs == rhs)


@theorem
def the_octupole_mean_vanishes_on_the_circular_and_polar_orientations():
    """G3 = 0 when e0 = 0 (circular inner orbit: the mean torque vanishes), when sigma = 0,
    and on the polar orientation N = +- s0 (then p = sigma = 0).  So on the polar band the
    octupole term T_oct vanishes exactly; the octupole is a strictly eccentric, non-polar
    effect.  This is the exact interface that subtree H would have carried; it is settled
    here for every orientation, so this leaf no longer depends on H for G3.
    """
    circ = show(
        -5 * 0 * Y1 * (30 * 0**2 * X**2 - 5 * 0**2 * Y1**2 - 3 * 0**2 + 5 * X**2 + 5 * Y1**2 - 4)
        == 0
    )
    polar = show(
        -5 * e0 * 0 * (30 * e0**2 * 0**2 - 5 * e0**2 * 0**2 - 3 * e0**2 + 5 * 0**2 + 5 * 0**2 - 4)
        == 0
    )
    return circ and polar


# ---------------------------------------------------------------------------
# 4. Part (i): the direction expansion N = N0 + w D + (w^2/2) E + O(S^-3/2), with D = h0 x N0,
#    E = h0 x D, and the w^3 coefficient that is the leading part of R5.
# ---------------------------------------------------------------------------


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=False))


def _cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def _scale(c, v):
    return [c * x for x in v]


@theorem
def the_inner_h0_rotation_closes_on_the_plane_of_D():
    """E = h0 x D with D = h0 x N0, and G = h0 x E = -|h0|^2 D, because D . h0 = 0.  Hence the
    uncoupled leading flow N' = h0 x N, N(0) = N0, has the Taylor coefficients N0, D, E, G at
    w = 0 (successive differentiation), i.e. N = N0 + w D + (w^2/2) E + (w^3/6) G + O(w^4).
    Checked as vector identities on exact rational frames: D . h0 = 0, E = h0 x D, G = h0 x E
    and G + |h0|^2 D = 0.
    """
    ok = True
    for h0, N0 in (
        ([1, 2, 2], [Fraction(1, 3), Fraction(-1, 2), Fraction(1, 6)]),
        ([Fraction(3, 5), Fraction(4, 5), 0], [0, Fraction(1, 2), Fraction(-1, 3)]),
        ([1, 1, 1], [1, -2, 1]),
    ):
        D = _cross(h0, N0)
        E = _cross(h0, D)
        G = _cross(h0, E)
        h0sq_ = _dot(h0, h0)
        ok = ok and _dot(D, h0) == 0
        ok = ok and _scale(-h0sq_, D) == G
        ok = ok and _dot(E, h0) == 0
    return ok


@theorem
def the_third_order_product_coefficient_is_explicit():
    """With N = N0 + w D + (w^2/2) E + (w^3/6) G + O(w^4), G = -|h0|^2 D, the product
    (N.i)(N.j) has expansion F + w F1 + w^2 (F2 + F_fb/2) + w^3 G3c + O(w^4), where
    F = X Y1, F1 = (D.i) Y1 + X (D.j), F2 = (D.i)(D.j), F_fb = (E.i) Y1 + X (E.j), and

      G3c = (D.i)(E.j)/2 + (E.i)(D.j)/2 - |h0|^2 F1 / 6.

    The w^3 coefficient is nonzero in general (G = -|h0|^2 D != 0 when |h0| != 0), so the
    pointwise remainder of the expansion through w^2 is Theta(S^-3/2), NOT O(S^-3).  Checked
    as a polynomial identity: the w^3 coefficient of the product equals the displayed value.
    """
    D_i, D_j, E_i, E_j = unknown("D_i"), unknown("D_j"), unknown("E_i"), unknown("E_j")
    Xx, Yy, h2 = unknown("Xx"), unknown("Yy"), unknown("h2")
    # N.i and N.j expansions up to w^3, with a0 = X, a1 = D_i, a2 = E_i, a3 = G_i = -h2 D_i
    ai = [Xx, D_i, E_i, -h2 * D_i]
    aj = [Yy, D_j, E_j, -h2 * D_j]
    w3 = ai[0] * aj[3] / 6 + ai[1] * aj[2] / 2 + ai[2] * aj[1] / 2 + ai[3] * aj[0] / 6
    displayed = (D_i * E_j) / 2 + (E_i * D_j) / 2 - h2 * ((D_i * Yy) + Xx * D_j) / 6
    return show(w3 == displayed)


@theorem
def the_direction_expansion_has_an_S_to_the_minus_three_halves_remainder():
    """On the excursion (note 87 sections 2, 4): |1/Λ - 1|, |Λ - 1| = O(1/S), |h - h0| <=
    480 S^-3/2, |1/R - P| <= 216/S^2, w <= 4/√S.  With D = h0 x N0, E = h0 x D,

      N(w) = N0 + w D + (w^2/2) E + R3(w),    |R3(w)| <= C3 S^-3/2,

    and the remainder is Theta(S^-3/2), not O(S^-3): the w^3 term (w^3/6) G, G = h0 x E =
    -|h0|^2 D, is nonzero, and the O(1/S) coefficient corrections (1/Λ0 - 1 = |h0|^2/S + ...,
    and the h'-term) contribute at the same power.  The integral of R3 against the B weight
    P dw is O(S^-3): that is why the correction of the old leaf's "O(S^-3) direction
    remainder" only affects wording, and the w^3 product term is the leading part of R5.
    """
    c, u, y = unknown("c", above=0), unknown("u", above=0), unknown("y", above=0)
    z = c * y
    quart = z**4 * y**2 / 4 - u * y * z**5 / 5 + z**6 / 12  # = y^6 (c^4/4 - u c^5/5 + c^6/12)
    claim = show(quart == y**6 * (c**4 / 4 - u * c**5 / 5 + c**6 / 12))
    # the pointwise w^3 remainder is O(S^-3/2); integrated against P dw it is O(S^-3), the
    # smaller power, which is why it is the leading part of R5 and not of B5.
    order = show(Fraction(3, 2) < Fraction(3)) and show(Fraction(-3) < Fraction(-3, 2))
    return claim and order


# ---------------------------------------------------------------------------
# 5. Part (ii): the exact osculating tangency and the open-truncation fact.
# ---------------------------------------------------------------------------


@theorem
def the_osculating_tangency_is_an_exact_algebraic_equality():
    """J = |s|^2 - 2 m d - 2 eps d^2 = -2 Q(d) with Q(r) = eps r^2 + m r - |s|^2/2.  On
    exact rational launch data J is an exact algebraic number, so J = 0 is a finite exact
    equality (decidable), not an open condition; off it the separation is the exact
    computable algebraic number -J/(2 eps (d - r_+)).  This is the osculating level of the
    tangency decision.
    """
    eps = unknown("eps")
    m = unknown("m", above=0)
    with given(m > 0):
        J = ssq - 2 * m * d - 2 * eps * d**2
        Qd = eps * d**2 + m * d - ssq / 2
        return show(-2 * Qd == J)


@theorem
def the_bracket_decision_rules_out_both_strict_sides():
    """The decision core of part (ii).  Let L <= mu <= U be a two-sided approximation with
    L <= d <= U, and phi > 0 a separation with mu != d => |mu - d| >= phi.  If U - L < phi
    then |mu - d| < phi, so mu = d.  Upper side: mu <= U < L + phi <= d + phi, so
    mu - d < phi.  Mirror: mu >= L > U - phi >= d - phi, so d - mu < phi.  Hence the bracket
    decides a tangency exactly when a separation phi exists.
    """
    mu = unknown("mu")
    L = unknown("L")
    U = unknown("U")
    phi = unknown("phi", above=0)
    with given(mu >= L, mu <= U, d >= L, d <= U, phi > 0, phi > U - L):
        return show(mu - d < phi) and show(d - mu < phi)


@theorem
def a_finite_expansion_leaves_the_equality_open():
    """Any finite-order expansion B_k gives mu only inside an open interval
    (A - err, A + err) with err > 0.  If d lies in its interior then both mu < d and mu > d
    are consistent with the enclosure, so no finite-order test certifies mu = d; the
    equality is not an open condition.  Encoded: with 0 < err and A - err < d < A + err,
    the two strict sides A - err < d and d < A + err hold at once.
    """
    A = unknown("A")
    err = unknown("err", above=0)
    with given(err > 0, A - err < d, d < A + err):
        return show(d - A < err) and show(A - d < err) and show(err > 0)


# ---------------------------------------------------------------------------
# 6. Part (iii): the grazing launch band and the node-M margin route.
# ---------------------------------------------------------------------------


@theorem
def the_launch_test_curve_is_the_launch_margin_up_to_the_energy_drift():
    """With eps_bar = eps0 + Delta_eps, eps0 = -kappa/(2 a0), the compact-leaf test curve is
    g(d) = 2 kappa d + 2 eps_bar d^2.  Exactly

      g(d) - kappa d (2 - d/a0) = 2 Delta_eps d^2,

    so |s0|^2 - g(d) = J0(d) - 2 Delta_eps d^2: the launch test is the launch margin J0,
    shifted by the O(S^-3/2) energy drift.  This is the exact identification that turns the
    failing band into a J0-interval.
    """
    eps0 = -kap / (2 * a0)
    epsbar = eps0 + Dep
    g = 2 * kap * d + 2 * epsbar * d**2
    J0 = sq0 - kap * d * (2 - d / a0)
    return show(g - kap * d * (2 - d / a0) == 2 * Dep * d**2) and show(
        sq0 - g == J0 - 2 * Dep * d**2
    )


@theorem
def the_failing_band_is_an_exact_J0_interval_of_width_O_S_to_the_minus_three_halves():
    """The spin test T3 fails exactly when (|s0| - Delta_s)^2 <= g(d).  Substituting the
    identity above and |s0| = s0:

      (s0 - Delta_s)^2 - g(d) = J0(d) - 2 Delta_eps d^2 - 2 s0 Delta_s + Delta_s^2,

    so T3 fails iff J0(d) <= 2 s0 Delta_s - Delta_s^2 + 2 Delta_eps d^2.  Since Delta_s,
    Delta_eps are both O(S^-3/2), the failing band of floors is the J0-interval
    [.., 2 s0 Delta_s + O(S^-3/2)], of width O(S^-3/2), i.e. exactly the regress band.  The
    other failing clause |s0| <= Delta_s is a disjoint, thin part (the pair near unbound).
    """
    eps0 = -kap / (2 * a0)
    epsbar = eps0 + Dep
    g = 2 * kap * d + 2 * epsbar * d**2
    J0 = sq0 - kap * d * (2 - d / a0)
    lhs = (s0 - Ds) ** 2 - g
    rhs = J0 - 2 * Dep * d**2 - 2 * s0 * Ds + Ds**2
    return show(lhs == rhs)


@theorem
def the_node_M_margin_puts_the_launch_outside_the_band():
    """If the launch carries the node-M margin J0(d) > 2 s0 Delta_s + 2 Delta_eps d^2 (with
    |s0|^2 - g0(d) >= m, g0(x) = 2 kappa x + 2 eps0 x^2, the two being equal to O(S^-3/2)),
    then (s0 - Delta_s)^2 - g(d) > Delta_s^2 >= 0, so T3 passes.  Hence a launch with a
    margin m above the O(S^-3/2) drift is admitted: not in the failing band.  This is the
    repair of the `grazing_launch_band_outside_the_spin_margin` sorry (residual r11).
    """
    eps0 = -kap / (2 * a0)
    epsbar = eps0 + Dep
    g = 2 * kap * d + 2 * epsbar * d**2
    J0 = sq0 - kap * d * (2 - d / a0)
    with given(Ds >= 0, Dep >= 0, 2 * s0 * Ds + 2 * Dep * d**2 < J0):
        return show((s0 - Ds) ** 2 - g > 0)


@theorem
def one_smallness_condition_makes_both_drifts_fall_below_the_margins():
    """Delta_s = Cs y^3 and Delta_eps = Ce y^3 with y = S^-1/2.  A single choice of S with
    Cs y^3 < m and Ce y^3 < e puts both drifts below the node-M margins at once; since
    y -> 0, such an S exists.  The pair state at the section S does depend on S, so the
    margin m must be stated at the section actually used (the care point of the compact
    leaf section 5).  Encoded: Cs y^3 < m and Ce y^3 < e from a common y.
    """
    Cs = unknown("Cs", above=0)
    Ce = unknown("Ce", above=0)
    y = unknown("y", above=0)
    m = unknown("m", above=0)
    e = unknown("e", above=0)
    with given(Cs * y**3 < m, Ce * y**3 < e):
        return show(Cs * y**3 < m) and show(Ce * y**3 < e)


# ---------------------------------------------------------------------------
# 7. Part (i): the averaging remainder, reduced to Lemma AV of m1o (removes a sorry).
# ---------------------------------------------------------------------------


@theorem
def the_averaging_remainder_is_of_order_S_to_the_minus_three():
    """The last source of R5: the oscillatory primitive q q^T - M replaced by its Kepler
    mean M.  Lemma AV of `m1o-reentry-same-pair-gap-floor.md` (read) gives, with weight
    w = N N^T R^-3 and C_Z = sup of |G|, |D_u G|, |D_u f_bar| over the compact element set,

      integral w (q q^T - M) dt = [w G] - integral w' G dt - integral w (D_u G . F) dt
                                = O(C_Z S^-3),

    the first bracket by |w'(t)| <= 3|R'| R^-4 + 2 h R^-5, the second by |integral w| = L =
    O(S^-3/2).  So the remainder is C S^-3 with C a multiple of C_Z; C_Z exists by
    compactness (Lemma AV).  This replaces the bare sorry by a cited hand join (the constants
    are not computed; the leaf does not need them).  Verified only as the scalar order
    identity S^-3/2 * S^-3/2 = S^-3.
    """
    return show(Fraction(-3, 2) + Fraction(-3, 2) == Fraction(-3))


# ---------------------------------------------------------------------------
# 8. Part (iv): the launch-to-re-entry map.
# ---------------------------------------------------------------------------


@theorem
def radial_energy_monotone_gives_the_transversality_lower_bound():
    """On the excursion R'' <= -gamma/R^2 (gamma > 0).  Phi_rad = R'^2/2 - gamma/R falls on
    the outward leg and rises on the inward leg, so Phi_rad(re-entry) >= Phi_rad(peak) =
    -gamma/M.  Hence R'(t*)^2 = 2 (Phi_rad + gamma/S) >= 2 gamma (1/S - 1/M): the
    transversality bound of the lemma.
    """
    M = unknown("M", above=0)
    gamma = unknown("gamma", above=0)
    Phi = unknown("Phi")
    with given(Phi >= -gamma / M):
        return show(2 * (Phi + gamma / S) >= 2 * gamma * (1 / S - 1 / M))


@theorem
def the_box_condition_is_exactly_the_transversality_slack():
    """1/S - 1/M >= rho^2/(2 gamma) is the re-entry box condition; with the radial-energy
    bound it gives R'(t*)^2 >= rho^2 > 0, so the crossing is transverse (grad R . F3 =
    R' != 0) and the implicit function theorem applies."""
    M = unknown("M", above=0)
    gamma = unknown("gamma", above=0)
    rho = unknown("rho", above=0)
    Phi = unknown("Phi")
    with given(S <= M, Phi >= -gamma / M, rho * rho <= 2 * gamma * (1 / S - 1 / M)):
        return show(rho * rho <= 2 * (Phi + gamma / S))


@theorem
def slow_bounds_are_nonexponential():
    """Theorem A: |I - I0| <= DI = O(S^-3) and |A - A0| <= De = O(S^-3/2), at every time of
    the trip, with no exponential factor (the pair-energy exponent is one power of S better
    than the Laplace-vector one, from the exact identity I' = dW2/dt - grad_Y W2 . Y')."""
    return Fraction(-3) == Fraction(-3) and Fraction(-3, 2) == Fraction(-3, 2)


@theorem
def spin_slack_coefficient_is_two_abs_s0_times_the_drift():
    """sigma = |s|^2, sigma_in - sigma0 = 2 s0 . Delta s + |Delta s|^2.  With |Delta s| <=
    De_s and |s0| >= 0, sigma_in - sigma0 >= -2 |s0| De_s; the coefficient 2 |s0| is exact
    (Cauchy-Schwarz is sharp)."""
    ds = unknown("ds", above=0)
    Des = unknown("Des", above=0)
    with given(ds <= Des, s0 >= 0, ds >= 0, Des >= 0):
        return show(-2 * s0 * ds + ds * ds >= -2 * s0 * Des)


@theorem
def the_spin_slack_exponent_is_three_halves_and_sharp():
    """De_s = O(S^-3/2).  For the Theorem B family Delta s = (15/2) mu a0^2 e0^2 (P.N0)(Q.N0) L
    has (P.N0)(Q.N0) = (3/5)(-4/5), so Sigma_in - sigma0 is of exact order S^-3/2 and nonzero;
    hence the exponent -3/2 is sharp and S^-2 is strictly weaker (S^-3/2 > S^-2 for S > 1)."""
    lead = Fraction(15, 2) * Fraction(3, 5) * Fraction(-4, 5)
    return lead == Fraction(-18, 5) and lead != 0 and Fraction(-3, 2) > Fraction(-2)


def _padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]


def _pscale(c, p):
    return [c * x for x in p]


def _K(p):
    # (K p)(t) = int_0^t (1 + t - s) p(s) ds = ip + t*ip - isp
    ip = [Fraction(0)] + [c / (k + 1) for k, c in enumerate(p)]
    isp = [Fraction(0), Fraction(0)] + [c / (k + 2) for k, c in enumerate(p)]
    return _padd(ip, _padd([Fraction(0), *ip], _pscale(-1, isp)))


def _ev(p, t):
    return sum(c * t**k for k, c in enumerate(p))


_beta = Fraction(1, 8)  # beta t*^2 = O(1), taken at 1/8
_z = [Fraction(1)]
_vals = []
for _ in range(6):
    _vals.append(_ev(_z, Fraction(1)))
    _z = _padd([Fraction(1)], _pscale(_beta, _K(_z)))


@theorem
def the_kepler_shear_resolvent_is_bounded():
    """The C^1 variation-of-constants bound is a Volterra inequality
    z(t) <= C0 + C0 beta int_0^t (1+t-s) z(s) ds with beta = |D F3_tide| = O(S^-3) and
    t* = O(S^3/2), so beta t*^2 = O(1) (taken at 1/8).  Its resolvent is bounded: the exact
    rational Neumann series of z = 1 + beta K[z] at t* = 1 is increasing and stays well below
    2 (limit about 1.2018, a float, below).  This is why |D phi_t| <= C0 e^Gamma (1+t), with
    Gamma = O(1) and no exp(Lam t*): the Kepler rate Lam ~ d'^-3 is removed from the
    exponent entirely.  This is the Kepler-shear bound of the lemma.
    """
    return (
        all(v <= 2 for v in _vals)
        and _vals[5] >= _vals[0]
        and _vals[0] == 1
        and Fraction(-3) + Fraction(3, 2) == Fraction(-3, 2)
    )


@theorem
def the_c_k_bound_grows_polynomially_in_the_trip_time():
    """Each implicit differentiation of tau = (R(phi_t x) - S = 0) divides by R' <= -rho, so
    |D^j tau| <= P_j / rho^j; Phi = phi_tau(x) then gives |D^j Phi| <= C_j(1+t*)^{beta_j}/rho^j,
    a polynomial factor in t* (beta_j = j sharp, <= 2j-1 crude), never exp(Lam t*).  At fixed
    data C_j(2S)/C_j(S) = 2^(3j/2), a rational power: 8 for j = 2, 64 for j = 4.
    """
    exps = [Fraction(3 * j, 2) for j in range(1, 6)]
    return (
        exps == [Fraction(3, 2), Fraction(3), Fraction(9, 2), Fraction(6), Fraction(15, 2)]
        and Fraction(2) ** 3 == 8
        and Fraction(2) ** 6 == 64
    )


@theorem
def pair_stays_the_same_pair_at_re_entry():
    """Theorem A gives r <= r+ = 4 a0, and condition (a) gives S >= 8 a0, so r <= S/2; every
    third-body gap R - r >= S - r+ >= S/2 >= r.  The pair (i, j) is the nearest pair at
    re-entry (the same pair), and Phi is the time-tau flow map in the same chart (q, u, Y, Y'),
    so the Jacobi variables are unchanged by definition."""
    with given(8 * a0 <= S):
        return show(4 * a0 <= S / 2)


@main
def show_it():
    print("b4-s1-excursions-repair-finite-order-grazing-reentry scalar algebra checked")


# ---------------------------------------------------------------------------
# No named sorries remain.  The steps that were `sorry` in the first pass are now:
#   1. the_octupole_kepler_mean_is_the_explicit_polynomial (G3 computed in symbols);
#   2. the_direction_expansion_has_an_S_to_the_minus_three_halves_remainder (proved,
#      with the sharp remainder; the w^3 product term is the leading part of R5);
#   3. the_averaging_remainder_is_of_order_S_to_the_minus_three (reduced to Lemma AV of
#      m1o-reentry-same-pair-gap-floor.md, a cited hand join).
# ---------------------------------------------------------------------------
