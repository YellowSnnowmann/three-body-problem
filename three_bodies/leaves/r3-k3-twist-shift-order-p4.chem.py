"""Checks for lemma r3-k3-twist-shift-order-p4 (see r3-k3-twist-shift-order-p4.md).

Joins by reading or by hand, not checked here:
  J2     Note 183 section 3: the forms of F, G, O_0 and d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5).  Read.
  J-E    Note 185 (1) and (3): the energy relation e^2 = e0^2 - 2 q0 U/(rho K p^2) with U the circular
         quadrupole mean of the inner pair, U = gamma (3x^2-1)/(4 R^3).  Read.  The coefficient is
         cross-checked below by 183's own (F,G); the additive constant is not (it is energy conservation).
  J3     The first-order variation formula and the dJ_2/de = -2 int W^-3 cos psi step: calculus by hand.
  J-chart  Added on review: chart B (inner-averaged) versus physical B_phys of note 185 (2).  They differ at
         O(p^4 xi^3) in D, the order of the shift.  Not shown that the difference is zero.
  J-sym  The closed form of I_1 (numerator N below) comes from a sympy Fourier reduction, plus quadrature
         agreement.  This file proves only what follows from N, not N.
Named sorries (listed by --sorries): J2-note-183, J-E-energy-relation, J-sym-closed-form-of-I1,
  J3-first-order-variation.
This file proves no dynamics.  Float runs in the md are evidence, not proof.
"""

from chemlean import *


# ---------------------------------------------------------------- the shift and the p^4 coefficient


@theorem
def the_gap_between_centred_and_osculating_e_is_the_energy_term_over_two_e():
    """e0^2 = es^2 + nu W0^3 (energy relation at the section, units of p^4) and e = (e0+es)/2 > 0 give
    2 e (e0 - es) = nu W0^3: the exact form of e0 - es = nu W0^3/(2e), e the midpoint."""
    e0, es, e, nu, W0 = (unknown(v) for v in ("e0", "es", "e", "nu", "W0"))
    with given(e0 * e0 == es * es + nu * W0**3, 2 * e == e0 + es, example=[e0 == 1, es == 1, e == 1, nu == 0, W0 == 1]):
        return show(2 * e * (e0 - es) == nu * W0**3)


@theorem
def the_quadrupole_term_in_the_energy_relation_is_nu_p4_w_cubed_times_the_angle_factor():
    """Units of note 185 (3).  U = gamma (3x^2-1) W^3/(4 Q^3) (R = Q/W), gamma = rho K nu, q0 = p^2 Q = 1.
    T = 2 q0 U/(rho K p^2) solves T rho K = 2 Q U.  Then 2 T = nu (3x^2-1) W^3 p^4."""
    U, Q, p, g, rho, K, nu, x, W, T = (unknown(v) for v in ("U", "Q", "p", "g", "rho", "K", "nu", "x", "W", "T"))
    with given(
        rho * K > 0,
        g == rho * K * nu,
        4 * Q**3 * U == g * (3 * x * x - 1) * W**3,
        T * rho * K == 2 * Q * U,
        Q * p * p == 1,
        example=[rho == 1, K == 1, g == 0, nu == 0, Q == 1, p == 1, U == 0, T == 0, x == 1, W == 1],
    ):
        return show(2 * T * Q * Q * (rho * K) == (rho * K) * nu * (3 * x * x - 1) * W**3) and show(
            2 * T == nu * (3 * x * x - 1) * W**3 * p**4
        )


@theorem
def the_angle_factor_is_two_at_both_sections():
    """theta = 0 has x = 1 and theta = pi has x = -1; in both 3 x^2 - 1 = 2."""
    x = unknown("x")
    with given(x * x == 1, example=[x == 1]):
        return show(3 * x * x - 1 == 2)


@theorem
def the_w0_cubed_factor_is_positive_for_every_phi_and_every_e_below_one():
    """W0 = 1 + e C with |C| <= 1, 0 < e < 1: W0 >= 1 - e > 0, and W0^3 > 0."""
    e, C, W0 = (unknown(v) for v in ("e", "C", "W0"))
    with given(e > 0, e < 1, C >= -1, C <= 1, W0 == 1 + e * C):
        return show(W0 >= 1 - e) and show(W0 > 0) and show(W0**3 > 0)


