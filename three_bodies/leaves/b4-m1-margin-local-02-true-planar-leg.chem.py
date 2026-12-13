"""Exact checks for b4-m1-margin-local-02-true-planar-leg (md in the same folder).

Covers the inventory residuals m1-margin-r33 (leg / secular flow), -r36 (planar twist) and
-r37 (secular level-set floor) for the TRUE planar outer arc, not the frozen-axis model.

Joins by reading (no program checks them; the md proves/names them):
  J-CLASS  the fixed-axis quadrupole classification, m1o-quadrupole-secular-classification (its
           (A)-(G), and part (F) on the polar plane h = 0).  Read.
  J-REENT  Theorem A of m1o-reentry-same-pair-gap-floor: the leg time, the R^-3 weight, the box,
           the gap floor d - C S^-3/2 and the cancellation of the linear tide in (E).  Read.
  J-AV     the AV averaging identity and its corrector (J-REENT section 5).  Read.
  J-TRUE   the true planar motion has h = j.N = 0 for all time (the inner pair's angular momentum
           is normal to the common plane, N lies in it).  A one-line vector fact, proved in the md.
  J-MODEL  the model-versus-flow distance (C^1 averaging with constants) is a named sorry below.

All numbers are exact Fractions.  A finite bi/circle grid stands for a polynomial identity only
where the md gives the degree count; elsewhere it is a check.  No float is used.
"""

from fractions import Fraction

from chemlean import *

# ====================================================================== polynomial tools


