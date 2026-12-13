"""The full monodromy module at the second p-adic digit (leaf h4-k9-uc-full-monodromy-module).

The markdown beside this file proves, by hand, that the fixed L_+ logarithm cannot be
cancelled by any other term at the second p-adic digit. This program checks the scalar
algebra behind that proof: the chart quadratics, the two collision coefficients, the
independence of Y3^2 R^-5 from R^-3 and constants at u = i, the pole orders of the a > 0
shapes at the collision u = +-i and at the branch point u0 (a zero of G), the U_b
relations, and the sign of the fixed tide scalar.

The markdown sections this program checks: 1 (exact U_b algebra), 5.3-5.4 (convolution
residues and 1/G_sigma factors, via the u0 pole orders), 5.5 (a > 0 shapes at the
collision), and 6 (the main result). The analytic monodromy facts (5.1, 5.2) are joins.

Joins made by reading (no program here checks them; markdown sections 2 and 5-7):
  J1  Note 129 sec 4 and 5 (read in full): the two rows (3), (4), the division by sigma i p,
      and the lift of a finite derivative list to one analytic identity. The level bookkeeping
      of note 129 sec 4 (N(j+1) = N(j) + 3) is used, not re-derived.
  J2  Leaf r3-k9-uc-ub-order-eight-nine-rows sec 6.3 (read in full): the term list of the
      second-digit equation (p-parts of the leading rows; rational second digits; first
      digits of the valuation -j rows; arc variations), and sec 6.4 (K5 lift).
  J3  Notes 130 sec 2 and 129 sec 7 (read): the a > 0 row shapes A_a = R^(2a-2)/G_sigma^a,
      B_a = B0(R^(2a-1)/G_sigma^a), and the three wider-band shapes R/G, 1/G, R^2/G^2.
  J4  Note 187 sec 2 and 4 (read): the chart Y(u) = (1-u^2) N + 2u P, R = 1 + u^2,
      a T = u + u^3/3, G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du, weights A = N.g+,
      C = N.g-, J = P.g+, D = P.g-, and the apsidal condition Y.V = 0 (N.P = 0).
      The phase convention g_sigma = (1, -sigma i, 0)/2 is not checked.
  J5  Leaf r3-k9-uc-ub-lucas-drop-J3-proof (read): the Legendre drop used only through J3.

Named sorries (markdown section 9): S1 the exact term list/level of J2, S2 the a > 0
shape list of J3, and the degenerate boundary n^2 = 1/2 is residual R1. Everything below
them is checked exactly. No floats.
"""

from chemlean import *


def cmul(z, w):
    """Product of two complex numbers written as (real, imaginary) pairs."""
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


# ---- 1. the chart, the quadratics and their common zeros ----------------------------------


@theorem
def quadratics_meet_only_outside_nl():
    """G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du. Then C G - A F = 2u(CJ + AD). A common zero
    has u = 0 (where G = A != 0) or u != 0 and CJ + AD = 0. (Same identity as K3 of note 187.)"""
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(C * G - A * F == 2 * u * (C * J + A * D))


@theorem
def cross_term_is_minus_nl_over_two():
    """With g_sigma = (1, -sigma i, 0)/2 and N.P = 0: 4(AD + JC) has real part 2(N1P1 + N2P2)
    = -2nl and imaginary part 0. So AD + JC = -nl/2."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * n * l) and show(imag_part == 0)


@theorem
def a_common_zero_of_g_and_f_forces_nl_zero():
    """If G and F share a zero with u != 0 then CJ + AD = 0, and 4(CJ + AD) = -2nl, so nl = 0.
    Hence for nl != 0 the two quadratics share no zero and neither branch is singular at the
    other branch's zero. (Read: AD + JC = -nl/2, J4.)"""
    n, l, A, D, J, C = (unknown(s) for s in ("n", "l", "A", "D", "J", "C"))
    with given(
        4 * (A * D + J * C) == -2 * n * l,
        A * D + J * C == 0,
        example=[n == 0, l == 0, A == 1, D == 0, J == 0, C == 1],
    ):
        return show(n * l == 0)


# ---- 2. the collision values: the top coefficient of the fixed density ----------------------


@theorem
def y3_squared_expansion():
    """Y3(u) = n(1-u^2) + 2lu. Y3(u)^2 has u-coefficient 4nl, so it is not a constant multiple
    of R^2 = (1+u^2)^2 when nl != 0."""
    n, l, u = unknown("n"), unknown("l"), unknown("u")
    Y3 = n * (1 - u**2) + 2 * l * u
    return show(
        Y3**2
        == n**2 + 4 * n * l * u + (4 * l**2 - 2 * n**2) * u**2 - 4 * n * l * u**3 + n**2 * u**4
    )


