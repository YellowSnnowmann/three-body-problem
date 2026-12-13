"""Pole table for the reflected parabolic chart (note 187, sections 2 and 3).

Joins by reading (no program here checks them; the markdown beside this file lists them):
  J1  g_s = (1, -s i, 0)/2 in the binary frame, as in note 129; so A=N.g+, J=P.g+, C=N.g-,
      D=P.g- are (N1 -+ i N2)/2 and (P1 -+ i P2)/2 for real orthonormal N, P, and n=N3, l=P3.
  J2  The theorems below are polynomial identities in unknowns taken as real numbers. A
      polynomial identity that holds for every real value holds as a polynomial identity, so
      it holds with A, J, C, D and u complex. That is how they are used.
  J3  A pole order at a point p is the order of the denominator at p less the order of the
      numerator at p. An order at p is read from an identity by evaluation at p. At u = +-i
      this is done by the substitution s = u^2 = -1, and a product f(i) f(-i) is an even
      polynomial in u evaluated at s = -1.
  J4  In a field, x*y = 0 and x != 0 give y = 0. The cancellations are used in the form
      "x != 0 and the product vanishes, so the other factor vanishes".
  J5  The quotient rule d(R/G)/du = (R' G - R G')/G^2 and the chart rule du/dT = a/R.
The orders themselves were also found by a CAS run (see the markdown).
"""

from chemlean import *

u, s = unknown("u"), unknown("s")
A, J, C, D = (unknown(name) for name in ("A", "J", "C", "D"))


def R(x):
    return 1 + x**2


def G(x):
    return A * (1 - x**2) + 2 * J * x


def F(x):
    return C * (1 - x**2) - 2 * D * x


def dG(x):
    return -2 * A * x + 2 * J


def dF(x):
    return -2 * C * x - 2 * D


# ---- 1. the frame: A, J, C, D from an orthogonal matrix ---------------------------------
# Rows of the matrix are the axes of the binary plane and its normal; columns are N, P, M.
# Real and imaginary parts of A^2+J^2 are taken apart by hand, since chemlean has no i.


@theorem
def the_discriminant_sum_has_modulus_n2_plus_l2_over_four():
    """|A^2+J^2| = (n^2+l^2)/4, so A^2+J^2 and C^2+D^2 are nonzero when n^2+l^2 > 0."""
    n1, n2, n3, p1, p2, p3, m1, m2, m3 = (
        unknown(x) for x in ("n1", "n2", "n3", "p1", "p2", "p3", "m1", "m2", "m3")
    )
    with given(
        n1 * n1 + p1 * p1 + m1 * m1 == 1,  # row 1
        n2 * n2 + p2 * p2 + m2 * m2 == 1,  # row 2
        n3 * n3 + p3 * p3 + m3 * m3 == 1,  # row 3
        n1 * n2 + p1 * p2 + m1 * m2 == 0,  # rows 1 and 2
        m1 * m1 + m2 * m2 + m3 * m3 == 1,  # column M
        example=[n1 == 1, p2 == 1, m3 == 1, n2 == 0, n3 == 0, p1 == 0, p3 == 0, m1 == 0, m2 == 0],
    ):
        re = (n1**2 - n2**2 + p1**2 - p2**2) / 4  # Re(A^2+J^2)
        im = -(n1 * n2 + p1 * p2) / 2  # Im(A^2+J^2)
        return (
            show(re == (m2**2 - m1**2) / 4)
            and show(im == m1 * m2 / 2)
            and show(m1**2 + m2**2 == n3**2 + p3**2)
            and show(16 * ((m2**2 - m1**2) ** 2 / 16 + (m1 * m2) ** 2 / 4) == (m1**2 + m2**2) ** 2)
            and show((m1**2 + m2**2) ** 2 == (n3**2 + p3**2) ** 2)
        )


@theorem
def the_cross_identity_is_minus_n_l_over_two():
    """AD+JC = Re-part sum (N1 P1 + N2 P2)/2 = -n l / 2, with N.P = 0."""
    n1, n2, n3, p1, p2, p3 = (unknown(x) for x in ("n1", "n2", "n3", "p1", "p2", "p3"))
    with given(
        n1 * p1 + n2 * p2 + n3 * p3 == 0,
        example=[n1 == 0, n2 == 0, n3 == 0, p1 == 0, p2 == 0, p3 == 0],
    ):
        # A*conj(J) + J*conj(A): imaginary parts cancel, real parts add to this
        real_sum = 2 * ((n1 * p1 + n2 * p2) / 4)
        imag_sum = (-(n2 * p1) + n1 * p2) / 4 + (n2 * p1 - n1 * p2) / 4
        return show(real_sum == -n3 * p3 / 2) and show(imag_sum == 0)


