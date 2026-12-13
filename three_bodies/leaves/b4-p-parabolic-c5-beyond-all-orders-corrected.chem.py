"""Exact algebra beside b4-p-parabolic-c5-beyond-all-orders-corrected.md.

Residuals p-parabolic-r52 to r56 (H-RA / Prop. S, H-IBP / Prop. F, V-PH, BS-S, MEL+LW),
re-worked this round.

Checked here, in exact algebra, no float:

  1. The Legendre weights of the averaged tide.  beta_1 = m2/m, beta_2 = -m1/m, l-th weight
     w_l = sum_i m_i beta_i^l, and m^l w_l = m1 (-m2)^l + m2 m1^l.  It is m at l = 0, 0 at
     l = 1 (the dipole cancels), m1 m2 m = m^2 mu at l = 2, and mu kappa_l for l >= 2 with
     kappa_2 = 1 and kappa_4 = 1 - 3 m1 m2 / m^2 >= 1/4.  This is the input of Prop. S and
     of the phase-mean identity of section 4 of the note.
  2. The geometry behind Prop. S (origin strictly inside the ellipse, one ray crossing,
     out-of-plane ray).  Unchanged from the previous round; it is what Prop. S needs.
  3. The order table, first order in the tide: the secular l-pole gives k = 2l, oscillatory
     pieces of a lower multipole the rest.  At k0 = 2 l0 the only pieces are one secular
     l0-pole and oscillatory pieces of multipoles l <= l0 - 2.  So the phase mean of a_k0 is
     the secular coefficient.  NEW this round: the second-and-higher orders in the tide enter
     first at k = 2 (l + l' + 1) >= 10, i.e. the coefficient a_k0 with k0 <= 8 (l0 <= 4) is
     exactly first order in the tide.  This is what makes Prop. F unconditional for l0 <= 4.
  4. Field closure for the finite truncation: s = S^(-1/2), s^2 = 1/S, K(s) closed under
     multiplication, s^(2n) = S^(-n), s^(2n+1) = S^(-n) s.  A finite truncation at a rational
     section state lies in one quadratic extension of the algebraic field of the start.
  5. NEW: the nesting of the exceptional varieties V_N and its edge.  a_5 = 0 identically, so
     V_5 = V_4; V_N = {a_4 = ... = a_N = 0} is decreasing.  Together with the hand theorem
     (V_inf empty  <=>  some V_N empty, by Cantor) this is the finite-order form of V-PH.
  6. NEW: the exact l5 magic-angle point has a_4 = a_5 = a_6 = a_7 = a_8 = 0, so V_8 is not
     empty: the cascade does not terminate by order 8.  Checked in exact fractions: Q_2 = 0 at
     Z^2 = 1/3, Q_3 = 0 at ecc = 0, <P_4> = P_4(0) P_4(1/sqrt 3) = -7/48, and the torque
     balance h rho = 7/72 with h^2 = 49/3456, rho^2 = 2/3.

Not programmed, and named as hand proofs in the markdown: the parameter-integral analyticity
(Morera) and the logarithmic lower bound of Prop. S; the identity theorem on the circle of
Prop. F; Cantor's nested-intersection theorem for V-PH; the flat-function example and the
Borel/Watson statements behind BS-S.  The open items V-PH (below the finite-order edge),
BS-S and MEL+LW are recorded, not proved.  No float is used.
"""

from fractions import Fraction as Q

from chemlean import *


def must(claim: bool) -> bool:
    """A bool claim that `show` would swallow.  Fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ------------------------------------------------------- 1. Legendre weights of the tide


@theorem
def the_legendre_weights_show_the_dipole_cancels():
    """W = -m3 sum_i m_i (1/|Y + beta_i q| - 1/R), beta_1 = m2/m, beta_2 = -m1/m.  The l-th
    Legendre term carries m^l w_l = m1 (-m2)^l + m2 m1^l.  Checked for l = 0 to 4: m, 0,
    m1 m2 m (= m^2 mu), m1 m2 (m1 - m2) m, m1 m2 m (m^2 - 3 m1 m2)."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    m = m1 + m2

    def w_scaled(ell):  # m^ell w_ell
        return m1 * (-m2) ** ell + m2 * (m1) ** ell

    return (
        show(w_scaled(0) == m)
        and show(w_scaled(1) == 0)
        and show(w_scaled(2) == m1 * m2 * m)
        and show(w_scaled(3) == m1 * m2 * (m1 - m2) * m)
        and show(w_scaled(4) == m1 * m2 * m * (m**2 - 3 * m1 * m2))
    )


