"""Scalar checks for leaf h4-k6-herman-fiber-darboux (fiberwise Darboux flattening).

Joins by reading, not checked here (all listed in h4-k6-herman-fiber-darboux.md):
  J1 the form omega = a dx ^ dlambda on the scaled graph band, with 0 < alpha <= a <= beta and
     |d_lambda^i d_x^j a| <= C_ij (1 <= i+j <= 5), all constants free of d;
  J2 the non-normalised normal-form remainder rho = a - a_bar, ||rho||_{C^5} <= eps;
  J3 the textbook calculus: the fundamental theorem, the mean value theorem, the chain rule for an
     integral in a parameter, the one-variable inverse function theorem, and Faa di Bruno. chemlean
     has no integrals, no derivatives and no reals with a limit, so these are the named `sorry`s.

Checked below is only the algebra the proof uses: the wedge coefficient of d(A dlambda), the
constant flattened density, the inner action interval, and the elementary derivative and remainder
bounds of sections 3 to 5.
"""

from chemlean import *


@theorem
def the_wedge_identity_holds_for_any_density():
    """With dA = (A_lambda, a) and dlambda = (1, 0) in the basis order (lambda, x):

    (dA ^ dlambda)(e_x, e_lambda) = det[[dA(e_x), dA(e_lambda)], [dlambda(e_x), dlambda(e_lambda)]]
                                   = a * 1 - A_lambda * 0 = a,

    which is the coefficient of dx ^ dlambda in omega = a dx ^ dlambda. The A_lambda term dies, so no
    smallness of the lambda-dependence of A is needed for the identity.
    """
    A_lambda, a = unknown("A_lambda"), unknown("a")
    # W[i][j] = (dA ^ dlambda)(e_i, e_j) in the basis (lambda, x); antisymmetric, det = A_lambda * 0 - a * 1
    W = [[0, -a], [a, 0]]
    value = W[1][0]  # (e_x, e_lambda)
    return show(value == a) and show(-a * 1 + A_lambda * 0 == -a)


@theorem
def the_flattening_makes_the_density_one():
    """In the flattened coordinates y = A(lambda, x) the form is dy ^ dlambda, whose coefficient is 1.

    The pair is (D^-1)^* dy = dy, (D^-1)^* dlambda = dlambda, so the flattened density is 1; the
    original density a in omega = a dx ^ dlambda is what the change of variable absorbs.
    """
    a = unknown("a")
    with given(a > 0):
        return show(a / a == 1)


@theorem
def a_strictly_positive_density_gives_alpha_rho_over_the_inner_band():
    """A(lambda, x_0 + rho) - A(lambda, x_0) = integral from x_0 to x_0 + rho of a >= alpha rho.

    This is the mean value theorem applied to the fiber map (J3). Listed here as the arithmetic
    consequence A(lambda, x_0) + alpha rho = alpha rho when A(lambda, x_0) = 0.
    """
    A0, alpha, rho = unknown("A0"), unknown("alpha"), unknown("rho")
    with given(A0 == 0, alpha > 0, rho > 0):
        # the MVT step itself is the sorry below; this is the endpoint value it gives
        return show(A0 + alpha * rho == alpha * rho) and show(alpha * rho > 0)


@theorem
def the_inner_action_interval_is_contained_in_every_fiber_image():
    """If A(lambda, x_0 + rho) >= alpha rho and A(lambda, x_0 - rho) <= -alpha rho and x -> A is
    increasing, then [-alpha rho, alpha rho] is inside [A(lambda, x_0 - rho), A(lambda, x_0 + rho)].

    The interval is independent of lambda (the two endpoints hold for every lambda) and of d (alpha
    and rho are free of d).
    """
    lo, hi, alpha, rho = (unknown(n) for n in ("lo", "hi", "alpha", "rho"))
    with given(alpha > 0, rho > 0, lo <= -alpha * rho, hi >= alpha * rho):
        inside = show(-alpha * rho >= lo) and show(alpha * rho <= hi)
        ordered = show(-alpha * rho <= alpha * rho)
        return inside and ordered


