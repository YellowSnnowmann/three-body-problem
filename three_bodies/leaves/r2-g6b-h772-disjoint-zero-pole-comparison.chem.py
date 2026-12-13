"""H772: disjoint zero-pole comparison (note 187, section 3), as a lemma on rational functions.

Lemma. Over a field K (characteristic 0, or p > 18), let a, A, C be nonzero, J, D any, with
  (H1) A^2+J^2 != 0 and C^2+D^2 != 0,   (H2) k = AD+JC != 0.
Put R=1+u^2, G=A(1-u^2)+2Ju, F=C(1-u^2)-2Du and
  f0 = -2 a u/R^3,  f1 = (a/R)(R/G)',  f2 = -(a/R)(R/F)',  f3 = R^2/G^3,  f4 = R^2/F^3.
Then 1, f0, ..., f4 are linearly independent over K, and the 18 x 5 matrix of
f_i^(m)(0), m = 1..18, has rank 5.

Joins by reading (no program here checks them; the markdown beside this file lists them):
  J1  Passing from the polynomial identity P(u) = 0 for the cleared combination to the vanishing
      of its quotients (P = G Q with G a nonzero polynomial gives Q = 0): K[u] is a domain.
  J2  The degree bound deg(D f_i) <= 18 and so "Taylor coefficients 0..18 vanish => zero".
  J3  A zero z of G exists in an algebraic closure (G has degree 2, A != 0). Real-to-formal:
      theorems are polynomial identities in unknowns, valid for any field values.
  J4  In a field, x*y = 0 and x != 0 give y = 0 (used in the markdown; here shown as a
      theorem with an explicit inverse).
  J5  Quotient rule (R/G)' = (R'G - RG')/G^2.
  J6  Rank over K from independence: kernel of Taylor map is the constants.
"""

from chemlean import *

u = unknown("u")
A, J, C, D, a = (unknown(x) for x in ("A", "J", "C", "D", "a"))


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


def WG(x):  # R'G - R G'
    return 2 * J * x**2 + 4 * A * x - 2 * J


def WF(x):  # R'F - R F'
    return -2 * D * x**2 + 4 * C * x + 2 * D


# ---- 1. disjointness and regularity ----------------------------------------------------


@theorem
def the_cross_identity_AF_minus_CG():
    """AF - CG = -2 k u with k = AD+JC; and k(1-u^2) = D G + J F."""
    k = A * D + J * C
    return show(A * F(u) - C * G(u) == -2 * k * u) and show(k * (1 - u**2) == D * G(u) + J * F(u))


@theorem
def a_common_zero_would_force_u_zero_and_then_A_zero():
    """2ku = CG - AF, so at a common zero k u = 0, hence u = 0 (k != 0, J4); but G(0) = A != 0.
    The identity and the two values at 0 are shown; the field step is J4."""
    k = A * D + J * C
    return show(2 * k * u == C * G(u) - A * F(u)) and show(G(0) == A) and show(F(0) == C)


@theorem
def a_zero_of_G_is_not_a_zero_of_F():
    """Same at the zero z of G: F(z) != 0, via 2kz = -A F(z) and k(1-z^2) = J F(z)."""
    k = A * D + J * C
    with given(G(u) == 0, example=[A == 1, J == 0, u == 1, C == 1, D == 1]):
        return (
            show(2 * k * u == -A * F(u))
            and show(k * (1 - u**2) == J * F(u))
            and show(k**2 * R(u) ** 2 == (J * F(u)) ** 2 + (A * F(u)) ** 2)
        )


@theorem
def a_zero_of_G_is_not_pole_of_R_and_simple():
    """Bezout: 2(A^2+J^2) = R(2J^2 - A(Ju-A)) - (Ju-A)G, and G'^2 + 4AG = 4(A^2+J^2)."""
    return show(2 * (A**2 + J**2) == R(u) * (2 * J**2 - A * (J * u - A)) - (J * u - A) * G(u)) and show(
        dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2)
    )


@theorem
def a_zero_of_F_is_not_pole_of_R_and_simple():
    """2(C^2+D^2) = (C+Du)(F+CR) + 2D^2 R, and F'^2 + 4CF = 4(C^2+D^2)."""
    return show(2 * (C**2 + D**2) == (C + D * u) * (F(u) + C * R(u)) + 2 * D**2 * R(u)) and show(
        dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2)
    )


@theorem
def the_second_row_numerators_are_quadratics():
    """R'G - RG' = 2Ju^2 + 4Au - 2J and R'F - RF' = -2Du^2 + 4Cu + 2D; at a zero of G, = -R G'."""
    return (
        show(2 * u * G(u) - R(u) * dG(u) == WG(u))
        and show(2 * u * F(u) - R(u) * dF(u) == WF(u))
    )


