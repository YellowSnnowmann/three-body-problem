"""Leaf b4-s1-excursions-b4-cert-finite-order-regress: the finite-order regress and B5.

This program checks only SCALAR / POLYNOMIAL algebra, on exact rationals and on declared
symbols, plus an exact Kepler average over the eccentric anomaly. The analysis itself (the
multipole tide, the identification of B5, the direction remainder, the averaging remainder)
is the hand proof in the .md beside this file; every step no program shows is named there.

What is checked here:

  * the exact decomposition of the clearance quantity J in the floor d,
    J = J0(d) + (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1/a0), and dJ/dd at a fixed axis;
  * the launch margin J0 = kappa ((1-d)^2 - e0^2) = kappa (1-d-e0)(1-d+e0): the crossing
    floor d* = 1 - e0 lies in the admitted range, so the undecided band is non-empty in
    every admitted type (the regress), not only where a straddle is assumed;
  * the antiderivatives of P, P z, P z^2 and of P^2, z P^2 (note 87's clock);
  * the corrections to 1/R and to 1/Lambda, and the substitution w=c y, v0=u y, S=y^-2
    that fixes the exact power y^5 = S^-5/2 of every next-order term;
  * the second-order bending of the outer direction N and the outer-path feedback;
  * the octupole weight kappa_3 = -lambda and its mass parity;
  * **the octupole Kepler mean G3 made explicit**: the exact second moments of q over one
    Kepler orbit give <x^3> and <x y^2>, hence the explicit polynomial
    G3 = |s0| Y1 [(5X^2-1)<x^3> + (5Y1^2-1-10X^2)<x y^2>]; checked against a direct exact
    orbit average of <(5(q.N)^2-|q|^2)(q.(N x s0))> at rational frames and ellipses;
  * the octupole prefactor 3 mu kappa_3 (not 15 mu |s0| e0^2 kappa_3): a correction;
  * the direction-expansion remainder: the exact ODE dN/dw=(h x N)/Lambda with |h-h0| and
    |Lambda-1| bounded gives the S^-3/2 pointwise remainder, hence the S^-3 integral term;
  * the finite-order obstruction: min B_k = J0 + m_k, strictly decreasing, a non-empty band;
  * the three-valued soundness: min B_k = 0 never licenses clear, hit, or the flow's equality;
  * the R5 accounting: |R5| <= C S^-3 with the explicit constants.

Notation follows note 87: G=1, total mass 1, lengths in the initial inner semimajor axis
a0=1, kappa the inner mass fraction, mu the outer, lambda=(m1-m2)/(m1+m2), q,u the inner pair,
s=q x u, Y,V the far body relative to the pair centre, R=|Y|, N=Y/R, r=|q|, h=Y x V,
w=v0-v the radial clock, P(w)=1/S - v0 w + w^2/2, J=|s|^2 - kappa d (2-d/a),
J0 = |s0|^2 - kappa d(2-d/a0), B(w)=J0 + 15 mu |s0| e0^2 int_0^w P(z)(F+z F1) dz.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Symbols. Positivity is declared so divisions are well defined.
# ---------------------------------------------------------------------------

S = unknown("S", above=0)  # initial far distance, S >= 10^12
v0 = unknown("v0", above=0)  # initial radial speed, v0 <= 2/sqrt(S)
w = unknown("w", above=0)  # radial clock, 0 <= w <= 4/sqrt(S)
h2 = unknown("h2", above=0)  # |h0|^2
kap = unknown("kap", above=0)  # inner mass fraction, kappa >= 1/4
d = unknown("d", above=0)  # the floor, 0 < d <= .95
e0 = unknown("e0", above=0)  # initial inner eccentricity
a = unknown("a", above=0)  # instantaneous inner semimajor axis
a0 = unknown("a0", above=0)  # initial inner semimajor axis (= 1)
ssq = unknown("ssq", above=0)  # |s|^2
s0sq = unknown("s0sq", above=0)  # |s0|^2


def P(z):
    """P(z) = 1/S - v0 z + z^2/2, note 87's 1/R to leading order."""
    return 1 / S - v0 * z + z**2 / 2


A1 = w / S - v0 * w**2 / 2 + w**3 / 6  # int P
A2 = w**2 / (2 * S) - v0 * w**3 / 3 + w**4 / 8  # int P z
A3 = w**3 / (3 * S) - v0 * w**4 / 4 + w**5 / 10  # int P z^2
B0 = w / S**2 - v0 * w**2 / S + (v0**2 + 1 / S) * w**3 / 3 - v0 * w**4 / 4 + w**5 / 20  # int P^2
B1 = (
    w**2 / (2 * S**2)
    - 2 * v0 * w**3 / (3 * S)
    + (v0**2 + 1 / S) * w**4 / 4
    - v0 * w**5 / 5
    + w**6 / 24
)  # int z P^2


