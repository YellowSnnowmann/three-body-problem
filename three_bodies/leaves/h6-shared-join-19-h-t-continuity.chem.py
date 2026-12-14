"""Finite exact checks for the shared join h6-shared-join-19-h-t-continuity.

The join, proved in the .md beside this file:

  Let x be a motion in the exterior-chart setting of note 185 section 2 on a safe prefix J,
  let z = Phi^-1(x) be its image orbit in the new coordinates, and let t = (I-I_inf)/p^2.
  Then t o z is C^omega on J, in particular continuous.

This program checks only finite exact algebra, the algebraic shadow of the analytic proof:

  * the exterior chart's radial derivative is -1/(p^2 R^2): the exact difference quotient of
    xi = 1/(p^2 R) is -1/(p^2 R (R+h)), so the derivative is finite and nonzero for R > 0, p > 0;
  * the radial chart coordinate is injective: p^2 xi R1 = 1 = p^2 xi R2 with p xi != 0 forces
    R1 = R2;
  * t = (I-I_inf)/p^2 is affine in the inner action I, with slope 1/p^2, and 1/p^2 != 0 for p > 0;
  * the centering I_inf = (-2E)^(-1/2) has d I_inf/dE = I_inf^3, an exact identity under
    2 E I_inf^2 = -1;
  * a near-identity cubic map expands with the invertible linear part (1 + 3 b x^2) y;
  * the chain rule shadow for h(u)=u^2 and g(u)=u+b u^2;
  * the determinant is multiplicative in 2x2, det(AB) = det A det B;
  * a composite of two invertible scalings is invertible.

No derivative, no limit, no flow and no continuity statement is proved here; those are the hand
proof in the .md, resting on the stated analysis base B1-B3.  No float is used, and there is no
named sorry.
"""

from chemlean import *


@theorem
def reciprocal_chart_derivative_shadow():
    """xi = 1/(p^2 R).  The difference quotient is exactly -1/(p^2 R (R+h)), so the
    derivative at h -> 0 is -1/(p^2 R^2), finite and nonzero for R > 0, p > 0."""
    p, R, h = unknown("p"), unknown("R"), unknown("h")
    ex = [p == 1, R == 1, h == 1]
    with given(p != 0, example=ex):  # noqa: SIM117
        with given(R != 0, example=ex):
            with given(R + h != 0, example=ex):
                with given(h != 0, example=ex):
                    lhs = (1 / (p**2 * (R + h)) - 1 / (p**2 * R)) / h
                    rhs = -1 / (p**2 * R * (R + h))
                    return show(lhs == rhs)


@theorem
def the_chart_radial_coordinate_is_injective():
    """The relation p^2 xi R = 1 determines R from xi when p xi != 0: two R with the same
    xi are equal.  A finite shadow of the exterior chart being a bijection in R."""
    p, xi, R1, R2 = unknown("p"), unknown("xi"), unknown("R1"), unknown("R2")
    ex = [p == 1, xi == 1, R1 == 1, R2 == 1]
    with given(p != 0, example=ex):  # noqa: SIM117
        with given(xi != 0, example=ex):
            with given(p**2 * xi * R1 == 1, example=ex):
                with given(p**2 * xi * R2 == 1, example=ex):
                    return show(R1 == R2)


@theorem
def t_is_affine_in_the_inner_action():
    """t = (I-I_inf)/p^2.  Under I -> I+h it changes by exactly h/p^2, and it is affine:
    t(I+h) = t(I) + h/p^2.  So t has the finite slope 1/p^2 in the coordinate I."""
    act, i_inf, p, h = unknown("I"), unknown("Iinf"), unknown("p"), unknown("h")
    ex = [act == 1, i_inf == 0, p == 1, h == 1]
    with given(p != 0, example=ex):  # noqa: SIM117
        with given(h != 0, example=ex):
            lhs = ((act + h - i_inf) / p**2 - (act - i_inf) / p**2) / h
            affine = (act + h - i_inf) / p**2 == (act - i_inf) / p**2 + h / p**2
            return show(lhs == 1 / p**2) and show(affine)


@theorem
def a_positive_square_has_a_nonzero_reciprocal():
    """The slope 1/p^2 of t in I is nonzero for p > 0, so t really depends on I."""
    p = unknown("p")
    ex = [p == 1]
    with given(p > 0, example=ex):
        return show(1 / p**2 != 0)


@theorem
def the_centering_energy_is_smooth_in_the_energy():
    """I_inf = (-2E)^(-1/2) obeys 2 E I_inf^2 = -1.  Differentiating implicitly gives
    d I_inf/dE = -I_inf/(2E) = I_inf^3, checked as an exact identity under the constraint."""
    E, act = unknown("E"), unknown("I")
    ex = [E == -1 / 2, act == 1]
    with given(E != 0, example=ex):  # noqa: SIM117
        with given(act != 0, example=ex):
            with given(2 * E * act**2 == -1, example=ex):
                return show(-act / (2 * E) == act**3)


@theorem
def near_identity_expansion_has_an_invertible_linear_part():
    """For F(u) = u + b u^3, F(x+y) - F(x) = (1 + 3 b x^2) y + 3 b x y^2 + b y^3.  The
    coefficient of y is the derivative at x; where it is nonzero the map is locally invertible."""
    b, x, y = unknown("b"), unknown("x"), unknown("y")

    def F(u):
        return u + b * u**3

    linear = (1 + 3 * b * x**2) * y
    return show(F(x + y) - F(x) - linear == 3 * b * x * y**2 + b * y**3)


@theorem
def chain_rule_shadow():
    """h(u) = u^2, g(u) = u + b u^2.  h(g(x)) = x^2 + 2 b x^3 + b^2 x^4 and
    2 g(x) (1 + 2 b x) = 2 x + 6 b x^2 + 4 b^2 x^3: the derivative of the composite is the
    product of the derivatives, the finite polynomial shadow of H-T-SMOOTH for k >= 1."""
    b, x = unknown("b"), unknown("x")

    def g(u):
        return u + b * u**2

    def h(u):
        return u**2

    lhs = 2 * g(x) * (1 + 2 * b * x)
    rhs = 2 * x + 6 * b * x**2 + 4 * b**2 * x**3
    return show(h(g(x)) == x**2 + 2 * b * x**3 + b**2 * x**4) and show(lhs == rhs)


@theorem
def determinant_is_multiplicative_in_two_by_two():
    """det(AB) = det A det B for 2x2 matrices, so a composite of invertible linear maps is
    invertible.  The finite linear shadow of 'a composite of diffeomorphisms is a
    diffeomorphism'."""
    a, b, c, d, e, f, g, h = (unknown(n) for n in "abcdefgh")
    det_a = a * d - b * c
    det_b = e * h - f * g
    det_ab = (a * e + b * g) * (c * f + d * h) - (a * f + b * h) * (c * e + d * g)
    return show(det_ab == det_a * det_b)


@theorem
def a_composite_of_invertible_scalings_is_invertible():
    """One-dimensional case of the previous theorem: a != 0 and c != 0 give a c != 0."""
    a, c = unknown("a"), unknown("c")
    ex = [a == 1, c == 1]
    with given(a != 0, example=ex):  # noqa: SIM117
        with given(c != 0, example=ex):
            return show(a * c != 0)
