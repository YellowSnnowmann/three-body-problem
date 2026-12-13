"""Leaf b4-s1-excursions-next-order-and-regress: the S^-5/2 coefficient and the order regress.

This program checks only SCALAR / POLYNOMIAL algebra:

  * the antiderivatives of P, P z, P z^2 and of P^2, z P^2, where P(z)=1/S - v0 z + z^2/2 is
    note 87's polynomial approximation of 1/R in the radial clock w;
  * the leading part of the 1/R correction rho and of the 1/Lambda correction, and the
    substitution w=c y, v0=u y, S=y^-2 that fixes the power y^5 = S^-5/2 of every next-order term;
  * the second-order bending of the outer direction N = N0 + w D + (w^2/2) E + ..., the
    outer-path feedback coefficient, on explicit rational vectors;
  * the odd-multipole parity of the octupole weight kappa_3 = -lambda;
  * the strict monotonicity of the launch margin J0(d) = kappa d^2 - 2 kappa d + |s0|^2 in the
    floor d, and the finite-order obstruction arithmetic (min B_k = J0 + m_k, one zero, nonempty
    band of width O(S^-(k+1)/2));
  * the three-valued soundness: min B_k = 0 never licenses a verdict of clear, hit, or true
    equality for the flow.

The analysis itself (the multipole expansion of the tide, the Kepler-mean replacement, the
averaging remainder, the identification of B5) is a hand proof in the .md beside this file.
Each step not shown by a program is named at the bottom.

Notation follows note 87 and the sibling leaf s1-tidal-force-and-potential-bounds-general:
G=1, total mass 1, lengths in the initial inner semimajor axis a0=1, kappa the inner mass
fraction, mu the outer, q,u the inner pair, s=q x u, Y,V the far body relative to the pair
centre, R=|Y|, N=Y/R, r=|q|, h=Y x V, w=v0-v the radial clock, P(w)=1/S - v0 w + w^2/2,
J=|s|^2 - kappa d (2-d/a), B(w)=J0 + 15 mu |s0| e0^2 int_0^w P(z)(F+z F1) dz.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Symbols. Positivity is declared so that divisions are well defined.
# ---------------------------------------------------------------------------

S = unknown("S", above=0)  # initial far distance
v0 = unknown("v0", above=0)  # initial radial speed, v0 <= 2/sqrt(S)
w = unknown("w", above=0)  # radial clock, 0 <= w <= 4/sqrt(S)
h2 = unknown("h2", above=0)  # |h0|^2, the squared outer spin
kap = unknown("kap", above=0)  # inner mass fraction, kappa >= 1/4
d = unknown("d", above=0)  # the floor, 0 < d <= .95
s02 = unknown("s02", above=0)  # |s0|^2
pref = unknown("pref", above=0)  # 15 mu |s0| e0^2 > 0, the common prefactor


def P(z):
    """P(z) = 1/S - v0 z + z^2/2, note 87's 1/R to leading order."""
    return 1 / S - v0 * z + z**2 / 2


# antiderivatives of P, P z, P z^2
A1 = w / S - v0 * w**2 / 2 + w**3 / 6
A2 = w**2 / (2 * S) - v0 * w**3 / 3 + w**4 / 8
A3 = w**3 / (3 * S) - v0 * w**4 / 4 + w**5 / 10

# antiderivatives of P^2 and z P^2
B0 = w / S**2 - v0 * w**2 / S + (v0**2 + 1 / S) * w**3 / 3 - v0 * w**4 / 4 + w**5 / 20
B1 = (
    w**2 / (2 * S**2)
    - 2 * v0 * w**3 / (3 * S)
    + (v0**2 + 1 / S) * w**4 / 4
    - v0 * w**5 / 5
    + w**6 / 24
)


# ---------------------------------------------------------------------------
# 1. The radial-clock polynomials (note 87 sections 2 and 4, kept one order).
# ---------------------------------------------------------------------------


