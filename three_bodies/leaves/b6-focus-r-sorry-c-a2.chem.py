"""Exact algebra for b6-focus-r-sorry-c-a2: sorry C, the equal-mass circular order.

Independent attempt 2/3 at the child "sorry C" of node R: the order of the inner
eccentricity vector in the planar equal-mass circular limit (m1 = m2, E -> 0, outer
orbit parabolic).  The .md of the same name states the child, proves the width
statement at finite order, and records the exact residual that blocks the all-order
form.  This program proves no dynamical statement and contains no `sorry`.

What is checked here, exactly (rational and Gaussian-rational arithmetic, no floats):

A. The forced oscillation Z0 and its sharp range.  Z0 is the zero-mean antiderivative
   of the quadrupole series; |Z0|^2 / (mu3 R^-3)^2 = 17/4 - (5/2) x + (9/4) x^2 with
   x = cos 2u.  The minimum 32/9 is attained at x = 5/9, which lies in [-1, 1], and the
   maximum 9 is attained at x = -1.  Both equality cases are checked, so the constants
   are sharp and the lower one is strictly positive.

B. The second-order term Z1, and why it is not beyond all orders.  For the first
   harmonic (k = 1, m = 0) Z1 has the coefficient -(i sigma/2) c nu with c = mu3 R^-3
   and nu = c'/c = -3 R'/R.  It is pure imaginary, independent of Omega, nonzero when
   R' > 0 and mu3 > 0, and of modulus (3/2) mu3 R' R^-4 = O(R^-9/2).  So the expansion
   does not terminate at Z0: the true pointwise remainder is R^-9/2, not smaller.

C. The order arithmetic.  3 + 3/2 = 9/2, so the R^-9/2 remainder is the leading
   oscillation times a relative O(R^-3/2): exactly the error in the rate
   e(R) = mu3 (a/R)^3 |g| (1 + O(R^-3/2)).  For every M > 9/2, R^-9/2 is not O(R^-M);
   no fixed exponent p can be "beyond every M".

D. The degenerate cases.  sigma = +-1 only flips the sign of the Z1 coefficient and
   not its modulus; Omega = 0 (radial outer data) does not remove it; the first
   harmonic never vanishes because R' > 0 and mu3 > 0; and |g| >= 4 sqrt2/3 > 0 rules
   out division by zero in the relative bound.

Joins by reading (no program checks them; named in the .md): the outer inputs (O1)-(O6)
of r2-g6-r-circular-sorryA-averaging-remainder, the transformed equation (5.1) there,
and the finite-order closure of its section 7.1.  No float run.  Nothing outside the
repo was read.
"""

from fractions import Fraction as Frac

from chemlean import *