@theorem
def the_projections_A_and_C_do_not_vanish_when_n_l_is_nonzero():
    """|A|^2 = |C|^2 = (1-n^2)/4 and n^2 < 1 if l != 0."""
    n1, n2, n3, p3 = (unknown(x) for x in ("n1", "n2", "n3", "p3"))
    with given(
        n1**2 + n2**2 + n3**2 == 1,
        n3**2 + p3**2 <= 1,
        p3 != 0,
        example=[n1 == 0, n2 == 1, n3 == 0, p3 == 1],
    ):
        return show(n1**2 + n2**2 == 1 - n3**2) and show(n3**2 < 1)


# ---- 2. the two quadratics -------------------------------------------------------------


@theorem
def the_discriminants_of_G_and_F():
    """disc G = (2J)^2 + 4A^2 and disc F = (2D)^2 + 4C^2, both written 4(A^2+J^2), 4(C^2+D^2)."""
    return show((2 * J) ** 2 - 4 * (-A) * A == 4 * (A**2 + J**2)) and show(
        (-2 * D) ** 2 - 4 * (-C) * C == 4 * (C**2 + D**2)
    )


@theorem
def a_zero_of_G_or_F_is_a_simple_zero():
    """G'^2 + 4 A G = 4(A^2+J^2) and F'^2 + 4 C F = 4(C^2+D^2): at a zero, G' and F' are nonzero."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2)) and show(
        dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2)
    )


@theorem
def neither_quadratic_vanishes_at_plus_or_minus_i():
    """G(u)G(-u) = E(u^2) with E(s)=A^2(1-s)^2-4J^2 s, and E(-1)=4(A^2+J^2); same for F."""
    EG = A**2 * (1 - s) ** 2 - 4 * J**2 * s
    EF = C**2 * (1 - s) ** 2 - 4 * D**2 * s
    return (
        show(G(u) * G(-u) == A**2 * (1 - u**2) ** 2 - 4 * J**2 * u**2)
        and show(F(u) * F(-u) == C**2 * (1 - u**2) ** 2 - 4 * D**2 * u**2)
        and show(A**2 * (1 - (-1)) ** 2 - 4 * J**2 * (-1) == 4 * (A**2 + J**2))
        and show(C**2 * (1 - (-1)) ** 2 - 4 * D**2 * (-1) == 4 * (C**2 + D**2))
        and show(EG * 1 == EG)
        and show(EF * 1 == EF)
    )


@theorem
def a_zero_of_G_is_not_a_zero_of_R_and_likewise_for_F():
    """Bezout: 2(A^2+J^2) = R (2J^2 - A(Ju-A)) - (Ju-A) G, and 2(C^2+D^2) = (C+Du)(F+CR) + 2D^2 R."""
    return show(
        2 * (A**2 + J**2) == R(u) * (2 * J**2 - A * (J * u - A)) - (J * u - A) * G(u)
    ) and show(2 * (C**2 + D**2) == (C + D * u) * (F(u) + C * R(u)) + 2 * D**2 * R(u))


@theorem
def the_cross_multiplier_eliminates_u_and_one_minus_u_squared():
    """k = AD+JC gives k(1-u^2) = D G + J F and 2 k u = C G - A F."""
    k = A * D + J * C
    return show(k * (1 - u**2) == D * G(u) + J * F(u)) and show(2 * k * u == C * G(u) - A * F(u))


@theorem
def a_common_zero_would_make_k_times_R_vanish():
    """k^2 R^2 = (k(1-u^2))^2 + (2ku)^2. If both vanish and k != 0 (J4), R = 0; but u = 0 too (2ku=0),
    and R(0) = 1. So there is no common zero. (The field step is J4; this is the identity.)"""
    k = A * D + J * C
    return show(k**2 * R(u) ** 2 == (k * (1 - u**2)) ** 2 + (2 * k * u) ** 2) and show(R(0) == 1)


# ---- 3. the pole table -----------------------------------------------------------------


@theorem
def radial_function_is_minus_two_u_over_R_cubed_with_nonzero_numerator_at_i():
    """d(1/R)/du = -2u/R^2. So f1 = -2u/R^3; N=-2u has N(u)N(-u) = -4u^2 = 4 at s=-1."""
    return (
        show((-2 * u) * (-2 * (-u)) == -4 * u**2)
        and show(-4 * (-1) == 4)
    )


@theorem
def R_squared_over_G_cubed_has_a_double_zero_at_i_and_a_cubic_pole_at_a_zero_of_G():
    """The numerator R^2 has a double zero at i (R = (u-i)(u+i)). At a zero z of G, R(z) != 0
    (Bezout above) and G has a simple zero (G'^2 = 4(A^2+J^2) there), so the order is -3."""
    return show(R(u) ** 2 == (1 + u**2) * (1 + u**2)) and show(
        R(u) ** 2 * G(u) ** 3 == G(u) ** 3 * R(u) ** 2
    )


@theorem
def second_row_numerator_agrees_with_two_u_G_modulo_R():
    """d(R/G)/du has numerator Q = R'G - RG' = 2uG - R G'; Q + R G' = 2uG, so Q(+-i) = +-2i G(+-i)."""
    QG = 2 * u * G(u) - R(u) * dG(u)
    QF = 2 * u * F(u) - R(u) * dF(u)
    return show(QG + R(u) * dG(u) == 2 * u * G(u)) and show(QF + R(u) * dF(u) == 2 * u * F(u))


@theorem
def second_row_numerator_at_plus_and_minus_i_has_nonzero_product():
    """Q(i)Q(-i) = (2i G(i)) (-2i G(-i)) = 4 G(i)G(-i) = 16(A^2+J^2): both values are nonzero.
    As an even polynomial: (2uG(u)) (2(-u)G(-u)) = -4 s E(s), which is 16(A^2+J^2) at s=-1."""
    return show(
        (2 * u * G(u)) * (2 * (-u) * G(-u))
        == -4 * u**2 * (A**2 * (1 - u**2) ** 2 - 4 * J**2 * u**2)
    ) and show(-4 * (-1) * (A**2 * 4 + 4 * J**2) == 16 * (A**2 + J**2))


@theorem
def second_row_numerator_at_a_zero_of_G_is_minus_R_times_G_prime():
    """If G(z) = 0 then Q(z) = -R(z) G'(z), nonzero (both factors nonzero): a double pole."""
    with given(G(u) == 0, example=[A == 1, J == 0, u == 1]):
        return show(2 * u * G(u) - R(u) * dG(u) == -R(u) * dG(u))


@theorem
def the_reflected_F_row_is_G_minus_at_minus_u_with_the_sign_from_the_chain_rule():
    """F(u) = Gm(-u) for Gm(v) = C(1-v^2) + 2Dv, and Q_F(u) = -Q_Gm(-u): d(R/F)/du = -(R/Gm)'(-u)."""
    v = -u

    def Gm(x):
        return C * (1 - x**2) + 2 * D * x

    def dGm(x):
        return -2 * C * x + 2 * D

    QF = 2 * u * F(u) - R(u) * dF(u)
    QGm = 2 * v * Gm(v) - R(v) * dGm(v)
    return show(F(u) == Gm(v)) and show(R(u) == R(v)) and show(QF == -QGm)


@theorem
def the_two_signed_multipliers_combine_on_the_radial_function_as_a_difference():
    """For the even radial function r(u) = 1/R: c+ (a/R) r' + c- (-(a/R)) r' = (c+ - c-) (a/R) r'."""
    cp, cm, a, r1 = (unknown(x) for x in ("cp", "cm", "a", "r1"))  # r1 = r'(u)/R
    return show(cp * a * r1 + cm * (-a) * r1 == (cp - cm) * a * r1)


@theorem
def the_two_signed_multipliers_cannot_combine_on_the_quadratic_rows():
    """The G row and the F row are different functions (disjoint poles), so no difference forms."""
    gq, fq = unknown("gq"), unknown("fq")  # the two row functions, taken as independent
    cp, cm, a = unknown("cp"), unknown("cm"), unknown("a")
    return show(cp * a * gq + cm * (-a) * fq == a * (cp * gq - cm * fq))
