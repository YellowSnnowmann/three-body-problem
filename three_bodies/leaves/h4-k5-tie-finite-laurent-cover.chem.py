"""h4-k5-tie-finite-laurent-cover: finite derivative functionals for the note-187 tie.

Slug h4-k5-tie-finite-laurent-cover (core k5, subtree H, node H7/H773, note 187). Every claim
below is a polynomial or exact-rational identity in the data a, A, C, J, D, u unless a named
sorry says otherwise. The analytic (Laurent / finite-Taylor) steps are written in full in the
markdown beside this file; chemlean has no power series, so the steps that cannot be a polynomial
identity are named sorries here.

Three stages, one convention (constants even in sigma), the tie sign not used:
  Stage A (note-181 range, H772). The five functions
      f0 = -2 a u/R^3,  f1 = (a/R)(R/G)',  f2 = -(a/R)(R/F)',  f3 = R^2/G^3,  f4 = R^2/F^3
    are independent modulo constants. Clearing by D = R^3 G^3 F^3 (degree 18) gives a finite
    Taylor matrix of orders 1..18 with rank 5, hence a nonzero 5x5 minor.
  Stage B (note-130 range, below difference 6, H773 reduced list). The three functions
      phi = -2 a u/R^3,  B1G = (a/R)(R/G)',  B1F = (a/R)(R/F)'
    are independent modulo constants, by their pole orders 3, 2, 2 at the three pole families
    (u = +-i; the zeros of G; the zeros of F).
  Stage C (order six). T = [A p^2 + C m^2]/R^5, p = n(1-u^2)+2 l u, m = n(1-u^2)-2 l u, has a
    fifth-order pole at u = +-i with coefficient 4[(n+il)^2 A + (n-il)^2 C]/(32 i), nonzero
    when D != 0. So T is outside the whole lower-pole span V4 = {pole order <= 4 at +-i} + K.

Joins by reading (no program here checks them; the markdown lists them with sources):
  J1  The three function lists are exactly the rows of notes 181 sec 5 / 129 (3),(4) / 130 sec 2-4
      and 187 sec 2-4 (five H772 functions; radial, B1+-, A_a; the fixed term T). Read.
  J2  Sigma data: A = C, D = -J, N2 = 0, and the doubling factor 2 (r2-g6b-sigma leaf sec 5-6).
      Read.
  J3  The radial scalar is c_+ - c_- == -i c (M_p/p) N1(t^p) up to a unit (r2-g6b-cplus-minus
      leaf (star)). Case (a): present at difference 5. Case (b): N1 = 0 or a Wieferich prime,
      absent below p/l. Read; (star) itself is proved there given its join 4.
  J4  T is the order-six fixed function of note 129 (4) after merging the radii, D = 3 c M_(p+2)/4
      carries no N1 (r3-k5-tie-n1-zero leaf sec 3, 7). Read.
"""

from chemlean import *

u = unknown("u")
A, C, J, D, a = (unknown(x) for x in ("A", "C", "J", "D", "a"))
n, l, N1, N2 = (unknown(x) for x in ("n", "l", "N1", "N2"))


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


def WG(x):  # R' G - R G'
    return 2 * J * x**2 + 4 * A * x - 2 * J


def WF(x):  # R' F - R F'
    return -2 * D * x**2 + 4 * C * x + 2 * D


# ---- complex numbers carried as (re, im) pairs over the exact rationals ---------------------


def cm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def ca(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cneg(x):
    return (-x[0], -x[1])


def cpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = cm(r, x)
    return r


# ============================================================================================
# 0. setup: the cross identities, simple zeros, and the poles at u = +-i
# ============================================================================================


@theorem
def cross_identity_AF_minus_CG():
    """AF - CG = -2 k u with k = AD + JC, and k (1-u^2) = D G + J F."""
    k = A * D + J * C
    return show(A * F(u) - C * G(u) == -2 * k * u) and show(k * (1 - u**2) == D * G(u) + J * F(u))


@theorem
def a_zero_of_G_is_simple_and_off_the_critical_points():
    """G'^2 + 4 A G = 4(A^2+J^2); 2(A^2+J^2) = R (2J^2 - A(Ju-A)) - (Ju-A) G. So at a zero z of
    G, G'(z)^2 = 4(A^2+J^2) != 0 and R(z) != 0; G has degree 2 (A != 0)."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2)) and show(
        R(u) * (2 * J**2 - A * (J * u - A)) - (J * u - A) * G(u) == 2 * (A**2 + J**2)
    )


@theorem
def a_zero_of_F_is_simple_and_off_the_critical_points():
    """F'^2 + 4 C F = 4(C^2+D^2); 2(C^2+D^2) = (C+Du)(F+CR) + 2 D^2 R."""
    return show(dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2)) and show(
        (C + D * u) * (F(u) + C * R(u)) + 2 * D**2 * R(u) == 2 * (C**2 + D**2)
    )


