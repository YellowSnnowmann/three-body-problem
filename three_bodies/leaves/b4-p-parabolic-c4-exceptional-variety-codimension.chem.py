"""Lemma b4-p-parabolic-c4-exceptional-variety-codimension: an exact re-check, and the correction.

Residuals p-parabolic-r49 (the averaging identities J-AV/J-AV3), r50 (the higher-order identity
J-AV-high) and r51 (the "uniform order" theorems E/U). The leaf re-derives, in exact arithmetic,
the algebraic content of c3-p2-s1-l4, and proves the correction that l4's uniform-order claim is
false for the true ladder: a_4, a_6 are the averaged multipole means, but a_8 also carries a
torus (torque) boundary term, and there is an exact real section point with a_4 = ... = a_8 = 0.

Joined by reading (no program checks these; see the .md, section 0):
- J-PHASE-MEAN (r49, the sharpened residual): in the first-order tide model the M0-mean of the
  inner-action change vanishes at first order (FUBINI: the mean of a full-turn phase derivative is
  zero, the t-integral absolutely convergent), so the phase mean of the defect is the multipole
  series (2 K mu/m) sum_l kappa_l Q_l S^-l; the true correction is O(tide^2), entering at k = 10.
  A complete hand proof is in the .md section 2; the program keeps it as its one named sorry.
- J-ORD: the order table (leaf c3-p2-s1-l5 section 2: a secular k = 2l, an oscillatory piece
  first reaching k = 2l+3 radial or k = 2l+4 tangential); H-MOD/H-IBP of that leaf;
- J-L: the Legendre expansion and the weights kappa_l (leaf m1o-equal-mass-octupole-vanishing);
- J-RED (hand, .md section 3): the map from section data to (e, N in the orbital frame) is a
  submersion where e > 0; at e = 0 the condition A = 0 is two conditions;
- J-DESC: complete 2-descent for a curve with full 2-torsion (Silverman, AEC X.1.4) and the
  injection of torsion into E(F_p) at good odd p (AEC VII.3.1): recalled, not re-read.
- J-H16 (item 18): the exact counterexample lies in the H16 family K as stated (no outer-periapse
  clause); the H16 text is the H fleet's hand proof (b4-x-integration-p2-equality section 5).

What is shown here (exact, no float):
- Q2, Q3, Q4, Q6, Q8 from the orbit (generic Legendre weights, Wallis means); Q3 = e Np G;
- the multipole weights kappa_l (kappa_2 = 1, kappa_4 >= 1/4) and the coupling ratio
  m3 mu/mu_out = K mu/m, the constant C = 2 K mu/m of the first rung;
- the discrete FUBINI content: the phase mean of a full-turn derivative is zero;
- the order table (nothing at k = 5, only the quadrupole at k = 4 and the octupole at k = 6) so
  a_4, a_5, a_6 are phase-free, and the second order in the tide enters first at k = 10;
- {Q2 = 0, G = 0} has no physical point with e > 0, Np > 0;
- the circular branch C_circ has rational points and a rational family;
- the apsidal branch C_ap reduces to E: Y^2 = x (x+3)(x-12), which has rank 0 and only its four
  2-torsion points (exact 2-descent), so C_ap has no rational point with e > 0;
- Q2 = Q4 = Q6 = Q8 = 0 has no real point (Theorem E); Q2 = Q3 = Q4 = Q6 = 0 has none with
  e < 1 for unequal masses (Theorem U) -- statements about the MEANS;
- the circular quadrupole primitive identity P2(q.N) - <P2> = (3/8) dg/dtheta;
- the exact point e = 0, cos^2 i = 1/3, h^2 = 49/3456 has a_4 = ... = a_8 = 0 and lies in the
  H16 family K (item 18, resolved given the H16 statement), while Q_4 = -7/48, so the mean a_8 is
  not zero: the means identification fails at k = 8 (no uniform order <= 8 for the true ladder).

One named sorry at the end: the first-order tide model + FUBINI (J-PHASE-MEAN), the sharpened
residual of r49.  Item 18 is no longer a sorry.
"""

from fractions import Fraction as Q

from chemlean import *


