"""Shared join 32: the apsidal chart X = e cos(theta_0), Y1 = e sin(theta_0), and X Y1.

What this program checks is the exact algebra of the apsidal chart once its frame is fixed:
  1. an orthonormal pair f, g and A_ecc = X f + Y1 g give |A_ecc|^2 = X^2 + Y1^2;
  2. with e = |A_ecc| > 0, the unit phase c = X/e, s = Y1/e has c^2 + s^2 = 1, X = e c, Y1 = e s;
  3. the product is X Y1 = e^2 c s = (e^2 / 2) (2 c s), and its sign is that of 2 c s for e > 0;
  4. the outer potential satisfies W - 1 = X x + Y1 y = e (x c + y s) on a section.

It does NOT check the two exact trigonometric identities of the coordinate identification:
sin 2p = 2 sin p cos p and cos(a - b) = cos a cos b + sin a sin b. Chemlean's sin and cos are
inexact waves with an error bound, and they refuse a symbolic angle (`sin(2 * phi)` for an
unknown phi is an error, not a check), so neither identity can be proved inside the program.
Both are proved by hand in the markdown from the power series of cos and sin. They are
standard exact identities, not read from any note or leaf.
"""

from chemlean import *


@theorem
def the_norm_of_the_apsidal_vector_is_the_quadrature_sum():
    """f and g orthonormal in R^3, A_ecc = X f + Y1 g: |A_ecc|^2 = X^2 + Y1^2."""
    f1, f2, f3 = unknown("f1"), unknown("f2"), unknown("f3")
    g1, g2, g3 = unknown("g1"), unknown("g2"), unknown("g3")
    X, Y1 = unknown("X"), unknown("Y1")
    with given(
        f1**2 + f2**2 + f3**2 == 1,
        g1**2 + g2**2 + g3**2 == 1,
        f1 * g1 + f2 * g2 + f3 * g3 == 0,
    ):
        a1, a2, a3 = X * f1 + Y1 * g1, X * f2 + Y1 * g2, X * f3 + Y1 * g3
        e2 = a1**2 + a2**2 + a3**2
        return show(e2 == X**2 + Y1**2)


@theorem
def the_apsidal_angle_has_unit_cosine_and_sine():
    """e > 0 and e^2 = X^2 + Y1^2: with c = X/e, s = Y1/e, c^2 + s^2 = 1, X = e c, Y1 = e s."""
    e, X, Y1 = unknown("e"), unknown("X"), unknown("Y1")
    with given(e > 0, e**2 == X**2 + Y1**2):
        c, s = X / e, Y1 / e
        return show(c**2 + s**2 == 1) and show(e * c == X) and show(e * s == Y1)


@theorem
def the_polar_components_have_the_apsidal_product():
    """X = e c, Y1 = e s, c^2 + s^2 = 1: X Y1 = e^2 c s and X^2 + Y1^2 = e^2."""
    e, c, s = unknown("e"), unknown("c"), unknown("s")
    with given(c**2 + s**2 == 1):
        X, Y = e * c, e * s
        return show(e**2 * c * s == X * Y) and show(e**2 == X**2 + Y**2)


@theorem
def the_product_is_half_the_square_times_twice_the_sine_cosine():
    """e^2 c s = (e^2 / 2) (2 c s): the algebraic half of the double-angle form."""
    e, c, s = unknown("e"), unknown("c"), unknown("s")
    return show(e**2 * c * s == (e**2 / 2) * (2 * c * s))


@theorem
def the_sign_of_the_product_is_the_sign_of_the_double_sine():
    """e > 0, S2 = 2 c s, X = e c, Y1 = e s: X Y1 = (e^2 / 2) S2 and e^2 / 2 > 0."""
    e, c, s, S2 = unknown("e"), unknown("c"), unknown("s"), unknown("S2")
    with given(e > 0, 2 * c * s == S2):
        X, Y = e * c, e * s
        return show((e**2 / 2) * S2 == X * Y) and show(e**2 / 2 > 0)


@theorem
def a_positive_double_sine_fixes_the_sign_of_the_product():
    """e > 0, S2 = 2 c s > 0, X = e c, Y1 = e s: X Y1 > 0."""
    e, c, s, S2 = unknown("e"), unknown("c"), unknown("s"), unknown("S2")
    with given(e > 0, 2 * c * s == S2, S2 > 0):
        X, Y = e * c, e * s
        return show((e**2 / 2) * S2 == X * Y) and show(X * Y > 0)


@theorem
def the_outer_potential_depends_on_the_apsidal_angle_difference():
    """X = e c0, Y1 = e s0 and K = x c0 + y s0 give X x + Y1 y = e K."""
    e, c0, s0, x, y, K = (
        unknown("e"),
        unknown("c0"),
        unknown("s0"),
        unknown("x"),
        unknown("y"),
        unknown("K"),
    )
    X, Y = e * c0, e * s0
    with given(x * c0 + y * s0 == K):
        return show(X * x + Y * y == e * K)


@main
def report():
    print(
        "Shared join 32: the apsidal chart algebra is checked; "
        "the double-angle and addition formulae are the exact trig base."
    )
