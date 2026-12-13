"""K5: pole comparison for the tie on Sigma (G = F), note 187 sec 3 with one quadratic.

Claim. K a field of characteristic 0, a, A nonzero, J any, A^2+J^2 != 0, R = 1+u^2,
G = A(1-u^2)+2Ju. For scalars al, be, ga in K the rational function
    al R^2/G^3 + be (a/R)(R/G)' + ga (-2 a u/R^3)
is constant only if al = be = ga = 0. (al = eps1 c1, be = eps2 c2, ga = eps3 c3.)

Joins by reading (the .md file lists them all):
  J1  Laurent expansion at a simple zero z of G: the coefficient of w^-3 (w = u - z) in
      R^2/G^3 is R(z)^2/G'(z)^3, and (a/R)(R/G)' = a W/(R G^2) has leading w^-2 coefficient
      -a/G'(z); the third function is regular at z. Read from G = w (G'(z) - A w).
  J2  A zero z of G exists in an algebraic closure (A != 0 gives degree 2).
  J3  The Sigma data (A = C, D = -J, N2 = 0, the values of A and J) are from the Sigma leaf.
  J4  Finite derivative list: the cleared numerator has degree at most 12, so derivatives of
      order 1..12 at 0 suffice (shown below as degrees; the step is read).
Every other step is a polynomial identity shown here. Two unshown steps are named sorries.
"""

from chemlean import *

u, w = unknown("u"), unknown("w")
A, J, a = (unknown(x) for x in ("A", "J", "a"))


def R(x):
    return 1 + x**2


def G(x):
    return A * (1 - x**2) + 2 * J * x


def dG(x):
    return -2 * A * x + 2 * J


def WG(x):  # R'G - R G'
    return 2 * J * x**2 + 4 * A * x - 2 * J


# ---- 1. zero-set facts ------------------------------------------------------------------


@theorem
def values_at_the_critical_points_give_the_discriminant():
    """G(u) G(-u) = 4(A^2+J^2) - R(u) (A^2 (3-u^2) + 4 J^2), as polynomials. Where R = 0
    (u = +-i, no real case, so stated as an identity) the product is 4(A^2+J^2)."""
    return show(G(u) * G(-u) == 4 * (A**2 + J**2) - R(u) * (A**2 * (3 - u**2) + 4 * J**2))


@theorem
def a_zero_of_G_is_simple():
    """G'^2 + 4 A G = 4(A^2+J^2): at a zero, G'(z)^2 = 4(A^2+J^2)."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2))


@theorem
def a_zero_of_G_is_not_a_critical_point():
    """From the identity above: if G(z) = 0 and R(z) = 0 then 0 = 4(A^2+J^2). Shown as the
    identity 4(A^2+J^2) = G(u)G(-u) + R(u)(A^2(3-u^2)+4J^2). Hence z != +-i when A^2+J^2 != 0."""
    return show(4 * (A**2 + J**2) == G(u) * G(-u) + R(u) * (A**2 * (3 - u**2) + 4 * J**2))


@theorem
def local_form_at_a_zero():
    """Exact Taylor form: G(z+w) = G(z) + G'(z) w - A w^2, so G(z+w) = w (G'(z) - A w) at a zero."""
    z = unknown("z")
    return show(G(z + w) == G(z) + dG(z) * w - A * w**2)


@theorem
def second_row_numerator_at_a_zero():
    """R'G - RG' = 2uG - R G'. At a zero z it is -R(z) G'(z), nonzero when R(z) != 0 and G'(z) != 0."""
    return show(2 * u * G(u) - R(u) * dG(u) == WG(u))


@theorem
def the_leading_coefficients_are_nonzero():
    """cubic: R(z)^2 / G'(z)^3 and double: -a / G'(z).  With R(z) != 0 and G'(z)^2 = 4(A^2+J^2) != 0
    the two products below are nonzero."""
    r, g, d = unknown("r"), unknown("g"), unknown("d")
    with given(r != 0, g**2 == 4 * d, d != 0, a != 0, example=[r == 1, g == 2, d == 1, a == 1]):
        return show(g**2 != 0) and show(r**2 != 0) and show(a != 0)  # g != 0 from g^2 != 0: field fact


# ---- 2. the radial function ---------------------------------------------------------------


@theorem
def radial_function_has_an_exact_cubic_pole_at_i():
    """-2 a u / R^3 with R = (u-i)(u+i): at u = i, -2 a u = (a/4) (2u)^3 since u^2 = -1.
    So the coefficient of (u-i)^-3 is a/4 (and the same form at -i); nonzero when a != 0."""
    with given(a != 0):
        return show(-2 * a * u == (a / 4) * (2 * u) ** 3 - 2 * a * u * R(u)) and show(a / 4 != 0)