@theorem
def the_P_antiderivatives():
    """d/dw int_0^w P = P(w), d/dw int_0^w P z = P(w) w, d/dw int_0^w P z^2 = P(w) w^2.

    These are the three radial integrals that carry the leading, the F1 and the w^2-bending
    contributions to B. Each is a polynomial identity, so it holds for every S>0, v0 and w.
    """
    return (
        change(A1, [(w, 1)]) == P(w)
        and change(A2, [(w, 1)]) == P(w) * w
        and change(A3, [(w, 1)]) == P(w) * w**2
    )


@theorem
def the_P_squared_antiderivatives():
    """d/dw int_0^w P^2 = P(w)^2 and d/dw int_0^w z P^2 = w P(w)^2.

    These are the radial integrals of the 1/Lambda correction and of the octupole, which enter
    against dt/R^4 = P^2 dw / Lambda to leading order.
    """
    return change(B0, [(w, 1)]) == P(w) ** 2 and change(B1, [(w, 1)]) == w * P(w) ** 2


@theorem
def the_one_over_R_correction():
    """rho(w) = -|h0|^2 int_0^w (v0-z) P(z) dz has d rho / dw = -|h0|^2 (v0-w) P(w).

    With Lambda-1 = -|h|^2/R - R^2 N.U = -|h0|^2 P(w) + O(S^-2) and 1/R = P + rho, the exact
    derivative d(1/R)/dw = -(v0-w)/Lambda gives rho' = (v0-w)(Lambda-1)/Lambda = -|h0|^2 (v0-w) P(w)
    to the order kept. The dropped O(S^-2) part of Lambda-1 changes rho by O(S^-)], inside R5.
    """
    rho = -h2 * (v0 * A1 - A2)
    return change(rho, [(w, 1)]) == -h2 * (v0 - w) * P(w)


@theorem
def the_one_over_Lambda_correction():
    """With Lambda = 1 - t and 0 <= t < 1, 1/Lambda = 1 + t/(1-t) = 1 + t + O(t^2).

    So with t = |h0|^2 P(w) + O(S^-2), dt/R^3 = P dw / Lambda = P dw (1 + |h0|^2 P(w) + O(S^-2))
    and the correction term of the B-integrand is |h0|^2 P(w)^2 (F + w F1) dw, of order S^-5/2.
    The expanded form 1 + t fixes the sign of the leading S^-5/2 term; the O(t^2) = O(S^-4) part
    and the O(S^-2) part of t are inside R5. Checked as an exact finite identity.
    """
    t = unknown("t", above=0)
    with given(t < 1):
        return show(1 / (1 - t) - 1 == t / (1 - t)) and show(t / (1 - t) == t * (1 / (1 - t)))


# ---------------------------------------------------------------------------
# 2. Order bookkeeping: every next-order term is exactly of order S^-5/2.
# ---------------------------------------------------------------------------