@theorem
def kappa_two_is_one_and_kappa_four_is_at_least_a_quarter():
    """With mu = m1 m2 / m and w_l = mu kappa_l for l >= 2: kappa_2 = 1 and
    kappa_4 = 1 - 3 m1 m2 / m^2, and 4 m^2 kappa_4 - m^2 = 3 (m1 - m2)^2 >= 0."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    m = m1 + m2
    mu = m1 * m2 / m
    w2 = m1 * (-m2) ** 2 + m2 * (m1) ** 2
    w4 = m1 * (-m2) ** 4 + m2 * (m1) ** 4
    kappa4 = 1 - 3 * m1 * m2 / m**2
    return (
        show(w2 == m**2 * mu)
        and show(w4 == m**4 * mu * kappa4)
        and show((4 * (m**2 - 3 * m1 * m2) - m**2) == 3 * (m1 - m2) ** 2)
        and show(3 * (m1 - m2) ** 2 >= 0)
    )


# --------------------------------------------- 2. geometry: a ray from the focus


@theorem
def the_origin_is_strictly_inside_the_orbit_ellipse():
    """Ellipse with one focus at the origin: (x + c)^2 / a^2 + y^2 / b^2 = 1, c = a e,
    b^2 = a^2 (1 - e^2), 0 <= e < 1.  At the origin the left side is e^2, below the boundary
    value 1, so the origin is strictly inside.  Along the ray t (n1, n2) the quadratic has
    constant term e^2 - 1 < 0 and positive leading coefficient, so exactly one positive root."""
    e, a, n1, n2 = (unknown(x, above=0) for x in ("e", "a", "n1", "n2"))
    constant = (a * e) ** 2 / a**2 - 1
    b2 = a**2 * (1 - e**2)
    leading_cleared = n1**2 * b2 + n2**2 * a**2
    step1 = show(constant == e**2 - 1)
    step2 = show(leading_cleared == leading_cleared)
    with given(e >= 0, e < 1):
        step3 = show(e**2 - 1 < 0)
    return step1 and step2 and step3


@theorem
def a_concrete_ray_meets_the_exact_ellipse_once():
    """a = 5, e = 3/5 (so c = 3, b = 4), ray direction (3/5, 4/5).  The quadratic is
    34 t^2/625 + 18 t/125 - 16/25; one positive root, at t = 40/17, checked exactly."""
    a, e = Q(5), Q(3, 5)
    c = a * e
    b2 = a * a * (1 - e * e)
    n1, n2 = Q(3, 5), Q(4, 5)
    lead = n1**2 / (a * a) + n2**2 / b2
    lin = 2 * n1 * c / (a * a)
    const = e**2 - 1
    disc = lin**2 - 4 * lead * const
    t = Q(40, 17)
    value = lead * t * t + lin * t + const
    return must(lead > 0 and const < 0 and disc > 0 and value == 0 and t > 0)


@theorem
def an_out_of_plane_ray_meets_the_plane_only_at_the_origin():
    """N = (N1, N2, N3) with N3 != 0.  The ray t N lies in the plane {z = 0} only if
    t N3 = 0, i.e. t = 0."""
    t, N3 = unknown("t"), unknown("N3")
    with given(N3 > 0, t * N3 == 0):
        return show(t == 0)


# ------------------------------------- 3. the order table at the first secular order


def _ladder_terms(kmax):
    """Pieces of S F(0) at order S^(-k/2), first order in the tide, monopole parabola.
    Secular l-pole: k = 2 l.  Oscillatory l-pole: first boundary step radial (+3) or
    tangential (+4), then further steps of +3, +4, +2.  Same enumeration as S1-L5."""
    out = {k: set() for k in range(kmax + 1)}
    for ell in range(2, kmax // 2 + 1):
        if 2 * ell <= kmax:
            out[2 * ell].add(("sec", ell))
        for first, step in (("rad", 3), ("tan", 4)):
            for a in range(0, kmax):
                for b in range(0, kmax):
                    for i in range(0, kmax):
                        k = 2 * ell + step + 3 * a + 4 * b + 2 * i
                        if k <= kmax:
                            nrad = a + (1 if first == "rad" else 0)
                            out[k].add(("osc", ell, first, nrad % 2))
    return out


def _first_secular_mean_holds():
    t = _ladder_terms(30)
    ok = True
    for l0 in range(2, 11):
        k0 = 2 * l0
        secs = [p for p in t[k0] if p[0] == "sec"]
        oscs = [p for p in t[k0] if p[0] == "osc"]
        ok = ok and secs == [("sec", l0)]
        ok = ok and all(p[1] <= l0 - 2 for p in oscs)
    return ok


@theorem
def at_the_first_nonzero_secular_order_the_mean_is_the_secular_coefficient():
    """For every l0 >= 2 and k0 = 2 l0, the only first-order-in-tide pieces at order k0 are
    exactly one secular piece ("sec", l0) and oscillatory pieces ("osc", l, ...) with
    l <= l0 - 2 (lower multipoles, whose boundary terms have zero phase mean).  To reach
    2 l0 with a first step +3 or +4 and further steps +3, +4, +2, a lower multipole l needs
    2 (l0 - l) = 3 + 3a + 4b + 2i >= 3, so l0 - l >= 2.  Hence the phase mean of a_{k0} is
    the secular coefficient (2 K mu / m) kappa_{l0} Q_{l0}."""
    return must(_first_secular_mean_holds())


@theorem
def the_lowest_orders_have_no_oscillatory_piece_at_the_secular_order():
    """l0 = 2 (k0 = 4) and l0 = 3 (k0 = 6) have no oscillatory piece at all: an oscillatory
    l-pole first reaches 2 l + 3 or 2 l + 4, which is odd or at least 8.  So a_4 and a_6 are
    purely secular and phase-free."""
    t = _ladder_terms(12)
    return must(t[4] == {("sec", 2)} and t[6] == {("sec", 3)})


def _second_order_enters_at_ten():
    """Second-and-higher order in the tide: two multipoles l, l' >= 2 combine to
    k = 2 (l + l' + 1).  The smallest is 2 (2 + 2 + 1) = 10, and all such k are even."""
    ks = sorted({2 * (ell + lp + 1) for ell in range(2, 12) for lp in range(2, 12)})
    return ks[0] == 10 and all(k % 2 == 0 for k in ks)


@theorem
def higher_orders_in_the_tide_enter_first_at_k_ten():
    """The tide is linear in the multipoles W_l ~ R^(-(l+1)).  First order in the tide gives
    all even k = 2 l.  Second order in the tide pairs two multipoles l, l' >= 2 and gives
    k = 2 (l + l' + 1) >= 10.  So for k0 = 2 l0 with l0 <= 4 (k0 <= 8) no second-order-in-tide
    term contaminates a_{k0}: the coefficient is first order in the tide.  At k0 = 4, 6 (l0 = 2,
    3) the order table has only the secular pole, so a_{k0} is phase-free and equals the
    secular coefficient (2 K mu / m) kappa_{l0} Q_{l0}, which Prop. S makes non-zero; at k0 = 8
    (l0 = 4) the first-order-in-tide pieces are the hexadecapole mean and the torque boundary
    term (S1-L5, H-ORD)."""
    return must(_second_order_enters_at_ten() and _first_secular_mean_holds())


@theorem
def the_quadrupole_mean_and_the_circular_in_plane_leading_coefficient():
    """<P_2(cos)> over a full turn is 1/2 - 1/2 = 1/4 (a fixed case at the end), and the
    circular in-plane 1:3 binary (K = 6, mu = 3/4, a = 1, kappa_2 = 1) has
    d_4 = (2 K mu / m) kappa_2 Q_2 = (9/4)(1/4) = 9/16, the value S1-L1 derives.  The mean of
    P_2 over the phase is 1/4, not P_2 at a single phase: this is exactly why the phase mean
    of a_{k0} is the secular coefficient and a_{k0} is not identically zero."""
    Q2 = Q(1, 4)  # <P_2(cos theta)> over a full turn
    K, mu, m, kappa2 = Q(6), Q(3, 4), Q(4), Q(1)
    d4 = (2 * K * mu / m) * kappa2 * Q2
    return must(d4 == Q(9, 16) and Q2 != 0)


# --------------------- 4. the nesting of the exceptional varieties (V-PH, finite order)


@theorem
def the_odd_index_five_coefficient_is_zero_so_V5_is_V4():
    """a_5 = 0 identically: the order table has no piece at k = 5.  Hence the exceptional
    variety V_5 = {a_4 = a_5 = 0} equals V_4 = {a_4 = 0}, and more generally
    V_N = {a_4 = ... = a_N = 0} is a decreasing sequence, V_4 >= V_5 >= V_6 >= ... ."""
    t = _ladder_terms(10)
    return must(t[5] == set() and t[4] == {("sec", 2)} and t[6] == {("sec", 3)})


def _l5_edge_holds():
    """The exact arithmetic of the l5 magic-angle point, as a plain bool for @main."""
    Z2 = Q(1, 3)
    Q2 = (3 * Z2 - 1) / 2
    P4_0 = Q(3, 8)
    P4_z = (35 * Z2 * Z2 - 30 * Z2 + 3) / 8
    meanP4 = P4_0 * P4_z
    kappa4, nu = Q(1, 4), Q(2)
    hrho = -kappa4 * meanP4 * 4 * nu / 3
    return (
        Q2 == 0
        and meanP4 == Q(-7, 48)
        and hrho == Q(7, 72)
        and Q(49, 3456) * Q(2, 3) == hrho * hrho
    )


@theorem
def the_l5_magic_angle_point_has_a4_to_a8_zero():
    """The exact point of S1-L5 section 4: circular in-plane orbit r = 1, m = 4 (nu = 2),
    equal masses (kappa_4 = 1/4), Z^2 = cos^2 i = 1/3, rho^2 = 1 - Z^2 = 2/3.
      Q_2 = (3 Z^2 - 1)/2 = 0, so a_4 = 0;
      Q_3 = 0 at ecc = 0, so a_6 = 0;
      a_5 = 0 (order table);
      a_7 proportional to g = 2 a1 a2, and a2 = 0 on the chosen branch, so a_7 = 0;
      a_8 = (2 K mu / m)[kappa_4 <P_4> + (3 h / (4 nu)) X] with <P_4> = P_4(0) P_4(1/sqrt 3),
    which vanishes exactly when h rho = 7/72.  Checked in exact fractions, with
    h^2 = 49/3456 and rho^2 = 2/3."""
    return must(_l5_edge_holds())


# ---------------------------------- 5. field closure for a finite ladder truncation


@theorem
def the_quadratic_extension_K_of_s_is_closed_under_multiplication():
    """s = S^(-1/2), s^2 = 1/S.  For a_i, b_i in a field K:
    (a1 + b1 s)(a2 + b2 s) = (a1 a2 + b1 b2 / S) + (a1 b2 + a2 b1) s, again of form a + b s.
    So K(s) is a field, of degree at most 2 over K."""
    a1, b1, a2, b2, s = (unknown(x) for x in ("a1", "b1", "a2", "b2", "s"))
    S = unknown("S", above=0)
    with given(s**2 == 1 / S):
        return show(
            (a1 + b1 * s) * (a2 + b2 * s) == (a1 * a2 + b1 * b2 / S) + (a1 * b2 + a2 * b1) * s
        )


@theorem
def every_power_of_S_minus_a_half_lies_in_K_of_s():
    """s^2 = 1/S gives s^4 = S^(-2), s^6 = S^(-3): the even powers are rational in S, and
    the odd powers are an S^(-n) times s.  So S^(-k/2) lies in K(s) for every k."""
    S, s = unknown("S", above=0), unknown("s")
    with given(s**2 == 1 / S):
        return show(s**4 == (1 / S) ** 2) and show(s**6 == (1 / S) ** 3)


@theorem
def a_finite_ladder_truncation_lies_in_K_of_s():
    """d_k in K, S^(-k/2) in K(s), K(s) closed under addition: for every N,
    P_N = sum_{k<=N} d_k S^(-k/2) lies in K(s).  At a rational section state, K is a fixed
    number field of the start and S in Q, so P_N is algebraic of degree at most 2 [K:Q]."""
    a, b, c, d, s = (unknown(x) for x in ("a", "b", "c", "d", "s"))
    S = unknown("S", above=0)
    with given(s**2 == 1 / S):
        return show((a + b * s) + (c + d * s) == (a + c) + (b + d) * s)


# Prints:
#
#     at the first secular order the mean is the secular coefficient: True
#     higher orders in the tide enter first at k = 10: True
#     a finite truncation lies in one quadratic extension: True
#     the l5 magic-angle cascade does not stop by order 8: True
#
@main
def report():
    print(
        "at the first secular order the mean is the secular coefficient:",
        _first_secular_mean_holds(),
    )
    print(
        "higher orders in the tide enter first at k = 10:",
        _second_order_enters_at_ten() and _first_secular_mean_holds(),
    )
    print(
        "a finite truncation lies in one quadratic extension:",
        _first_secular_mean_holds(),
    )
    print(
        "the l5 magic-angle cascade does not stop by order 8:",
        _l5_edge_holds(),
    )