@theorem
def a_zero_of_G_is_not_a_zero_of_F():
    """2 k u = C G - A F and k (1-u^2) = D G + J F; at a common zero k^2 R^2 = 0 forces k = 0 or
    R = 0, and then G(0) = A != 0. Shown: the two cross equations and G(0) = A, F(0) = C."""
    k = A * D + J * C
    return (
        show(2 * k * u == C * G(u) - A * F(u))
        and show(G(0) == A)
        and show(F(0) == C)
        and show(k**2 * R(u) ** 2 == (D * G(u) + J * F(u)) ** 2 + (C * G(u) - A * F(u)) ** 2 / 1)
    )


@theorem
def the_radial_function_has_an_exact_cubic_pole_at_i():
    """R = (u-i)(u+i). -2 a u = (a/4)(2u)^3 - 2 a u R. So the coefficient of (u-i)^-3 in
    phi = -2 a u/R^3 is a/4 (and the same at -i); nonzero when a != 0. Also R^3 phi = -2 a u."""
    with given(a != 0):
        return show(-2 * a * u == (a / 4) * (2 * u) ** 3 - 2 * a * u * R(u)) and show(a / 4 != 0)


@theorem
def the_second_rows_have_at_most_a_simple_pole_at_the_critical_points():
    """W_G = R' G - R G' = 2 J u^2 + 4 A u - 2 J and W_F = R' F - R F' = -2 D u^2 + 4 C u + 2 D
    are quadratics (the u^3 terms cancel). With G(+-i) = 2(A +- iJ) != 0 and
    F(+-i) = 2(C -+ iD) != 0, B1G = a W_G/(R G^2) and B1F = -a W_F/(R F^2) have at most a simple
    pole at u = +-i: only one factor R = (u-i)(u+i) sits in their denominators."""
    return show(WG(u) == 2 * u * G(u) - R(u) * dG(u)) and show(WF(u) == 2 * u * F(u) - R(u) * dF(u))


# ============================================================================================
# 1. Stage A: the five H772 functions, cleared combination, rank-five conclusion
# ============================================================================================


@theorem
def stageA_cleared_denominators_are_these_products():
    """f0 = -2 a u/R^3, f1 = a W_G/(R G^2), f2 = -a W_F/(R F^2), f3 = R^2/G^3, f4 = R^2/F^3.
    Clearing by D = R^3 G^3 F^3 (degree 18) gives the five numerators used in PA below."""
    return (
        show(
            R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == (R(u) * G(u) ** 2) * (R(u) ** 2 * G(u) * F(u) ** 3)
        )
        and show(
            R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == (R(u) * F(u) ** 2) * (R(u) ** 2 * F(u) * G(u) ** 3)
        )
        and show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == G(u) ** 3 * (R(u) ** 3 * F(u) ** 3))
        and show(R(u) ** 3 * G(u) ** 3 * F(u) ** 3 == F(u) ** 3 * (R(u) ** 3 * G(u) ** 3))
        and show(R(u) ** 5 == R(u) ** 3 * R(u) ** 2)
    )


c, c0, c1, c2, c3, c4 = (unknown(x) for x in ("c", "c0", "c1", "c2", "c3", "c4"))


def PA(x):
    """The cleared combination c + c0 f0 + c1 f1 + c2 f2 + c3 f3 + c4 f4, times R^3 G^3 F^3."""
    return (
        c * R(x) ** 3 * G(x) ** 3 * F(x) ** 3
        + c0 * (-2 * a * x) * G(x) ** 3 * F(x) ** 3
        + c1 * a * WG(x) * R(x) ** 2 * G(x) * F(x) ** 3
        - c2 * a * WF(x) * R(x) ** 2 * F(x) * G(x) ** 3
        + c3 * R(x) ** 5 * F(x) ** 3
        + c4 * R(x) ** 5 * G(x) ** 3
    )