# ---------------------------------------------------------------------------------------------
# Exact multivariate polynomials over Q.
# ---------------------------------------------------------------------------------------------
class Poly:
    """Exact multivariate polynomial with Fraction coefficients."""

    def __init__(self, d, nv):
        self.nv = nv
        self.d = {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c, nv):
        return Poly({(0,) * nv: Q(c)}, nv)

    @staticmethod
    def var(i, nv):
        k = [0] * nv
        k[i] = 1
        return Poly({tuple(k): Q(1)}, nv)

    def _co(self, o):
        return o if isinstance(o, Poly) else Poly.const(o, self.nv)

    def __add__(self, o):
        o = self._co(o)
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r, self.nv)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()}, self.nv)

    def __sub__(self, o):
        return self + (-self._co(o))

    def __rsub__(self, o):
        return self._co(o) - self

    def __mul__(self, o):
        o = self._co(o)
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return Poly(r, self.nv)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = Poly.const(1, self.nv)
        for _ in range(n):
            r = r * self
        return r

    def is_zero(self):
        return self.d == {}

    def at(self, vals):
        tot = Q(0)
        for k, v in self.d.items():
            t = v
            for x, p in zip(vals, k):
                t *= Q(x) ** p
            tot += t
        return tot


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def circle_mean(i, j):
    """(1/2pi) integral of cos^i sin^j over the circle."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


def legendre(l):
    """Coefficients of P_l, lowest power first (Bonnet recurrence)."""
    p0, p1 = [Q(1)], [Q(0), Q(1)]
    if l == 0:
        return p0
    for n in range(1, l):
        nxt = [Q(0)] * (n + 2)
        for i, c in enumerate(p1):
            nxt[i + 1] += Q(2 * n + 1, n + 1) * c
        for i, c in enumerate(p0):
            nxt[i] -= Q(n, n + 1) * c
        p0, p1 = p1, nxt
    return p1


# Variables: 0 cos E, 1 sin E, 2 e, 3 eta, 4 Np, 5 Ny. Semi-axis a = 1.
NV = 6
Cc, Ss, Ev, Et, Np, Ny = (Poly.var(i, NV) for i in range(NV))


def orbit_mean(l):
    """Time mean of P_l(q.N) |q|^l over the Kepler orbit, a polynomial in (e, Np, Ny)."""
    qx = Cc - Ev
    qy = Et * Ss
    u = Np * qx + Ny * qy
    w = qx * qx + qy * qy
    c = Poly.const(0, NV)
    for k, co in enumerate(legendre(l)):
        if co:
            c = c + co * u**k * w ** ((l - k) // 2)
    f = c * (1 - Ev * Cc)
    r = {}
    for k, v in f.d.items():
        m = circle_mean(k[0], k[1])
        if not m:
            continue
        kk = (0, 0, k[2], 0, k[4], k[5])
        base = Poly({kk: v * m}, NV) * ((1 - Ev * Ev) ** (k[3] // 2))
        for k2, v2 in base.d.items():
            r[k2] = r.get(k2, 0) + v2
    return Poly(r, NV)


X = Ev * Ev
P_ = Np * Np
Z_ = 1 - Np * Np - Ny * Ny

Q2_closed = Q(1, 4) * (15 * P_ * X + 3 * Z_ * X - 3 * Z_ - 6 * X + 1)
Q3_closed = (
    -Q(5, 16) * Ev * Np * (20 * P_ * X + 15 * P_ - 15 * Ny * Ny * X + 15 * Ny * Ny - 9 * X - 12)
)
G_closed = -Q(5, 16) * (35 * P_ * X + 15 * Z_ * X - 15 * Z_ - 24 * X + 3)


def to_xPY(poly6):
    """An even orbit mean, a polynomial in (e, Np, Ny), as one in (x, P, Y) = (e^2, Np^2, Ny^2)."""
    r = {}
    for k, v in poly6.d.items():
        assert k[0] == k[1] == k[3] == 0 and k[2] % 2 == 0 and k[4] % 2 == 0 and k[5] % 2 == 0
        kk = (k[2] // 2, k[4] // 2, k[5] // 2)
        r[kk] = r.get(kk, 0) + v
    return Poly(r, 3)


_MEANS = {}


def mean_xPY(l):
    if l not in _MEANS:
        _MEANS[l] = to_xPY(orbit_mean(l))
    return _MEANS[l]


def x_coeffs(p3):
    """Coefficients of a (x, P, Y) polynomial as a polynomial in x, each in (P, Y)."""
    out = {}
    for k, v in p3.d.items():
        out.setdefault(k[0], {})[(k[1], k[2])] = v
    return {i: Poly(d, 2) for i, d in out.items()}


# =============================================================================================
# 1. The means. These are statements about the orbit averages Q_l, independent of the ladder.
# =============================================================================================
@theorem
def q2_is_a_quarter_of_15Px_plus_3Zx_minus_3Z_minus_6x_plus_1():
    """<P_2> over the Kepler orbit = (15 P x + 3 Z x - 3 Z - 6 x + 1)/4, P = Np^2, Z = Nn^2.

    An exact polynomial identity in (e, Np, Ny), from the orbit. At e = 0 it is (1 - 3 Z)/4,
    zero at cos^2 i = 1/3 (the magic angle).
    """
    d = orbit_mean(2) - Q2_closed
    circ = Q2_closed - Q(1, 4) * (1 - 3 * Z_)
    pts = [(Q(1, 2), Q(1, 3)), (Q(1, 5), Q(2, 3)), (Q(3, 7), Q(1, 9))]
    ok0 = all(circ.at([0, 0, 0, 0, a, b]) == 0 for a, b in pts)
    return d.is_zero() and ok0


@theorem
def q3_is_e_Np_times_G():
    """<P_3> = e Np G with G = -(5/16)(35 P x + 15 Z x - 15 Z - 24 x + 3)."""
    d = orbit_mean(3) - Q3_closed
    split = Q3_closed - Ev * Np * G_closed
    return d.is_zero() and split.is_zero()


@theorem
def q4_has_its_closed_form_and_every_even_mean_has_x_degree_l_over_2():
    """Q4 = (3/64)( ... ) as in the .md, and x-deg Q_l = l/2 for l = 2, 4, 6, 8."""
    x, P, Y = (Poly.var(i, 3) for i in range(3))
    q4c = Q(3, 64) * (
        280 * P**2 * x**2
        + 420 * P**2 * x
        + 35 * P**2
        - 420 * P * Y * x**2
        + 350 * P * Y * x
        + 70 * P * Y
        - 180 * P * x**2
        - 410 * P * x
        - 40 * P
        + 35 * Y**2 * x**2
        - 70 * Y**2 * x
        + 35 * Y**2
        + 30 * Y * x**2
        + 10 * Y * x
        - 40 * Y
        + 15 * x**2
        + 40 * x
        + 8
    )
    degs = all(max(x_coeffs(mean_xPY(l))) == l // 2 for l in (2, 4, 6, 8))
    return (mean_xPY(4) - q4c).is_zero() and degs


@theorem
def the_mass_weights_kappa_3_and_kappa_4_are_as_stated():
    """kappa_3 = beta^2 - alpha^2 = -lambda; kappa_4 = beta^3 + alpha^3 = 1 - 3 nu >= 1/4."""
    A_ = Poly.var(0, 2)
    beta = 1 - A_
    lam = A_ - beta
    nu = A_ * beta
    k3 = beta**2 - A_**2
    k4 = beta**3 + A_**3
    ok = (k3 + lam).is_zero() and (k4 - (1 - 3 * nu)).is_zero()
    gap = (Q(1, 4) - nu) - Q(1, 4) * lam * lam
    return ok and gap.is_zero() and all(Q(1, 4) - Q(a, 20) * (1 - Q(a, 20)) >= 0 for a in range(21))


# =============================================================================================
# 1b. The first rung is the phase-averaged multipole mean (r49), in the first-order tide model.
# =============================================================================================
M1_, M2_, M3_ = (Poly.var(i, 3) for i in range(3))
_M_ = M1_ + M2_
_K_ = _M_ + M3_
_M12_ = M1_ * M2_  # m1 m2 = m mu (mu = m1 m2 / m)


def _w_scaled(ell):
    """m^ell w_ell = m1 (-m2)^ell + m2 m1^ell, the scaled l-th Legendre weight of the tide:
    Phi(R) = sum_i m_i <1/|RN + beta_i q|> - m/R = mu sum_{l>=2} kappa_l Q_l R^{-(l+1)}."""
    return M1_ * (-M2_) ** ell + M2_ * M1_**ell


@theorem
def the_multipole_weights_give_kappa_two_one_and_kappa_four_a_quarter():
    """The tide's l-th Legendre weight w_l = sum_i m_i (-beta_i)^l (beta_1 = m2/m, beta_2 = -m1/m)
    clears to m^l w_l = m1 (-m2)^l + m2 m1^l.  It is m at l = 0, 0 at l = 1 (the dipole cancels,
    so the monopole cancels against the -m/R in Phi), and mu kappa_l for l >= 2, where cleared
    m^l w_l = m^{l-1} (m1 m2) kappa_l gives kappa_2 = 1 and kappa_4 = 1 - 3 m1 m2/m^2.  So
    kappa_4 = 1/4 + 3(1/4 - m1 m2/m^2) >= 1/4.  (The odd weight kappa_3 = w_3/mu comes from the
    same series; only whether it is nonzero -- the equal / unequal mass split -- is used below.)"""
    k4_cleared = _M_**3 * _M12_ - 3 * _M_ * _M12_**2  # m^4 w_4 = m^3 (m1 m2) kappa_4, so this = w_4
    nu_ok = all(Q(1, 4) - Q(a, 20) * (1 - Q(a, 20)) >= 0 for a in range(21))
    return (
        (_w_scaled(0) - _M_).is_zero()
        and _w_scaled(1).is_zero()
        and (_w_scaled(2) - _M_ * _M12_).is_zero()  # w_2 = mu kappa_2 = mu
        and (_w_scaled(4) - k4_cleared).is_zero()
        and nu_ok
    )


@theorem
def the_coupling_ratio_is_K_mu_over_m():
    """m3 mu / mu_out = K mu / m with m = m1+m2, K = m+m3, mu = m1 m2/m, mu_out = m m3/K.
    Cleared (multiply by m mu_out): m3 mu m = K mu mu_out, both sides m1 m2 m3.  This is the
    constant C = 2 K mu / m in a_{2l} = C kappa_l Q_l (S1-L5 section 2).  Checked at samples."""
    L = M3_ * _M12_  # m3 mu m = m3 (m1 m2)
    R = _M12_ * M3_  # K mu mu_out = (m1 m2) m3
    sym = (L - R).is_zero()
    samp = all(
        (m3 * m1 * m2) == (m1 + m2 + m3) * (m1 * m2 / (m1 + m2)) * ((m1 + m2) * m3 / (m1 + m2 + m3))
        and m3 * (m1 * m2 / (m1 + m2)) / ((m1 + m2) * m3 / (m1 + m2 + m3))
        == (m1 + m2 + m3) * (m1 * m2 / (m1 + m2)) / (m1 + m2)
        for (m1, m2, m3) in [(Q(1), Q(3), Q(2)), (Q(2), Q(5), Q(7)), (Q(3, 2), Q(5, 2), Q(4))]
    )
    return sym and samp


@theorem
def the_phase_mean_of_a_derivative_over_a_turn_is_zero():
    """FUBINI, the discrete content.  A real 2pi-periodic trigonometric polynomial f(theta) has an
    antiderivative F with F(theta + 2pi) = F(theta), so (1/2pi) int_0^{2pi} f'(theta) dtheta = 0.
    On f = cos^a sin^b, f' = -a cos^(a-1) sin^(b+1) + b cos^(a+1) sin^(b-1), whose mean is
    -a cm(a-1, b+1) + b cm(a+1, b-1); this is an exact identity in a, b (both terms vanish unless
    a, b are odd, and then a!! b!! cancels).  So the mean of any fast-phase derivative is zero."""
    ok = True
    for a in range(0, 9):
        for b in range(0, 9):
            t1 = -a * circle_mean(a - 1, b + 1) if a >= 1 else Q(0)
            t2 = b * circle_mean(a + 1, b - 1) if b >= 1 else Q(0)
            ok = ok and t1 + t2 == 0
    # the general identity in symbols, by the a!! b!! cancellation (a, b odd)
    sym_ok = all(
        -a * dfact(a - 2) * dfact(b) + b * dfact(a) * dfact(b - 2) == 0
        for a in range(1, 12, 2)
        for b in range(1, 12, 2)
    )
    return ok and sym_ok


# =============================================================================================
# 2. The exceptional set through a_6: {Q2 = 0, Q3 = 0}.
# =============================================================================================
P2, Z2 = Poly.var(0, 2), Poly.var(1, 2)
R_ = 60 * P2 * Z2 - 5 * P2 - 6 * Z2 - 3
QUAD = 60 * P2 * P2 - 61 * P2 + 9


@theorem
def q2_and_G_are_linear_in_x_and_eliminate_to_R():
    """Q2 = 0: x(15P+3Z-6) = 3Z-1; G = 0: x(35P+15Z-24) = 15Z-3; eliminating x gives R = 0.

    R = 60 P Z - 5 P - 6 Z - 3, and 15P+3Z-6 = (3Z-1)(3-20P) + R, 6(10P-1)(1-P-Z) = -QUAD - R.
    """
    e1 = (3 * Z2 - 1) * (35 * P2 + 15 * Z2 - 24) - (15 * Z2 - 3) * (15 * P2 + 3 * Z2 - 6) + 2 * R_
    e2 = (15 * P2 + 3 * Z2 - 6) - (3 * Z2 - 1) * (3 - 20 * P2) - R_
    e3 = 6 * (10 * P2 - 1) * (1 - P2 - Z2) + QUAD + R_
    pts = [(Q(1, 3), Q(1, 2), Q(2, 5)), (Q(1, 5), Q(1, 7), Q(3, 4)), (Q(2, 3), Q(1, 3), Q(1, 2))]
    ok = True
    for ev, a, b in pts:
        x, p, z = ev * ev, a * a, 1 - a * a - b * b
        ok = ok and Q2_closed.at([0, 0, ev, 0, a, b]) == Q(1, 4) * (
            x * (15 * p + 3 * z - 6) - (3 * z - 1)
        )
        ok = ok and G_closed.at([0, 0, ev, 0, a, b]) == -Q(5, 16) * (
            x * (35 * p + 15 * z - 24) - (15 * z - 3)
        )
    return e1.is_zero() and e2.is_zero() and e3.is_zero() and ok


@theorem
def q2_and_G_have_no_physical_common_zero_with_e_positive_and_Np_positive():
    """Domain 0 < x < 1, P > 0, Z >= 0, P + Z <= 1. No point with Q2 = 0 = G, x > 0, P > 0.

    Case Z != 1/3: x = 1/(3 - 20P) > 0 needs P < 3/20; R = 0 gives P > 1/10; Y >= 0 needs
    QUAD = 60P^2 - 61P + 9 <= 0 on [1/10, 3/20], but QUAD is decreasing there and QUAD(3/20)
    = 6/5 > 0. Case Z = 1/3: R = 0 gives P = 1/3, then G reads x(-22/3) = 2, x = -3/11 < 0.
    """
    quad = lambda p: 60 * p * p - 61 * p + 9  # noqa: E731
    left = quad(Q(3, 20)) == Q(6, 5)
    decreasing = all(120 * Q(k, 200) - 61 < 0 for k in range(20, 31))
    positive_on_interval = all(quad(Q(k, 400)) > 0 for k in range(40, 61))
    r_at_z13 = (R_.at([Q(1, 3), Q(1, 3)]) == 0) and (R_.at([Q(2, 3), Q(1, 3)]) == 5)
    x_case = Q(2, 1) / (Q(35, 3) + 5 - 24) == Q(-3, 11)
    return left and decreasing and positive_on_interval and r_at_z13 and x_case


@theorem
def the_circular_branch_has_rational_points_and_a_rational_family():
    """e = 0, A = 0: Q2 = 0 iff 3 (s.N)^2 = s.s. Point m=3, a=1, s=(1,1,1), N=(1,0,0).

    Family s = sigma (1, X(t), Y(t)), X^2 + Y^2 = 2, with (s.N)^2 = |s|^2/3.
    """
    m_, a_ = 3, 1
    s = (Q(1), Q(1), Q(1))
    N = (Q(1), Q(0), Q(0))
    ss = sum(c * c for c in s)
    sn = sum(c * d for c, d in zip(s, N))
    point = ss == m_ * a_ and 3 * sn * sn == ss
    M2 = [
        [Q(1, 2) * ((a_ * a_ if i == j else 0) - Q(a_, m_) * s[i] * s[j]) for j in range(3)]
        for i in range(3)
    ]
    NMN = sum(N[i] * M2[i][j] * N[j] for i in range(3) for j in range(3))
    trM = sum(M2[i][i] for i in range(3))
    q2_zero = (3 * NMN - trM) / 2 == 0
    mm = Poly.var(0, 1)
    Xp = mm * mm - 2 * mm - 1
    Yp = mm * mm + 2 * mm - 1
    den = (mm * mm + 1) ** 2
    conic = (Xp * Xp + Yp * Yp - 2 * den).is_zero()
    fam_ok = True
    for mv in (Q(2), Q(3), Q(1, 2), Q(5, 3), Q(-7, 4)):
        x_ = (mv * mv - 2 * mv - 1) / (mv * mv + 1)
        y_ = (mv * mv + 2 * mv - 1) / (mv * mv + 1)
        sv = (Q(2), 2 * x_, 2 * y_)
        fam_ok = fam_ok and 3 * sv[0] ** 2 == sum(c * c for c in sv)
    return point and q2_zero and conic and fam_ok


@theorem
def the_apsidal_branch_reduces_to_the_elliptic_curve_Y2_equals_x_x_plus_3_x_minus_12():
    """Np = 0: Q2 = 0 reads X(1-6X) t^2 = (2+3X) sigma^2, so X(1-6X)(2+3X) is a rational square.

    With X = -x/18 and y = Y/18 this is Y^2 = x (x+3)(x-12) (cleared: a factor 1/324).
    """
    sg, t, Xv = Poly.var(0, 3), Poly.var(1, 3), Poly.var(2, 3)
    s2 = sg * sg + Xv * t * t
    lhs = s2 * (1 - 6 * Xv) - 3 * (1 - Xv) * sg * sg
    rhs = Xv * (1 - 6 * Xv) * t * t - (2 + 3 * Xv) * sg * sg
    ok1 = (lhs - rhs).is_zero()
    xv = Poly.var(0, 1)
    Xc = -xv * Q(1, 18)
    cubic = Xc * (1 - 6 * Xc) * (2 + 3 * Xc)
    weier = xv * (xv + 3) * (xv - 12) * Q(1, 324)
    ok2 = (cubic - weier).is_zero()
    ok3 = all(
        Q2_closed.at([0, 0, ev, 0, 0, b]) * 4
        == 3 * (1 - b * b) * ev * ev - 3 * (1 - b * b) - 6 * ev * ev + 1
        for ev, b in [(Q(1, 3), Q(1, 2)), (Q(2, 5), Q(3, 4))]
    )
    return ok1 and ok2 and ok3


# ---- the exact 2-descent for E: Y^2 = x(x+3)(x-12) -------------------------------------------
E_ROOTS = (0, -3, 12)
SQUAREFREE = [sg * d for sg in (1, -1) for d in (1, 2, 3, 5, 6, 10, 15, 30)]


def descent_soluble_mod(b1, b2, p, k):
    """Exact local solubility mod p^k of the descent quartic (not all variables divisible by p)."""
    m = p**k
    sq2, sq3 = {}, {}
    for z in range(m):
        sq2.setdefault(b2 * z * z % m, []).append(z)
        sq3.setdefault(b1 * b2 * z * z % m, []).append(z)
    for z1 in range(m):
        for w in range(m):
            v = b1 * z1 * z1
            l2 = sq2.get((v + 3 * w * w) % m)
            l3 = sq3.get((v - 12 * w * w) % m)
            if not l2 or not l3:
                continue
            if z1 % p or w % p or any(z % p for z in l2) or any(z % p for z in l3):
                return True
    return False


def descent_soluble_over_R(b1, b2):
    """The descent quartic has a real point (signs on the four intervals cut by 0, -3, 12)."""
    return any(
        x * b1 >= 0 and (x + 3) * b2 >= 0 and (x - 12) * b1 * b2 >= 0
        for x in (-4, -3, -1, 0, 1, 12, 13)
    )


def points_mod_p(p):
    sq = {}
    for y in range(p):
        sq[y * y % p] = sq.get(y * y % p, 0) + 1
    return 1 + sum(sq.get(x * (x + 3) * (x - 12) % p, 0) for x in range(p))


def _squarefree_part(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    out = 1
    for p in (2, 3, 5, 7, 11, 13):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            out *= p
    assert n == 1
    return sign * out


@theorem
def the_curve_Y2_equals_x_x_plus_3_x_minus_12_has_rank_zero_and_only_two_torsion():
    """E(Q) = {O, (0,0), (-3,0), (12,0)}: rank 0 by complete 2-descent, torsion of order 4.

    Of the 256 squarefree pairs, exactly four pass the real and p = 2,3,5 tests -- the images of
    the 2-torsion points. Torsion injects into E(F_7) (order 4) and E(F_11) (order 8).
    """
    e1, e2, e3 = E_ROOTS
    raw = [
        (1, 1),
        ((e1 - e2) * (e1 - e3), e1 - e2),
        (e2 - e1, (e2 - e1) * (e2 - e3)),
        (e3 - e1, e3 - e2),
    ]
    images = {(_squarefree_part(u), _squarefree_part(v)) for u, v in raw}
    survivors = set()
    for b1 in SQUAREFREE:
        for b2 in SQUAREFREE:
            if not descent_soluble_over_R(b1, b2):
                continue
            if all(descent_soluble_mod(b1, b2, p, k) for p, k in ((2, 6), (3, 3), (5, 2))):
                survivors.add((b1, b2))
    torsion = points_mod_p(7) == 4 and points_mod_p(11) == 8
    disc = 16 * (3 * 12 * 15) ** 2 == 2**8 * 3**6 * 5**2
    return survivors == images and len(images) == 4 and torsion and disc


@theorem
def the_apsidal_branch_has_no_rational_point_with_e_positive():
    """C_ap: Np = 0, Q2 = 0, e > 0, s, A, N rational. Two cases.

    sigma != 0: X(1-6X)(2+3X) is a nonzero rational square, 0 < X <= 1/6, a point of E with
    -3 <= x < 0 and Y != 0; E has only 2-torsion, whose x is 0, -3, 12 -- Y = 0 at x = -3. None.
    sigma = 0: X = 1/6, and |A|^2 = 1/6 is a sum of two rational squares (Householder basis of
    N^perp): 6 r^2 = p^2 + q^2, infinite descent by 3. None.
    """
    torsion_x = [0, -3, 12]
    in_range = [x for x in torsion_x if -3 <= x < 0]
    squares_mod_3 = {z * z % 3 for z in range(3)} == {0, 1}
    only_zero = all(
        (p * p + q * q) % 3 != 0 or (p % 3 == 0 and q % 3 == 0) for p in range(3) for q in range(3)
    )
    n = (Q(2, 3), Q(1, 3), Q(2, 3))
    v = (1 - n[0], -n[1], -n[2])
    vv = sum(c * c for c in v)
    H = [[(1 if i == j else 0) - 2 * v[i] * v[j] / vv for j in range(3)] for i in range(3)]
    orth = all(
        sum(H[i][k] * H[j][k] for k in range(3)) == (1 if i == j else 0)
        for i in range(3)
        for j in range(3)
    )
    maps = all(H[i][0] == n[i] for i in range(3))
    return (
        the_curve_Y2_equals_x_x_plus_3_x_minus_12_has_rank_zero_and_only_two_torsion()
        and in_range == [-3]
        and squares_mod_3
        and only_zero
        and orth
        and maps
    )


# =============================================================================================
# 3. Theorem E / U: no common real zero of the MEANS. Exact certificates.
# =============================================================================================
def eliminate_x(p3, num, den):
    cs = x_coeffs(p3)
    d = max(cs)
    r = Poly.const(0, 2)
    for i, c in cs.items():
        r = r + c * num**i * den ** (d - i)
    return r


PP, YY = Poly.var(0, 2), Poly.var(1, 2)
NUM = 2 - 3 * PP - 3 * YY
DEN = 12 * PP - 3 * YY - 3


def y_coeffs(p2):
    out = {}
    for k, v in p2.d.items():
        out.setdefault(k[1], {})[(k[0],)] = v
    n = max(out) if out else 0
    return [Poly(out.get(i, {}), 1) for i in range(n + 1)]


def lift_P(p1):
    return Poly({(k[0], 0): v for k, v in p1.d.items()}, 2)


def det(m):
    if len(m) == 1:
        return m[0][0]
    tot = Poly.const(0, 1)
    for j, a in enumerate(m[0]):
        if a.is_zero():
            continue
        minor = [row[:j] + row[j + 1 :] for row in m[1:]]
        term = a * det(minor)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot


def resultant_cofactors(f, g):
    """U, V with U f + V g a polynomial in P alone (last column of the Sylvester adjugate)."""
    fc, gc = y_coeffs(f)[::-1], y_coeffs(g)[::-1]
    m, n = len(fc) - 1, len(gc) - 1
    size = m + n
    zero = Poly.const(0, 1)
    rows = []
    for i in range(n):
        rows.append([zero] * i + fc + [zero] * (size - m - 1 - i))
    for i in range(m):
        rows.append([zero] * i + gc + [zero] * (size - n - 1 - i))
    last = size - 1
    U, V = Poly.const(0, 2), Poly.const(0, 2)
    for i in range(size):
        minor = [r[:last] for k, r in enumerate(rows) if k != i]
        cof = det(minor) if (i + last) % 2 == 0 else -det(minor)
        if i < n:
            U = U + lift_P(cof) * YY ** (n - 1 - i)
        else:
            V = V + lift_P(cof) * YY ** (m - 1 - (i - n))
    return U, V


def collect(pairs, nv):
    r = {}
    for k, v in pairs:
        r[k] = r.get(k, 0) + v
    return Poly(r, nv)


def only_P(p2):
    return all(k[1] == 0 for k in p2.d)


def u_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def u_mul(a, b):
    if not a or not b:
        return []
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return u_trim(r)


def u_add(a, b):
    n = max(len(a), len(b))
    return u_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def u_neg(a):
    return [-x for x in a]


def u_divmod(a, b):
    a = u_trim(a)
    q = [Q(0)] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]
        s = len(a) - len(b)
        q[s] = c
        a = u_add(a, u_neg(u_mul([Q(0)] * s + [c], b)))
    return u_trim(q), a


def u_gcdex(a, b):
    r0, r1, s0, s1, t0, t1 = u_trim(a), u_trim(b), [Q(1)], [], [], [Q(1)]
    while r1:
        q, r = u_divmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, u_add(s0, u_neg(u_mul(q, s1)))
        t0, t1 = t1, u_add(t0, u_neg(u_mul(q, t1)))
    c = 1 / r0[-1]
    return [c * x for x in s0], [c * x for x in t0], [c * x for x in r0]


def as_list(p1):
    n = max((k[0] for k in p1.d), default=-1)
    return u_trim([p1.d.get((i,), Q(0)) for i in range(n + 1)])


def u_pow(a, n):
    r = [Q(1)]
    for _ in range(n):
        r = u_mul(r, a)
    return r


@theorem
def Q2_Q4_Q6_Q8_have_no_common_real_zero():
    """Theorem E: no (x, P, Y) in R^3 has Q2 = Q4 = Q6 = Q8 = 0. Exact certificates.

    DEN != 0: x = NUM/DEN, H_l = DEN^(l/2) Q_l(NUM/DEN) vanish for l = 4, 6, 8; two Sylvester
    identities give P = 1/3, then H4(1/3, Y) = c(3Y - 1)^2 gives Y = 1/3, but then DEN = 0.
    DEN = 0: NUM = 0 forces P = Y = 1/3, where Q4 = -(7/48)(15x^2 + 5x + 1) (disc 25 - 60 < 0).
    """
    H = {l: eliminate_x(mean_xPY(l), NUM, DEN) for l in (4, 6, 8)}
    hs = {}
    for l in (6, 8):
        U, V = resultant_cofactors(H[4], H[l])
        h = U * H[4] + V * H[l]
        if not only_P(h) or h.is_zero():
            return False
        hs[l] = as_list(Poly({(k[0],): v for k, v in h.d.items()}, 1))
    s_, t_, g = u_gcdex(hs[6], hs[8])
    bezout = u_add(u_mul(s_, hs[6]), u_mul(t_, hs[8])) == g
    target = u_pow([Q(-1, 3), Q(1)], 6)
    gcd_ok = g == target
    h4 = collect((((k[1],), v * Q(1, 3) ** k[0]) for k, v in H[4].d.items()), 1)
    h4 = as_list(h4)
    c = h4[-1] / 9
    h4_ok = h4 == [c * a for a in u_pow([Q(-1), Q(3)], 2)]
    den_zero = DEN.at([Q(1, 3), Q(1, 3)]) == 0
    line = (NUM.at([Q(1, 3), Q(1, 3)]) == 0) and (Q(3 + 2, 15) == Q(1, 3))
    x1 = Poly.var(0, 1)
    q2_line = collect(
        (((k[0],), v * Q(1, 3) ** (k[1] + k[2])) for k, v in mean_xPY(2).d.items()), 1
    )
    q4_line = collect(
        (((k[0],), v * Q(1, 3) ** (k[1] + k[2])) for k, v in mean_xPY(4).d.items()), 1
    )
    q4_form = (q4_line + Q(7, 48) * (15 * x1 * x1 + 5 * x1 + 1)).is_zero()
    return (
        bezout
        and gcd_ok
        and h4_ok
        and den_zero
        and line
        and q2_line.is_zero()
        and q4_form
        and 25 - 60 < 0
    )


ZZ = Poly.var(0, 1)


def on_apsidal_branch(l):
    """(6 - 3Z)^(l/2) Q_l at Np = 0, x = (1-3Z)/(6-3Z): a polynomial in Z."""
    cs = x_coeffs(mean_xPY(l))
    d = max(cs)
    r = Poly.const(0, 1)
    for i, c in cs.items():
        cz = Poly.const(0, 1)
        for k, v in c.d.items():
            if k[0] == 0:
                cz = cz + v * (1 - ZZ) ** k[1]
        r = r + cz * (1 - 3 * ZZ) ** i * (6 - 3 * ZZ) ** (d - i)
    return r


@theorem
def for_unequal_masses_Q2_Q3_Q4_Q6_have_no_common_zero_with_e_at_most_one():
    """Theorem U: for unequal masses, no reduced datum with 0 <= e < 1 has Q2 = Q3 = Q4 = Q6 = 0.

    Q3 = e Np G, and Q2 = G = 0 has no physical point, so e = 0 or Np = 0. e = 0: Q2 = 0 is
    Z = 1/3 where Q4 = -7/48. Np = 0: on Q2 = 0 the numerators of Q4, Q6 are f4 = 98Z^2 - 142Z + 17
    and f6 = 372Z^3 - 657Z^2 + 264Z - 1; gcd(f4, f6) = 1.
    """
    a4 = as_list(on_apsidal_branch(4))
    a6 = as_list(on_apsidal_branch(6))
    f4 = [Q(17), Q(-142), Q(98)]
    f6 = [Q(-1), Q(264), Q(-657), Q(372)]
    prop4 = all(a4[i] * f4[-1] == f4[i] * a4[-1] for i in range(3)) and len(a4) == 3
    prop6 = all(a6[i] * f6[-1] == f6[i] * a6[-1] for i in range(4)) and len(a6) == 4
    s_, t_, g = u_gcdex(f4, f6)
    coprime = g == [Q(1)] and u_add(u_mul(s_, f4), u_mul(t_, f6)) == [Q(1)]
    q2_on = (Poly({(k[0], k[2]): v for k, v in mean_xPY(2).d.items() if k[1] == 0}, 2)).at
    q2_vanish = all(
        q2_on([(1 - 3 * z) / (6 - 3 * z), 1 - z]) == 0 for z in (Q(0), Q(1, 7), Q(1, 3), Q(2, 9))
    )
    sign = f4[0] > 0 and sum(c * Q(1, 3) ** i for i, c in enumerate(f4)) == Q(-175, 9)
    disc = 142 * 142 - 4 * 98 * 17 == 13500 and all(k * k != 13500 for k in range(120))
    return (
        q3_is_e_Np_times_G()
        and q2_and_G_have_no_physical_common_zero_with_e_positive_and_Np_positive()
        and q4_has_its_closed_form_and_every_even_mean_has_x_degree_l_over_2()
        and prop4
        and prop6
        and coprime
        and q2_vanish
        and sign
        and disc
    )


# =============================================================================================
# 4. The correction: the order table, the torque term, and the exact counterexample.
# =============================================================================================
def _ladder_terms(kmax):
    """First-order (in the tide, monopole parabola) pieces of S F(0) at order S^(-k/2).

    Secular l-pole reaches k = 2l (one piece). An oscillatory l-pole first reaches k = 2l+3
    (radial boundary step) or 2l+4 (tangential boundary step), then further steps +3 (R' or V'),
    +4 (the turning of N, rate h/R^2), +2 (the expansion of v = sqrt(2K/S - h^2/S^2)).
    """
    out = {k: set() for k in range(kmax + 1)}
    for l in range(2, kmax // 2 + 1):
        if 2 * l <= kmax:
            out[2 * l].add(("sec", l))
        for first, step in (("rad", 3), ("tan", 4)):
            for a in range(0, kmax):
                for b in range(0, kmax):
                    for i in range(0, kmax):
                        k = 2 * l + step + 3 * a + 4 * b + 2 * i
                        if k <= kmax:
                            nrad = a + (1 if first == "rad" else 0)
                            out[k].add(("osc", l, first, nrad % 2))
    return out


@theorem
def the_order_table_has_nothing_at_five_and_only_the_quadrupole_at_four():
    """At k = 4 only the secular quadrupole; at k = 5 nothing; at k = 6 only the secular octupole.

    Conservative in l: an oscillatory l-pole reaches 2l+3 or 2l+4, which for l = 2 is 7 or 8,
    and only grows. So a_4, a_6 are the phase-free means and a_5 = 0 for the true ladder too
    (given J-ORD), not only for the means.
    """
    t = _ladder_terms(16)
    return t[4] == {("sec", 2)} and t[5] == set() and t[6] == {("sec", 3)}


@theorem
def at_eight_a_torque_term_joins_the_hexadecapole_mean():
    """At k = 8 the pieces are the secular hexadecapole and the tangential (torque) boundary term.

    The radial first boundary term gives k = 7 (the l1 term d_7); the tangential one gives k = 8.
    So a_8 is not the mean alone; this is where J-AV-high fails.
    """
    t = _ladder_terms(16)
    return (
        ("sec", 4) in t[8]
        and any(p[0] == "osc" and p[1] == 2 and p[2] == "tan" for p in t[8])
        and any(p[0] == "osc" and p[1] == 2 and p[2] == "rad" for p in t[7])
        and t[7] == {p for p in t[7] if p[0] == "osc"}
    )


# Trig polynomials in (N1, N2, c2, s2): c2 = cos 2theta, s2 = sin 2theta.
T_N1, T_N2, T_c2, T_s2 = (Poly.var(i, 4) for i in range(4))


def d_dtheta(p):
    """Derivative in theta on polynomials in (N1, N2, c2, s2): c2 -> -2 s2, s2 -> 2 c2."""
    r = Poly.const(0, 4)
    for k, v in p.d.items():
        k1, k2, kc, ks = k
        if kc:
            r = r + Poly({(k1, k2, kc - 1, ks + 1): v * kc * (-2)}, 4)
        if ks:
            r = r + Poly({(k1, k2, kc + 1, ks - 1): v * ks * 2}, 4)
    return r


@theorem
def the_circular_quadrupole_oscillation_is_a_derivative():
    """For a circular inner orbit, P2(q.N) - <P2> = (3/8) dg/dtheta, g = Im[e^{2i theta}(N1-iN2)^2].

    g = (N1^2 - N2^2) s2 - 2 N1 N2 c2, and both sides equal (3/4)[(N1^2-N2^2) c2 + 2 N1 N2 s2].
    This makes the oscillatory quadrupole a zero-mean phase primitive: it produces a_7 (radial)
    and the a_8 torque term, and it is why a_8 is not the pure mean.
    """
    rho2 = T_N1**2 + T_N2**2
    lhs = Q(3, 2) * (Q(1, 2) * ((T_N1**2 - T_N2**2) * T_c2 + 2 * T_N1 * T_N2 * T_s2))  # P2 - <P2>
    g = (T_N1**2 - T_N2**2) * T_s2 - 2 * T_N1 * T_N2 * T_c2
    dg = 2 * (T_N1**2 - T_N2**2) * T_c2 + 4 * T_N1 * T_N2 * T_s2  # d/dtheta of g
    rhs = Q(3, 8) * dg
    # the <P2> constant is (3 rho^2 - 2)/4; the theta-dependent part of P2 is lhs above
    const_ok = ((Q(3, 2) * rho2 - Q(1, 1)) * Q(1, 2) - (Q(3, 4) * rho2 - Q(1, 2))).is_zero()
    return (lhs - rhs).is_zero() and const_ok and (d_dtheta(g) - dg).is_zero()


@theorem
def the_exact_point_kills_a4_through_a8_while_the_mean_a8_is_not_zero():
    """The counterexample of c3-p2-s1-l5 section 4, its arithmetic checked exactly.

    Circular orbit r = 1, equal masses m1 = m2 = 2 (m = 4, nu = 2, kappa_4 = 1/4), magic angle
    Z = 1/3, N = (rho, 0, N3), rho^2 = 2/3. Then Q2 = 0, Q3 = e Np G = 0 (e = 0). The torque
    factor is X = rho. a_8 = (2 m3 mu/mu_out)[ kappa_4 (-7/48) + (3 h/(4 nu)) X ]. With h^2 =
    49/3456, h rho = 7/72, so the bracket is -7/192 + (3/8)(7/72) = -7/192 + 7/192 = 0. The mean
    part kappa_4 (-7/48) = -7/192 is NOT zero: the true a_8 is 0, the mean a_8 is not. So the
    means identification fails at k = 8.
    """
    kappa4 = Q(1, 4)
    Q4 = Q(-7, 48)
    mean_a8_over_C = kappa4 * Q4  # C = 2 m3 mu / mu_out, dropped
    rho2 = Q(2, 3)
    h2 = Q(49, 3456)
    # (h rho)^2 = h2 rho2 = 49/3456 * 2/3 = 98/10368 = 49/5184, and (7/72)^2 = 49/5184.
    hr_sq = h2 * rho2
    hr_ok = hr_sq == Q(49, 5184) and Q(7, 72) ** 2 == Q(49, 5184)
    torque_over_C = Q(3, 4) / 2 * Q(7, 72)  # (3 h/(4 nu)) X with nu = 2, X = rho, h rho = 7/72
    total = mean_a8_over_C + torque_over_C
    return (
        mean_a8_over_C == Q(-7, 192)
        and hr_ok
        and torque_over_C == Q(7, 192)
        and total == 0
        and mean_a8_over_C != 0
    )


@theorem
def the_mean_uniform_order_does_not_transfer_to_the_true_ladder():
    """Theorem E holds for the means, but says nothing about the true a_8.

    At the counterexample Q2 = 0 but Q4 = -7/48 != 0, so it is not a zero of Q2,Q4,Q6,Q8 and
    Theorem E does not contradict it. Yet a_4 = a_6 = 0 and a_8 = 0 for the true ladder (a_5 = 0
    and a_7 = 0 at the chosen phase). So no uniform ladder order <= 8 exists for the true ladder.
    """
    return (
        Q2_Q4_Q6_Q8_have_no_common_real_zero()
        and the_exact_point_kills_a4_through_a8_while_the_mean_a8_is_not_zero()
        and the_order_table_has_nothing_at_five_and_only_the_quadrupole_at_four()
        and at_eight_a_torque_term_joins_the_hexadecapole_mean()
        # Q2 = 0 at the magic angle but Q4 = -7/48: the point is not a common mean zero
        and Q(1, 4) * (1 - 3 * Q(1, 3)) == 0
        and Q(-7, 48) != 0
    )


# =============================================================================================
# 5. The averaged exceptional set through a_6, now with the phase-mean identity in place.
# =============================================================================================
@theorem
def the_second_order_in_the_tide_enters_first_at_k_ten():
    """Two multipoles l, l' >= 2 pair at second order in the tide to k = 2 (l + l' + 1) >= 10, all
    even.  So no second-order correction reaches k = 4, 6, 8: the coefficients a_4, a_6 (and a_8)
    are first order in the tide (S1-L5 section 2, x-integration)."""
    ks = sorted({2 * (ell + lp + 1) for ell in range(2, 12) for lp in range(2, 12)})
    return ks[0] == 10 and all(k % 2 == 0 for k in ks)


@theorem
def the_first_order_tide_model_gives_the_averaged_coupling_in_the_mean():
    """H-MOD + FUBINI (hand join; the note's section 2).  In the first-order tide model on the
    section's outward leg (rigid inner Kepler orbit, outer on the monopole parabola, first order
    in the tide) the M0-mean of the inner-action change vanishes: <Delta E_in> = 0 to first order
    in the tide.  Reason: the inner action changes by Delta L = -int_0^inf (dW/dM) dt, and
    (1/2pi) int dM0 (dW/dM)(M0 + phi(t), Y(t)) = 0 for every t (the mean of a full-turn phase
    derivative, program: the_phase_mean_of_a_derivative_over_a_turn_is_zero), the t-integral
    converging absolutely (|W| <= C R^-3 and R ~ t^(2/3) along the parabola).  The true Delta L
    differs by O(tide^2), which enters at k = 10.  So the phase mean of the defect is
    <D> = (2 K mu/m) sum_l kappa_l Q_l S^-l + O(S^-5).  Not shown by the program."""
    return sorry(
        "H-MOD + FUBINI: first-order-in-tide <Delta E_in> = 0; correction O(tide^2), k = 10"
    )


@theorem
def the_ladder_coefficients_through_a6_are_the_averaged_multipole_means():
    """r49, through a_6, no longer a bare J-AV sorry: a_4 = (2 K mu/m) kappa_2 Q_2 = (2 K mu/m) Q_2,
    a_5 = 0, a_6 = (2 K mu/m) kappa_3 Q_3, and a_4, a_6 are phase-free.

    Proof.  (i) By H-MOD + FUBINI the phase mean of the defect is
    <D> = (2 K mu/m) sum_l kappa_l Q_l S^-l + O(S^-5) (program: the multipole weights and the
    coupling ratio; the O(S^-5) is second order in the tide, program:
    the_second_order_in_the_tide_enters_first_at_k_ten).  (ii) By the order table the first
    oscillatory piece is at k = 7, so a_4, a_5, a_6 carry no phase dependence (program:
    the_order_table_has_nothing_at_five_and_only_the_quadrupole_at_four).  Hence a_k = <a_k> for
    k = 4, 6, and a_5 = 0; reading the coefficients off (i) gives the claim.  The residual is the
    one named model input, not the un-named J-AV/J-AV3 normal form."""
    return (
        the_first_order_tide_model_gives_the_averaged_coupling_in_the_mean()
        and the_multipole_weights_give_kappa_two_one_and_kappa_four_a_quarter()
        and the_coupling_ratio_is_K_mu_over_m()
        and the_second_order_in_the_tide_enters_first_at_k_ten()
        and the_order_table_has_nothing_at_five_and_only_the_quadrupole_at_four()
        and the_phase_mean_of_a_derivative_over_a_turn_is_zero()
    )


@theorem
def the_exceptional_set_through_a6_is_Ccirc_union_Cap_for_unequal_masses_and_Q2_for_equal():
    """The corrected statement through a_6, on the TRUE ladder (given the phase-mean identity).

    With a_4 = C Q_2, a_5 = 0, a_6 = C kappa_3 Q_3 (program:
    the_ladder_coefficients_through_a6_are_the_averaged_multipole_means), and C = 2 K mu/m a
    nonzero constant of the masses:
    kappa_3 != 0 (unequal masses): {a_4 = a_5 = a_6 = 0} = {Q2 = 0} and ({e = 0} or {Np = 0}) =
    C_circ u C_ap (the {G = 0} piece is empty).  In the reduced space (e, N) C_circ and C_ap are
    each codim 2 (curves); in the section data C_ap has codim 2 and C_circ codim 3 (A = 0 is two
    conditions), so codim 3 with F(0) = 0.  kappa_3 = 0 (equal masses): {Q2 = 0}, codim 1 (2 with
    F(0) = 0).  Rational points: those of C_circ only (r49/r51)."""
    return (
        q2_is_a_quarter_of_15Px_plus_3Zx_minus_3Z_minus_6x_plus_1()
        and q3_is_e_Np_times_G()
        and q2_and_G_are_linear_in_x_and_eliminate_to_R()
        and q2_and_G_have_no_physical_common_zero_with_e_positive_and_Np_positive()
        and the_circular_branch_has_rational_points_and_a_rational_family()
        and the_apsidal_branch_has_no_rational_point_with_e_positive()
        and the_ladder_coefficients_through_a6_are_the_averaged_multipole_means()
    )


@theorem
def the_counterexample_lies_in_the_H16_family():
    """Item 18 (was a sorry; now resolved given the H16 family as stated).  The exact
    a_4 = ... = a_8 = 0 point of Theorem 6.1 lies in the H16 family K.

    H16's family K requires only: inner Kepler state with energy negative and bounded away from 0,
    spin bounded away from 0, e a unit vector, b perpendicular to e and bounded -- no outer
    periapse clause.  The point has inner energy -m/(2a) = -2, |s| = sqrt(m a) = 2, e = N a unit
    vector and b perpendicular to N with |b| = h; h^2 = 49/3456, rho^2 = 2/3 (program:
    the_exact_point_kills_a4_through_a8...).  Its outer periapse h^2/(2K) = 49/(6912 K) < a = 1
    sits inside the binary, which H16 as stated does not forbid; the one-sided ladder uses only
    R >= S.  So l4's "the circular magic angle dies at a_8" is refuted on K.  (The H16 text itself
    is the H fleet's hand proof; the reading of "no periapse clause" is a hand judgment.  Read in
    b4-x-integration-p2-equality section 5.)"""
    rho2, h2 = Q(2, 3), Q(49, 3456)
    m_, a_, K_ = Q(4), Q(1), Q(6)
    energy, spin_sq = -m_ / (2 * a_), m_ * a_  # |s|^2 = m a = 4
    periapse_inside = h2 / (2 * K_) < a_
    return (
        energy == Q(-2)
        and spin_sq == Q(4)
        and spin_sq > 0
        and rho2 + Q(1, 3) == 1  # cos^2 i = 1/3, rho^2 = 2/3
        and periapse_inside
        and h2 == Q(49, 3456)
        and the_exact_point_kills_a4_through_a8_while_the_mean_a8_is_not_zero()
    )