@theorem
def the_osculating_chart_term_is_three_pi_nu_w0_cubed_over_u_to_the_fifth():
    """J_2 = 2 pi u^-3, u^2 = 1 - e^2, so u du = -e dE... with du u = -e: dJ u^5 = 6 pi e.  Times the gap
    g = nu W0^3/(2e) (2 e g = nu W0^3): dJ g u^5 = 3 pi nu W0^3."""
    e, u, du, dJ, g, nu, W0, P = (unknown(v) for v in ("e", "u", "du", "dJ", "g", "nu", "W0", "P"))
    with given(
        e > 0,
        u > 0,
        du * u == -e,
        dJ * u**4 == -6 * P * du,
        2 * e * g == nu * W0**3,
        example=[e == 1, u == 1, du == -1, dJ == 6, g == 0, nu == 0, W0 == 1, P == 1],
    ):
        return show(dJ * u**5 == 6 * P * e) and show(dJ * g * u**5 == 3 * P * nu * W0**3)


@theorem
def j_two_from_the_recursion():
    """j = 2 of the recursion of r2-g2 section 2: u^2 J_2 = J_1 and u J_1 = 2 pi give u^3 J_2 = 2 pi."""
    u, J1, J2, P = (unknown(v) for v in ("u", "J1", "J2", "P"))
    with given(u * u * J2 == J1, u * J1 == 2 * P, example=[u == 1, J1 == 2, J2 == 2, P == 1]):
        return show(u**3 * J2 == 2 * P)


@theorem
def the_relative_size_of_the_osculating_term():
    """A u^5 = 3 pi nu W0^3 and J u^3 = 2 pi give 2 A u^2 = 3 nu W0^3 J: A/J = 3 nu W0^3/(2 u^2).
    With u^2 = 2 t/(rho K) and gamma = rho K nu: A/J = 3 gamma W0^3/(4 t).  At W0 = 2: 6 gamma/t."""
    A, J, u, nu, W0, P, t, rK, g = (unknown(v) for v in ("A", "J", "u", "nu", "W0", "P", "t", "rK", "g"))
    with given(
        u > 0,
        A * u**5 == 3 * P * nu * W0**3,
        J * u**3 == 2 * P,
        P > 0,
        example=[u == 1, A == 3, J == 2, P == 1, nu == 1, W0 == 1],
    ):
        first = show(2 * A * u * u == 3 * nu * W0**3 * J)
    with given(u * u * rK == 2 * t, g == rK * nu, rK > 0, example=[u == 1, rK == 2, t == 1, g == 2, nu == 1]):
        second = show(u * u * rK * nu * 3 * W0**3 == 6 * t * nu * W0**3) and show(u * u * g == 2 * t * nu)
    return first and second


# ---------------------------------------------------------------- the 183 flow: derivative cross-check


@theorem
def the_eccentricity_rate_of_note_183_is_an_exact_derivative_plus_a_spin_term():
    """With note 183 section 3 (J2): W = 1 + X x + Y y, O_0 = -3 W x^2/4, T1 = (15x^2-9)x, T2 = (15x^2-3)y,
    F = (W^2 T2 + 6 W x y (X + x))/4 + O_0 Y,  G = (-W^2 T1 + 6 W x y (Y + y))/4 - O_0 X.
    d/dtheta acts by x' = -y, y' = x, so W' = -X y + Y x.  As a polynomial identity,
      X F + Y G + (1/4) d/dtheta[W^3 (3x^2-1)] + (3/2)(1 - X^2 - Y^2) W x y = -(3/2) Y x W^2 (x^2 + y^2 - 1).
    On the circle the right side is 0.  So (1/2) d(e^2)/dtheta = nu p^4 (X F + Y G) is the derivative of
    -(nu p^4/4) W^3 (3x^2-1) minus (3/2) nu p^4 (1-e^2) W x y.  The second part is -u^2 d log q0/2 ... i.e.
    the change of e0^2; the first is the quadrupole term of the energy relation.  Same coefficient as J-E."""
    X, Y, x, y = (unknown(v) for v in ("X", "Y", "x", "y"))
    W = 1 + X * x + Y * y
    Wp = -X * y + Y * x
    O0 = exact("-3/4") * W * x**2
    T1 = (15 * x**2 - 9) * x
    T2 = (15 * x**2 - 3) * y
    F = (W**2 * T2 + 6 * W * x * y * (X + x)) / 4 + O0 * Y
    G = (-(W**2) * T1 + 6 * W * x * y * (Y + y)) / 4 - O0 * X
    dpot = 3 * W**2 * Wp * (3 * x**2 - 1) - 6 * W**3 * x * y
    lhs = X * F + Y * G + dpot / 4 + exact("3/2") * (1 - X * X - Y * Y) * W * x * y
    return show(lhs == exact("-3/2") * Y * x * W**2 * (x * x + y * y - 1))