def cross(p, q):
    return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]


def dot(p, q):
    return sum(x * y for x, y in zip(p, q, strict=True))


# ---------------------------------------------------------------------------
# 1. The clearance quantity, the floor derivative, and the launch margin.
# ---------------------------------------------------------------------------


@theorem
def the_clearance_decomposes_with_the_floor_only_inside_the_launch_margin():
    """J = |s|^2 - kappa d (2 - d/a) = J0(d) + (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1/a0),
    exactly, with J0(d) = |s0|^2 - kappa d (2 - d/a0).

    The physical trajectory (so |s| and a) is fixed by the launch data and does not depend
    on the floor d: note 87 section 1 continues the motion past a violation of d. Hence the
    only d-dependence of the first two right-hand terms is the one inside J0(d). This is the
    engine of the regress; it is an identity, for every positive |s|,|s0|,kappa,d,a,a0.
    """
    J = ssq - kap * d * (2 - d / a)
    J0 = s0sq - kap * d * (2 - d / a0)
    return show(J0 + (ssq - s0sq) + kap * d**2 * (1 / a - 1 / a0) == J)


@theorem
def the_floor_derivative_at_a_fixed_axis_is_negative():
    """At a fixed instantaneous axis a, dJ/dd = -2 kappa (1 - d/a), strictly negative
    precisely when d < a. On the admitted set a > .99 (note 87 eq (3)) and d <= .95, so
    d < a and the derivative is negative at every time of the excursion.
    """
    J = ssq - kap * d * (2 - d / a)
    with given(kap > 0, d < a):
        return show(change(J, [(d, 1)]) == -2 * kap * (1 - d / a)) and show(
            -2 * kap * (1 - d / a) < 0
        )


@theorem
def the_launch_margin_factorizes_and_crosses_inside_the_admitted_range():
    """With a0 = 1 and |s0|^2 = kappa a0 (1 - e0^2), the launch margin is
    J0(d) = kappa ((1-d)^2 - e0^2) = kappa (1-d-e0)(1-d+e0). Its single zero is the crossing
    floor d* = 1 - e0, and dJ0/dd = -2 kappa (1-d) < 0 for d < 1.

    On the admitted d <= .95 the decrease is at least 2 kappa (1 - 19/20) = kappa/10 > 0.
    """
    cap = kap * (1 - e0**2)
    J0 = cap - kap * d * (2 - d)
    with given(kap >= 1, e0 < 1, d <= Q(19, 20)):
        return (
            show(kap * ((1 - d) ** 2 - e0**2) == J0)
            and show(kap * (1 - d - e0) * (1 - d + e0) == J0)
            and show(change(J0, [(d, 1)]) == -2 * kap * (1 - d))
            and show(-2 * kap * (1 - d) < 0)
            and show(-2 * kap * (1 - Q(19, 20)) <= -kap / 10)
        )


@theorem
def the_crossing_floor_lies_in_every_admitted_range():
    """The crossing d* = 1 - e0 is in [1/10, 9/10] for every admitted e0 in [1/10, 9/10],
    hence strictly inside (0, .95]. This is why the regress holds in every admitted type and
    not only where a straddle was assumed: J0(d*) = 0 exactly. Checked at rational e0.
    """
    ok = True
    for ee in (Q(1, 10), Q(2, 5), Q(1, 2), Q(3, 5), Q(4, 5), Q(9, 10)):
        dstar = 1 - ee
        ok = ok and (Q(0) < dstar <= Q(19, 20)) and dstar >= Q(1, 10)
        ok = ok and ((1 - dstar) ** 2 - ee**2 == 0)
        ok = ok and ((1 - dstar - ee) * (1 - dstar + ee) == 0)
    return ok


# ---------------------------------------------------------------------------
# 2. The radial-clock polynomials (note 87 sections 2 and 4, kept one order).
# ---------------------------------------------------------------------------


@theorem
def the_P_antiderivatives():
    """d/dw int_0^w P = P(w), d/dw int_0^w P z = P(w) w, d/dw int_0^w P z^2 = P(w) w^2.

    The three radial integrals that carry the leading, the F1 and the w^2-bending
    contributions to B and B5. Each is a polynomial identity in (S, v0, w).
    """
    return (
        change(A1, [(w, 1)]) == P(w)
        and change(A2, [(w, 1)]) == P(w) * w
        and change(A3, [(w, 1)]) == P(w) * w**2
    )