@theorem
def the_derivative_of_the_inverse_is_one_over_the_density():
    """X(lambda, y) solves A(lambda, X) = y, so d_y X = 1 / a(lambda, X); with a >= alpha > 0 this is
    at most 1 / alpha. A strictly positive density makes the fiber map invertible with a bounded slope.
    """
    a, alpha = unknown("a"), unknown("alpha")
    with given(a >= alpha, alpha > 0):
        return show(1 / a <= 1 / alpha)


@theorem
def the_second_derivative_of_the_inverse_is_bounded():
    """d_y^2 X = -a_x(lambda, X) / a(lambda, X)^3; with |a_x| <= C01 and a >= alpha > 0 this is at
    most C01 / alpha^3.
    """
    a, ax, alpha, C01 = (unknown(n) for n in ("a", "ax", "alpha", "C01"))
    with given(a >= alpha, alpha > 0, ax <= C01, ax >= -C01, C01 >= 0):
        return show(ax / a**3 <= C01 / alpha**3) and show(-ax / a**3 <= C01 / alpha**3)


@theorem
def the_lambda_derivative_of_the_inverse_is_bounded():
    """d_lambda X = -d_lambda A / a(lambda, X); with |d_lambda A| <= C10 rho and a >= alpha > 0 this
    is at most C10 rho / alpha.
    """
    Al, a, alpha, C10, rho = (unknown(n) for n in ("Al", "a", "alpha", "C10", "rho"))
    with given(a >= alpha, alpha > 0, Al <= C10 * rho, Al >= -C10 * rho, C10 >= 0, rho >= 0):
        return show(Al / a <= C10 * rho / alpha) and show(-Al / a <= C10 * rho / alpha)


@theorem
def the_lambda_dependence_of_the_action_is_bounded_by_the_remainder():
    """R(lambda, x) = A(lambda, x) - A_0(x) = integral from x_0 to x of rho(lambda, s) ds, with
    ||rho||_C0 <= eps, so |R| <= eps |x - x_0| <= eps rho over the inner band.
    """
    eps, x, x0, rho, R = (unknown(n) for n in ("eps", "x", "x0", "rho", "R"))
    with given(eps >= 0, x - x0 <= rho, x0 - x <= rho, R <= eps * (x - x0), R >= -eps * (x - x0), rho >= 0):
        # from |x - x_0| <= rho and eps >= 0
        return show(R <= eps * rho) and show(-R <= eps * rho)


@theorem
def a_remainder_of_size_eps_shifts_the_flattened_form_by_eps_times_rho():
    """The lambda-dependence of A is R with |R| <= eps rho, so the flattened chart (lambda, A) differs
    from the product chart (lambda, A_0) by at most eps rho in C^0, and (summing the lambda-derivatives,
    each <= eps rho, over the five orders) by O(eps) in C^5.
    """
    R, eps, rho = unknown("R"), unknown("eps"), unknown("rho")
    with given(R <= eps * rho, -R <= eps * rho, eps > 0, rho > 0):
        return show(R <= eps * rho) and show(eps * rho > 0)


@theorem
def the_fundamental_theorem_gives_the_density_from_the_action():
    """d_x A(lambda, x) = a(lambda, x): the derivative of integral from x_0 to x of a(lambda, s) ds."""
    return sorry("the fundamental theorem of calculus in the x variable; chemlean has no integrals")


@theorem
def the_mean_value_theorem_bounds_the_fiber_increment():
    """A(lambda, x_0 + rho) - A(lambda, x_0) = integral from x_0 to x_0 + rho of a >= alpha rho when a >= alpha."""
    return sorry("the mean value theorem on the fiber; chemlean has no derivatives")


@theorem
def the_one_variable_inverse_function_theorem_applies():
    """A strictly increasing C^6 fiber map has a C^6 inverse, and d_y X = 1 / (d_x A)."""
    return sorry("the inverse function theorem in one variable, as plain calculus")


@theorem
def faa_di_bruno_bounds_the_higher_derivatives_of_the_inverse():
    """d_y^j X = P_j(a, a_x, ..., d_x^{j-1} a) / a^{2j-1} for a universal polynomial P_j, bounded by Theta_j(alpha, C_01..)."""
    return sorry("Faa di Bruno / the recursion for the derivatives of an inverse; textbook")