@theorem
def the_p4_w_cubed_piece_of_the_eccentricity_has_no_mean_against_cos_psi():
    """P = X (2y - y^3) + Y (x - x^3) is periodic and, modulo x^2 + y^2 = 1, its theta-derivative
    (x' = -y, y' = x) is X x (3x^2-1) + Y y (3x^2-1) = e cos(psi) (3x^2-1).  So the circle integral of
    cos(psi)(3x^2-1) is 0: the W^3 piece of e - e0 adds nothing to I_1 (the 'B' term of r2-g2 is 0)."""
    X, Y, x, y = (unknown(v) for v in ("X", "Y", "x", "y"))
    with given(x * x + y * y == 1, example=[x == 1, y == 0]):
        dP = X * (2 * x - 3 * y * y * x) + Y * (-y + 3 * x * x * y)
        return show(dP == (X * x + Y * y) * (3 * x * x - 1))


@theorem
def the_flow_of_note_183_is_odd_under_the_half_turn_of_the_section():
    """(X, Y, x, y) -> (-X, -Y, -x, -y) sends F -> -F and G -> -G.  So the section theta = pi with
    direction phi has the same first-order drift as theta = 0 with direction phi + pi: W0 = 1 - e cos(phi)."""
    X, Y, x, y = (unknown(v) for v in ("X", "Y", "x", "y"))

    def FG(X, Y, x, y):
        W = 1 + X * x + Y * y
        O0 = exact("-3/4") * W * x**2
        T1 = (15 * x**2 - 9) * x
        T2 = (15 * x**2 - 3) * y
        F = (W**2 * T2 + 6 * W * x * y * (X + x)) / 4 + O0 * Y
        G = (-(W**2) * T1 + 6 * W * x * y * (Y + y)) / 4 - O0 * X
        return F, G

    F1, G1 = FG(X, Y, x, y)
    F2, G2 = FG(-X, -Y, -x, -y)
    return show(F2 == -F1) and show(G2 == -G1)


# ---------------------------------------------------------------- the closed form of I_1 and the cancellation of A


@theorem
def the_numerator_of_i_one_minus_the_osculating_term_is_u_squared_times_a_polynomial():
    """From J-sym: I_1 = 3 pi N/(8 e^2 u^5), with C = cos(phi), cos 2phi = 2C^2-1 and
      N = e^2 u^4 (12C^2-4) + e^2 u^2 (-4e^2C^2 + 2e^2 - 8eC^3 - 8eC - 18C^2 - 9)
          + e^2 (12e^2C^2 - 6e^2 + 8eC^3 + 8eC + 6C^2 + 17) - 16 e u^2 C + 16 e C
          + 2 u^5 (5u-4)(2C^2-1) - 5 u^4 (2C^2-1) + 6C^2 - 3.
    The osculating term is A = 3 pi W0^3 u^-5 = 3 pi (8 e^2 W0^3)/(8 e^2 u^5).  With u^2 = 1 - e^2:
      N - 8 e^2 (1 + e C)^3 = -4 u^2 (1-u) K,
      K = C^2 (u^3 - 3u^2 + u + 1) + 2 C e (u + 1) - u^3 + u^2 + u + 1.
    So A cancels from I_1 and I_1 - A has numerator divisible by u^2."""
    e, u, C = (unknown(v) for v in ("e", "u", "C"))
    c2 = 2 * C * C - 1
    with given(u * u == 1 - e * e, example=[e == 0, u == 1, C == 0]):
        N = (
            e**2 * u**4 * (12 * C**2 - 4)
            + e**2 * u**2 * (-4 * e**2 * C**2 + 2 * e**2 - 8 * e * C**3 - 8 * e * C - 18 * C**2 - 9)
            + e**2 * (12 * e**2 * C**2 - 6 * e**2 + 8 * e * C**3 + 8 * e * C + 6 * C**2 + 17)
            - 16 * e * u**2 * C
            + 16 * e * C
            + 2 * u**5 * (5 * u - 4) * c2
            - 5 * u**4 * c2
            + 6 * C**2
            - 3
        )
        K = C**2 * (u**3 - 3 * u**2 + u + 1) + 2 * C * e * (u + 1) - u**3 + u**2 + u + 1
        return show(N - 8 * e**2 * (1 + e * C) ** 3 == -4 * u**2 * (1 - u) * K)