@theorem
def at_a_zero_of_G_the_second_row_numerator_is_minus_R_G_prime():
    with given(G(u) == 0, example=[A == 1, J == 0, u == 1]):
        return show(WG(u) == -R(u) * dG(u))


@theorem
def at_a_zero_of_F_the_second_row_numerator_is_minus_R_F_prime():
    with given(F(u) == 0, example=[C == 1, D == 0, u == 1]):
        return show(WF(u) == -R(u) * dF(u))


# ---- 2. the cleared combination --------------------------------------------------------
# S = c + c0 f0 + c1 f1 + c2 f2 + c3 f3 + c4 f4,  P = S * R^3 G^3 F^3.
c, c0, c1, c2, c3, c4 = (unknown(x) for x in ("c", "c0", "c1", "c2", "c3", "c4"))


def P(x):
    return (
        c * R(x) ** 3 * G(x) ** 3 * F(x) ** 3
        + c0 * (-2 * a * x) * G(x) ** 3 * F(x) ** 3
        + c1 * a * WG(x) * R(x) ** 2 * G(x) * F(x) ** 3
        - c2 * a * WF(x) * R(x) ** 2 * F(x) * G(x) ** 3
        + c3 * R(x) ** 5 * F(x) ** 3
        + c4 * R(x) ** 5 * G(x) ** 3
    )


@theorem
def the_cleared_terms_are_these_polynomials():
    """Numerators after multiplying by R^3 G^3 F^3: a W_G/(R G^2) gives a W_G R^2 G F^3, and
    R^2/G^3 gives R^5 F^3. Checked as the cancellation R^3 G^3 F^3 = (R G^2)(R^2 G F^3) etc."""
    return (
        show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == (R(u) * G(u) ** 2) * (R(u) ** 2 * G(u) * F(u) ** 3))
        and show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == (R(u) * F(u) ** 2) * (R(u) ** 2 * F(u) * G(u) ** 3))
        and show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == G(u) ** 3 * (R(u) ** 3 * F(u) ** 3))
        and show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == F(u) ** 3 * (R(u) ** 3 * G(u) ** 3))
        and show(WG(u) == 2 * u * G(u) - R(u) * dG(u))
        and show(WF(u) == 2 * u * F(u) - R(u) * dF(u))
    )


def QG(x):  # P = c3 R^5 F^3 + G Q3
    return (
        c * R(x) ** 3 * G(x) ** 2 * F(x) ** 3
        + c0 * (-2 * a * x) * G(x) ** 2 * F(x) ** 3
        + c1 * a * WG(x) * R(x) ** 2 * F(x) ** 3
        - c2 * a * WF(x) * R(x) ** 2 * F(x) * G(x) ** 2
        + c4 * R(x) ** 5 * G(x) ** 2
    )


def QF(x):  # P = c4 R^5 G^3 + F Q4
    return (
        c * R(x) ** 3 * G(x) ** 3 * F(x) ** 2
        + c0 * (-2 * a * x) * G(x) ** 3 * F(x) ** 2
        + c1 * a * WG(x) * R(x) ** 2 * G(x) * F(x) ** 2
        - c2 * a * WF(x) * R(x) ** 2 * G(x) ** 3
        + c3 * R(x) ** 5 * F(x) ** 2
    )


@theorem
def step_G_split_of_P():
    """P = c3 R^5 F^3 + G Q3. At a zero z of G: P(z) = c3 R^5 F^3 (so c3 = 0 by nonvanishing
    of R(z), F(z), J4). With c3 = 0, P = G Q3 and P = 0 gives Q3 = 0 (J1)."""
    return show(P(u) == c3 * R(u) ** 5 * F(u) ** 3 + G(u) * QG(u))


@theorem
def step_G_double_pole_value():
    """Q3 = c1 a W_G R^2 F^3 + G^2 (...). At a zero z of G, Q3(z) = c1 a W_G R^2 F^3, and
    W_G = 2uG - R G' gives W_G(z) = -R G'(z): Q3(z) = -c1 a R^3 G'(z) F^3, all factors but c1 nonzero."""
    rest = c * R(u) ** 3 * F(u) ** 3 - 2 * a * c0 * u * F(u) ** 3 - c2 * a * WF(u) * R(u) ** 2 * F(u) + c4 * R(u) ** 5
    return show(QG(u) == c1 * a * WG(u) * R(u) ** 2 * F(u) ** 3 + G(u) ** 2 * rest) and show(
        c1 * a * WG(u) * R(u) ** 2 * F(u) ** 3
        == c1 * a * (2 * u * G(u) - R(u) * dG(u)) * R(u) ** 2 * F(u) ** 3
    )