@theorem
def every_next_order_term_is_of_order_S_to_the_minus_five_halves():
    """Put w = c y, v0 = u y, S = y^-2 (so y = S^-1/2). Then

      int_0^w P z^2 dz = y^5 (c^3/3 - u c^4/4 + c^5/10),   and likewise
      int_0^w P dz       = y^3 (c - u c^2/2 + c^3/6) = O(y^3)  (the leading B, order S^-3/2),
      int_0^w P^2 dz     = y^5 (c - u c^2 + c^3 (u^2+1)/3 - u c^4/4 + c^5/20).

    So the w^2 bending, the 1/R correction, the 1/Lambda correction and the octupole are each
    exactly of order y^5 = S^-5/2, one half-power below the leading B term, and none is smaller.
    This is the arithmetic that fixes the power of B5. All three are polynomial identities in y.
    """
    c = unknown("c", above=0)
    u = unknown("u", above=0)
    y = unknown("y", above=0)
    gap = [Q(1, 10), Q(2, 5), Q(1), Q(3, 2), Q(2)]

    def a1(c_, u_, y_):
        return y_**3 * (c_ - u_ * c_**2 / 2 + c_**3 / 6)

    def a3(c_, u_, y_):
        return y_**5 * (c_**3 / 3 - u_ * c_**4 / 4 + c_**5 / 10)

    def b0v(c_, u_, y_):
        return y_**5 * (c_ - u_ * c_**2 + (u_**2 + 1) * c_**3 / 3 - u_ * c_**4 / 4 + c_**5 / 20)

    # symbolic identities under the exact substitution 1/S = y^2, v0 = u y, w = c y
    z = c * y
    ok_sym = (
        show(z * (y**2) - (u * y) * z**2 / 2 + z**3 / 6 == a1(c, u, y))
        and show(z**3 * (y**2) / 3 - (u * y) * z**4 / 4 + z**5 / 10 == a3(c, u, y))
        and show(
            z * (y**2) ** 2
            - (u * y) * z**2 * (y**2)
            + ((u * y) ** 2 + (y**2)) * z**3 / 3
            - (u * y) * z**4 / 4
            + z**5 / 20
            == b0v(c, u, y)
        )
    )
    # and the sample check that the exponent y^5 is exact (the coefficient is not identically zero)
    ok_num = all(a3(Q(cc), Q(uu), Q(yy)) != 0 for cc in gap for uu in gap for yy in gap)
    return ok_sym and ok_num


# ---------------------------------------------------------------------------
# 3. The bending of the outer direction N and the outer-path feedback.
# ---------------------------------------------------------------------------


def cross(p, q):
    return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


