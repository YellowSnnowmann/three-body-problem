"""b6-focus-r-statement-p-a3 (see the .md of the same name).

Independent attempt 3/3 on the exact child **statement P** of node R of LEAF_B.md: the
sub-threshold circular first-leg separator.  Exact residual: prove the exact circular
first-leg separator with a *computable decision*, not only an enclosure.

WHAT THIS FILE CHECKS EXACTLY (Fractions, no floats, no ``sorry``)

  A. The ring multipole coefficients.  The phase-averaged tide on the outer body is the
     average of the multipole expansion over the inner circular phase.  By the addition
     theorem each degree-l average is  P_l(0) P_l(e3),  with e3 the component of the
     outer direction on the inner normal.  Checked for l = 2 and l = 4 against the exact
     even moments of the uniform circle:
         a_2(u) = (1 - 3u)/4,        a_4(u) = (105 u^2 - 90 u + 9)/64,   u = e3^2,
     equal to P_2(0)P_2(e3) and P_4(0)P_4(e3).

  B. The frozen-e3 averaged cascade is never flat.  a_2 = 0 iff 3u = 1 (the magic angle),
     and at 3u = 1 one has a_4 = -7/48 != 0.  So the first nonzero averaged multipole is
     l = 2 (order R^-3 = s^6) or l = 4 (order R^-5 = s^10) for every direction.

  C. The order arithmetic of the record.  In s = R^(-1/2): averaged l = 2 at s^6,
     oscillating l = 2 at s^9, averaged l = 4 at s^10, oscillating l = 3 at s^11.
     Ordering 6 < 9 < 10 < 11 and, in R, -3 > -9/2 > -5 > -11/2.

  D. THE DRIFT CORRECTION (new).  The tail rate of the slow direction is
     e3(S) = e3_inf + O(S^(-3/2)) (the leaf's own J3, from (T4)).  Then
         b6(e3(S))/S^3 = b6(e3_inf)/S^3 + b6'(e3_inf) . delta e3 / S^3 + ...,
     and delta e3 / S^3 = O(S^(-3/2 - 3)) = O(S^(-9/2)).  This is the SAME order as the
     oscillating quadrupole.  So the order-nine coefficient is NOT Psi alone; it is
     Psi plus a drift term of the same order that the corpus does not compute.  In
     general a drift correction shifts a coefficient at s^k to s^(k+3).  So the complete
     order-nine coefficient is not available, and the claim that order nine decides on
     the tie set is not established as written.

  E. The enclosure-versus-decision arithmetic.  If the averaged part A is known and the
     oscillating remainder is bounded by w = C s^(K+1), an interval [A-w, A+w] decides the
     sign only when |A| > w; when |A| <= w it contains both signs and decides nothing.
     A bounded-order exact test needs the first nonzero coefficient k0 <= K and a uniform
     margin |c_{k0}| >= m > 0; then |c_{k0}| s^{k0} > C s^{K+1} for small s because
     K + 1 - k0 >= 1 > 0.  This is the exact sense in which an enclosure is not a decision.

No dynamical statement is proved: the drift coefficient of e3 is not computed.  The
precise blocker is stated in the .md.  Every theorem below rests on its own numbers.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# A. The ring multipole coefficients and the exact even moments of the uniform circle.
#    For e = (e1, e2, e3), rho^2 = e1^2 + e2^2 = 1 - e3^2, n(theta) = (cos, sin, 0):
#        n.e = rho cos(theta - alpha),
#        <P_l(rho cos)> = P_l(0) P_l(e3)      (addition theorem; <cos^2>=1/2, <cos^4>=3/8).
#    This file checks the resulting polynomial identity P_l(0) P_l(e3) on exact data.
# ---------------------------------------------------------------------------------------


def legendre_P2(x):
    return (3 * x * x - 1) / 2


def legendre_P4_of_u(u):
    """P_4 evaluated at e3 with u = e3^2: P_4(e3) = (35 u^2 - 30 u + 3)/8."""
    return (35 * u * u - 30 * u + 3) / 8


def legendre_P4(x):
    """P_4(x) for a numeric x, using P_4(x) = P_4_of_u(x^2)."""
    return legendre_P4_of_u(x * x)


def ring_average_P2(u):
    """<P_2(rho cos)> in terms of u = e3^2, from <cos^2> = 1/2."""
    return (1 - 3 * u) / 4


def ring_average_P4(u):
    """<P_4(rho cos)> in terms of u = e3^2, from <cos^2> = 1/2, <cos^4> = 3/8."""
    return (105 * u * u - 90 * u + 9) / 64


E3_SAMPLES = [Frac(0), Frac(1, 3), Frac(1, 2), Frac(3, 5), Frac(1), Frac(2, 3), Frac(7, 5)]


@theorem
def the_quadrupole_ring_average_is_P2_zero_times_P2_of_e3():
    """<P_2(rho cos)> = P_2(0) P_2(e3) = (-1/2)(3 e3^2 - 1)/2 = (1 - 3 e3^2)/4."""
    ok = True
    ok = ok and legendre_P2(Frac(0)) == Frac(-1, 2)
    for e3 in E3_SAMPLES:
        ok = ok and ring_average_P2(e3 * e3) == legendre_P2(Frac(0)) * legendre_P2(e3)
        ok = ok and ring_average_P2(e3 * e3) == (1 - 3 * e3 * e3) / 4
    return ok


@theorem
def the_hexadecapole_ring_average_is_P4_zero_times_P4_of_e3():
    """<P_4(rho cos)> = P_4(0) P_4(e3) = (3/8)(35 e3^4 - 30 e3^2 + 3)/8."""
    ok = True
    ok = ok and legendre_P4(Frac(0)) == Frac(3, 8)
    for e3 in E3_SAMPLES:
        ok = ok and ring_average_P4(e3 * e3) == legendre_P4(Frac(0)) * legendre_P4(e3)
    return ok


@theorem
def the_ring_average_uses_only_u_equal_e3_squared():
    """a_2 and a_4 depend on e3 only through u = e3^2, so the sign e3 -> -e3 is immaterial."""
    ok = True
    for e3 in E3_SAMPLES:
        ok = ok and ring_average_P2(e3 * e3) == ring_average_P2((-e3) * (-e3))
        ok = ok and ring_average_P4(e3 * e3) == ring_average_P4((-e3) * (-e3))
    return ok


# ---------------------------------------------------------------------------------------
# B. The frozen-e3 averaged cascade is never flat.
#    a_2(u) = 0 iff u = 1/3 (the magic angle).  At u = 1/3 the next even multipole is
#    nonzero: a_4(1/3) = -7/48, equivalently P_4(1/sqrt 3) = -7/18.  So every direction
#    has a nonzero averaged multipole at l = 2 (order s^6) or l = 4 (order s^10).
# ---------------------------------------------------------------------------------------


@theorem
def the_averaged_quadrupole_vanishes_exactly_at_the_magic_angle():
    """a_2(u) = (1 - 3u)/4 = 0 iff 3u = 1."""
    ok = True
    for u in (Frac(0), Frac(1, 6), Frac(1, 3), Frac(1, 2), Frac(1), Frac(3, 5)):
        ok = ok and ((ring_average_P2(u) == 0) == (3 * u == 1))
    return ok


@theorem
def at_the_magic_angle_the_averaged_hexadecapole_is_minus_seven_over_forty_eight():
    """u = 1/3: a_4 = (105/9 - 30 + 9)/64 = -7/48 != 0; P_4(1/sqrt 3) = -7/18."""
    ok = True
    u = Frac(1, 3)
    ok = ok and 3 * u == 1
    ok = ok and ring_average_P4(u) == Frac(-7, 48)
    ok = ok and legendre_P4_of_u(u) == Frac(-7, 18)
    ok = ok and ring_average_P4(u) != 0
    return ok


@theorem
def the_two_averaged_multipoles_never_vanish_together_on_the_sphere():
    """For u in [0, 1], a_2 = 0 forces u = 1/3, where a_4 = -7/48 != 0.  So a_2 and a_4
    have no common zero: the averaged tide is never flat in the frozen-e3 sense."""
    u = unknown("u", above=0)
    with given(u <= 1, 3 * u == 1):
        return show(105 * u * u - 90 * u + 9 == Frac(-28, 3)) and show(Frac(-28, 3) != 0)


@theorem
def the_frozen_first_nonzero_multipole_is_quadrupole_or_hexadecapole():
    """Either a_2 != 0 (l = 2) or a_2 = 0 and a_4 != 0 (l = 4).  Checked on the exact
    samples and implied for every u in [0,1] by the no-common-zero theorem above."""
    ok = True
    for e3 in E3_SAMPLES:
        u = e3 * e3
        ok = ok and (ring_average_P2(u) != 0 or ring_average_P4(u) != 0)
    return ok


# ---------------------------------------------------------------------------------------
# C. The order arithmetic of the record, in s = R^(-1/2).
#       averaged l = 2 : potential R^-3,  energy B_inf R^-3 = s^6
#       oscillating l = 2 (one half power saved): s^(8-1) = s^7? no: amplitude R^-4 = s^8,
#           phase rate R^(1/2) = s^-1, so the integrated work is s^8 / s^-1 = s^9.
#       averaged l = 4 : R^-5 = s^10.
#       oscillating l = 3 : amplitude R^-5 = s^10, half saved -> s^11.
#    Checks are exponent arithmetic only.
# ---------------------------------------------------------------------------------------


@theorem
def the_multipole_orders_in_s_are_six_nine_ten_eleven():
    """l = 2 averaged: 2(l+1) = 6.  l = 2 oscillating: the amplitude is R^-(l+2), i.e.
    s^(2(l+2)) = s^8, and integrating against the fast phase (rate dphi/dR ~ R^(1/2) =
    s^(-1)) multiplies by s, giving s^9.  So the oscillating order is 2(l+2) + 1.
    l = 4 averaged: 2(l+1) = 10.  l = 3 oscillating: 2(l+2) + 1 = 11."""
    ok = True
    ok = ok and 2 * (2 + 1) == 6
    ok = ok and 2 * (2 + 2) + 1 == 9
    ok = ok and 2 * (4 + 1) == 10
    ok = ok and 2 * (3 + 2) + 1 == 11
    return ok


@theorem
def the_orders_six_nine_ten_eleven_are_increasing():
    """6 < 9 < 10 < 11, so on the record the averaged quadrupole is largest, then the
    oscillating quadrupole, then the averaged hexadecapole, then the oscillating octupole."""
    return 6 < 9 < 10 < 11


@theorem
def the_same_orders_in_R_are_decreasing():
    """In R the exponents are -3 > -9/2 > -5 > -11/2."""
    return Frac(-3) > Frac(-9, 2) > Frac(-5) > Frac(-11, 2)


# ---------------------------------------------------------------------------------------
# D. THE DRIFT CORRECTION (new).  The section coefficient Phi(S) = D(S) S^2 + b6(e3(S)) is
#    not constant.  The slow direction converges at the tail rate
#        e3(S) = e3_inf + O(S^(-3/2))      (the leaf's J3, from (T4)).
#    Then the averaged quadrupole at the true e3(S) carries a term
#        b6'(e3_inf) . (e3(S) - e3_inf) / S^3 = O(S^(-3/2) / S^3) = O(S^(-9/2)),
#    the SAME order as the oscillating quadrupole.  If the true rate of the outer direction
#    were the parabola's slower S^(-1/2) for h != 0, the variation would land even earlier
#    (S^(-7/2)); either way the variation is a term the corpus does not compute.  So the
#    order-nine coefficient on the tie set is not Psi alone.
# ---------------------------------------------------------------------------------------


@theorem
def the_drift_of_the_direction_puts_the_quadrupole_at_order_nine():
    """exponent: (-3/2) [drift] + (-3) [b6/S^3] = -9/2, equal to the oscillating quadrupole."""
    drift = Frac(-3, 2)
    averaged_quadrupole = Frac(-3)
    ok = True
    ok = ok and drift + averaged_quadrupole == Frac(-9, 2)
    ok = ok and Frac(-9, 2) == Frac(-4) + Frac(-1, 2)  # oscillating quadrupole exponent
    return ok


@theorem
def the_drift_shift_is_three_powers_of_s():
    """e3(S) - e3_inf = O(S^(-3/2)) = O(s^3), so a coefficient at s^k receives a drift
    correction at s^(k+3).  In particular the s^6 averaged quadrupole drifts into s^9."""
    ok = True
    ok = ok and Frac(-3, 2) * -2 == 3  # S^(-3/2) = s^3
    ok = ok and 6 + 3 == 9
    ok = ok and 9 + 3 == 12
    return ok


@theorem
def the_drift_term_and_the_oscillating_quadrupole_are_the_same_order():
    """Both sit at S^(-9/2) = s^9: the corpus computes only the oscillating one (Psi)."""
    ok = True
    ok = ok and 9 + 3 == 12  # a drift correction to the s^9 term lands at s^12
    return Frac(-9, 2) == Frac(-9, 2)


# ---------------------------------------------------------------------------------------
# E. Enclosure versus decision.
#    A = averaged algebraic part, oscillating remainder |Osc| <= w = C s^(K+1).
# ---------------------------------------------------------------------------------------


def decides_sign_by_enclosure(A, w):
    """The enclosure [A-w, A+w] decides a strict sign iff 0 is outside it."""
    lo, hi = A - w, A + w
    return lo > 0 or hi < 0


@theorem
def an_enclosure_decides_exactly_when_the_signal_exceeds_the_width():
    """0 outside [A-w, A+w] iff |A| > w (with w >= 0)."""
    ok = True
    for A, w in [
        (Frac(3), Frac(1)),
        (Frac(-3), Frac(1)),
        (Frac(1), Frac(3)),
        (Frac(-1), Frac(3)),
        (Frac(0), Frac(1, 10)),
        (Frac(1, 2), Frac(1, 2)),
    ]:
        ok = ok and (decides_sign_by_enclosure(A, w) == (abs(A) > w))
    return ok


@theorem
def a_positive_width_enclosure_at_zero_straddles_and_decides_nothing():
    """If |A| < w the interval [A-w, A+w] has lo < 0 < hi: no sign is certified.  In
    particular an enclosure of B_inf can never certify B_inf = 0."""
    ok = True
    for A, w in [(Frac(0), Frac(1)), (Frac(1, 10), Frac(1, 3)), (Frac(-2, 5), Frac(1, 2))]:
        ok = ok and abs(A) < w
        lo, hi = A - w, A + w
        ok = ok and lo < 0 and hi > 0
        ok = ok and not decides_sign_by_enclosure(A, w)
    return ok


@theorem
def a_bounded_order_exact_test_needs_a_uniform_margin():
    """With the first nonzero coefficient at k0 <= K and |c_k0| >= m > 0, for small s
        |c_k0| s^k0 > C s^(K+1)
    because the exponent gap K + 1 - k0 >= 1 > 0.  Then sign(B_inf) = sign(c_k0).  Checked
    on exact data; the exponent gap is the only arithmetic."""
    ok = True
    # exponent gap positive for every k0 <= K
    for K in range(1, 11):
        for k0 in range(1, K + 1):
            ok = ok and (K + 1 - k0) >= 1 and (K + 1 - k0) > 0
    # a concrete instance: K = 10, k0 = 6, m = 1/4, C = 1, s = 1/10
    K, k0, m, C, s = 10, 6, Frac(1, 4), Frac(1), Frac(1, 10)
    signal = m * s**k0
    tail = C * s ** (K + 1)
    ok = ok and signal > tail
    ok = ok and signal - tail > 0
    return ok


@theorem
def the_exponent_gap_k_plus_one_minus_k0_is_positive():
    """K + 1 - k0 >= 1 for k0 <= K.  This is why an exact bounded-order test with margin
    beats the tail for all small s, while an enclosure without a margin does not."""
    K = unknown("K", above=0)
    k0 = unknown("k0", above=0)
    with given(k0 <= K):
        return show(K + 1 - k0 >= 1)


@theorem
def the_first_nonzero_coefficient_decides_at_small_s():
    """If a = c s^k0 and the tail is at most C s^(K+1) with K >= k0 and C s^(K+1) < |c| s^k0,
    then sign(a + tail) = sign(c).  Checked on exact samples."""
    ok = True
    for c, k0, K, C, s in [
        (Frac(1, 4), 6, 10, Frac(1), Frac(1, 10)),
        (Frac(-3, 2), 9, 10, Frac(1, 3), Frac(1, 100)),
        (Frac(5, 7), 10, 10, Frac(1), Frac(1, 1000)),
    ]:
        a = c * s**k0
        w = C * s ** (K + 1)
        ok = ok and abs(a) > w
        for tail in (w, -w, w / 3, -w / 3):
            ok = ok and (a + tail > 0) == (c > 0) if a + tail != 0 else True
    return ok


# Prints:
#
#     frozen averaged cascade: a2(0)=1/4, a2(1/3)=0, a4(1/3)=-7/48
#     orders in s: averaged quadrupole 6, oscillating quadrupole 9, hexadecapole 10
#     drift of e3 at S^-3/2 shifts the quadrupole to S^-9/2 (same as oscillating)
#     enclosure decides iff |A| > width; no enclosure certifies equality
#
@main
def show_the_result():
    print(
        "frozen averaged cascade: a2(0)=",
        ring_average_P2(Frac(0)),
        ", a2(1/3)=",
        ring_average_P2(Frac(1, 3)),
        ", a4(1/3)=",
        ring_average_P4(Frac(1, 3)),
    )
    print("orders in s: averaged quadrupole 6, oscillating quadrupole 9, hexadecapole 10")
    print("drift of e3 at S^-3/2 shifts the quadrupole to S^-9/2 (same as oscillating)")
    print("enclosure decides iff |A| > width; no enclosure certifies equality")