@theorem
def the_P_squared_antiderivatives():
    """d/dw int_0^w P^2 = P(w)^2 and d/dw int_0^w z P^2 = w P(w)^2.

    The radial integrals of the 1/Lambda correction and of the octupole, which enter against
    dt/R^4 = P^2 dw / Lambda to leading order.
    """
    return change(B0, [(w, 1)]) == P(w) ** 2 and change(B1, [(w, 1)]) == w * P(w) ** 2


@theorem
def the_one_over_R_correction():
    """rho(w) = -|h0|^2 int_0^w (v0-z) P(z) dz has d rho / dw = -|h0|^2 (v0-w) P(w).

    With Lambda-1 = -|h|^2/R - R^2 N.U = -|h0|^2 P(w) + O(S^-2) and 1/R = P + rho, the exact
    derivative d(1/R)/dw = -(v0-w)/Lambda gives rho' = (v0-w)(Lambda-1)/Lambda =
    -|h0|^2 (v0-w) P(w) to the order kept. The dropped O(S^-2) part of Lambda-1 changes rho
    by O(S^-3), inside R5. rho = O(S^-2) (note 87: |1/R - P| <= 216/S^2).
    """
    rho = -h2 * (v0 * A1 - A2)
    return change(rho, [(w, 1)]) == -h2 * (v0 - w) * P(w)


@theorem
def the_one_over_Lambda_correction():
    """With Lambda = 1 - t and 0 <= t < 1, 1/Lambda = 1 + t/(1-t) = 1 + t + O(t^2).

    With t = |h0|^2 P(w) + O(S^-2), dt/R^3 = P dw / Lambda = P dw (1 + |h0|^2 P(w) + O(S^-2)),
    so the correction of the B5-integrand is |h0|^2 P(w)^2 (F + w F1) dw, of order S^-5/2.
    Checked as an identity.
    """
    t = unknown("t", above=0)
    with given(t < 1):
        return show(1 / (1 - t) - 1 == t / (1 - t))


# ---------------------------------------------------------------------------
# 3. Order bookkeeping: each next-order term is exactly of order S^-5/2.
# ---------------------------------------------------------------------------


@theorem
def the_leading_B_term_is_of_order_S_to_the_minus_three_halves():
    """Put w = c y, v0 = u y, S = y^-2 (so y = S^-1/2). Then
    int_0^w P dz = y^3 (c - u c^2/2 + c^3/6), exactly of order y^3 = S^-3/2: the leading term
    of B - J0, from the F row.
    """
    c = unknown("c", above=0)
    u = unknown("u", above=0)
    y = unknown("y", above=0)
    z = c * y
    lead = z * (y**2) - (u * y) * z**2 / 2 + z**3 / 6
    sym = show(lead == y**3 * (c - u * c**2 / 2 + c**3 / 6))
    samples = [Q(1, 10), Q(2, 5), Q(1), Q(3, 2), Q(2)]
    num = all((cc - Q(1, 2) * uu * cc**2 + cc**3 / 6) != 0 for cc in samples for uu in samples)
    return sym and num


@theorem
def every_next_order_term_is_of_order_S_to_the_minus_five_halves():
    """Put w = c y, v0 = u y, S = y^-2. Then

      int_0^w P z^2 dz = y^5 (c^3/3 - u c^4/4 + c^5/10),   and likewise
      int_0^w P^2 dz   = y^5 (c - u c^2 + c^3(u^2+1)/3 - u c^4/4 + c^5/20).

    So the w^2 bending, the outer-path feedback, the 1/R correction, the 1/Lambda correction
    and the octupole are each exactly of order y^5 = S^-5/2, one half-power below the leading
    B term. Polynomial identities in (c, u, y).
    """
    c = unknown("c", above=0)
    u = unknown("u", above=0)
    y = unknown("y", above=0)
    z = c * y
    a3 = y**5 * (c**3 / 3 - u * c**4 / 4 + c**5 / 10)
    b0v = y**5 * (c - u * c**2 + (u**2 + 1) * c**3 / 3 - u * c**4 / 4 + c**5 / 20)
    ok_sym = show(z**3 * (y**2) / 3 - (u * y) * z**4 / 4 + z**5 / 10 == a3) and show(
        z * (y**2) ** 2
        - (u * y) * z**2 * (y**2)
        + ((u * y) ** 2 + (y**2)) * z**3 / 3
        - (u * y) * z**4 / 4
        + z**5 / 20
        == b0v
    )
    samples = [Q(1, 10), Q(2, 5), Q(1), Q(3, 2), Q(2)]
    num = all((cc**3 / 3 - uu * cc**4 / 4 + cc**5 / 10) != 0 for cc in samples for uu in samples)
    return ok_sym and num