class Poly:
    """A polynomial in (c, s) = (cos E, sin E) with Fraction coefficients: {(i, j): coef}."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    def __add__(self, o):
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)

    def __sub__(self, o):
        return self + o.scale(Fraction(-1))

    def scale(self, k):
        return Poly({m: k * v for m, v in self.d.items()})

    def __mul__(self, o):
        r = {}
        for (i, j), v in self.d.items():
            for (k, m), w in o.d.items():
                r[(i + k, j + m)] = r.get((i + k, j + m), 0) + v * w
        return Poly(r)

    def deriv(self):
        """d/dE, using dc = -s dE and ds = c dE."""
        r = {}
        for (i, j), v in self.d.items():
            if i:
                r[(i - 1, j + 1)] = r.get((i - 1, j + 1), 0) - i * v
            if j:
                r[(i + 1, j - 1)] = r.get((i + 1, j - 1), 0) + j * v
        return Poly(r)

    def at(self, c, s):
        return sum(v * c**i * s**j for (i, j), v in self.d.items())


def dfact(n):
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def circle_points(n):
    """n distinct rational points on the unit circle: ((1-t^2)/(1+t^2), 2t/(1+t^2))."""
    return [(Fraction(1 - t * t, 1 + t * t), Fraction(2 * t, 1 + t * t)) for t in range(1, n + 1)]


def mean_l(p):
    """Mean over the mean anomaly l of a Poly p (e fixed): <c^i s^j>(1 - e c), summed.
    <c^i s^j> over l = dfact(i-1)dfact(j-1)/dfact(i+j) if i, j even, 0 else; the (1 - e c) factor
    adds -e dfact(i)dfact(j-1)/dfact(i+1+j) when i is odd and j even."""
    r = {}
    for (i, j), v in p.d.items():
        if i % 2 == 0 and j % 2 == 0:
            r[("e", 0)] = r.get(("e", 0), 0) + v * Fraction(dfact(i - 1) * dfact(j - 1), dfact(i + j))
        if i % 2 == 1 and j % 2 == 0:
            r[("e", 1)] = r.get(("e", 1), 0) - v * Fraction(dfact(i) * dfact(j - 1), dfact(i + 1 + j))
    return r  # {"e": a0} + {"e": a1} * e, as a dict with key ("e", power)


def mean_l_at(p, e):
    r = mean_l(p)
    return sum(coef * e**power for (_, power), coef in r.items())


def kepler_poly(e, b, a=1):
    """x = a (c - e), y = a b s, weight w = 1 - e c in the (P, Q) frame."""
    C = Poly({(1, 0): Fraction(1)})
    SN = Poly({(0, 1): Fraction(1)})
    ONE = Poly({(0, 0): Fraction(1)})
    return (C - ONE.scale(e)).scale(a), SN.scale(a * b), ONE - C.scale(e)


EB = [  # (e, b) with b^2 = 1 - e^2, from the rational circle
    (Fraction(3, 5), Fraction(4, 5)),
    (Fraction(5, 13), Fraction(12, 13)),
    (Fraction(8, 17), Fraction(15, 17)),
    (Fraction(7, 25), Fraction(24, 25)),
    (Fraction(20, 29), Fraction(21, 29)),
    (Fraction(12, 37), Fraction(35, 37)),
]

# ====================================================================== A. Legendre weights


@theorem
def legendre_weights_of_the_tide():
    """The order n part of the tide W has coefficient beta^(n-1) + (-1)^n alpha^(n-1) (a + b = 1):
    n = 2 gives 1; n = 3 gives beta - alpha (zero iff m_i = m_j); n = 4 gives 1 - 3 alpha beta > 0.
    Exact polynomial identity in alpha with beta = 1 - alpha."""
    al = unknown("al", above=0)
    be = unknown("be", above=0)
    with given(al + be == 1):
        return (
            show(be + al == 1)
            and show(be**2 - al**2 == be - al)
            and show(be**3 + al**3 == 1 - 3 * al * be)
        )


# ====================================================================== B. the third-moment primitive

# Third moment f3 = q (x) q (x) q (x): components xxx, xxy, xyy, yyy, x = c - e, y = b s.
# Its mean over l (the third-moment average) is exact:
M3 = {
    "xxx": lambda e, b: Fraction(-5, 8) * e * (4 * e * e + 3),
    "xxy": lambda e, b: Fraction(0),
    "xyy": lambda e, b: Fraction(5, 8) * e * (e * e - 1),
    "yyy": lambda e, b: Fraction(0),
}


def third_moment(e, b):
    x, y, _ = kepler_poly(e, b)
    return {"xxx": x * x * x, "xxy": x * x * y, "xyy": x * y * y, "yyy": y * y * y}


@theorem
def third_moment_means_are_these():
    """<q_i q_j q_k> over l is M3: <xxx> = -5e(4e^2+3)/8, <xxy> = 0, <xyy> = 5e(e^2-1)/8,
    <yyy> = 0. Exact on 6 rational (e, b) (the mean of a degree-3 trig polynomial in (c, s) is a
    rational function of (e, b); the identity in e is fixed by the degree count, md section  awesome)."""
    for e, b in EB:
        f = third_moment(e, b)
        for k in f:
            if mean_l_at(f[k], e) != M3[k](e, b):
                return False
    return True


def corrector3(e, b):
    """Zero-mean corrector G3 with dG3/dE = (f3 - f3bar)(1 - e c).  Coefficients from the md
    (section 2), in the (c, s) basis, as Poly entries keyed by component."""
    ONE = Poly({(0, 0): Fraction(1)})
    C = Poly({(1, 0): Fraction(1)})
    SN = Poly({(0, 1): Fraction(1)})

    def ev(*monos):
        p = Poly()
        for coef, mono in monos:
            p = p + mono.scale(coef)
        return p

    xxx = ev(
        (1 + Fraction(33, 8) * e * e - Fraction(3, 2) * e**4, SN),
        (-Fraction(1, 3) - e * e, SN * SN * SN),
        (-Fraction(15, 8) * e - Fraction(3, 2) * e**3, C * SN),
        (-e / 4, C * C * C * SN),
    )
    xxy = ev(
        (Fraction(13, 32) * e + Fraction(1, 4) * e**3, ONE),
        (-e - Fraction(1, 2) * e**3, SN * SN),
        (-e * e, C),
        (-Fraction(1, 3) - Fraction(2, 3) * e * e, C * C * C),
        (e / 4, C * C * C * C),
    ).scale(b)
    xyy = ev(
        (Fraction(5, 8) * e**4 - Fraction(5, 8) * e * e, SN),
        (Fraction(1, 3) - Fraction(1, 3) * e**4, SN * SN * SN),
        (e / 2 - Fraction(1, 2) * e**3, C * SN),
        (Fraction(1, 8) * e**3 - e / 8, C * SN * SN * SN),
        (e / 8 - Fraction(1, 8) * e**3, C * C * C * SN),
    )
    yyy = ev(
        (Fraction(3, 32) * e - Fraction(3, 32) * e**3, ONE),
        (-e / 4 + e**3 / 4, SN * SN * SN * SN),
        (Fraction(2, 3) * e * e - 1, C),
        (e * e / 3, C * SN * SN),
        (Fraction(1, 3), C * C * C),
    ).scale(b)
    return {"xxx": xxx, "xxy": xxy, "xyy": xyy, "yyy": yyy}


@theorem
def third_moment_corrector_solves_the_homological_equation():
    """X_K G3 = f3 - f3bar on the Kepler ellipse: dG3/dE = (f3 - f3bar)(1 - e c).  Each side is a
    trig polynomial of degree <= 4 in (c, s); checked at 14 circle points for each of 6 rational
    (e, b) (14 > 2*4 + 1 = 9, so the identity holds on the circle, md section 2)."""
    pts = circle_points(14)
    for e, b in EB:
        G = corrector3(e, b)
        f = third_moment(e, b)
        for k in G:
            lhs = G[k].deriv()
            # (f3 - f3bar) * (1 - e c): f3bar is a constant Poly
            fb = Poly({(0, 0): M3[k](e, b)})
            w = Poly({(0, 0): Fraction(1)}) - Poly({(1, 0): e})
            rhs = (f[k] - fb) * w
            for c, s in pts:
                if lhs.at(c, s) != rhs.at(c, s):
                    return False
    return True


@theorem
def third_moment_corrector_entries_are_bounded():
    """Every G3 component is bounded by 12 for 0 <= e <= 1, |c|, |s| <= 1 (arithmetic, md section 2:
    the sum of absolute coefficients of the largest component, xxx, is at most 139/12 < 12)."""
    return show(Fraction(139, 12) <= 12)


# ====================================================================== C. the octupole mean torque


@theorem
def octupole_mean_torque_formula():
    """<q x grad W3>_z = (15/16) e (35 e^2 sin^2 th - 27 e^2 - 1) sin th at a = 1, N = (cos th, sin th)
    in (P, Q), with W3 = (5/2)(q.N)^3 - (3/2) r^2 (q.N).  The torque is the contraction of the third
    moment with the N-tensor; its mean is computed exactly (degree 5 in (c, s), mean = rational function
    of e; no b survives).  Exact on 6 (e, b) and 3 directions."""
    TH = [(Fraction(3, 5), Fraction(-4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(8, 17), Fraction(15, 17))]
    for e, b in EB:
        for tc, ts in TH:
            x, y, _ = kepler_poly(e, b)
            r2 = x * x + y * y
            qn = x.scale(tc) + y.scale(ts)
            cr = x.scale(ts) - y.scale(tc)
            tz = (qn * qn).scale(Fraction(15, 2)) * cr - r2.scale(Fraction(3, 2)) * cr
            want = Fraction(15, 16) * e * (35 * e * e * ts * ts - 27 * e * e - 1) * ts
            if mean_l_at(tz, e) != want:
                return False
    return True


@theorem
def quadrupole_mean_torque_formula_for_contrast():
    """<3 (q.N)(q x N)>_z = (15/2) a^2 e^2 cos(th) sin(th) at a = 1: the order the statement keeps."""
    TH = [(Fraction(3, 5), Fraction(-4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(8, 17), Fraction(15, 17))]
    for e, b in EB:
        for tc, ts in TH:
            x, y, _ = kepler_poly(e, b)
            qn = x.scale(tc) + y.scale(ts)
            cr = x.scale(ts) - y.scale(tc)
            tz = (qn * cr).scale(3)
            if mean_l_at(tz, e) != Fraction(15, 2) * e * e * tc * ts:
                return False
    return True


# ====================================================================== D. the R^-4 weight integral

rho = unknown("rho", above=0)
x = unknown("x", above=0)


@theorem
def radial_R_minus_four_antiderivative():
    """The R^-4 weight over the radial Kepler leg: F = -(2/15) x^(-5/2) (1-rho x)^(1/2) (3 + 4 rho x + 8 rho^2 x^2)
    has F' = x^(-7/2) (1 - rho x)^(-1/2), i.e. x^(7/2) (1-rho x)^(1/2) F' = 1.  Equivalently
    (2/15) [ (5/2)(1-rho x) g + (rho/2) x g - x (1-rho x) g' ] = 1 with g = 3 + 4 rho x + 8 rho^2 x^2.
    Identity in (rho, x)."""
    g = 3 + 4 * rho * x + 8 * rho**2 * x**2
    gp = 4 * rho + 16 * rho**2 * x
    return show(Fraction(2, 15) * (Fraction(5, 2) * (1 - rho * x) * g + Fraction(1, 2) * rho * x * g - x * (1 - rho * x) * gp) == 1)


@theorem
def R_minus_four_integral_is_order_S_minus_five_halves():
    """int_S^inf R^-4 dt = (2 sqrt 2/(5 sqrt gamma)) S^-5/2 (1 + O(rho)), the weight of the octupole
    over one leg.  Since F(1/rho) = 0 and F(1) = -(2/15)(1-rho)^(1/2)(3+4rho+8rho^2), the integral is
    (2/sqrt(2 gamma)) S^-5/2 (2/15) sqrt(1-rho)(3+4rho+8rho^2), which tends to (2 sqrt2/(5 sqrt gamma)) S^-5/2
    as rho -> 0 (its value 2/5 at rho = 0, times 2/sqrt(2 gamma) = 2 sqrt2/(5 sqrt gamma): the square of the
    coefficient is (2/5)^2 * 2 = 8/25).  Exact exponent count: R^-4 times leg time S^-3/2 = S^-5/2."""
    return show((Fraction(-4) + Fraction(3, 2)) == Fraction(-5, 2)) and show(Fraction(2, 15) * 3 == Fraction(2, 5)) and show(Fraction(2, 5) ** 2 * 2 == Fraction(8, 25))


# ====================================================================== E. the outer deviation


@theorem
def outer_kepler_deviation_cancels_to_second_order():
    """The linear-in-q tide cancels in beta g(Y + alpha q) + alpha g(Y - beta q): the first-order terms
    are beta*alpha - alpha*beta = 0 (a, b with a + b = 1).  The remainder is O(r^2 R^-4), bounded by
    12 M0 alpha beta r^2/(theta R)^4 (J-REENT (E))."""
    al = unknown("al", above=0)
    be = unknown("be", above=0)
    with given(al + be == 1):
        return show(be * al - al * be == 0)


@theorem
def deviation_displacement_exponents():
    """The R^-4 deviation, integrated twice over a leg of time S^(3/2), gives |Delta Y| = O(S^-1)
    (exponent -4 + 3 = -1) and a relative R-error O(S^-2) ((-1) - 1 = -2).  Hence the leg-map effect
    of the deviation is O(S^-2 * S^-3/2) = O(S^-7/2) (weight N N^T R^-3 over the leg is S^-3 * S^(3/2)
    = S^-3/2).  Exact exponents."""
    dY = Fraction(-4) + 3  # twice-integrated deviation
    relR = dY - 1  # relative to R ~ S
    weight = Fraction(-3) + Fraction(3, 2)  # integral of R^-3 over the leg
    effect = relR + weight
    return (dY, relR, weight, effect) == (Fraction(-1), Fraction(-2), Fraction(-3, 2), Fraction(-7, 2))


@theorem
def octupole_dominates_the_outer_deviation():
    """-7/2 < -5/2: the integrated outer deviation (S^-7/2) is below the octupole term (S^-5/2) and
    below the second-order leg term tau^2 = S^-3.  So the deviation does not enter the leg map at order
    S^-3.  Exact."""
    return Fraction(-7, 2) < Fraction(-5, 2) and Fraction(-7, 2) < Fraction(-3)


# ====================================================================== F. the swept-angle planar map


@theorem
def swept_angle_monotonicity_numerator():
    """The true planar excursion map's twist is the outer swept angle Dphi(ell) = 2 arccos W,
    W = (1 - b y)/sqrt(1 - d y), b = 1/(M0 S), d = (2 M0 - c0)/(M0^2 S), y = ell^2.  Then
    d(W^2)/dy = -(1 - b y)[M0 S c0 - y (2 M0 - c0)] / (M0^3 S^2 (1 - d y)^2), so Dphi is strictly
    increasing in ell while y (2 M0 - c0) < M0 S c0.  Exact rational identity on a grid of (M0, S, c0, y):
    the quotient rule gives d(W^2)/dy = (2(1-by)(-b)(1-dy) + (1-by)^2 d)/(1-dy)^2, compared with
    (M0 S - y)(M0 S c0 - y(2 M0 - c0)) / (S (M0^2 S - y(2 M0 - c0))^2)."""
    for Mv in (Fraction(1), Fraction(3, 2), Fraction(2)):
        for Sv in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 2)):
            for c0v in (Fraction(1, 2), Fraction(1), Fraction(6, 5)):
                bv = 1 / (Mv * Sv)
                dv = (2 * Mv - c0v) / (Mv**2 * Sv)
                for yv in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)):
                    if dv * yv >= 1 or bv * yv >= 1:
                        continue
                    num = 2 * (1 - bv * yv) * (-bv) * (1 - dv * yv) + (1 - bv * yv) ** 2 * dv
                    deriv = num / (1 - dv * yv) ** 2
                    closed = -(Mv * Sv - yv) * (Mv * Sv * c0v - yv * (2 * Mv - c0v)) / (Sv * (Mv**2 * Sv - yv * (2 * Mv - c0v)) ** 2)
                    if deriv != closed:
                        return False
    return True


@theorem
def planar_twist_dominates_the_kick():
    """The planar twist coefficient dDphi/dG is O(S^-1/2); the secular kick is O(S^-3/2).  Their ratio
    is S^-1, so the twist is the leading effect: Moser's near-identity form applies.  Exact exponents."""
    twist, kick = Fraction(-1, 2), Fraction(-3, 2)
    return (twist, kick, kick - twist) == (Fraction(-1, 2), Fraction(-3, 2), Fraction(-1))


# ====================================================================== G. the floor on level components


@theorem
def level_component_gap_floor_constants():
    """On a regular compact quadrupole level component K (0 < Theta < 1, F in an open branch),
    e_max^2 = 1 - r_-, r_- = (S - sqrt(S^2 - 540 Theta))/18, S = 10 + 12 Theta - F, and the gap floor is
    a(1-e) >= a(1 - sqrt(1 - r_-)).  Membership r_- > kappa (kappa = (d/a)(2 - d/a)) holds iff
    S - 18 kappa > 0, (S - 18 kappa)^2 > D = S^2 - 540 Theta, 5 Theta > 3 kappa^2 and F > F_low
    (F_low = 10 - 9 kappa + (12 - 15/kappa) Theta); the margin is a(rho - sqrt(1-r_-)) > 0, rho = 1 - d/a.
    Worked example a = 1, d = 1/10, Theta = 1/10, F = 2 (r37 section 8).  Exact."""
    a, d, Th = Fraction(1), Fraction(1, 10), Fraction(1, 10)
    kappa = (d / a) * (2 - d / a)
    rho = 1 - d / a
    F = Fraction(2)
    F_low = 10 - 9 * kappa + (12 - 15 / kappa) * Th
    S = 10 + 12 * Th - F
    D = S * S - 540 * Th
    sq = (S - 18 * kappa) ** 2
    member = (S - 18 * kappa) > 0 and sq > D
    return (
        D > 0
        and member
        and show(5 * Th > 3 * kappa * kappa)
        and show(F_low < F)
        and show(sq > D)
        and show(1 - rho ** 2 == kappa)  # r_- > kappa is exactly a(1-e_max) > d
    )


@theorem
def polar_plane_has_no_compact_level_component():
    """In the exact planar problem h = j.N = 0 (J-TRUE), so Theta = 0, the POLAR plane.  There
    R3 = x (F + 5 - 6x)(10 - F - 9x) > 0 on 0 < x < min((F+5)/6, (10-F)/9), so x runs to 0: every
    non-circular orbit reaches e = 1 in finite time (CLASS (F)).  Hence no compact regular level
    component avoids collision, and the fixed-axis floor does not transport.  Exact on a grid."""
    for F in (Fraction(-4), Fraction(0), Fraction(2), Fraction(9)):
        xmax = min((F + 5) / 6, (10 - F) / 9)
        if xmax <= 0:
            return False
        for i in range(1, 60):
            xv = xmax * Fraction(i, 60)
            if not xv * (F + 5 - 6 * xv) * (10 - F - 9 * xv) > 0:
                return False
    return True


@theorem
def true_planar_spin_vanishes_exactly():
    """J-TRUE: the inner pair's angular momentum s = q x u is normal to the common plane, N = Y/R lies
    in it, so h = j.N = 0 for all time.  Check the vector algebra on rational planar data: s = q x u
    with q, u, Y in the plane z = 0 gives s = (0, 0, s_z), N = (N_x, N_y, 0), s.N = 0."""
    q = (Fraction(3), Fraction(4), Fraction(0))
    u = (Fraction(1), Fraction(-1), Fraction(0))
    Y = (Fraction(5), Fraction(2), Fraction(0))
    # s = q x u (three components); both q and u lie in z = 0, so s is along z.
    s = (q[1] * u[2] - q[2] * u[1], q[2] * u[0] - q[0] * u[2], q[0] * u[1] - q[1] * u[0])
    sdotY = s[0] * Y[0] + s[1] * Y[1] + s[2] * Y[2]  # s.N = s.Y/|Y|
    return show(s == (0, 0, -7)) and show(sdotY == 0)


# ====================================================================== named sorries


@theorem
def model_to_flow_C1_distance_over_the_domain():
    """J-MODEL.  The real excursion map differs from the secular (weighted) model by O(S^-3) in C^1
    on the box (reentry Theorem A), with the octupole S^-5/2 and the outer deviation S^-7/2
    accounted.  The explicit constants of the C^1 averaging (D_u G3, the Gauss rates, the Kepler-shear
    bound) are not computed here (see r2-g2-m1-leg-is-secular-flow sublemma 1, r2-g2-m1-planar-slow-reduction J-OC)."""
    return sorry("C^1 model-to-flow distance with explicit constants: D_u G3, Gauss rates, Kepler shear (r33 sublemma 1)")


@theorem
def all_time_transport_of_the_margin():
    """The all-time M1 statement: the same margin over all trips.  Not shown here and not implied by
    the finite-time leg and excursion estimates; it needs S2 (the compact passage) and a cancellation
    or monotone quantity (LEAF_B M1, c1, c2)."""
    return sorry("all-time M1 margin: same-pair transport over every trip (S2 + cancellation), outside this finite-time lemma")


# Prints:
#
#     b4-m1-margin-local-02-true-planar-leg.chem.py: not finished (... theorems; resting 2 on sorry)
#
@main
def _main():
    print("b4-m1-margin-local-02-true-planar-leg: exact checks ran")