def QG_A(x):  # PA = c3 R^5 F^3 + G QG_A
    return (
        c * R(x) ** 3 * G(x) ** 2 * F(x) ** 3
        + c0 * (-2 * a * x) * G(x) ** 2 * F(x) ** 3
        + c1 * a * WG(x) * R(x) ** 2 * F(x) ** 3
        - c2 * a * WF(x) * R(x) ** 2 * F(x) * G(x) ** 2
        + c4 * R(x) ** 5 * G(x) ** 2
    )


def QF_A(x):  # PA = c4 R^5 G^3 + F QF_A
    return (
        c * R(x) ** 3 * G(x) ** 3 * F(x) ** 2
        + c0 * (-2 * a * x) * G(x) ** 3 * F(x) ** 2
        + c1 * a * WG(x) * R(x) ** 2 * G(x) * F(x) ** 2
        - c2 * a * WF(x) * R(x) ** 2 * G(x) ** 3
        + c3 * R(x) ** 5 * F(x) ** 2
    )


@theorem
def stageA_split_at_a_zero_of_G():
    """PA = c3 R^5 F^3 + G QG_A. At a zero z of G: c3 R(z)^5 F(z)^3 = 0, so c3 = 0; then QG_A = 0.
    QG_A = c1 a W_G R^2 F^3 + G^2(...); at z, W_G = -R G', so 0 = -c1 a R(z)^3 G'(z) F(z)^3, and
    c1 = 0."""
    rest = (
        c * R(u) ** 3 * F(u) ** 3
        - 2 * a * c0 * u * F(u) ** 3
        - c2 * a * WF(u) * R(u) ** 2 * F(u)
        + c4 * R(u) ** 5
    )
    return (
        show(PA(u) == c3 * R(u) ** 5 * F(u) ** 3 + G(u) * QG_A(u))
        and show(QG_A(u) == c1 * a * WG(u) * R(u) ** 2 * F(u) ** 3 + G(u) ** 2 * rest)
        and show(WG(u) == 2 * u * G(u) - R(u) * dG(u))
    )


@theorem
def stageA_split_at_a_zero_of_F():
    """PA = c4 R^5 G^3 + F QF_A; at a zero w of F, c4 = 0; then QF_A = -c2 a W_F R^2 G^3 + F^2(...),
    W_F = -R F' at w, so c2 = 0."""
    rest = (
        c * R(u) ** 3 * G(u) ** 3
        + c0 * (-2 * a * u) * G(u) ** 3
        + c1 * a * WG(u) * R(u) ** 2 * G(u)
        + c3 * R(u) ** 5
    )
    return (
        show(PA(u) == c4 * R(u) ** 5 * G(u) ** 3 + F(u) * QF_A(u))
        and show(QF_A(u) == -c2 * a * WF(u) * R(u) ** 2 * G(u) ** 3 + F(u) ** 2 * rest)
        and show(WF(u) == 2 * u * F(u) - R(u) * dF(u))
    )


@theorem
def stageA_radial_and_constant_cancel():
    """With c1 = c2 = c3 = c4 = 0, PA = G^3 F^3 (c R^3 - 2 a c0 u), so c R^3 = 2 a c0 u. u = 0
    gives c = 0; u = 1 gives 8c - 2 a c0 = 0, and a != 0, char != 2 give c0 = 0."""
    p0 = c * R(u) ** 3 - 2 * a * c0 * u
    return (
        show(
            PA(u)
            - (
                c1 * a * WG(u) * R(u) ** 2 * G(u) * F(u) ** 3
                - c2 * a * WF(u) * R(u) ** 2 * F(u) * G(u) ** 3
                + c3 * R(u) ** 5 * F(u) ** 3
                + c4 * R(u) ** 5 * G(u) ** 3
            )
            == G(u) ** 3 * F(u) ** 3 * p0
        )
        and show(p0 == c * (1 + u**2) ** 3 - 2 * a * c0 * u)
        and show(c * R(0) ** 3 - 2 * a * c0 * 0 == c)
        and show(c * R(1) ** 3 - 2 * a * c0 * 1 == 8 * c - 2 * a * c0)
    )


@theorem
def stageA_nonzero_factor_cancellation():
    """Field fact used five times: x != 0 and x y = 0 give y = 0 (explicit inverse)."""
    x = unknown("x")
    y = unknown("y")
    with given(x != 0, x * y == 0, example=[x == 1, y == 0]):
        return show(y == (1 / x) * (x * y))


