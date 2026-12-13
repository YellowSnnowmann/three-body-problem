"""Exact checks for r2-g2-m1-leg-is-secular-flow (md in the same folder).

Joins by reading (no program checks them; hand proofs are in the md):
  1. The Kepler form of the outer leg (angle law, closed form of L and psi) is a hand proof (md 3.1).
     Only the radial limit and its antiderivative are checked here.
  2. The Jacobi equations, the tide expansion in Legendre terms, the averaging identity of lemma AV
     (md 4), and the Gauss-rate bounds on the corrector are hand proofs.
  3. A finite-point count (more points than the degree allows) stands for a polynomial identity on the
     circle. The degree bounds are stated in each docstring and are hand counts.
  4. Sibling leaves m1o-reentry-same-pair-gap-floor and m1o-quadrupole-secular-classification are read,
     not re-proved. The planar collision time (md 3.2) is read from the sibling's part (F).
No float is used.
"""

from fractions import Fraction

from chemlean import *

rho = unknown("rho", above=0)
x = unknown("x", above=0)

# ------------------------------------------------------------------ the radial leg (md 3.1)


@theorem
def radial_antiderivative():
    """With s^2 = 1 - rho x and F = -(2/3) s x^(-3/2) (1 + 2 rho x): x^(5/2) s F' = 1.
    So F' = x^(-5/2) (1 - rho x)^(-1/2). The identity is
    -(2/3) [ -rho x (1 + 2 rho x)/2 + (1 - rho x)(-(3/2)(1 + 2 rho x) + 2 rho x) ] = 1."""
    inner = -rho * x * (1 + 2 * rho * x) / 2 + (1 - rho * x) * (-Fraction(3, 2) * (1 + 2 * rho * x) + 2 * rho * x)
    return show(-Fraction(2, 3) * inner == 1)


@theorem
def radial_leg_factor_squared():
    """f(rho) = sqrt(1 - rho)(1 + 2 rho) has f^2 = 1 + 3 rho - 4 rho^3 (so f = 1 + 3 rho/2 + O(rho^2)),
    and 2 - f^2 = (2 rho - 1)^2 (rho + 1) >= 0: f <= sqrt 2, with equality at rho = 1/2."""
    return show((1 - rho) * (1 + 2 * rho) ** 2 == 1 + 3 * rho - 4 * rho**3) and show(
        2 - (1 + 3 * rho - 4 * rho**3) == (2 * rho - 1) ** 2 * (rho + 1)
    )


@theorem
def radial_leg_factor_is_at_least_one_for_small_rho():
    """For 0 < rho <= 3/4: f^2 - 1 = rho (3 - 4 rho^2) >= 0 (3 - 4 rho^2 >= 3 - 9/4 > 0). So tau >= c_* S^-3/2
    on the whole box rho <= 7/2, and tau <= sqrt 2 c_* S^-3/2 for every rho in (0, 1)."""
    with given(rho <= Fraction(3, 4)):
        return show(rho * (3 - 4 * rho * rho) >= 0)


@theorem
def parabolic_coefficient():
    """c_* = 2 sqrt 2/(3 sqrt gamma): its square is 8/(9 gamma). From L = 2 (1/sqrt(2 gamma)) (2/3) f S^-3/2:
    (2 * 2/3)^2 / (2) = 8/9."""
    return (Fraction(2) * Fraction(2, 3)) ** 2 / 2 == Fraction(8, 9)


# ----------------------------------------------------- the Kepler second moment and its corrector (md 4)