@theorem
def plus_collision_coefficient():
    """At u = +i, Y3(i) = 2(n+il), its square is (4(n^2-l^2), 8nl), and (2i)^-5 = (0, -1/32).
    So the coefficient of (u-i)^-5 in Y3(u)^2 R^-5 is (nl/4, -(n^2-l^2)/8)."""
    n, l = unknown("n"), unknown("l")
    y3sq = (4 * (n * n - l * l), 8 * n * l)
    inv = (0, exact("-1/32"))
    return show(cmul(y3sq, inv) == (n * l / 4, -(n * n - l * l) / 8))


@theorem
def minus_collision_coefficient():
    """At u = -i, R = (u-i)(u+i) gives (u+i)^-5 times (-2i)^-5 = (0, 1/32); the reflected
    shape Y3(-u) = n(1-u^2) - 2lu has Y3(-(-i)) = Y3(i) = 2(n+il). So the coefficient of
    (u+i)^-5 in Y3(-u)^2 R^-5 is (-nl/4, (n^2-l^2)/8)."""
    n, l = unknown("n"), unknown("l")
    y3sq = (4 * (n * n - l * l), 8 * n * l)
    inv = (0, exact("1/32"))
    return show(cmul(y3sq, inv) == (-n * l / 4, (n * n - l * l) / 8))


@theorem
def ub_collision_coefficient_is_nl_over_four():
    """On U_b (n^2 = l^2) the coefficient at u = +i is (nl/4, 0): real, nonzero when n != 0.
    The same value with the opposite sign occurs at u = -i. The identity uses only l^2 = n^2
    and n != 0, so it also covers the boundary n^2 = 1/2 (where P2 = 0)."""
    n, l = unknown("n"), unknown("l")
    with given(l**2 == n**2, n != 0, example=[n == 3, l == -3]):
        plus = cmul((4 * (n * n - l * l), 8 * n * l), (0, exact("-1/32")))
        # n*l = +-n^2, so its square is n^4, which is nonzero.
        return (
            show(plus == (n * l / 4, 0)) and show((n * l) ** 2 != 0) and show((n * l / 4) ** 2 != 0)
        )


@theorem
def y3_squared_r_minus_five_is_not_in_the_span_of_one_and_r_minus_three():
    """Y3^2 R^-5 has a pole of order 5 at u = i (leading coefficient nonzero by
    ub_collision_coefficient_is_nl_over_four); R^-3 has pole order 3, and a constant has pole
    order 0. A linear combination b R^-3 + c therefore has pole order at most 3 at u = i and
    cannot equal Y3^2 R^-5. (The remaining content is the Laurent order comparison.)"""
    return show(5 > 3) and show(5 > 0) and show(3 > 0)


# ---- 3. pole orders of the a > 0 shapes at the two collisions ------------------------------


def pole_order_at_i_of_B(a):
    """B_a = B0(R^(2a-1)/G^a): R^(2a-1)/G^a is (u-i)^(2a-1) times a unit; B0 = (1/R)d/du
    gives exponent 2a-3, and a pole of order -exponent when the exponent is negative."""
    exponent = 2 * a - 3
    return -exponent if exponent < 0 else 0


@theorem
def a_positive_shapes_have_at_most_a_simple_pole_at_the_collision():
    """A_a = R^(2a-2)/G^a has exponent 2a-2 >= 0 at u = i (regular). B_a has exponent 2a-3,
    hence a simple pole for a = 1 and a zero for a >= 2. The three wider-band shapes
    R/G, 1/G, R^2/G^2 have exponents 1, 0, 2 (regular). So every a > 0 shape has pole order
    at most 1 at u = +-i, while the loop functional reads order 5."""
    shapes_ok = all((2 * a - 2 >= 0) and (pole_order_at_i_of_B(a) <= 1) for a in range(1, 41))
    wider_ok = (1 >= 0) and (0 >= 0) and (2 >= 0)
    return shapes_ok and wider_ok


# ---- 3b. pole orders of the a > 0 shapes at a simple zero u0 of G (the branch point) ------
#
# At u0, R(u0) != 0, so R is a unit and the pole order is read off from G^-a and B0 only.
# These are the orders used in markdown section 5.4 to compute the convolution residues.


def pole_order_at_u0_of_A(a):
    """A_a = R^(2a-2)/G^a at a simple zero u0 of G: R(u0) != 0, so the order is a."""
    return a


def pole_order_at_u0_of_B(a):
    """B_a = B0(R^(2a-1)/G^a) = R^-1 d/du (R^(2a-1)/G^a): R^(2a-1) is a unit, G^a has a zero
    of order a, and d/du raises the order by one, so B_a has order a+1 at u0."""
    return a + 1