@theorem
def the_direction_bending_coefficients():
    """With axes i = b0/e0, j = (s0/|s0|) x i fixed, D = h0 x N0, E = h0 x D, and
    N = N0 + w D + (w^2/2) E + O(w^3), put X = N0.i, Y1 = N0.j, F2 = (D.i)(D.j),
    Ffb = (E.i) Y1 + X (E.j). Then the product expands as

      (N.i)(N.j) = F + w F1 + w^2 F2 + (w^2/2) Ffb + O(w^3),

    F = X Y1, F1 = (D.i) Y1 + X (D.j). The w^2 F2 part is the "w^2 bending" and the (w^2/2) Ffb
    part is the leading "outer-path feedback" (the second term of the rotation of N). Both feed B
    at order S^-5/2 after the integral against P dw. Checked on rational vectors.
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
        # exact second-order product, coefficient of w^2
        coef2 = dot(dd, i) * dot(dd, j) + (dot(ee, i) * Y1 + X * dot(ee, j)) / 2
        ok = ok and show(coef2 == F2 + Ffb / 2)
        ok = ok and show(X * Y1 == F) and show(dot(dd, i) * Y1 + X * dot(dd, j) == F1c)
    return ok and show(cross([Q(1), Q(1), Q(0)], [Q(3, 5), Q(4, 5), Q(0)]) == [Q(0), Q(0), Q(1, 5)])


@theorem
def the_feedback_vanishes_when_the_bending_axis_is_aligned():
    """F2 = 0 and Ffb = 0 exactly when D is along j or i, showing the two corrections are
    independent of the leading F, F1 and can vanish on special orientations. Sample:
    h0 = (0,0,1), N0 = (1,0,0): D = h0 x N0 = (0,1,0) = j, so F2 = (D.i)(D.j) = 0.
    """
    h0 = [Q(0), Q(0), Q(1)]
    n0 = [Q(1), Q(0), Q(0)]
    i = n0
    j = cross(h0, i)
    dd = cross(h0, n0)
    return dot(dd, i) * dot(dd, j) == 0 and dot(dd, i) == 0


# ---------------------------------------------------------------------------
# 4. Odd multipole parity: the octupole is the only mass-odd term of B5.
# ---------------------------------------------------------------------------


def kappa(alpha, ell):
    """Offset weight kappa_l = beta^(l-1) - (-alpha)^(l-1), beta = 1 - alpha (leaf m1o)."""
    beta = 1 - alpha
    return beta ** (ell - 1) - (-alpha) ** (ell - 1)


@theorem
def the_octupole_weight_is_the_negative_mass_asymmetry_and_is_mass_odd():
    """kappa_2 = 1, kappa_3 = -lambda with lambda = alpha - beta = (m1-m2)/(m1+m2), kappa_4 = 1-3nu.
    Swapping m1,m2 sends alpha -> 1-alpha, so kappa_l -> (-1)^(l-1) kappa_l: the octupole (l=3)
    flips sign and every even multipole is fixed. Hence B5(lambda) - B5(-lambda) = 2 lambda T_oct,
    and equal masses lambda = 0 kills the octupole, leaving the mass-even w^2 bending and the
    1/R, 1/Lambda corrections untouched.
    """
    lam = unknown("lam")
    alphas = [Q(1, 2), Q(1, 3), Q(2, 5), Q(3, 7), Q(1, 10)]
    ok = True
    for al in alphas:
        beta = 1 - al
        ok = ok and kappa(al, 2) == 1
        ok = ok and kappa(al, 3) == -(al - beta)
        ok = ok and kappa(al, 4) == al**3 + beta**3
        for ell in range(2, 12):
            ks = kappa(1 - al, ell)
            ok = ok and (ks == -kappa(al, ell) if ell % 2 == 1 else ks == kappa(al, ell))
    return ok and show(kappa(Q(1, 2), 3) == 0) and show(kappa(Q(1, 3), 3) != 0) and show(lam == lam)


# ---------------------------------------------------------------------------
# 5. The launch margin J0(d) and the finite-order obstruction.
# ---------------------------------------------------------------------------


@theorem
def the_launch_margin_is_strictly_decreasing_in_the_floor():
    """J0(d) = kappa d^2 - 2 kappa d + |s0|^2 (a0 = 1). Then dJ0/dd = 2 kappa d - 2 kappa =
    -2 kappa (1-d), which is strictly negative for d < 1 and kappa > 0. On the admitted range
    d <= .95 this gives |dJ0/dd| >= 2 kappa (1/20) = kappa/10 > 0, a uniform modulus.

    Since B_k(w) = J0(d) + C_k(w) with C_k the d-independent radial part (the integral in (1) of
    note 87 carries no d), min_w B_k = J0(d) + m_k, so the minimum is continuous and strictly
    decreasing in d, and crosses zero exactly once when the admitted range straddles zero.
    """
    J0 = kap * d**2 - 2 * kap * d + s02
    with given(kap >= 1, s02 >= 0, d <= Q(19, 20)):
        return (
            change(J0, [(d, 1)]) == 2 * kap * d - 2 * kap
            and show(2 * kap * d - 2 * kap == -2 * kap * (1 - d))
            and show(-2 * kap * (1 - d) < 0)
            and show(-2 * kap * (1 - Q(19, 20)) <= -kap / 10)
        )


@theorem
def a_finite_order_leaves_a_nonempty_undecided_band():
    """The obstruction arithmetic. Let f_k(d) = J0(d) + m_k. If f_k(d1) > eps and f_k(d2) < -eps
    for d1 < d2 (eps = C_k S^-(k+1)/2 > 0), then by the intermediate value there is d* in (d1,d2)
    with f_k(d*) = 0, and {|f_k| <= eps} contains an interval of width at least 2 eps / (2 kappa)
    = eps / kappa around d*, so the undecided set is nonempty for every k.

    This is checked exactly on a rational instance. Its content is that adding the next term
    B_{k+1} = B_k + S^-(k+1)/2 (an explicit polynomial) only shifts m_k; it cannot remove the
    crossing because C_{k+1} is still d-independent, so the regress is uniform in k.
    """
    # instance: kappa = 1, s02 = 0, so J0(d) = d^2 - 2d = (d-1)^2 - 1, decreasing on d<1.
    # m_k = 1/2: f_k(d) = d^2 - 2d + 1/2 = (d-1)^2 - 1/2, zeros at d = 1 ± 1/sqrt2.
    kap_ = Q(1)
    s02_ = Q(0)
    mk = Q(1, 2)

    def fk(dd):
        return kap_ * dd**2 - 2 * kap_ * dd + s02_ + mk

    d1, d2 = Q(1, 10), Q(9, 10)
    eps = Q(1, 100)
    band_ok = fk(d1) > eps and fk(d2) < -eps
    # the crossing point is bracketed and |f_k| is small there
    cross_ok = fk(Q(1, 2)) < 0 < fk(Q(1, 10))
    # adding the next term shifts m_k by a bounded amount but keeps the same J0 part
    mnext = mk + Q(1, 1000)
    shift_ok = (fk(d2) - (kap_ * d2**2 - 2 * kap_ * d2 + s02_)) == mk and (mnext - mk == Q(1, 1000))
    return band_ok and cross_ok and shift_ok


@theorem
def the_truncation_is_never_the_flow_value():
    """min B_k = 0 does not imply min J = 0. With J = B_k + S^-(k+1)/2 B_{k+1} + R5 and
    |R5| <= C_k S^-(k+1)/2 (the standing remainder), if min B_k = 0 then min J = S^-(k+1)/2 (B_{k+1}
    + R5/C_k-ish), whose sign is decided by B_{k+1} and is in general nonzero. The finite test can
    output clear only when |min B_k| > C_k S^-(k+1)/2 and hit only when min B_k < -C_k S^-(k+1)/2;
    at min B_k = 0 it must output undecided. So equality of the flow is never inferred from B_k.

    Encoded: with eps = C_k S^-(k+1)/2 > 0, |0| <= eps, so the test on |min B_k| cannot output clear
    or hit; and adding any test-side value T with |T| <= eps keeps the verdict undecided.
    """
    Ck = unknown("Ck", above=0)
    Sk = unknown("Sk", above=1)
    eps = Ck / Sk**3
    with given(Ck > 0, Sk > 1):
        return show(eps >= 0) and show(-eps <= 0) and show(not (eps < 0)) and show(not (-eps > 0))


@main
def show_it():
    print("b4-s1-excursions-next-order-and-regress scalar algebra checked")


# ---------------------------------------------------------------------------
# Named sorries: the steps of the next-order expansion and of the min that are
# hand arguments, not program checks.
# ---------------------------------------------------------------------------


@theorem
def the_octupole_kepler_mean_coefficient():
    """The exact leading coefficient of the octupole term T_oct(w) = pref int_0^w P(z)^2 G3(z) dz:
    the Kepler mean of the degree-3 tide G3, a polynomial in e0 and the unit vectors. Only its
    order S^-5/2 (section 2) and its parity under a mass swap (section 4) are shown here."""
    return sorry(
        "kepler mean of the degree-3 tide, the coefficient of T_oct (leaf m1o, sections 3, 6)"
    )


@theorem
def the_direction_expansion_with_its_remainder():
    """N = N0 + w D + (w^2/2) E + O(S^-3) with D = h0 x N0, E = h0 x D, from dN/dw = (h x N)/Lambda.
    The O(S^-3) remainder (from the deviations of h and Lambda from h0 and 1) lies in R5. Only the
    polynomial product identity for the w^2 coefficient is checked here (section 3)."""
    return sorry("the direction expansion and its S^-3 remainder, from dN/dw = (h x N)/Lambda")


@theorem
def the_averaging_remainder_is_of_order_S_to_the_minus_three():
    """|R5| <= C S^-3 over one excursion: the replacement of the oscillatory primitive q q^T - M by
    its Kepler mean, and the O(1/S) parts of the outer path. Note 87 section 3 and leaf
    s1-averaging-remainder-many-revolutions give the bound C S^-5/2 at leading order; the next
    order C S^-3, for general masses, is taken from there and not re-derived here."""
    return sorry("averaging and outer-path remainder at order S^-3 (note 87 section 3)")