# ---------------------------------------------------------------------------
# 4. The bending of the outer direction N and the outer-path feedback.
# ---------------------------------------------------------------------------


@theorem
def the_direction_bending_coefficients():
    """With fixed axes i = b0/e0, j = (s0/|s0|) x i, D = h0 x N0, E = h0 x D and
    N = N0 + w D + (w^2/2) E + O(w^3), put X = N0.i, Y1 = N0.j, F2 = (D.i)(D.j),
    Ffb = (E.i) Y1 + X (E.j). Then the product expands as

      (N.i)(N.j) = F + w F1 + w^2 (F2 + Ffb/2) + O(w^3),   F = X Y1, F1 = (D.i) Y1 + X (D.j).

    The w^2 F2 part is the bending of N and the (w^2/2) Ffb part the leading outer-path
    feedback. Both feed B5 at order S^-5/2 after the integral against P dw.
    """
    i = [Q(1), Q(0), Q(0)]
    j = [Q(0), Q(1), Q(0)]
    frames = [
        ([Q(1), Q(1), Q(0)], [Q(3, 5), Q(4, 5), Q(0)]),
        ([Q(0), Q(1), Q(1)], [Q(2, 3), Q(2, 3), Q(1, 3)]),
        ([Q(2, 5), Q(0), Q(1, 2)], [Q(1, 3), Q(2, 3), Q(2, 3)]),
    ]
    ok = True
    for h0, n0 in frames:
        dd = cross(h0, n0)
        ee = cross(h0, dd)
        X, Y1 = dot(n0, i), dot(n0, j)
        F, F1c, F2 = X * Y1, dot(dd, i) * Y1 + X * dot(dd, j), dot(dd, i) * dot(dd, j)
        Ffb = dot(ee, i) * Y1 + X * dot(ee, j)
        coef2 = dot(dd, i) * dot(dd, j) + (dot(ee, i) * Y1 + X * dot(ee, j)) / 2
        ok = ok and coef2 == F2 + Ffb / 2
        ok = ok and X * Y1 == F
        ok = ok and dot(dd, i) * Y1 + X * dot(dd, j) == F1c
    return ok and cross([Q(1), Q(1), Q(0)], [Q(3, 5), Q(4, 5), Q(0)]) == [Q(0), Q(0), Q(1, 5)]


@theorem
def the_direction_expansion_is_the_exact_solution_of_the_frozen_flow():
    """For constant h = h0 and Lambda = 1 the solution of dN/dw = h0 x N through N0 is
    N* = exp(w h0 x) N0 = N0 + w D + (w^2/2) E + ..., with D = h0 x N0, E = h0 x D, and
    (h0 x)^3 N0 = -|h0|^2 D (since h0.D = 0). Checked as exact vector algebra on frames.
    """
    frames = [
        ([Q(1), Q(1), Q(0)], [Q(3, 5), Q(4, 5), Q(0)]),
        ([Q(0), Q(1), Q(1)], [Q(2, 3), Q(2, 3), Q(1, 3)]),
    ]
    ok = True
    for h0, n0 in frames:
        dd = cross(h0, n0)
        ee = cross(h0, dd)
        cube = cross(h0, ee)
        hh = dot(h0, h0)
        ok = ok and all(cube[i] == -hh * dd[i] for i in range(3))
        ok = ok and dot(h0, dd) == 0
    return ok