@theorem
def stageA_the_five_functions_are_independent_mod_constants():
    """Assembly of Stage A: the pole eliminations force c3 = c1 = c4 = c2 = c = c0 = 0, so
    1, f0, f1, f2, f3, f4 are independent modulo constants. One read step (S-laurentA)."""
    return (
        cross_identity_AF_minus_CG()
        and a_zero_of_G_is_simple_and_off_the_critical_points()
        and a_zero_of_F_is_simple_and_off_the_critical_points()
        and a_zero_of_G_is_not_a_zero_of_F()
        and stageA_split_at_a_zero_of_G()
        and stageA_split_at_a_zero_of_F()
        and stageA_radial_and_constant_cancel()
        and stageA_nonzero_factor_cancellation()
        and sorry(
            "S-laurentA: at a simple zero z of G, R^2/G^3 has leading coefficient R(z)^2/G'(z)^3 "
            "and (a/R)(R/G)' has -a/G'(z); at a simple zero w of F the same with R/F; read off "
            "from G(z+du) = du (G'(z) - A du). Textbook Laurent expansion; full in the .md."
        )
    )


@theorem
def stageA_finite_taylor_matrix_has_rank_five():
    """The 18 x 5 matrix M[m,i] = f_i^(m)(0), m = 1..18, has rank 5 over any field of
    characteristic 0 or p > 18: a kernel vector makes S = sum c_i f_i satisfy S - S(0) = O(u^19),
    a polynomial of degree <= 18 divisible by u^19, hence 0, so S is constant, so c_i = 0."""
    return stageA_the_five_functions_are_independent_mod_constants() and sorry(
        "S-taylorA: deg(R^3 G^3 F^3 f_i) <= 18 for each i, so a combination with all Taylor "
        "coefficients 1..18 zero is identically zero; then a kernel vector gives a constant "
        "combination, so it is 0 by independence. Textbook; full in the .md."
    )


# ============================================================================================
# 2. Stage B: the reduced H773 list {phi, B1G, B1F}, poles 3, 2, 2, independence
# ============================================================================================


@theorem
def stageB_the_three_pole_orders_are_three_two_two():
    """phi = -2 a u/R^3 has an exact cubic pole at u = +-i; B1G = (a/R)(R/G)' has an exact double
    pole at each zero z of G (R G^2 B1G = a W_G, W_G(z) = -R(z)G'(z) != 0); B1F the same at each
    zero w of F. The two zero sets are disjoint and off u = +-i (section 0)."""
    return (
        the_radial_function_has_an_exact_cubic_pole_at_i()
        and the_second_rows_have_at_most_a_simple_pole_at_the_critical_points()
        and show(WG(u) == 2 * u * G(u) - R(u) * dG(u))
        and show(WF(u) == 2 * u * F(u) - R(u) * dF(u))
        and sorry(
            "S-laurentB: B1G's leading double-pole coefficient at a zero z of G is -a/G'(z) "
            "(nonzero), B1F's is +a/F'(w) at a zero w of F; textbook Laurent expansion."
        )
    )


@theorem
def stageB_the_three_functions_are_independent_mod_constants():
    """If c0 phi + c1 B1G + c2 B1F is constant: the order-3 pole at u = i forces c0 = 0 (only phi
    has it, coefficient a/4 != 0); the double pole at a zero z of G forces c1 = 0; the double pole
    at a zero w of F forces c2 = 0. Hence independent modulo constants."""
    return (
        stageB_the_three_pole_orders_are_three_two_two()
        and a_zero_of_G_is_not_a_zero_of_F()
        and stageA_nonzero_factor_cancellation()
    )


@theorem
def stageB_finite_taylor_matrix_has_rank_three():
    """The finite Taylor matrix of phi, B1G, B1F (orders 1..M, M >= 14) has rank 3: clearing by
    R^3 G^2 F^2 (degree 6 + 4 + 4 = 14) bounds the numerator degree by 14, so M = 14 suffices."""
    return stageB_the_three_functions_are_independent_mod_constants() and sorry(
        "S-taylorB: deg(R^3 G^2 F^2 * phi) = 1 + 4 + 4 = 9, deg(R^3 G^2 F^2 * B1G) = 10, "
        "deg(R^3 G^2 F^2 * B1F) = 10, deg(R^3 G^2 F^2) = 6 + 4 + 4 = 14; so a combination with "
        "all Taylor coefficients 1..14 zero is zero. Textbook; full in the .md."
    )