@theorem
def step_F_split_of_P():
    """P = c4 R^5 G^3 + F Q4. At a zero z of F, c4 = 0 (R(z), G(z) nonzero)."""
    return show(P(u) == c4 * R(u) ** 5 * G(u) ** 3 + F(u) * QF(u))


@theorem
def step_F_double_pole_value():
    """Q4 = -c2 a W_F R^2 G^3 + F^2 (...). At a zero z of F, W_F = 2uF - R F' gives
    Q4(z) = +c2 a R^3 F'(z) G^3, all factors but c2 nonzero."""
    rest = c * R(u) ** 3 * G(u) ** 3 + c0 * (-2 * a * u) * G(u) ** 3 + c1 * a * WG(u) * R(u) ** 2 * G(u) + c3 * R(u) ** 5
    return show(QF(u) == -c2 * a * WF(u) * R(u) ** 2 * G(u) ** 3 + F(u) ** 2 * rest) and show(
        -c2 * a * WF(u) * R(u) ** 2 * G(u) ** 3
        == -c2 * a * (2 * u * F(u) - R(u) * dF(u)) * R(u) ** 2 * G(u) ** 3
    )


# ---- 3. the last two functions: constant and common radial -----------------------------


@theorem
def the_common_radial_row_and_the_constant_are_independent():
    """With c1 = c2 = c3 = c4 = 0, P = G^3 F^3 (c R^3 - 2 a c0 u), so c R^3 - 2 a c0 u = 0
    as a polynomial (J1). u = 0 gives c = 0 and u = 1 gives 8c - 2 a c0 = 0, so c0 = 0 (a != 0)."""
    p0 = c * R(u) ** 3 - 2 * a * c0 * u
    return (
        show(
            P(u) - (c1 * a * WG(u) * R(u) ** 2 * G(u) * F(u) ** 3 - c2 * a * WF(u) * R(u) ** 2 * F(u) * G(u) ** 3
                    + c3 * R(u) ** 5 * F(u) ** 3 + c4 * R(u) ** 5 * G(u) ** 3)
            == G(u) ** 3 * F(u) ** 3 * p0
        )
        and show(p0 == c * (1 + u**2) ** 3 - 2 * a * c0 * u)
    )


@theorem
def evaluating_the_radial_polynomial_at_zero_and_one():
    c_, c0_, a_ = unknown("c_"), unknown("c0_"), unknown("a_")
    return show(c_ * R(0) ** 3 - 2 * a_ * c0_ * 0 == c_) and show(
        c_ * R(1) ** 3 - 2 * a_ * c0_ * 1 == 8 * c_ - 2 * a_ * c0_
    )


@theorem
def nonzero_factor_cancellation():
    """J4: x != 0, x y = 0 implies y = 0, shown with an explicit inverse."""
    x, y = unknown("x"), unknown("y")
    with given(x != 0, x * y == 0, example=[x == 1, y == 0]):
        return show(y == (1 / x) * (x * y))


# ---- 4. assembly: independence, then the Taylor rank ----------------------------------


@theorem
def the_six_functions_are_independent():
    """1, f0..f4 are linearly independent: the steps above, in the order c3, c1, c4, c2, then (c, c0).

    The identities above are shown. Three steps are by reading: the nonvanishing of R(z), F(z), G'(z)
    at a zero z of G (and of R, G, F' at a zero of F) from the Bezout and cross identities; P = 0 as a
    polynomial identity from S = 0 in K(u); and the cancellation of a polynomial factor (J1)."""
    return (
        the_cross_identity_AF_minus_CG()
        and step_G_split_of_P()
        and step_G_double_pole_value()
        and step_F_split_of_P()
        and step_F_double_pole_value()
        and the_common_radial_row_and_the_constant_are_independent()
        and sorry("S1: from S = 0 as rational functions, P = S R^3 G^3 F^3 = 0 as a polynomial, and the cancellation of G from G Q = 0 (K[u] is a domain)")
    )


@theorem
def the_taylor_rank_is_five_with_orders_up_to_eighteen():
    """The 18 x 5 matrix f_i^(m)(0), m = 1..18, has rank 5, over any field of characteristic 0 or p > 18."""
    return the_six_functions_are_independent() and sorry(
        "S2: deg(R^3 G^3 F^3 f_i) <= 18, so S with Taylor coefficients 0..18 all zero is zero; "
        "then a kernel vector of the matrix gives sum c_i f_i = const, hence c_i = 0 by independence"
    )