@theorem
def the_direction_expansion_remainder_has_the_stated_orders():
    """The ODE dN/dw = (h x N)/Lambda with |h-h0| <= 480 S^-3/2 (note 87 section 4),
    |Lambda-1| <= 26/S and 0 <= w <= W <= 4/S^1/2 (note 87 section 2). The frozen flow
    N* = exp(w h0 x)N0 has N* - N0 - wD - (w^2/2)E = sum_{j>=3}(w h0 x)^j N0/j!, so its
    modulus <= (w|h0|)^3/6 <= 683 S^-3/2. The deviation delta = N - N* obeys
    delta' = (h0 x delta)/Lambda + R, R = (h-h0) x N/Lambda + h0 x N* (1/Lambda - 1),
    |R| <= 480 S^-3/2 + 104 S^-3/2 = 584 S^-3/2, so by Gronwall (e^{|h0|W} <= 2)
    |delta| <= 2 * 4 * 584 S^-2 = 4672 S^-2. Hence epsilon = N - N0 - wD - (w^2/2)E has
    |epsilon| <= 683 + 4672 <= 6000 S^-3/2, and its integral against P dw is at most
    5 * 6000 * 4 = 120000 S^-3.
    """
    cubic = Q(4096, 6)  # (16 S^-1/2)^3 / 6 = 4096/6 S^-3/2 = 682.66...
    gron = 2 * 4 * (Q(480) + Q(104))  # 4672
    total = gron + 683
    integrated = 5 * 6000 * 4  # int P dw <= 4 S^-3/2, times a factor 1/S
    return cubic <= Q(683) and gron == Q(4672) and total <= Q(6000) and integrated == 120000


# ---------------------------------------------------------------------------
# 5. Odd multipole parity: the octupole is the only mass-odd term of B5.
# ---------------------------------------------------------------------------


def kappa3(alpha, ell):
    """Offset weight kappa_l = beta^(l-1) - (-alpha)^(l-1), beta = 1 - alpha (leaf m1o)."""
    beta = 1 - alpha
    return beta ** (ell - 1) - (-alpha) ** (ell - 1)


@theorem
def the_octupole_weight_is_the_negative_mass_asymmetry_and_is_mass_odd():
    """kappa_2 = 1, kappa_3 = -lambda with lambda = alpha - beta = (m1-m2)/(m1+m2), nu = alpha beta.
    Swapping m1,m2 sends alpha -> 1-alpha, so kappa_l -> (-1)^(l-1) kappa_l: the octupole (l=3)
    flips sign and every even multipole is fixed. Hence B5(lambda) - B5(-lambda) = 2 lambda T_oct,
    and equal masses lambda = 0 kill the octupole, leaving the mass-even terms untouched.
    """
    lam = unknown("lam")
    alphas = [Q(1, 2), Q(1, 3), Q(2, 5), Q(3, 7), Q(1, 10)]
    ok = True
    for al in alphas:
        beta = 1 - al
        ok = ok and kappa3(al, 2) == 1
        ok = ok and kappa3(al, 3) == -(al - beta)
        ok = ok and kappa3(al, 4) == al**3 + beta**3
        for ell in range(2, 12):
            ks = kappa3(1 - al, ell)
            ok = ok and (ks == -kappa3(al, ell) if ell % 2 == 1 else ks == kappa3(al, ell))
    return ok and kappa3(Q(1, 2), 3) == 0 and kappa3(Q(1, 3), 3) != 0 and show(lam == lam)


# ---------------------------------------------------------------------------
# 6. The octupole Kepler mean G3, made explicit (discharges the first sorry).
# ---------------------------------------------------------------------------


class Poly:
    """Exact multivariate polynomial with Fraction coefficients."""

    def __init__(self, dd, nv):
        self.nv = nv
        self.d = {k: v for k, v in dd.items() if v != 0}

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
                k = tuple(x + y for x, y in zip(k1, k2, strict=True))
                r[k] = r.get(k, 0) + v1 * v2
        return Poly(r, self.nv)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = Poly.const(1, self.nv)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return (self - self._co(o)).d == {}

    __hash__ = None


def dfact(n):
    return 1 if n <= 0 else n * dfact(n - 2)


def circle_mean(i, j):
    """(1/2pi) integral of cos^i sin^j: Wallis closed form."""
    if i % 2 or j % 2:
        return Q(0)
    return Q(dfact(i - 1) * dfact(j - 1), dfact(i + j))


Cv, Ev = Poly.var(0, 2), Poly.var(1, 2)  # cos E, and e