# ============================================================================================
# 3. Stage C: the order-six fixed function T against the lower-pole span
# ============================================================================================


@theorem
def stageC_fifth_pole_numerator_is_the_quadratic_form():
    """T = (A p^2 + C m^2)/R^5 with p = n(1-u^2)+2 l u, m = n(1-u^2)-2 l u. Then
    p^2 - m^2 = 8 n l u(1-u^2). At u = i, 1-u^2 = 2, p = 2(n+il), m = 2(n-il), so the numerator
    A p^2 + C m^2 is 4[(n+il)^2 A + (n-il)^2 C]; at u = -i the two conjugates swap. Pairs."""
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    return (
        show(p**2 - m**2 == 8 * n * l * u * (1 - u**2))
        and show(p + m == 2 * n * (1 - u**2))
        and show(p - m == 4 * l * u)
    )


@theorem
def stageC_determinant_of_the_pole_system():
    """With alpha = n + i l and abar = n - i l, alpha^2 + abar^2 = 2(n^2 - l^2) and
    alpha^2 - abar^2 = 4 i n l. The determinant of [[alpha^2, abar^2], [abar^2, alpha^2]] is
    (alpha^2 - abar^2)(alpha^2 + abar^2) = 8 i n l (n^2 - l^2), nonzero under 187's hypotheses.
    Carried as (re, im) pairs."""
    alpha = (n, l)
    abar = (n, -l)
    a2 = cpow(alpha, 2)
    b2 = cpow(abar, 2)
    ssum = ca(a2, b2)  # alpha^2 + abar^2
    sdiff = ca(a2, cneg(b2))  # alpha^2 - abar^2
    det = cm(sdiff, ssum)  # (alpha^2 - abar^2)(alpha^2 + abar^2)
    return (
        show(ssum == (2 * (n**2 - l**2), 0))
        and show(sdiff == (0, 4 * n * l))
        and show(det == (0, 8 * n * l * (n**2 - l**2)))
    )


@theorem
def stageC_T_is_outside_the_lower_pole_span():
    """V4 = {rational functions regular after multiplication by R^4 at u = +-i} + constants. If
    D T + s + k is constant with s in the span, D != 0, then R^4(D T + s + k) is regular at +-i;
    but R^4 s and R^4 k are regular and R^4 T = (A p^2 + C m^2)/R is not (numerator nonzero at
    +-i). Contradiction. Hence T is not in V4."""
    return (
        stageC_fifth_pole_numerator_is_the_quadratic_form()
        and stageC_determinant_of_the_pole_system()
        and sorry(
            "S-degreeC: 4[(n+il)^2 A + (n-il)^2 C] != 0 when nl(n^2-l^2) != 0 and A, C != 0 "
            "(its determinant 8 i nl(n^2-l^2) is a unit); and every element of V4 times R^4 is "
            "regular at +-i. Textbook; written in full in the .md."
        )
    )


# ============================================================================================
# 4. Sigma: F = G, the doubling factor 2, and the N1 = 0 order-six coefficient
# ============================================================================================


@theorem
def sigma_F_equals_G():
    """On Sigma, C = A and D = -J, so F(u) = C(1-u^2) - 2 D u = A(1-u^2) + 2 J u = G(u).
    Shown: the substitution D -> -J, C -> A turns F into G."""
    return show(A * (1 - u**2) - 2 * (-J) * u == A * (1 - u**2) + 2 * J * u) and show(
        A * (1 - u**2) - 2 * (-J) * u == G(u)
    )


@theorem
def sigma_the_tie_doubles():
    """On Sigma each signed row has kappa_+ = kappa_- and Phi_-(-T) = Phi_+(T), so the two signed
    terms add to 2 kappa_+ Phi_+(T). With (e1, e2) in {0,2}^2 (K1), the row scalars are even in
    sigma, so no row cancels: eps * c = 0 only when eps = 0 or c = 0, and eps = 2 gives 2c."""
    c1 = unknown("c1")
    c2 = unknown("c2")
    return (
        show(2 * c1 == c1 + c1)
        and show(0 * c1 == 0)
        and show(0 * c2 == 0)
        and show(2 * c2 == c2 + c2)
    )


