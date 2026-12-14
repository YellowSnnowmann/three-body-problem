"""Finite exact checks for the shared join h6-shared-join-6-h-real-slice-identity.

The join is the real-slice identity theorem, proved in the .md beside this file:

  Let Omega be a nonempty connected open subset of C^N, let V be a real form of C^N
  (a real N-plane with V cap iV = {0}), and let Sigma be a nonempty subset of
  Omega cap V that is relatively open in V.  If f is holomorphic on Omega and f = 0
  on Sigma, then f = 0 on Omega.

This program checks only finite exact scalar and linear algebra.  It proves no
complex-analysis statement: the power-series development, the absolute-convergence
estimate and the connectedness argument are the hand proof in the .md.  No float is
used, and there is no named sorry.

What is checked exactly:
  * the naive "limit point" form and the naive "any real N-dimensional set" form are
    both false: f(z1,z2)=z2 vanishes on the complex line {z2=0}, which has real
    dimension 2 = N and has limit points, yet f(0,1)=1;
  * that line is not totally real: it contains the complex direction i(1,0)=(i,0)
    and its two real generators are C-linearly dependent (determinant 0);
  * a genuine real form in C^2, V = span_R((1,i),(1,-i)), has C-linearly independent
    real generators (determinant -2i != 0), so it meets iV only in 0;
  * the leading homogeneous part scales as P_m(t v) = t^m P_m(v), in degree 2;
  * a nonzero homogeneous quadratic in two variables cannot vanish on three
    non-collinear directions;
  * a nonzero homogeneous cubic in two variables cannot vanish on four directions;
  * a linear and a quadratic real polynomial with more roots than their degree have
    zero coefficients.
"""

from fractions import Fraction

from chemlean import *

# ------------------------------------------------ exact complex scalar arithmetic


def cx(re, im=0):
    """The exact complex number re + i im, as a pair of rationals."""
    return (Fraction(re), Fraction(im))


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


ZERO = cx(0)
ONE = cx(1)
IU = cx(0, 1)


# ------------------------------------------------ vectors in C^2 = pairs of complex scalars


def vec(a, b):
    return (a, b)


def vscale(c, u):
    return (cmul(c, u[0]), cmul(c, u[1]))


def cdet2(u, w):
    """Determinant of the 2x2 complex matrix whose columns are u and w."""
    return csub(cmul(u[0], w[1]), cmul(w[0], u[1]))


# The complex line L = {z2 = 0} = C x {0}: a real 2-plane in C^2.
L_E1 = vec(ONE, ZERO)  # (1, 0)
L_IE1 = vec(IU, ZERO)  # i (1, 0) = (i, 0), the other real generator of L
L_E2 = vec(ZERO, ONE)  # (0, 1), outside L


# ------------------------------------------------ the two false forms


@theorem
def the_limit_point_and_real_N_dimensional_forms_are_false():
    """f(z1,z2)=z2 vanishes at (1,0) and (i,0), two points of the complex line
    {z2=0}, a real 2-dimensional set with (0,0) as a limit point.  Yet
    f(0,1)=1 != 0.  So neither 'vanishes on a set with a limit point' nor
    'vanishes on a real set of full real dimension N' forces a holomorphic
    function of two variables to be zero.  The line is complex, not a real form."""
    line_generators = (L_E1, L_IE1)

    def f(z):
        return z[1]

    return (
        show(f(line_generators[0]) == ZERO)
        and show(f(line_generators[1]) == ZERO)
        and show(f(L_E2) == ONE)
        and show(f(L_E2) != ZERO)
    )


@theorem
def a_complex_line_is_not_a_real_form():
    """The line L={z2=0} contains the complex direction i(1,0)=(i,0), so it is
    closed under multiplication by i.  Its real generators (1,0) and (i,0) are
    C-linearly dependent: their complex determinant is 0.  So L cap iL = L != {0}:
    it is not a real form, even though its real dimension is 2 = N."""
    return (
        show(vscale(IU, L_E1) == L_IE1)
        and show(vscale(IU, L_E1) != L_E1)
        and show(vscale(IU, vscale(IU, L_E1)) == vscale(cx(-1), L_E1))
        and show(cdet2(L_E1, L_IE1) == ZERO)
    )


@theorem
def a_non_axis_real_form_in_C2_has_a_complex_basis():
    """V = span_R(v1,v2) with v1=(1,i), v2=(1,-i).  If a v1 + b v2 = 0 with real
    a,b, then a+b=0 and a-b=0, so a=b=0: v1,v2 are real-linearly independent.
    Their complex determinant is 1*(-i) - 1*(i) = -2i != 0, so they are also
    C-linearly independent.  Hence V is a real 2-plane with V cap iV = {0}: a real
    form, unlike the complex line above."""
    a, b = unknown("a"), unknown("b")
    real_example = [a == 0, b == 0]
    v1 = vec(ONE, IU)  # (1, i)
    v2 = vec(ONE, cx(0, -1))  # (1, -i)
    with given(a + b == 0, example=real_example):  # noqa: SIM117
        with given(a - b == 0, example=real_example):
            real_independent = show(a == 0) and show(b == 0)
    determinant = cdet2(v1, v2)  # (1)(-i) - (1)(i) = -2i
    return real_independent and show(determinant == cx(0, -2)) and show(determinant != ZERO)