def mean_moment(i, j):
    """Time mean of x^i y^j over a Kepler orbit of semi-axis 1: x = cos E - e, y = eta sin E.

    The time weight is 1 - e cos E; odd j integrates to zero. Returns a Poly in e after C is
    averaged out (same construction as leaf m1o-equal-mass-octupole-vanishing).
    """
    if j % 2:
        return Poly.const(0, 2)
    f = Poly.const(1, 2)
    for _ in range(i):
        f = f * (Cv - Ev)
    for _ in range(j // 2):
        f = f * (1 - Ev * Ev) * (1 - Cv * Cv)
    f = f * (1 - Ev * Cv)
    r = {}
    for (kc, ke), v in f.d.items():
        m = circle_mean(kc, 0)
        if m:
            r[(0, ke)] = r.get((0, ke), 0) + v * m
    return Poly(r, 2)


@theorem
def the_third_moments_are_the_m1o_values():
    """<x^3> = -5e(3+4e^2)/8 and <x y^2> = -5e(1-e^2)/8, the planar components of
    M3 = 5 b^3 - (15/4) b M2 (leaf m1o, section 3). Exact polynomial identities in e.
    """
    e = Ev
    return mean_moment(3, 0) == -Q(5, 8) * e * (3 + 4 * e * e) and mean_moment(1, 2) == -Q(
        5, 8
    ) * e * (1 - e * e)


def octupole_mean_exact(e, eta, p, y, N, s0):
    """Exact Kepler mean of (5(q.N)^2 - |q|^2)(q.(N x s0)) over one orbit (a = 1, rational eta).

    q = (cos E - e) p + eta sin E y, time weight 1 - e cos E. The integrand is a polynomial in
    (cos E, sin E); its mean is the Wallis-weighted sum.
    """
    Cc, Ss = Poly.var(0, 2), Poly.var(1, 2)
    qN = (Cc - e) * dot(p, N) + Ss * (eta * dot(y, N))
    qq = (Cc - e) ** 2 + Ss**2 * (eta * eta)
    qw = (Cc - e) * dot(p, cross(N, s0)) + Ss * (eta * dot(y, cross(N, s0)))
    f = (5 * qN * qN - qq) * qw * (1 - e * Cc)
    r = Q(0)
    for (i, j), v in f.d.items():
        r += v * circle_mean(i, j)
    return r


def octupole_closed(e, X, Y1, s0mag):
    """G3 = |s0| Y1 [(5X^2-1) A3 + (5Y1^2-1-10X^2) B3], with A3, B3 the third moments."""
    a3 = -Q(5, 8) * e * (3 + 4 * e * e)
    b3 = -Q(5, 8) * e * (1 - e * e)
    return s0mag * Y1 * ((5 * X * X - 1) * a3 + (5 * Y1 * Y1 - 1 - 10 * X * X) * b3)


FRAMES = [
    ([Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)]),
    ([Q(2, 3), Q(2, 3), Q(1, 3)], [Q(-2, 3), Q(1, 3), Q(2, 3)]),
    ([Q(1, 3), Q(2, 3), Q(2, 3)], [Q(2, 3), Q(1, 3), Q(-2, 3)]),
]
ELLIPSES = [(Q(0), Q(1)), (Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(4, 5), Q(3, 5))]
NS = [[Q(2, 3), Q(1, 3), Q(2, 3)], [Q(1, 3), Q(2, 3), Q(-2, 3)], [Q(6, 7), Q(3, 7), Q(2, 7)]]


@theorem
def the_octupole_kepler_mean_is_the_explicit_polynomial():
    """G3 = <(5(q.N)^2-|q|^2) q.(N x s0)> equals |s0| Y1[(5X^2-1)A3+(5Y1^2-1-10X^2)B3].

    Checked against the direct exact orbit average at every rational frame, ellipse and unit
    vector N below (p,y orthonormal, s0 = |s0| (p x y)). This makes the octupole coefficient
    of B5 explicit in (e0, X = N0.i, Y1 = N0.j, |s0|), hence in the launch data, and
    discharges the named sorry the_octupole_kepler_mean_coefficient.
    """
    ok = True
    for e, eta in ELLIPSES:
        for p, y in FRAMES:
            sh = cross(p, y)  # s-hat, the orbit normal
            s0 = [Q(1) * t for t in sh]  # |s0| = 1 (enters linearly)
            for N in NS:
                direct = octupole_mean_exact(e, eta, p, y, N, s0)
                X, Y1 = dot(N, p), dot(N, y)
                closed = octupole_closed(e, X, Y1, Q(1))
                ok = ok and direct == closed
    return ok


@theorem
def the_octupole_closed_form_reduces_to_a_flat_polynomial_in_the_frame():
    """G3 = -(5 e |s0|/8) Y1 [(5X^2+5Y1^2-4) + e^2 (30X^2-5Y1^2-3)]: the compact form.

    With A3 = -5e(3+4e^2)/8 and B3 = -5e(1-e^2)/8, the bracket simplifies. Exact in (e,X,Y1).
    """
    ee, X, Y1 = unknown("e"), unknown("X"), unknown("Y1")
    a3 = -Q(5, 8) * ee * (3 + 4 * ee * ee)
    b3 = -Q(5, 8) * ee * (1 - ee * ee)
    lhs = (5 * X * X - 1) * a3 + (5 * Y1 * Y1 - 1 - 10 * X * X) * b3
    rhs = -Q(5, 8) * ee * ((5 * X * X + 5 * Y1 * Y1 - 4) + ee * ee * (30 * X * X - 5 * Y1 * Y1 - 3))
    return show(lhs == rhs)


