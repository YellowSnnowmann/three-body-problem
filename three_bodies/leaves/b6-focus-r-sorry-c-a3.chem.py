"""Exact algebra behind b6-focus-r-sorry-c-a3.md.

The equal-mass circular order (sorry C of r6), independent attempt 3. Checked here,
exactly (rational and Gaussian-rational arithmetic, no floats, no sorry):

  1. Equal masses: the degree-j mass factor `(-a_m)^j - b_m^j` vanishes for every even
     j and equals `-2 (1/2)^j` for every odd j, so every even tidal degree is turned off
     and every odd degree stays on.
  2. `|g|^2 = (9 c^2 - 10 c + 17)/4`, `c = cos 2u`, and its exact range on `c in [-1, 1]`
     is `[32/9, 9]`: the minimum `32/9` at `c = 5/9` (inside the interval) and the maximum
     `9` at `c = -1` (an endpoint). So `|g|` never vanishes and `4 sqrt2/3` is the sharp
     lower constant.
  3. The backward-Gronwall closure `M <= theta M + b` with `0 <= theta <= 1/2` gives
     `M <= 2b`.
  4. A remainder of relative size `q` keeps the leading range: `|E - Z0| <= q |Z0|`
     gives `|Z0| (1 - q) <= |E| <= |Z0| (1 + q)`.
  5. Order bookkeeping for the finite-order remainder: a leftover rate `R^-6` has tail
     `R^-9/2`, and relative to the leading `R^-3` that is `R^-3/2`. The second-order
     quadrupole and the Taylor remainder are both `R^-6` in the rate.

What the program does NOT check, and the markdown says: the finite-order remainder bound
`E = Z0 + O(R^-9/2)` itself. It rests on the outer inputs (O1)-(O6) of the sorry-A leaf and
the exact transformed equation (5.1) there. Those are analytic hand steps. No source outside
the repo was opened. No float run.
"""

from fractions import Fraction as Frac

from chemlean import *