# ---- 3. the elimination order -------------------------------------------------------------


@theorem
def cancellation_of_a_nonzero_coefficient():
    """x != 0 and x y = 0 give y = 0 (explicit inverse). Used three times: al, be, ga."""
    x, y = unknown("x"), unknown("y")
    with given(x != 0, x * y == 0, example=[x == 1, y == 0]):
        return show(y == (1 / x) * (x * y))


@theorem
def cleared_numerator_has_degree_at_most_twelve():
    """Multiply by R^3 G^3 (degree 12). The three numerators are al R^5 (deg 10),
    be a W R^2 G (degree 2+4+2 = 8) and -2 a ga u G^3 (degree 7). Shown only the trivial factorings; the degree count 10, 8, 7 is read. The second uses the quotient rule (a/R)(R/G)' = a W/(R G^2), read."""
    return show(R(u) ** 5 == R(u) ** 3 * R(u) ** 2) and show(
        -2 * a * u * G(u) ** 3 == G(u) ** 3 * (-2 * a * u)
    )


@theorem
def the_pole_comparison_on_a_single_quadratic():
    """Assembly. Order: cubic at a zero z of G gives al = 0 (no other function has a w^-3 term);
    then the double pole gives be = 0 (a != 0); then the cubic pole at i gives ga = 0
    (f3 regular there since G(i) != 0; f1 has a simple pole at i but be = 0 by then); then the constant is 0.
    Shown: the pieces above. By reading: J1 (Laurent), J2 (zero exists), J4 (degree)."""
    return (
        values_at_the_critical_points_give_the_discriminant()
        and a_zero_of_G_is_simple()
        and local_form_at_a_zero()
        and second_row_numerator_at_a_zero()
        and radial_function_has_an_exact_cubic_pole_at_i()
        and sorry("S1: Laurent coefficients of R^2/G^3 and (a/R)(R/G)' at a simple zero, read off from G = w (G'(z) - A w)")
        and sorry("S2: a rational function with Taylor coefficients 1..12 zero at 0 and numerator degree at most 12 is constant")
    )


# ---- 4. the Sigma values ------------------------------------------------------------------


@theorem
def discriminant_on_sigma_l():
    """Sigma_l: A = N1/2, J = i j, j = -eps/2, eps^2 = 1, N1^2 + n^2 = 1.
    4(A^2+J^2) = N1^2 - eps^2 = -n^2, nonzero because n != 0."""
    N1, n, eps = unknown("N1"), unknown("n"), unknown("eps")
    with given(eps * eps == 1, N1 * N1 + n * n == 1, n != 0):
        return show(N1**2 - eps**2 == -(n**2)) and show(-(n**2) != 0)


@theorem
def discriminant_on_sigma_n():
    """Sigma_n: A = N1/2, N1^2 = 1, j = -P2/2, P2^2 + l^2 = 1. 4(A^2+J^2) = N1^2 - P2^2 = l^2."""
    N1, P2, l = unknown("N1"), unknown("P2"), unknown("l")
    with given(N1 * N1 == 1, P2 * P2 + l * l == 1, l != 0):
        return show(N1**2 - P2**2 == l**2) and show(l**2 != 0)


@theorem
def sigma_l_has_p1_zero():
    """Sigma_l: N.P = 0 with N2 = 0, l = 0 reads N1 P1 + n l = N1 P1 = 0; N1 != 0 gives P1 = 0."""
    N1, P1, n, l = unknown("N1"), unknown("P1"), unknown("n"), unknown("l")
    with given(N1 * P1 + n * l == 0, l == 0, N1 != 0, example=[N1 == 1, P1 == 0, n == 0, l == 0]):
        return show(N1 * P1 == 0) and show(P1 == (1 / N1) * (N1 * P1))


# ---- 5. the tie patterns ------------------------------------------------------------------


@theorem
def the_two_scalars_of_rows_one_and_two_on_a_tie():
    """With eps in {0,2}: eps * c == 0 iff eps == 0 or c == 0 (char 0). Case (0,0): both scalars
    vanish whatever c1, c2 are, so no pole is produced. Case (2,.): eps1 c1 = 2 c1 != 0 iff c1 != 0."""
    c1, c2 = unknown("c1"), unknown("c2")
    return show(0 * c1 == 0) and show(0 * c2 == 0) and show(2 * c1 == c1 + c1)