@theorem
def sigma_order_six_fifth_pole_survives():
    """On Sigma A = C: the fifth-pole numerator 4[(n+il)^2 A + (n-il)^2 C] = 4 A[(n+il)^2+(n-il)^2]
    = 8 A (n^2 - l^2), nonzero because A = N1/2 != 0 and n^2 - l^2 != 0 on Sigma. Pairs."""
    alpha = (n, l)
    abar = (n, -l)
    ssum = ca(cpow(alpha, 2), cpow(abar, 2))  # = 2(n^2 - l^2)
    coeff = cm((4 * A, 0), ssum)  # 4 A * ssum
    return show(ssum == (2 * (n**2 - l**2), 0)) and show(coeff == (8 * A * (n**2 - l**2), 0))


@theorem
def sigma_case_b_N1_zero_factors_T():
    """Case (b), N1 = 0: A = -i N2/2, C = -A. Then A p^2 + C m^2 = A(p^2 - m^2) = 8 n l A u (1-u^2),
    so T = 8 n l A u(1-u^2)/R^5. Shown as a polynomial identity in u."""
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    return show(A * p**2 + (-A) * m**2 == 8 * n * l * A * u * (1 - u**2))


@theorem
def sigma_case_b_fifth_pole_coefficient_is_nlN2_over_4i():
    """Case (b): with A = -i N2/2 the fifth-pole numerator of T = 8 n l A u(1-u^2)/R^5 at u = i is
    8 n l N2; (2i)^5 = 32 i, so the coefficient of (u-i)^-5 is 8 n l N2/(32 i) = n l N2/(4 i),
    the same at u = -i. Nonzero iff n l N2 != 0. Carried as pairs."""
    Av = (0, -N2 / 2)
    ui = (0, 1)
    oneminusu2 = (1 - ui[0] ** 2 + ui[1] ** 2, -2 * ui[0] * ui[1])  # 1 - i^2 = (2, 0)
    uu = cm(ui, oneminusu2)  # u(1-u^2) at u=i = (0, 2)
    num = cm(cm((8 * n * l, 0), Av), uu)  # 8 n l A u(1-u^2) at u=i
    with given(example=[n == 3 / 5, l == 1 / 5, N2 == 4 / 5]):
        return (
            show(oneminusu2 == (2, 0))
            and show(uu == (0, 2))
            and show(num == (8 * n * l * N2, 0))
            and show(cpow((0, 2), 5) == (0, 32))
        )


# ============================================================================================
# 5. assembly: inconsistency in both note-181 and note-130 ranges
# ============================================================================================


@theorem
def the_tie_is_inconsistent_on_both_ranges():
    """Assembly. Stage A closes the note-181 range; Stage B closes the note-130 range below
    difference 6; Stage C closes order six. On Sigma the same with the doubling factor 2 (F = G),
    and case (b) (N1 = 0 or Wieferich) has the order-five coefficient n l N2/(4 i). The steps by
    reading are named J1, J2, J3, J4 and S-laurentA, S-taylorA, S-laurentB, S-taylorB, S-degreeC."""
    return (
        stageA_finite_taylor_matrix_has_rank_five()
        and stageB_finite_taylor_matrix_has_rank_three()
        and stageC_T_is_outside_the_lower_pole_span()
        and sigma_F_equals_G()
        and sigma_the_tie_doubles()
        and sigma_order_six_fifth_pole_survives()
        and sigma_case_b_N1_zero_factors_T()
        and sigma_case_b_fifth_pole_coefficient_is_nlN2_over_4i()
        and sorry("J1: the three function lists are the note 181/129/130/187 rows (read)")
        and sorry("J2: Sigma data A = C, D = -J, N2 = 0 and the doubling factor 2 (read)")
        and sorry(
            "J3: the radial scalar c_+ - c_- == -i c (M_p/p) N1(t^p); case (a) present at "
            "difference 5, case (b) (N1 = 0 or Wieferich) absent below p/l (read)"
        )
        and sorry(
            "J4: T is the order-six fixed function of note 129 (4); D = 3 c M_(p+2)/4 has no N1"
        )
    )


# Prints:
#
#     h4-k5-tie-finite-laurent-cover: polynomial identities verified
#
@main
def report():
    print("h4-k5-tie-finite-laurent-cover: polynomial identities verified")