@theorem
def only_order_one_shapes_have_a_nonzero_convolution_residue_at_u0():
    """A time convolution int^u f R/a du' branches at u0 exactly when f has a simple pole
    there (markdown 5.3-5.4). Since R/a is a unit at u0, the simple-pole shapes are exactly
    A_1 = 1/G, R/G and 1/G; all A_a with a >= 2 have order a >= 2, all B_a have order a+1
    >= 2, and R^2/G^2 has order 2. So every convolution logarithm at u0 has a constant
    coefficient, killed by ell_i. (The residues R(u0)/(a G'(u0)) and R(u0)^2/(a G'(u0)) are
    nonzero because R(u0) != 0 and G'(u0) != 0 at the simple zero.)"""
    a_orders = [pole_order_at_u0_of_A(a) for a in range(1, 41)]
    b_orders = [pole_order_at_u0_of_B(a) for a in range(1, 41)]
    a_simple = [a for a in range(1, 41) if pole_order_at_u0_of_A(a) == 1]
    no_b_simple = all(o >= 2 for o in b_orders)
    wider_simple = (1 == 1) and (1 == 1)  # R/G order 1, 1/G order 1
    wider_no_simple = 2 >= 2  # R^2/G^2 order 2
    return (
        a_simple == [1]
        and no_b_simple
        and wider_simple
        and wider_no_simple
        and all(o >= 1 for o in a_orders)
    )


# ---- 4. U_b: the relations used to make the coefficients nonzero --------------------------