class Zc:
    """A Gaussian rational."""

    def __init__(self, re=0, im=0):
        self.re, self.im = Frac(re), Frac(im)

    def __add__(self, o):
        return Zc(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Zc(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __neg__(self):
        return Zc(-self.re, -self.im)

    def __sub__(self, o):
        return Zc(self.re - o.re, self.im - o.im)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def same2(a, b):
    keys = set(a) | set(b)
    zero = Zc(0)
    return all(a.get(k, zero) == b.get(k, zero) for k in keys)


# ----------------------------------------------------------------------------------------
# 1. Equal masses: the mass factor of each tidal degree.


@theorem
def equal_masses_turn_off_every_even_degree_and_keep_every_odd_degree():
    """With a_m = b_m = 1/2, the degree-j factor (-a_m)^j - b_m^j is 0 for j even and
    -2 (1/2)^j for j odd. Checked for j = 1, ..., 6. a_m + b_m = 1 is also checked."""
    a = unknown("a")
    with given(2 * a == 1):
        return (
            show(a + a == 1)
            and show((-a) ** 1 - a**1 == -1)
            and show((-a) ** 2 - a**2 == 0)
            and show((-a) ** 3 - a**3 == -Frac(1, 4))
            and show((-a) ** 4 - a**4 == 0)
            and show((-a) ** 5 - a**5 == -Frac(1, 16))
            and show((-a) ** 6 - a**6 == 0)
        )


# ----------------------------------------------------------------------------------------
# 2. The quadrupole oscillation, its range, and the zero-mean antiderivative.

# (3.1) of r6: the quadrupole rate, sigma = +1, units mu3 R^-3, z = e^(i phi), w = e^(i theta).
# Key (k, m) is z^k w^m.
Q1 = {(1, 0): Zc(0, Frac(-1, 2)), (-1, 2): Zc(0, Frac(-9, 4)), (3, -2): Zc(0, Frac(3, 4))}
Z0 = {(1, 0): Zc(Frac(-1, 2)), (-1, 2): Zc(Frac(9, 4)), (3, -2): Zc(Frac(1, 4))}


def dphi2(s):
    return {(k, m): Zc(0, k) * c for (k, m), c in s.items() if k != 0}


def dt_z0(nu, omega):
    """Slow-time derivative of Z0 at fixed phi: c'/c = nu, w'/w = i m Omega."""
    return {(k, m): c * Zc(nu, m * omega) for (k, m), c in Z0.items()}


def z1(nu, omega):
    """Z1 with d Z1/d phi = - d Z0/dt: coefficient b_k = i a_k / k."""
    return {(k, m): Zc(0, Frac(1, k)) * a for (k, m), a in dt_z0(nu, omega).items()}


@theorem
def z0_is_the_zero_mean_antiderivative_of_the_quadrupole_series():
    """d Z0/d phi = (3.1), and Z0 has no z^0 term, so it is the zero-mean antiderivative."""
    return same2(dphi2(Z0), Q1) and all(k != 0 for (k, m) in Z0)


@theorem
def z1_removes_the_slow_time_derivative_of_z0_exactly():
    """d Z1/d phi + d Z0/dt = 0, checked on two basis rates and a third sample."""
    for nu, om in [(1, 0), (0, 1), (Frac(3, 7), Frac(-5, 11))]:
        lhs = dphi2(z1(nu, om))
        rhs = {(k, m): Zc(0) - c for (k, m), c in dt_z0(nu, om).items()}
        if not same2(lhs, rhs):
            return False
    return True


@theorem
def the_modulus_squared_of_the_quadrupole_oscillation_is_a_quadratic_in_cos_2u():
    """z = x + i y, x^2 + y^2 = 1, c = x^2 - y^2 = cos 2u:
    |g|^2 = (9 c^2 - 10 c + 17)/4."""
    x, y = unknown("x"), unknown("y")
    with given(x**2 + y**2 == 1):
        re = -x / 2 + 9 * x / 4 + (x**3 - 3 * x * y**2) / 4
        im = -y / 2 - 9 * y / 4 + (3 * x**2 * y - y**3) / 4
        c = x**2 - y**2
        return show(re**2 + im**2 == (9 * c**2 - 10 * c + 17) / 4)


@theorem
def the_sharp_lower_bound_is_32_over_9_at_an_interior_point():
    """9 c^2 - 10 c + 17 = 9 (c - 5/9)^2 + 128/9, so |g|^2 >= 32/9 for every c, with
    equality at c = 5/9, which lies in [-1, 1]."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return (
            show((9 * c**2 - 10 * c + 17) / 4 == 9 * (c - Frac(5, 9)) ** 2 / 4 + Frac(32, 9))
            and show((9 * c**2 - 10 * c + 17) / 4 >= Frac(32, 9))
            and show(Frac(5, 9) >= -1)
            and show(Frac(5, 9) <= 1)
            and show(Frac(16 * 2, 9) == Frac(32, 9))
        )


@theorem
def the_upper_bound_is_9_at_the_endpoint_minus_one():
    """On [-1, 1], 36 - (9 c^2 - 10 c + 17) = (1 + c)(19 - 9 c) >= 0, so |g|^2 <= 9,
    with equality at c = -1."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return (
            show(36 - (9 * c**2 - 10 * c + 17) == (1 + c) * (19 - 9 * c))
            and show((1 + c) * (19 - 9 * c) >= 0)
            and show((9 * c**2 - 10 * c + 17) / 4 <= 9)
        )


@theorem
def the_lower_constant_is_strict_and_the_old_three_halves_is_not_sharp():
    """32/9 > 0 (so |g| never vanishes), and 9/4 < 32/9 (so 3/2 is valid but not sharp)."""
    return show(Frac(32, 9) > 0) and show(Frac(9, 4) < Frac(32, 9))


# ----------------------------------------------------------------------------------------
# 3. The backward-Gronwall closure used by the shadowing argument.


@theorem
def the_backward_closure_step_gives_twice_the_forcing():
    """M <= theta M + b, 0 <= theta <= 1/2, M >= 0 gives M <= 2 b."""
    m, theta, b = unknown("M"), unknown("theta"), unknown("b")
    with given(m >= 0, theta >= 0, theta <= Frac(1, 2), m <= theta * m + b):
        return show((1 - theta) * m <= b) and show(m <= 2 * b)


# ----------------------------------------------------------------------------------------
# 4. A relative remainder keeps the leading range.


@theorem
def a_remainder_of_relative_size_q_keeps_the_leading_range():
    """If |E - Z0| <= q |Z0| with q >= 0, then |Z0| (1 - q) <= |E| <= |Z0| (1 + q).

    e = |E|, z = |Z0|, w = |E - Z0|; the triangle inequality gives e - z <= w and
    z - e <= w."""
    e, z, w, q = unknown("e"), unknown("z"), unknown("w"), unknown("q")
    with given(z > 0, w >= 0, q >= 0, e - z <= w, z - e <= w, w <= q * z):
        return show(e <= z * (1 + q)) and show(e >= z * (1 - q))


# ----------------------------------------------------------------------------------------
# 5. Order bookkeeping: the finite-order remainder and its relative size.


@theorem
def a_rate_of_order_minus_six_has_a_tail_of_order_minus_nine_halves():
    """int_t^inf R^-6 ds is order R^(-6 + 3/2) = R^-9/2 since dR/dt is R^-1/2. The
    second-order quadrupole (R^-3 tidal times R^-3 oscillation) and the Taylor remainder
    are both R^-6 in the rate, so the leftover after Z0 is R^-9/2."""
    return (
        show(-6 + Frac(3, 2) == Frac(-9, 2))
        and show(-3 + -3 == -6)
        and show(Frac(9, 2) - 3 == Frac(3, 2))
    )


@theorem
def a_remainder_of_order_minus_nine_halves_is_relative_order_minus_three_halves():
    """|Z0| is order R^-3 and bounded below, so O(R^-9/2)/|Z0| = O(R^-3/2). Hence
    e(R) = |Z0| (1 + O(R^-3/2))."""
    return show(Frac(9, 2) - 3 == Frac(3, 2)) and show(Frac(9, 2) > 3)


# Prints:
#
#     equal-mass circular order: E = Z0 + O(R^-9/2), so e(R) = |Z0| (1 + O(R^-3/2)),
#     with |Z0| / (mu3 (a/R)^3) in [4 sqrt2/3, 3].
@main
def the_equal_mass_circular_order():
    print(
        "equal-mass circular order: E = Z0 + O(R^-9/2), so e(R) = |Z0| (1 + O(R^-3/2)), "
        "with |Z0| / (mu3 (a/R)^3) in [4 sqrt2/3, 3]."
    )