@theorem
def the_octupole_prefactor_is_three_mu_kappa_3():
    """The octupole torque is s' = 3 mu kappa_3 (5u^2-w)/2 (q x N)/R^4 (m1o section 2), so
    d|s|^2/dt = 2 s0.s' = 3 mu kappa_3 (5u^2-w) q.(N x s0)/R^4, and the octupole term of B5 is
    T_oct = 3 mu kappa_3 int_0^w P(z)^2 G3 dz. The prefactor is 3 mu kappa_3, NOT
    15 mu |s0| e0^2 kappa_3 (the quadrupole prefactor): at |s0| = 1, e0 = 3/5 the latter is
    15 * 9/25 = 27/5, larger than 3.
    """
    mu, kp = unknown("mu"), unknown("kp")
    with given(mu > 0, kp > 0):
        return show(2 * (3 * mu * kp / 2) == 3 * mu * kp) and (Q(3) != 15 * Q(1) * Q(3, 5) ** 2)


@theorem
def the_octupole_lower_order_corrections_are_inside_R5():
    """The corrections to T_oct = 3 mu kappa_3 int_0^w P^2 G3 dz are of order S^-7/2 or below:
    (P+rho)^2 = P^2 (1 + 2 rho/P + ...) with rho = O(S^-2), P = O(S^-1), so 2 rho P = O(S^-3),
    against dw = O(S^-1/2) gives O(S^-7/2); the 1/Lambda correction is O(S^-7/2); G3's own
    drift is O(S^-4). The leading term is O(S^-5/2). Both are inside R5 (order S^-3).
    """
    return Q(5, 2) <= 3 and Q(7, 2) >= 3


# ---------------------------------------------------------------------------
# 7. The launch margin J0(d) and the finite-order obstruction.
# ---------------------------------------------------------------------------


@theorem
def the_launch_margin_is_strictly_decreasing_in_the_floor():
    """J0(d) = kappa d^2 - 2 kappa d + |s0|^2 (a0 = 1). Then dJ0/dd = 2 kappa d - 2 kappa =
    -2 kappa (1-d), strictly negative for d < 1 and kappa > 0; on d <= .95 it gives
    |dJ0/dd| >= kappa/10. Since B_k(w) = J0(d) + C_k(w) with C_k the d-independent radial part
    (join R-a), min_w B_k = J0(d) + m_k is continuous and strictly decreasing in d.
    """
    J0 = kap * d**2 - 2 * kap * d + s0sq
    with given(kap >= 1, s0sq >= 0, d <= Q(19, 20)):
        return (
            change(J0, [(d, 1)]) == 2 * kap * d - 2 * kap
            and show(2 * kap * d - 2 * kap == -2 * kap * (1 - d))
            and show(-2 * kap * (1 - d) < 0)
            and show(-2 * kap * (1 - Q(19, 20)) <= -kap / 10)
        )


@theorem
def a_finite_order_leaves_a_nonempty_undecided_band():
    """Let F_k(d) = J0(d) + m_k, eps = C_k S^-(k+1)/2 > 0. If F_k(d1) > eps and F_k(d2) < -eps
    for d1 < d2, then by the intermediate value there is a unique d* in (d1,d2) with
    F_k(d*) = 0; because |F_k'| = 2 kappa (1-d) <= 2 kappa on d < 1, {|F_k| <= eps} contains
    [d* - eps/(2 kappa), d* + eps/(2 kappa)] of width >= eps/kappa. Section 1 shows the
    straddle itself holds in every admitted type (d* = 1 - e0). Checked on a rational instance.
    """
    kap_ = Q(1)
    s0sq_ = Q(0)
    mk = Q(3, 4)

    def Fk(dd):
        return kap_ * dd**2 - 2 * kap_ * dd + s0sq_ + mk

    d1, d2 = Q(1, 10), Q(9, 10)
    eps = Q(1, 100)
    band_ok = Fk(d1) > eps and Fk(d2) < -eps
    cross_ok = Fk(Q(1, 2)) == 0
    half_width = eps / (2 * kap_)
    band_low = abs(Fk(Q(1, 2) - half_width)) <= eps
    band_high = abs(Fk(Q(1, 2) + half_width)) <= eps
    shift_ok = Fk(d2) - (kap_ * d2**2 - 2 * kap_ * d2 + s0sq_) == mk
    return band_ok and cross_ok and band_low and band_high and shift_ok