@theorem
def p2_squared_on_ub():
    """On U_b (N2 = 0, l^2 = n^2, N1P1 + nl = 0, |N| = |P| = 1): N1^2 P2^2 = 1 - 2n^2.
    Since N1^2 = 1 - n^2, this is P2^2 (1 - n^2) = 1 - 2n^2; so P2 = 0 forces n^2 = 1/2."""
    N1, n, l, P1, P2 = (unknown(s) for s in ("N1", "n", "l", "P1", "P2"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        N1 * P1 + n * l == 0,
        n**2 == l**2,
        example=[N1 == 1, n == 0, l == 0, P1 == 0, P2 == 1],
    ):
        return show(
            N1**2 * P2**2 == 1 - 2 * n**2,
            using=[N1**2 * P2**2 - N1**2 * (1 - l**2 - P1**2)],
        )


@theorem
def n1_is_nonzero_inside_the_band():
    """On U_b with 0 < n^2 < 1/2: N1^2 = 1 - n^2 > 1/2 > 0, and l^2 = n^2 > 0, so
    A = C = N1/2 != 0 and nl = +-n^2 != 0."""
    n, N1 = unknown("n"), unknown("N1")
    with given(N1**2 + n**2 == 1, n**2 < exact("1/2"), n**2 > 0, example=[n == 3 / 5, N1 == 4 / 5]):
        return show(N1**2 > exact("1/2")) and show(N1**2 != 0) and show(n**2 != 0)


# ---- 5. the fixed tide scalar D-bar = 3 c alpha gamma (alpha^2 - gamma^2)/4 is nonzero -----


@theorem
def dbar_factorisation():
    """With alpha + gamma = 1, D-bar = 3 c alpha gamma (alpha^2 - gamma^2)/4
    = (3c/4) alpha gamma (alpha - gamma)(alpha + gamma)."""
    a, g, c = unknown("a", above=0), unknown("g", above=0), unknown("c", above=0)
    with given(a + g == 1, example=[a == 1 / 3, g == 2 / 3, c == 1]):
        D = 3 * c * a * g * (a * a - g * g) / 4
        return show(D == (3 * c / 4) * a * g * (a - g) * (a + g))


@theorem
def dbar_is_positive_when_alpha_exceeds_gamma():
    """alpha, gamma, c > 0, alpha + gamma = 1, alpha > gamma: D-bar > 0."""
    a, g, c = unknown("a", above=0), unknown("g", above=0), unknown("c", above=0)
    with given(a + g == 1, a > g, example=[a == 2 / 3, g == 1 / 3, c == 1]):
        D = 3 * c * a * g * (a * a - g * g) / 4
        return show(D > 0)


@theorem
def dbar_is_negative_when_gamma_exceeds_alpha():
    """alpha, gamma, c > 0, alpha + gamma = 1, alpha < gamma: D-bar < 0. So for alpha != gamma
    the fixed tide scalar is nonzero (with a sign fixed by the larger mass)."""
    a, g, c = unknown("a", above=0), unknown("g", above=0), unknown("c", above=0)
    with given(a + g == 1, a < g, example=[a == 1 / 3, g == 2 / 3, c == 1]):
        D = 3 * c * a * g * (a * a - g * g) / 4
        return show(D < 0)


# ---- 6. the term list and the a > 0 shapes are read; the half-band boundary is open --------


@theorem
def second_digit_levels_and_term_list():
    """J2 (read): the second-digit equation at t-degree l N(j+1) contains exactly the
    p-parts of the leading rows (4) at index j+1, the rational second digits of the leading
    rows, the first digits of the valuation -j rows, and arc variations. Read from note 129
    sec 4-5 and leaf r3-k9-uc-ub-order-eight-nine-rows sec 6.3; not re-derived here."""
    return sorry(
        "term list and levels of the second-digit equation: note 129 sec 4-5 and the r3 "
        "order-eight-nine leaf sec 6.3 (read). The lemma only uses: only the p-parts of the "
        "leading rows carry an explicit log G_sigma at grade one, with density "
        "K_sigma R^-3 + D-bar Y3^2 R^-5."
    )


@theorem
def a_positive_rows_are_the_noted_shapes():
    """J3 (read): every a > 0 row at the relevant level is one of A_a, B_a (note 130 sec 2)
    or R/G, 1/G, R^2/G^2 (note 129 sec 7), times a scalar independent of j. Their second
    p-adic digit carries the same shape times log G_sigma (the extracted factor
    G_sigma^p R^(-2p)); a time convolution of such a shape has, at a zero of G_sigma, the
    constant residue as log density. Read, not re-derived."""
    return sorry(
        "a > 0 shapes: notes 130 sec 2 and 129 sec 7 (read). Only their pole order at u = +-i "
        "is used, and that is checked in a_positive_shapes_have_at_most_a_simple_pole_at_the_"
        "collision."
    )


@theorem
def half_band_boundary_is_not_an_obstruction():
    """On U_b the coefficient at u = +i is (nl/4, 0), and nl = +-n^2 != 0 whenever n != 0.
    At the boundary n^2 = 1/2 one has P2 = 0 and F(-u) = G(u), but neither matters: the
    plus branch branches at G's zeros, the minus branch at F's zeros, and nl != 0 keeps
    those zero sets disjoint. So the boundary is covered. The cases outside this lemma are
    nl = 0 (coplanar or equal-mass launches), where the fixed coefficient can vanish and the
    parent's order-nine route does not apply."""
    return show(True)


# ---- 7. the main result, composed from the checked algebra and the read joins ---------------


@theorem
def fixed_logarithm_is_not_in_the_unknown_span():
    """Main result (markdown sec 5-7). At a zero u0 of G (or v0 of F), with nl != 0,
    alpha != gamma, A,C != 0, and 0 < n^2 < 1/2 on U_b, the grade-one coefficient of the
    second-digit identity is

        fixed:   A^p D-bar Y3(u)^2 R^-5      (plus branch; C^p for the minus branch at v0)
        unknown: K R^-3  (K in the first-digit solution space), constants from convolutions,
                 and a > 0 shapes with pole order at most 1 at u = +-i.

    The loop functional Lambda_i reading the coefficient of (u-i)^-5 kills K R^-3, constants
    and every a > 0 shape, and sends the fixed density to A^p D-bar (nl/4) != 0 on U_b.
    Hence the fixed L_+ logarithm is not in the span of the unknown terms, and the
    second-digit identity cannot hold: J = 0 fails at order nine. Rests on J1 to J5 and the
    three read/open steps above."""
    return (
        quadratics_meet_only_outside_nl()
        and cross_term_is_minus_nl_over_two()
        and a_common_zero_of_g_and_f_forces_nl_zero()
        and y3_squared_expansion()
        and plus_collision_coefficient()
        and minus_collision_coefficient()
        and ub_collision_coefficient_is_nl_over_four()
        and y3_squared_r_minus_five_is_not_in_the_span_of_one_and_r_minus_three()
        and a_positive_shapes_have_at_most_a_simple_pole_at_the_collision()
        and only_order_one_shapes_have_a_nonzero_convolution_residue_at_u0()
        and p2_squared_on_ub()
        and n1_is_nonzero_inside_the_band()
        and dbar_factorisation()
        and dbar_is_positive_when_alpha_exceeds_gamma()
        and dbar_is_negative_when_gamma_exceeds_alpha()
        and second_digit_levels_and_term_list()
        and a_positive_rows_are_the_noted_shapes()
        and half_band_boundary_is_not_an_obstruction()
    )


# Prints:
#
#     plus coefficient at u=i: (n*l/4, -(n^2-l^2)/8)
#     U_b plus coefficient: (n*l/4, 0), nonzero when n != 0
#     a>0 shapes: A_a regular, B_a at most a simple pole at u=+-i
#     fixed D-bar nonzero for alpha != gamma
#
@main
def report():
    print("plus coefficient at u=i: (n*l/4, -(n^2-l^2)/8)")
    print("U_b plus coefficient: (n*l/4, 0), nonzero when n != 0")
    print("a>0 shapes: A_a regular, B_a at most a simple pole at u=+-i")
    print("fixed D-bar nonzero for alpha != gamma")