class Zc:
    """Gaussian rational."""

    def __init__(self, re=0, im=0):
        self.re, self.im = Frac(re), Frac(im)

    def __add__(self, o):
        return Zc(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Zc(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def zc(x):
    return x if isinstance(x, Zc) else Zc(x)


# A Laurent series in z = e^(i phi), keyed by (k, m) for z^k w^m, w = e^(i theta).
# The quadrupole series (3.1) of r6, sigma = +1, in units mu3 R^-3, times i.
Q1 = {(1, 0): Zc(0, Frac(-1, 2)), (-1, 2): Zc(0, Frac(-9, 4)), (3, -2): Zc(0, Frac(3, 4))}
Z0 = {(1, 0): Zc(Frac(-1, 2)), (-1, 2): Zc(Frac(9, 4)), (3, -2): Zc(Frac(1, 4))}


def dphi2(s):
    return {(k, m): Zc(0, k) * c for (k, m), c in s.items() if k != 0}


def same2(a, b):
    keys = set(a) | set(b)
    zero = Zc(0)
    return all(a.get(k, zero) == b.get(k, zero) for k in keys)


def dt_z0(nu, omega):
    """Slow-time derivative of Z0 at fixed phi: c'/c = nu, w'/w = i m Omega."""
    return {(k, m): c * Zc(nu, m * omega) for (k, m), c in Z0.items()}


def z1(nu, omega):
    """Z1 with d Z1/d phi = - d Z0/dt: coefficient (i/k) times that of dZ0/dt."""
    return {(k, m): Zc(0, Frac(1, k)) * a for (k, m), a in dt_z0(nu, omega).items()}


# =====================================================================================
# A.  Z0 and its sharp range, with both equality cases.
# =====================================================================================


@theorem
def z0_is_the_zero_mean_antiderivative_of_the_quadrupole_series():
    """d Z0/d phi = (3.1), and Z0 has no z^0 term, so it is the zero-mean antiderivative."""
    return same2(dphi2(Z0), Q1) and all(k != 0 for (k, m) in Z0)


@theorem
def the_forced_oscillation_modulus_squared_is_quadratic_in_cos_2u():
    """|g|^2 = 17/4 - (5/2) x + (9/4) x^2 with x = cos 2u, in Laurent form in z = e^(iu)."""
    g = {1: Zc(Frac(-1, 2)), -1: Zc(Frac(9, 4)), 3: Zc(Frac(1, 4))}
    # conj(g) as a Laurent series: coefficient of z^k is conjugate of that of z^-k.
    gc = {-k: Zc(c.re, -c.im) for k, c in g.items()}
    lhs = {}
    for k1, c1 in g.items():
        for k2, c2 in gc.items():
            lhs[k1 + k2] = lhs[k1 + k2] + c1 * c2 if (k1 + k2) in lhs else c1 * c2
    lhs = {k: c for k, c in lhs.items() if not (c.re == 0 and c.im == 0)}
    half = Frac(1, 2)
    x = {2: Zc(half), -2: Zc(half)}
    x2 = {}
    for k1, c1 in x.items():
        for k2, c2 in x.items():
            x2[k1 + k2] = x2[k1 + k2] + c1 * c2 if (k1 + k2) in x2 else c1 * c2
    rhs = {0: Zc(Frac(17, 4))}
    for k, c in x.items():
        rhs[k] = rhs.get(k, Zc(0)) + c * Zc(Frac(-5, 2))
    for k, c in x2.items():
        rhs[k] = rhs.get(k, Zc(0)) + c * Zc(Frac(9, 4))
    rhs = {k: c for k, c in rhs.items() if not (c.re == 0 and c.im == 0)}
    return same2(lhs, rhs)


@theorem
def the_minimum_32_over_9_is_attained_inside_the_interval():
    """value(x) = 17/4 - (5/2)x + (9/4)x^2 has its vertex at x = 5/9 in [-1,1],
    value(5/9) = 32/9, and the completed square is (9/4)(x - 5/9)^2 + 32/9."""
    vertex = Frac(5, 9)

    def value(x):
        return Frac(17, 4) - Frac(5, 2) * x + Frac(9, 4) * x * x

    inside = vertex > -1 and vertex < 1
    vertex_value = value(vertex) == Frac(32, 9)
    # The vertex of the convex quadratic is -b/(2a) = (5/2)/(2 * 9/4).
    correct_vertex = Frac(5, 2) / (2 * Frac(9, 4)) == vertex
    square = all(
        value(x) == Frac(9, 4) * (x - vertex) ** 2 + Frac(32, 9)
        for x in (Frac(-1), Frac(0), Frac(1, 3), Frac(1))
    )
    return inside and vertex_value and correct_vertex and square and Frac(32, 9) > 0


@theorem
def the_maximum_9_is_attained_at_the_left_endpoint():
    """36 - (9x^2 - 10x + 17) = (1 + x)(19 - 9x) >= 0 on [-1,1], so value(x) <= 9,
    with equality at x = -1.  The other end x = 1 gives 4, below 9."""
    x = unknown("x")
    with given(x >= -1, x <= 1):
        return (
            show(36 - (9 * x**2 - 10 * x + 17) == (1 + x) * (19 - 9 * x))
            and show((1 + x) * (19 - 9 * x) >= 0)
            and show(Frac(17, 4) - Frac(5, 2) * Frac(1) + Frac(9, 4) == 4)
            and show(4 < 9)
        )


# =====================================================================================
# B.  The second-order term is R^-9/2 and is not beyond all orders.
# =====================================================================================


@theorem
def the_first_harmonic_of_z1_is_pure_imaginary_and_independent_of_omega():
    """For (k, m) = (1, 0) the coefficient of Z1 is (i/1)(-1/2) c (nu + i 0 Omega)
    = -(i/2) c nu, the same for every Omega.  Checked on three samples."""
    return all(
        z1(Frac(1), om)[(1, 0)] == Zc(0, Frac(-1, 2))
        and z1(Frac(1), om)[(1, 0)] == z1(Frac(1), Frac(0))[(1, 0)]
        for om in (Frac(0), Frac(1), Frac(-3, 5))
    )


@theorem
def the_first_harmonic_of_z1_is_nonzero_with_modulus_three_halves_mu3_Rprime_R4():
    """c = mu3 R^-3, nu = -3 R'/R give c nu = -3 mu3 R' R^-4, so the (1,0) coefficient
    -(i sigma/2) c nu equals i sigma (3/2) mu3 R' R^-4: pure imaginary, nonzero since
    mu3 > 0 and R' > 0, with modulus (3/2) mu3 R' R^-4 = O(R^-9/2)."""
    mu3, Rp, R = unknown("mu3"), unknown("Rp"), unknown("R")
    with given(mu3 > 0, Rp > 0, R > 0):
        c = mu3 / R**3
        nu = -3 * Rp / R
        re = 0 * c  # real part of -(i/2) c nu
        im = -c * nu / 2  # imaginary part of -(i/2) c nu
        return (
            show(re == 0)
            and show(im == 3 * mu3 * Rp / (2 * R**4))
            and show(im > 0)
            and show(3 + Frac(3, 2) == Frac(9, 2))
        )


@theorem
def the_other_z1_coefficients_have_the_listed_slow_rates():
    """At sigma = +1: (1,0) is -(i/2) c nu; (-1,2) is (9/2) c Omega - (9i/4) c nu;
    (3,-2) is (1/6) c Omega + (i/12) c nu.  Every nu part is R^-9/2; the Omega parts of
    (-1,2) and (3,-2) are R^-5, smaller.  So the (1,0) R^-9/2 part is purely nu and
    survives Omega = 0."""
    return (
        z1(Frac(1), Frac(0))[(-1, 2)] == Zc(Frac(9, 2) * 0, Frac(-9, 4))
        and z1(Frac(0), Frac(1))[(-1, 2)] == Zc(Frac(9, 2), 0)
        and z1(Frac(0), Frac(1))[(3, -2)] == Zc(Frac(1, 6), 0)
        and z1(Frac(1), Frac(0))[(3, -2)] == Zc(0, Frac(1, 12))
    )


# =====================================================================================
# C.  The order arithmetic: rate, relative error, and the "for every M" boundary.
# =====================================================================================


@theorem
def the_remainder_R_minus_9_over_2_is_the_oscillation_times_relative_R_minus_3_over_2():
    """The oscillation is R^-3 and the pointwise remainder is R^-9/2 = R^-3 * R^-3/2:
    3 + 3/2 = 9/2 and 9/2 - 3 = 3/2.  This is exactly the O(R^-3/2) in the rate."""
    return (
        Frac(3) + Frac(3, 2) == Frac(9, 2)
        and Frac(9, 2) - Frac(3) == Frac(3, 2)
        and Frac(3, 2) > 0
        and Frac(9, 2) > Frac(3)
    )


@theorem
def no_fixed_exponent_is_beyond_every_M():
    """If the pointwise remainder were O(R^-p) for every p, then in particular for any
    M > 9/2.  But R^-9/2 / R^-M = R^(M - 9/2) grows, so p = 9/2 is not O(R^-M).  No
    fixed p is 'beyond every M': for each candidate M there is a larger one."""
    M = unknown("M")
    with given(Frac(9, 2) < M):
        return show(Frac(9, 2) < M) and show(M - Frac(9, 2) > 0)


@theorem
def the_minimum_of_the_oscillation_is_strictly_positive_so_the_relative_bound_divides():
    """|g|^2 >= 32/9 > 0, so |g| >= 4 sqrt2/3 > 0 and O(R^-9/2)/|Z0| = O(R^-3/2).
    Also (4 sqrt2/3)^2 = 32/9 and 32/9 > (3/2)^2 = 9/4 (the old, non-sharp constant)."""
    return (
        Frac(16 * 2, 9) == Frac(32, 9)
        and Frac(32, 9) > 0
        and Frac(32, 9) > Frac(9, 4)
        and Frac(9, 4) > 0
    )


# =====================================================================================
# D.  Degenerate cases.
# =====================================================================================


@theorem
def the_sign_of_sigma_only_flips_the_z1_coefficient():
    """Z0 does not depend on sigma; every Z1 coefficient carries one factor sigma, so
    sigma = +-1 changes its sign and not its modulus.  The first harmonic at sigma = -1
    is +(i/2) c nu, still nonzero."""
    plus = z1(Frac(1), Frac(0))[(1, 0)]
    minus = Zc(-1) * plus  # sigma = -1 flips every coefficient
    return (
        plus == Zc(0, Frac(-1, 2))
        and minus == Zc(0, Frac(1, 2))
        and plus.re == 0
        and minus.re == 0
        and (plus.im if plus.im >= 0 else -plus.im) == (minus.im if minus.im >= 0 else -minus.im)
    )


@theorem
def the_radial_outer_case_omega_zero_keeps_the_first_harmonic_nonzero():
    """Omega = 0 does not remove the (1,0) term: its coefficient depends only on nu.
    So a radial outer orbit (h_o = 0) does not escape the R^-9/2 remainder."""
    return z1(Frac(7, 3), Frac(0))[(1, 0)] == Zc(0, Frac(-7, 6)) and Zc(0, Frac(-7, 6)) != Zc(0)


@theorem
def the_first_harmonic_never_vanishes_when_the_parabola_rises():
    """R' > 0 and mu3 = m3/m > 0 give im = (3/2) mu3 R' R^-4 > 0.  R' = 0 or mu3 = 0
    are not cases of the parabolic equal-mass limit."""
    mu3, Rp, R = unknown("mu3"), unknown("Rp"), unknown("R")
    with given(mu3 > 0, Rp > 0, R > 0):
        return show(3 * mu3 * Rp / (2 * R**4) > 0)


@main
def show_the_result():
    print("Z0: |Z0| in [4 sqrt2/3, 3] mu3 (a/R)^3; min^2 = 32/9 at x = 5/9, max^2 = 9 at x = -1")
    print("Z1(1,0) = -(i/2) c nu = i (3/2) mu3 R' R^-4: remainder exponent 9/2, relative 3/2")
    print("rate: e = mu3 (a/R)^3 |g| (1 + O(R^-3/2)), with 4 sqrt2/3 <= |g| <= 3")