class Poly:
    """Polynomial in (c, s) = (cos E, sin E) with Fraction coefficients, as {(i, j): coef}."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    def __add__(self, o):
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)

    def __sub__(self, o):
        return self + o.scale(-1)

    def scale(self, k):
        return Poly({m: k * v for m, v in self.d.items()})

    def __mul__(self, o):
        r = {}
        for (i, j), v in self.d.items():
            for (k, m), w in o.d.items():
                r[(i + k, j + m)] = r.get((i + k, j + m), 0) + v * w
        return Poly(r)

    def deriv(self):
        """d/dE with dc = -s dE, ds = c dE."""
        r = {}
        for (i, j), v in self.d.items():
            if i:
                r[(i - 1, j + 1)] = r.get((i - 1, j + 1), 0) - i * v
            if j:
                r[(i + 1, j - 1)] = r.get((i + 1, j - 1), 0) + j * v
        return Poly(r)

    def at(self, c, s):
        return sum(v * c**i * s**j for (i, j), v in self.d.items())


C = Poly({(1, 0): Fraction(1)})
SN = Poly({(0, 1): Fraction(1)})
ONE = Poly({(0, 0): Fraction(1)})


def circle_points(n):
    """n distinct rational points on the unit circle, from t = 1..n: ((1-t^2)/(1+t^2), 2t/(1+t^2))."""
    return [(Fraction(1 - t * t, 1 + t * t), Fraction(2 * t, 1 + t * t)) for t in range(1, n + 1)]


def circle_mean(p):
    """Mean over E of c^i s^j: (i-1)!!(j-1)!!/(i+j)!! for i, j even, else 0. Exact."""

    def dfact(n):
        r = 1
        while n > 1:
            r *= n
            n -= 2
        return r

    total = Fraction(0)
    for (i, j), v in p.d.items():
        if i % 2 == 0 and j % 2 == 0:
            total += v * Fraction(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    return total


def kepler_poly(e, b, a=1):
    """x = a (c - e), y = a b s in the frame (P, Q); b^2 = 1 - e^2; weight w = 1 - e c = dl/dE."""
    xx = (C - ONE.scale(e)).scale(a)
    yy = SN.scale(a * b)
    w = ONE - C.scale(e)
    return xx, yy, w


def quadrupole_mean_torque(e, b, th_c, th_s):
    """Mean over the mean anomaly of q x grad_q [(3 (q.N)^2 - q^2)/2], z-part, N = (th_c, th_s) in (P, Q)."""
    X, Y, w = kepler_poly(e, b)
    qn = X.scale(th_c) + Y.scale(th_s)
    # z-part of 3 (q.N)(q x N) = 3 (q.N)(x N_y - y N_x)
    tz = (qn * (X.scale(th_s) - Y.scale(th_c))).scale(3)
    return circle_mean(tz * w)


def octupole_mean_torque(e, b, th_c, th_s):
    """Mean over l of q x grad_q W3, z-part, W3 = (5/2)(q.N)^3 - (3/2) r^2 (q.N); a = 1.
    grad_q W3 = (15/2)(q.N)^2 N - (3/2) r^2 N - 3 (q.N) q, so the z-part of q x grad is
    ((15/2)(q.N)^2 - (3/2) r^2) (x N_y - y N_x)."""
    X, Y, w = kepler_poly(e, b)
    qn = X.scale(th_c) + Y.scale(th_s)
    r2 = X * X + Y * Y
    cr = X.scale(th_s) - Y.scale(th_c)
    tz = (qn * qn).scale(Fraction(15, 2)) * cr - r2.scale(Fraction(3, 2)) * cr
    return circle_mean(tz * w)


EB = [  # (e, b) with b^2 = 1 - e^2
    (Fraction(3, 5), Fraction(4, 5)),
    (Fraction(5, 13), Fraction(12, 13)),
    (Fraction(8, 17), Fraction(15, 17)),
    (Fraction(7, 25), Fraction(24, 25)),
    (Fraction(20, 29), Fraction(21, 29)),
    (Fraction(1, 2) * 0 + Fraction(12, 37), Fraction(35, 37)),
]
TH = [(Fraction(3, 5), Fraction(-4, 5)), (Fraction(5, 13), Fraction(12, 13)), (Fraction(8, 17), Fraction(15, 17))]


@theorem
def quadrupole_mean_torque_formula():
    """<3 (q.N)(q x N)>_z = (15/2) a^2 e^2 cos(th) sin(th) (used in md 3.3 and the sibling's section 5).
    Exact on 6 values of e and 3 directions. The torque is a polynomial of degree 5 in (c, s), so its mean
    is an exact function; the identity in e is a polynomial identity of degree 4 in (e, b) on the circle,
    and 6 values of e do NOT make a proof of it (see the sibling leaf for the proof). A check only."""
    for e, b in EB:
        for tc, ts in TH:
            if quadrupole_mean_torque(e, b, tc, ts) != Fraction(15, 2) * e * e * tc * ts:
                return False
    return True


@theorem
def octupole_mean_torque_formula():
    """<q x grad W3>_z = (15/16) e (35 e^2 sin^2 - 27 e^2 - 1) sin(th), a = 1, N = (cos th, sin th) in (P, Q).
    It is NOT zero in general: at e = 3/5, N = (3/5, -4/5) it equals the value below. Exact on the grid
    (a check, not a proof in e; the formula was derived symbolically in the md)."""
    for e, b in EB:
        for tc, ts in TH:
            want = Fraction(15, 16) * e * (35 * e * e * ts * ts - 27 * e * e - 1) * ts
            if octupole_mean_torque(e, b, tc, ts) != want:
                return False
    e, b = EB[0]
    return octupole_mean_torque(e, b, TH[0][0], TH[0][1]) != 0


def corrector(e, b):
    """Zero-mean-in-l antiderivative of f - fbar, a = 1, as Poly entries (xx, xy, yy):
    dG/dl = f - fbar, with d/dl = (1/(1 - e c)) d/dE."""
    gxx = (ONE.scale(e**3 - Fraction(5, 2) * e) + C.scale(e * e + Fraction(1, 2)) + (SN * SN).scale(e / 3)) * SN
    gxy = (
        (C * C).scale(-(e * e + 1) / 2)
        + ONE.scale(Fraction(7, 8) * e * e + Fraction(1, 4))
        + (C * C * C).scale(e / 3)
        + C.scale(e)
    ).scale(b)
    gyy = (
        (SN * SN).scale(2 * e**3 - 2 * e)
        + ONE.scale(-3 * e**3 + 3 * e)
        + C.scale(3 * e * e - 3)
    ) * SN
    return gxx, gxy, gyy.scale(Fraction(1, 6))


@theorem
def corrector_solves_the_homological_equation():
    """X_K G = f - fbar for f = q q^T on the Kepler ellipse (md 4.2): dG/dE = (f - fbar)(1 - e c), where
    fbar = ((1-e^2)/2) Id + (5/2) A A^T has entries xx = (1 + 4 e^2)/2, xy = 0, yy = (1 - e^2)/2 in (P, Q).
    Each side is a polynomial of degree <= 6 in (c, s) with coefficients of degree <= 6 in (e, b). Checked
    at 14 circle points for each of 14 values of (e, b) from the same parametrisation: more than the
    2*6 + 1 = 13 needed on each circle, so the polynomial identity holds (hand count of degrees)."""
    n = 14
    pts = circle_points(n)
    for t in range(1, n + 1):
        e = Fraction(1 - t * t, 1 + t * t)
        b = Fraction(2 * t, 1 + t * t)
        gxx, gxy, gyy = corrector(e, b)
        X, Y, w = kepler_poly(e, b)
        fxx = X * X - ONE.scale((1 + 4 * e * e) / 2)
        fxy = X * Y
        fyy = Y * Y - ONE.scale((1 - e * e) / 2)
        for G, f in ((gxx, fxx), (gxy, fxy), (gyy, fyy)):
            lhs = G.deriv()
            rhs = f * w
            for c, s in pts:
                if lhs.at(c, s) != rhs.at(c, s):
                    return False
    return True


@theorem
def fbar_means_are_the_second_moments():
    """The means of f over l: <xx> = (1 + 4 e^2)/2, <xy> = 0, <yy> = (1 - e^2)/2 (a = 1). Exact."""
    for e, b in EB:
        X, Y, w = kepler_poly(e, b)
        if circle_mean(X * X * w) != (1 + 4 * e * e) / 2:
            return False
        if circle_mean(X * Y * w) != 0:
            return False
        if circle_mean(Y * Y * w) != (1 - e * e) / 2:
            return False
    return True


@theorem
def corrector_entry_bounds():
    """|s|, |c|, e, b <= 1 give |G_xx| <= e^3 + e^2 + e/3 + 5e/2 + 1/2 <= 16/3,
    |G_xy| <= b (e^2/2 + e^2/2 + 7 e^2/8 + 1/4 + e/3 + e) <= 7/2,
    |G_yy| <= (2 + 2 + 3 + 3 + 3 + 3)/6 = 8/3 (times a^2/n, with n the mean motion). Arithmetic only."""
    gxx = Fraction(1) + 1 + Fraction(1, 3) + Fraction(5, 2) + Fraction(1, 2)
    gxy = Fraction(1, 2) + Fraction(1, 2) + Fraction(7, 8) + Fraction(1, 4) + Fraction(1, 3) + 1
    gyy = Fraction(2 + 2 + 3 + 3 + 3 + 3, 6)
    return gxx == Fraction(16, 3) and gxy <= Fraction(7, 2) and gyy == Fraction(8, 3)


# ---------------------------------------------------- the tide expansion: octupole weight (md 3.3)

al = unknown("al", above=0)
be = unknown("be", above=0)


@theorem
def octupole_weight_is_mass_asymmetry():
    """The Legendre term of order n of W has coefficient mu r^n R^-(n+1) (beta^(n-1) + (-1)^n alpha^(n-1)).
    For n = 2 with alpha + beta = 1 it is 1. For n = 3 it is beta^2 - alpha^2 = beta - alpha: zero iff m_i = m_j.
    For n = 4 it is beta^3 + alpha^3 = 1 - 3 alpha beta > 0 (does not vanish)."""
    with given(al + be == 1):
        return (
            show(be + al == 1)
            and show(be**2 - al**2 == be - al)
            and show(be**3 + al**3 == 1 - 3 * al * be)
        )


# ----------------------------------------------------------- frozen axis against the weighted axis (md 3.1)


@theorem
def weighted_axis_is_rank_one_up_to_lambda():
    """On the parabolic leg Q_out = (gamma/h^3) * 2 int_0^phi (1 - cos chi) (cos^2, sin^2) d chi, with
    phi^2 ~ 2 lambda. Leading terms: trace ~ phi^3/6 and Q_yy ~ phi^5/10: Q_yy/trace ~ (3/5) phi^2 = (6/5) lambda.
    Check of the arithmetic: int chi^2/2 * chi^2 = phi^5/10 and int chi^2/2 = phi^3/6, so the ratio is 6/10 = 3/5."""
    return Fraction(1, 10) / Fraction(1, 6) == Fraction(3, 5) and Fraction(3, 5) * 2 == Fraction(6, 5)


# -------------------------------------------------------------------------------- what is not shown


@theorem
def explicit_state_derivative_of_the_corrector():
    """AV needs |D_u G| on the compact set Z = {e_- <= e <= e_+, a <= a_+}. G is explicit (above) in (a, e, omega, l).
    Its e-, a-, omega-derivatives are explicit polynomials. The rates of (a, e, omega) under the tide F are the
    Gauss equations, bounded by |F| with factors 1/(e (1 - e)). The rate of the phase l under F, and the Jacobian
    of the map (q, u) to (a, e, omega, l), are not bounded here."""
    return sorry("explicit bound of the Gauss rates and the Jacobian of the Kepler elements for AV on Z(e_-, e_+)")


@theorem
def second_order_averaging_with_octupole():
    """The version of the leg map with error S^-3 for unequal masses carries the octupole secular term with the
    weight R^-4 (md 5). Its second-order bookkeeping (ordered exponential of two weights, endpoint corrector) is a
    hand sketch only."""
    return sorry("ordered exponential of w2 H_quad + w3 H_oct along the Kepler leg, with endpoint corrector, error S^-3")


@theorem
def composition_across_trips_needs_the_compact_map():
    """Trip n+1 starts from the compact phase S2 (not shown here), with a new axis N_{n+1}. The relative angle
    omega_{n+1} = angle(A, N_{n+1}) is not the relative angle left by trip n. No statement about one fixed
    vector field follows."""
    return sorry("S2 map in relative variables (x, omega, I) between the inbound crossing and the next launch")