@theorem
def the_centred_chart_twist_correction_has_a_u_to_the_minus_three_pole_only():
    """I_c = I_1 - A solves 8 e^2 u^5 I_c = 3 pi (-4 u^2 (1-u) K).  Since e^2 = (1-u)(1+u) and 0 < u < 1,
    2 (1+u) u^3 I_c = -3 pi K."""
    e, u, Ic, K, P = (unknown(v) for v in ("e", "u", "Ic", "K", "P"))
    with given(
        e > 0,
        u > 0,
        u < 1,
        u * u == 1 - e * e,
        8 * e * e * u**5 * Ic == 3 * P * (-4 * u * u * (1 - u) * K),
        example=[e == exact("3/5"), u == exact("4/5"), Ic == 0, K == 0, P == 1],
    ):
        return show(2 * (1 + u) * u**3 * Ic == -3 * P * K)


@theorem
def the_leading_coefficient_of_the_centred_correction_is_a_square():
    """At e = 1, u = 0 the polynomial K is C^2 + 2C + 1 = (1 + C)^2.  So I_c ~ -(3 pi/2)(1+C)^2 u^-3:
    it has one sign, and it is a relative O(p^4) term, with no 1/d."""
    C, K = unknown("C"), unknown("K")
    with given(K == C**2 * 1 + 2 * C * 1 + 1):
        return show(K == (1 + C) ** 2) and show((1 + C) ** 2 >= 0)


@theorem
def joins_of_the_remaining_steps():
    """The steps that are not shown here, named so --sorries lists them."""
    return (
        sorry(
            "J2-note-183: note 183 section 3, read not rederived: d(X,Y1)/dtheta = nu p^4 (F,G) + O(p^5) with the "
            "F, G, O_0, T_1, T_2 as written, and the zero circle means of F, G"
        )
        and sorry(
            "J-E-energy-relation: note 185 (1) and (3), read not rederived: e^2 = 1 - 2 q0 D(t)/(rho K) "
            "- 2 q0 U/(rho K p^2) with U = -<Psi> = gamma (3x^2-1)/(4R^3) and no additive constant, the circular "
            "quadrupole mean quoted from memory; the p^4 W^3 (3x^2-1)/2 coefficient is re-derived from 183 "
            "(Lemma A) up to an orbit constant that only energy conservation fixes"
        )
        and sorry(
            "J-chart-physical-vs-chart-B: the e_start of B_phys (note 185 (2), error O(p^4 xi^3)) equals the "
            "chart e at the section used in the energy relation (3), to o(p^4 xi^3)"
        )
        and sorry(
            "J-sym-closed-form-of-I1: I_1 = 3 pi N/(8 e^2 u^5), by Fourier reduction of -2 int W^-3 (dX x + dY y) "
            "in sympy, agreeing with mpmath quadrature to 12 digits at five points; not checked by chemlean"
        )
        and sorry(
            "J3-first-order-variation: I_1 = -2 int W^-3 (dX x + dY y) is the first-order variation of int W^-2 "
            "dtheta; dJ_2/de = -2 int W^-3 cos psi; second-order terms are O(p^8)"
        )
    )