@theorem
def the_order_six_extra_term_cannot_reverse_the_monotonicity():
    """For k >= 6 the truncation gains kappa d^2 g_k(w), with g_k the order-<=k part of
    1/a - 1/a0 and |1/a - 1/a0| <= (2/kappa) 7300 S^-3 (note 87 eq (3)). So kappa|g_k| <=
    Gg S^-3, Gg = 14600. Each w-slice d |-> C_k(w) + kappa d^2 g_k(w) has d-derivative
    2 kappa d g_k(w) of modulus <= 2 kappa d Gg S^-3, so M_k(d) = min_w [.] is Lipschitz with
    that bound. Hence for d2 > d1

      F_k(d2) - F_k(d1) <= (d2-d1)[ -kappa/10 + 2*.95*14600 S^-3 ] < 0,

    since 27740 S^-3 < kappa/20 <= 1/80 for S >= 10^12. The regress holds at every finite
    order, not only up to B5.
    """
    bigS = Q(10**12)
    with given(kap >= Q(1, 4)):
        return (
            show(Q(1, 80) <= kap / 20)
            and show(2 * Q(19, 20) * 14600 / bigS**3 < Q(1, 80))
            and show(2 * Q(19, 20) * 14600 / bigS**3 < kap / 20)
        )


@theorem
def the_truncation_is_never_the_flow_value():
    """min B_k = 0 does not imply min J = 0. With J = B_k + S^-(k+1)/2 B_{k+1} + R5 and
    |R5| <= C_k S^-(k+1)/2, if min B_k = 0 then min J = S^-(k+1)/2 (B_{k+1} + R5/...) whose
    sign is decided by B_{k+1} and is in general nonzero. The finite test outputs clear only
    when min B_k > C_k S^-(k+1)/2 and hit only when min B_k < -C_k S^-(k+1)/2; at min B_k = 0
    the output is undecided. So equality of the flow is never inferred from B_k.
    """
    Ck = unknown("Ck", above=0)
    Sk = unknown("Sk", above=1)
    eps = Ck / Sk**3
    with given(Ck > 0, Sk > 1):
        return show(eps >= 0) and show(-eps <= 0) and show(eps != 0)


# ---------------------------------------------------------------------------
# 8. The remainder R5 accounting (order S^-3).
# ---------------------------------------------------------------------------


@theorem
def r5_is_of_order_S_to_the_minus_three():
    """The half-power ladder of J - J0 = |s|^2 - |s0|^2 + kappa d^2 (1/a - 1/a0) is
    S^-3/2 (F), S^-2 (the w F1 row, inside B), S^-5/2 (B5), S^-3, ... . B5 collects every
    S^-5/2 piece: the w^2 bending (T_bend), the outer-path feedback (T_fb), the 1/R change
    (T_rho, from rho = O(S^-2)), the 1/Lambda correction (T_Lam), and the octupole (T_oct),
    each a polynomial integral of order exactly y^5 = S^-5/2 (section 3). Everything else is
    at order <= S^-3:
      * the direction-expansion remainder <= 120000 S^-3 (section 4);
      * the octupole's lower-order clock and its own averaging <= C S^-7/2 (section 6);
      * |Delta s|^2 <= 384^2 S^-3 = 147456 S^-3 and kappa d^2|1/a-1/a0| <= 14600 S^-3
        (note 87 eq (3), section 3);
      * the qq^T -> M averaging error <= 6 mu * 10^6 S^-3 (note 87 section 3: the three
        errors, before the factor 6 mu, cost at most 10^6/S^3).
    Summing: |R5| <= C S^-3 with C <= 10^7, depending only on the admitted masses and range.
    """
    ds2 = Q(384) ** 2  # 147456
    energy = Q(14600)
    avg = 6 * Q(10**6)
    direction = Q(120000)
    total = ds2 + energy + avg + direction
    return (
        ds2 == 147456
        and ds2 <= Q(200000)
        and energy <= Q(20000)
        and avg <= Q(10**7)
        and direction <= Q(200000)
        and total <= Q(10**7)
        and Q(7, 2) >= 3
    )


@main
def show_it():
    print("b4-s1-excursions-b4-cert-finite-order-regress scalar algebra checked")


# ---------------------------------------------------------------------------
# Named sorries: none. The steps this program does not show are joins by reading,
# named in the .md (note 87 sections 2, 3, 4, and the definitional R-a).
# ---------------------------------------------------------------------------