# ------------------------------------------------ the positive algebraic core


@theorem
def the_leading_part_scales_homogeneously():
    """For P(x,y)=a x^2 + b x y + c y^2, P(t x,t y) = t^2 P(x,y).  This is the
    homogeneity that makes the leading Taylor term P_m(t v) = t^m P_m(v) in the
    proof of Lemma A.3 of the .md."""
    a, b, c = (unknown(n) for n in ("a", "b", "c"))
    x, y, t = (unknown(n) for n in ("x", "y", "t"))
    p_xy = a * x**2 + b * x * y + c * y**2
    p_tx = a * (t * x) ** 2 + b * (t * x) * (t * y) + c * (t * y) ** 2
    return show(p_tx == t**2 * p_xy)


@theorem
def a_homogeneous_quadratic_vanishing_on_three_directions_is_zero():
    """P(x,y)=a x^2 + b x y + c y^2 with P(1,0)=P(0,1)=P(1,1)=0 has a=b=c=0.
    Three non-collinear directions are a finite shadow of 'P vanishes on an open
    set of directions'.  The general degree and general N are in the .md."""
    a, b, c = (unknown(n) for n in ("a", "b", "c"))
    ex = [a == 0, b == 0, c == 0]
    with given(a == 0, example=ex):  # noqa: SIM117
        with given(c == 0, example=ex):
            with given(a + b + c == 0, example=ex):
                return show(a == 0) and show(c == 0) and show(b == 0, using=[a, c])


@theorem
def a_homogeneous_cubic_vanishing_on_four_directions_is_zero():
    """P(x,y)=a x^3 + b x^2 y + c x y^2 + d y^3 with P(1,0)=P(0,1)=P(1,1)=P(1,-1)=0
    has a=b=c=d=0.  Four directions are a finite shadow of the degree-three case of
    Lemma A.3; the general degree is the hand proof."""
    a, b, c, d = (unknown(n) for n in ("a", "b", "c", "d"))
    ex = [a == 0, b == 0, c == 0, d == 0]
    p10 = a
    p01 = d
    p11 = a + b + c + d
    p1m1 = a - b + c - d
    with given(p10 == 0, example=ex):  # noqa: SIM117
        with given(p01 == 0, example=ex):
            with given(p11 == 0, example=ex):
                with given(p1m1 == 0, example=ex):
                    return (
                        show(a == 0)
                        and show(d == 0)
                        and show(b == 0, using=[a, d, p11, p1m1])
                        and show(c == 0, using=[a, d, p11, p1m1])
                    )


# ------------------------------------------------ real polynomials with more roots than degree


@theorem
def a_linear_series_vanishing_at_two_points_is_zero():
    """P(t)=a0+a1 t with P(t1)=P(t2)=0 and t1 != t2 forces a0=a1=0."""
    a0, a1 = unknown("a0"), unknown("a1")
    t1, t2 = unknown("t1"), unknown("t2")
    ex = [a0 == 0, a1 == 0, t1 == 0, t2 == 1]
    with given(t1 != t2, example=ex):  # noqa: SIM117
        with given(a0 + a1 * t1 == 0, example=ex):
            with given(a0 + a1 * t2 == 0, example=ex):
                return show(a0 == 0) and show(a1 == 0)


@theorem
def a_quadratic_series_vanishing_at_three_points_is_zero():
    """P(t)=a0+a1 t+a2 t^2 with P(0)=P(1)=P(-1)=0 has a0=a1=a2=0.

    Three chosen distinct points are the degree-two shadow of the rigidity lemma;
    the general degree and arbitrary distinct points are proved in the .md by the
    leading-part argument."""
    a0, a1, a2 = (unknown(n) for n in ("a0", "a1", "a2"))
    ex = [a0 == 0, a1 == 0, a2 == 0]
    p0 = a0
    pp1 = a0 + a1 + a2
    pm1 = a0 - a1 + a2
    with given(p0 == 0, example=ex):  # noqa: SIM117
        with given(pp1 == 0, example=ex):
            with given(pm1 == 0, example=ex):
                return (
                    show(a0 == 0)
                    and show(a2 == 0, using=[a0, pp1, pm1])
                    and show(a1 == 0, using=[a0, pp1, pm1, a2])
                )
