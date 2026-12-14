"""Canonical exact checks for b6-focus-r-sorry-c (sorry C of node R).

Sorry C, the equal-mass circular order, has two clauses that the three attempts separate.
This program checks every exact algebraic and order statement behind both; it proves no
dynamical or analytic statement and contains no `sorry` and no float.

  1. The forced quadrupole oscillation Z0: its modulus squared, the completed square, the
     sharp range [32/9, 9] = [(4 sqrt2/3)^2, 3^2], both equality cases (interior minimum at
     cos 2u = 5/9, endpoint maximum at cos 2u = -1), nonvanishing, and that the old lower
     constant 3/2 is valid but not sharp.
  2. Z0 is the zero-mean antiderivative of the quadrupole series (3.1) of r6, and Z1 removes
     dZ0/dt.  The first harmonic of Z1 is pure imaginary, independent of Omega, and equals
     i sigma (3/2) mu3 R' R^-4: the second-order auxiliary term is R^-9/2 and not smaller.
     (It cancels in the physical remainder; the program does not claim the physical
     R^-9/2 coefficient is nonzero.)
  3. The order arithmetic: a leftover rate R^-6 has tail R^-9/2, relative R^-3/2; no fixed
     exponent is beyond every M; the a_in correction R^-3 is inside the relative R^-3/2.
  4. The backward-Gronwall closure M <= theta M + b with theta <= 1/2 gives M <= 2b, with
     its equality cases (theta = 1/2 sharp; theta = 0 stronger; b = 0 forces M = 0) and the
     threshold t >= 2C.  The N-table: N = 0 insufficient, N = 1 the equality boundary,
     N = 2 the first sufficient order, all N for all orders.
  5. Equal masses are used: the degree-j mass factor vanishes for every even j and is
     nonzero for every odd j; d != 0 gives a nonzero octupole constant term and order
     R^-5/2, larger than R^-3.
  6. Non-resonance: |Omega| <= n/4 keeps n and n - 2 Omega and 3n - 2 Omega at least n/2
     from zero.
  7. The spatial degeneracy: at sin^2 iota = 1 the spatial quadratic is the planar one; at
     sin^2 iota = 1/4, cos^2(phi - theta) = 0 it vanishes, so the planar lower bound is
     planar-only.
  8. A relative remainder keeps the leading range, for the two-sided bound.

What is NOT checked, and the markdown states: the finite-order theorem E = Z0 + O(R^-9/2)
itself, which rests on the outer inputs (O1)-(O6) and the hand analysis of sorry A section
7.1; and the analytic averaging theorem N1 with its composition N2, which is the precise
blocker for the all-orders mean.  No source outside the repo was opened.  No float run.
"""

from fractions import Fraction

from chemlean import *


class Zc:
    """A Gaussian rational."""

    def __init__(self, re=0, im=0):
        self.re, self.im = Fraction(re), Fraction(im)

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


# =====================================================================================
# 1.  The forced oscillation Z0: identity, sharp range, every equality case.
# =====================================================================================

x, y = unknown("x"), unknown("y")
c = unknown("c")
cc = unknown("cc")
X = unknown("X")


@theorem
def the_quadrupole_modulus_squared_is_a_quadratic_in_cos_2u():
    """z = x + i y, x^2 + y^2 = 1, c = x^2 - y^2 = cos 2u: |g|^2 = (9 c^2 - 10 c + 17)/4."""
    with given(x**2 + y**2 == 1):
        re = -x / 2 + 9 * x / 4 + (x**3 - 3 * x * y**2) / 4
        im = -y / 2 - 9 * y / 4 + (3 * x**2 * y - y**3) / 4
        cos2u = x**2 - y**2
        return show(re**2 + im**2 == (9 * cos2u**2 - 10 * cos2u + 17) / 4)


@theorem
def the_same_quadratic_in_the_cosine_squared_coordinate():
    """With X = cos^2 u and c = cos 2u = 2X - 1, the value is 9X^2 - 14X + 9."""
    return show(9 * X**2 - 14 * X + 9 == (9 * (2 * X - 1) ** 2 - 10 * (2 * X - 1) + 17) / 4)


@theorem
def the_completed_square_has_the_sharp_minimum():
    """(9c^2 - 10c + 17)/4 = (9/4)(c - 5/9)^2 + 32/9, so the minimum is 32/9."""
    return show(
        (9 * cc**2 - 10 * cc + 17) / 4 == 9 * (cc - Fraction(5, 9)) ** 2 / 4 + Fraction(32, 9)
    )


@theorem
def the_lower_bound_is_32_over_9_and_its_equality_is_unique():
    """On [-1, 1], |g|^2 >= 32/9, with equality exactly at c = 5/9 (which is inside)."""
    with given(c >= -1, c <= 1):
        lower = show((9 * c**2 - 10 * c + 17) / 4 >= Fraction(32, 9))
    with given(
        c >= -1,
        c <= 1,
        (9 * c**2 - 10 * c + 17) / 4 == Fraction(32, 9),
        example=[c == Fraction(5, 9)],
    ):
        unique = show(c == Fraction(5, 9), using=[the_completed_square_has_the_sharp_minimum])
    return lower and unique


@theorem
def the_lower_equality_value_is_exactly_32_over_9():
    """c = 5/9 is admissible and gives exactly 32/9; the minimiser is not an endpoint."""
    with given(c == Fraction(5, 9)):
        return (
            show((9 * c**2 - 10 * c + 17) / 4 == Fraction(32, 9)) and show(c >= -1) and show(c <= 1)
        )


@theorem
def the_upper_bound_is_9_and_its_equality_is_unique():
    """On [-1, 1], |g|^2 <= 9, with equality exactly at c = -1 (an endpoint)."""
    with given(c >= -1, c <= 1):
        bound = show((9 * c**2 - 10 * c + 17) / 4 <= 9)
        factor = show(36 - (9 * c**2 - 10 * c + 17) == (1 + c) * (19 - 9 * c))
        positive = show(19 - 9 * c > 0)
    with given(
        c >= -1,
        c <= 1,
        (9 * c**2 - 10 * c + 17) / 4 == 9,
        example=[c == -1],
    ):
        unique = show(c == -1)
    return bound and factor and positive and unique


@theorem
def the_upper_equality_value_is_exactly_9():
    """c = -1 is admissible and gives exactly 9."""
    with given(c == -1):
        return show((9 * c**2 - 10 * c + 17) / 4 == 9)


@theorem
def the_oscillation_never_vanishes_in_the_plane():
    """|g|^2 >= 32/9 > 0 on [-1, 1]: the relative bound divides at every phase."""
    with given(c >= -1, c <= 1):
        return show((9 * c**2 - 10 * c + 17) / 4 >= Fraction(32, 9)) and show(Fraction(32, 9) > 0)


@theorem
def the_old_constant_is_valid_but_not_sharp():
    """(3/2)^2 = 9/4 < 32/9 = (4 sqrt2/3)^2 < 9 = 3^2."""
    return show(Fraction(9, 4) < Fraction(32, 9)) and show(Fraction(32, 9) < 9)


@theorem
def the_parameter_interval_is_covered():
    """Every c in [-1, 1] has (1 + c)/2 >= 0 and (1 - c)/2 >= 0 and they sum to 1, so
    c = x^2 - y^2 is attained on x^2 + y^2 = 1 (the choice of real roots is a hand join)."""
    with given(c >= -1, c <= 1):
        return (
            show((1 + c) / 2 >= 0)
            and show((1 - c) / 2 >= 0)
            and show((1 + c) / 2 + (1 - c) / 2 == 1)
        )


# =====================================================================================
# 2.  Z0 is the zero-mean antiderivative; Z1 removes dZ0/dt; its first harmonic is R^-9/2.
# =====================================================================================

# (3.1) of r6, sigma = +1, units mu3 R^-3, z = e^(i phi), w = e^(i theta); key (k, m).
Q1 = {
    (1, 0): Zc(0, Fraction(-1, 2)),
    (-1, 2): Zc(0, Fraction(-9, 4)),
    (3, -2): Zc(0, Fraction(3, 4)),
}
Z0 = {(1, 0): Zc(Fraction(-1, 2)), (-1, 2): Zc(Fraction(9, 4)), (3, -2): Zc(Fraction(1, 4))}


def dphi2(s):
    return {(k, m): Zc(0, k) * v for (k, m), v in s.items() if k != 0}


def dt_z0(nu, omega):
    """Slow-time derivative of Z0 at fixed phi: c'/c = nu, w'/w = i m Omega."""
    return {(k, m): v * Zc(nu, m * omega) for (k, m), v in Z0.items()}


def z1(nu, omega):
    """Z1 with d Z1/d phi = - d Z0/dt: coefficient (i/k) times that of dZ0/dt."""
    return {(k, m): Zc(0, Fraction(1, k)) * a for (k, m), a in dt_z0(nu, omega).items()}


@theorem
def z0_is_the_zero_mean_antiderivative_of_the_quadrupole_series():
    """d Z0/d phi = (3.1), and Z0 has no z^0 term, so it is the zero-mean antiderivative."""
    return same2(dphi2(Z0), Q1) and all(k != 0 for (k, m) in Z0)


@theorem
def z1_removes_the_slow_time_derivative_of_z0_exactly():
    """d Z1/d phi + d Z0/dt = 0, checked on two basis rates and a third sample."""
    for nu, om in [(1, 0), (0, 1), (Fraction(3, 7), Fraction(-5, 11))]:
        lhs = dphi2(z1(nu, om))
        rhs = {(k, m): Zc(0) - v for (k, m), v in dt_z0(nu, om).items()}
        if not same2(lhs, rhs):
            return False
    return True


@theorem
def the_first_harmonic_of_z1_is_pure_imaginary_and_independent_of_omega():
    """For (k, m) = (1, 0) the Z1 coefficient is (i/1)(-1/2) c (nu + i 0 Omega) = -(i/2) c nu,
    independent of Omega.  Checked on three samples."""
    return all(
        z1(Fraction(1), om)[(1, 0)] == Zc(0, Fraction(-1, 2))
        and z1(Fraction(1), om)[(1, 0)] == z1(Fraction(1), Fraction(0))[(1, 0)]
        for om in (Fraction(0), Fraction(1), Fraction(-3, 5))
    )


@theorem
def the_first_harmonic_of_z1_is_i_three_halves_mu3_Rprime_R_minus_4():
    """c = mu3 R^-3, nu = -3 R'/R give c nu = -3 mu3 R' R^-4, so -(i/2) c nu = i (3/2) mu3 R'
    R^-4: pure imaginary, nonzero when mu3 > 0 and R' > 0, of modulus O(R^-9/2)."""
    mu3, Rp, R = unknown("mu3"), unknown("Rp"), unknown("R")
    with given(mu3 > 0, Rp > 0, R > 0):
        cc0 = mu3 / R**3
        nu = -3 * Rp / R
        re = 0 * cc0
        im = -cc0 * nu / 2
        return (
            show(re == 0)
            and show(im == 3 * mu3 * Rp / (2 * R**4))
            and show(im > 0)
            and show(3 + Fraction(3, 2) == Fraction(9, 2))
        )


@theorem
def the_other_z1_coefficients_have_the_listed_slow_rates():
    """At sigma = +1: the (-1,2) coefficient is (9/2) c Omega - (9i/4) c nu and the (3,-2)
    coefficient is (1/6) c Omega + (i/12) c nu.  Every nu part is R^-9/2; the Omega parts
    are R^-5, smaller.  So the (1,0) R^-9/2 part is purely nu and survives Omega = 0."""
    return (
        z1(Fraction(1), Fraction(0))[(-1, 2)] == Zc(Fraction(9, 2) * 0, Fraction(-9, 4))
        and z1(Fraction(0), Fraction(1))[(-1, 2)] == Zc(Fraction(9, 2), 0)
        and z1(Fraction(0), Fraction(1))[(3, -2)] == Zc(Fraction(1, 6), 0)
        and z1(Fraction(1), Fraction(0))[(3, -2)] == Zc(0, Fraction(1, 12))
    )


@theorem
def the_sign_of_sigma_flips_the_z1_coefficient_and_not_its_modulus():
    """Z0 does not depend on sigma; every Z1 coefficient carries one factor sigma, so
    sigma = +-1 changes its sign and not its modulus."""
    plus = z1(Fraction(1), Fraction(0))[(1, 0)]
    minus = Zc(-1) * plus
    return (
        plus == Zc(0, Fraction(-1, 2))
        and minus == Zc(0, Fraction(1, 2))
        and plus.re == 0
        and minus.re == 0
        and (plus.im if plus.im >= 0 else -plus.im) == (minus.im if minus.im >= 0 else -minus.im)
    )


# =====================================================================================
# 3.  Order arithmetic: rate, relative error, and the "for every M" boundary.
# =====================================================================================


@theorem
def a_rate_of_order_minus_six_has_a_tail_of_order_minus_nine_halves():
    """int_t^inf R^-6 ds is order R^(-6 + 3/2) = R^-9/2, because dR/dt is R^-1/2.  The
    second-order quadrupole (R^-3 tidal times R^-3 oscillation) and the Taylor remainder
    both give rate R^-6, so the physical leftover after Z0 is R^-9/2."""
    return (
        show(-6 + Fraction(3, 2) == Fraction(-9, 2))
        and show(-3 + -3 == -6)
        and show(Fraction(9, 2) - 3 == Fraction(3, 2))
    )


@theorem
def a_remainder_of_order_minus_nine_halves_is_relative_order_minus_three_halves():
    """|Z0| is order R^-3 and bounded below, so O(R^-9/2)/|Z0| = O(R^-3/2)."""
    return show(Fraction(9, 2) - 3 == Fraction(3, 2)) and show(Fraction(9, 2) > 3)


@theorem
def no_fixed_exponent_is_beyond_every_M():
    """If the pointwise remainder were O(R^-p) for every exponent, then for every M > 9/2 in
    particular; but R^-9/2 / R^-M = R^(M - 9/2) grows.  So the total is only known to
    R^-9/2, not beyond every M."""
    M = unknown("M")
    with given(Fraction(9, 2) < M):
        return show(Fraction(9, 2) < M) and show(M - Fraction(9, 2) > 0)


@theorem
def the_a_in_correction_is_inside_the_relative_error():
    """a_in/a_inf - 1 = O(R^-3) by (O5), and 3 > 3/2, so the a_in vs a_inf change is inside
    the relative O(R^-3/2) error of the order."""
    return show(Fraction(3) > Fraction(3, 2)) and show(Fraction(3, 2) < 3)


# =====================================================================================
# 4.  Backward Gronwall, its equality cases, and the exponent table.
# =====================================================================================

M, theta, bb = unknown("M"), unknown("theta"), unknown("b")


@theorem
def the_backward_closure_step_gives_twice_the_forcing():
    """M <= theta M + b, 0 <= theta <= 1/2, M >= 0 gives M <= 2 b."""
    with given(M >= 0, theta >= 0, theta <= Fraction(1, 2), theta * M + bb >= M):
        return show(2 * bb >= M)


@theorem
def the_closure_equality_case_is_attained():
    """At theta = 1/2, M = 2b (b >= 0) the hypothesis holds with equality: the factor 2 is
    sharp, not an artefact of a strict inequality."""
    with given(theta == Fraction(1, 2), 2 * bb == M, bb >= 0):
        return show(theta * M + bb >= M) and show(2 * bb == M)


@theorem
def the_zero_share_case_is_stronger():
    """If the linear share is zero, M <= b, hence M <= 2b."""
    with given(theta == 0, bb >= M, M >= 0):
        return show(bb >= M) and show(2 * bb >= M)


@theorem
def the_zero_forcing_case_forces_zero():
    """If b = 0, M >= 0, 0 <= theta <= 1/2 and M <= theta M, then M = 0."""
    with given(M >= 0, theta >= 0, theta <= Fraction(1, 2), theta * M >= M, bb == 0):
        return show(M == 0)


t, K, N = unknown("t"), unknown("K"), unknown("N")


@theorem
def the_gronwall_threshold_is_t_at_least_twice_the_constant():
    """The share is C/t; C/t <= 1/2 holds for every t >= 2C (C >= 0, t > 0), with equality
    at t = 2C allowed."""
    with given(t > 0, K >= 0, t >= 2 * K):
        return show(K / t <= Fraction(1, 2))


@theorem
def the_remainder_integral_gains_one_power():
    """int_t^inf s^-(2+N) ds = t^-(1+N)/(1+N): the mean gains one power over the forcing."""
    with given(N >= 0):
        return show((2 + N) - 1 == 1 + N) and show(1 + N >= 1)


@theorem
def the_time_radius_conversion_gives_three_halves():
    """R ~ t^(2/3), so t^-(1+N) = R^(-(3/2)(1+N)).  Exact values at N = 0, 1, 2, 3."""
    with given(N == 0):
        n0 = show(Fraction(3, 2) * (1 + N) == Fraction(3, 2))
    with given(N == 1):
        n1 = show(Fraction(3, 2) * (1 + N) == 3)
    with given(N == 2):
        n2 = show(Fraction(3, 2) * (1 + N) == Fraction(9, 2))
    with given(N == 3):
        n3 = show(Fraction(3, 2) * (1 + N) == 6)
    return n0 and n1 and n2 and n3


@theorem
def order_zero_and_one_do_not_beat_the_oscillation():
    """N = 0 gives R^-3/2, larger than R^-3; N = 1 gives exactly R^-3, the degenerate
    equality boundary.  Neither determines the leading constant."""
    with given(N == 0):
        worse = show(Fraction(3, 2) * (1 + N) < 3)
    with given(N == 1):
        equal = show(Fraction(3, 2) * (1 + N) == 3)
    return worse and equal


@theorem
def order_two_is_the_first_that_beats_the_oscillation():
    """N = 2 gives R^-9/2 = R^-3 R^-3/2; for every real N >= 2 the relative exponent is at
    least 3/2.  So the finite-order route is exactly the N = 2 row."""
    with given(N == 2):
        first = show(Fraction(3, 2) * (1 + N) - 3 == Fraction(3, 2))
    with given(N >= 2):
        every = show(Fraction(3, 2) * (1 + N) - 3 >= Fraction(3, 2))
    return first and every


# =====================================================================================
# 5.  Equal masses are used: mass factors, the octupole constant, the unequal order.
# =====================================================================================


@theorem
def equal_masses_turn_off_every_even_degree_and_keep_every_odd_degree():
    """With a_m = b_m = 1/2, the degree-j factor (-a_m)^j - b_m^j is 0 for j even and
    -2 (1/2)^j for j odd; checked for j = 1, ..., 6.  a_m + b_m = 1 is also checked."""
    aa = unknown("aa")
    with given(2 * aa == 1):
        return (
            show(aa + aa == 1)
            and show((-aa) ** 1 - aa**1 == -1)
            and show((-aa) ** 2 - aa**2 == 0)
            and show((-aa) ** 3 - aa**3 == -Fraction(1, 4))
            and show((-aa) ** 4 - aa**4 == 0)
            and show((-aa) ** 5 - aa**5 == -Fraction(1, 16))
            and show((-aa) ** 6 - aa**6 == 0)
        )


d = unknown("d")


@theorem
def a_nonzero_mass_difference_gives_a_nonzero_octupole_constant_term():
    """The averaged octupole rate at E = 0 is -(15 i/16) d mu3 n (a/R)^4 e^(i theta).  It
    vanishes exactly at d = 0, so the all-orders cancellation is an equal-mass fact."""
    with given(d != 0):
        return show(Fraction(15, 16) * d != 0)


@theorem
def the_unequal_mass_octupole_order_is_five_halves_and_larger_than_r_minus_3():
    """The rate is R^-4; with dt = R^(1/2) dR / sqrt(2K) the tail is R^(-7/2+1) = R^-5/2,
    which is larger than the equal-mass R^-3.  Constant: ((15/16)(2/5))^2/2 = 9/128."""
    return (
        show(-4 + Fraction(1, 2) == Fraction(-7, 2))
        and show(Fraction(-7, 2) + 1 == Fraction(-5, 2))
        and show(Fraction(-5, 2) > -3)
        and show((Fraction(15, 16) * Fraction(2, 5)) ** 2 / 2 == Fraction(9, 128))
    )


# =====================================================================================
# 6.  Non-resonance: the three fast frequencies stay away from zero.
# =====================================================================================

n, Omega = unknown("n"), unknown("Omega")


@theorem
def the_three_frequencies_stay_above_half_the_inner_frequency():
    """n, n - 2 Omega and 3n - 2 Omega stay >= n/2 when |Omega| <= n/4, which Omega = O(R^-2)
    gives for large R.  This is the non-resonance input of N1 and of the finite removal."""
    with given(n > 0, Omega >= -n / 4, Omega <= n / 4):
        return (
            show(n - 2 * Omega >= n / 2) and show(3 * n - 2 * Omega >= n / 2) and show(n >= n / 2)
        )


@theorem
def a_resonance_would_need_omega_half_of_n():
    """The forbidden value n - 2 Omega = 0 is Omega = n/2, outside the strip |Omega| <= n/4."""
    with given(n > 0):
        return show(n / 4 < n / 2) and show(2 * (n / 2) == n)


# =====================================================================================
# 7.  Spatial degeneracy: the planar lower bound does not extend off the plane.
# =====================================================================================

a_iota = unknown("a_iota")


@theorem
def the_planar_polynomial_is_the_spatial_polynomial_at_a_equal_one():
    """With a = sin^2 iota, the spatial oscillation modulus squared is
    9 a^2 X^2 + (10a - 24a^2) X + (1 - 4a)^2, X = cos^2(phi - theta).  At a = 1 it reduces
    to the planar 9X^2 - 14X + 9."""
    with given(a_iota == 1):
        return show(
            9 * a_iota * X**2 + (10 * a_iota - 24 * a_iota**2) * X + (1 - 4 * a_iota) ** 2
            == 9 * X**2 - 14 * X + 9
        )


@theorem
def the_spatial_oscillation_can_vanish():
    """At a = 1/4 (sin^2 iota = 1/4) and X = 0 the spatial oscillation is exactly zero, so
    the planar lower bound is not a spatial lower bound."""
    with given(a_iota == Fraction(1, 4), X == 0):
        return show(
            9 * a_iota * X**2 + (10 * a_iota - 24 * a_iota**2) * X + (1 - 4 * a_iota) ** 2 == 0
        )


@theorem
def the_planar_lower_bound_does_not_extend_to_space():
    """The vanishing spatial value 0 is strictly below the planar lower bound 32/9."""
    with given(a_iota == Fraction(1, 4), X == 0):
        return show(
            9 * a_iota * X**2 + (10 * a_iota - 24 * a_iota**2) * X + (1 - 4 * a_iota) ** 2
            < Fraction(32, 9)
        )


# =====================================================================================
# 8.  A relative remainder keeps the leading range: the two-sided bound.
# =====================================================================================


@theorem
def a_relative_remainder_keeps_the_leading_range():
    """If |E - Z0| <= q |Z0| with q >= 0 and |Z0| > 0, then |Z0| (1 - q) <= |E| <= |Z0| (1 + q).
    With q = O(R^-3/2) this is e(R) = |Z0| (1 + O(R^-3/2))."""
    e, z, wv, q = unknown("e"), unknown("z"), unknown("w"), unknown("q")
    with given(z > 0, wv >= 0, q >= 0, e - z <= wv, z - e <= wv, wv <= q * z):
        return show(e <= z * (1 + q)) and show(e >= z * (1 - q))


@theorem
def the_two_sharp_constants_are_ordered():
    """4 sqrt2/3 < 3, and both are positive."""
    return show(Fraction(32, 9) < 9) and show(Fraction(32, 9) > 0) and show(9 > 0)


# Prints:
#
#     sorry C: order E = Z0 + O(R^-9/2) and e = |Z0|(1 + O(R^-3/2)), |Z0|/(mu3 (a/R)^3) in
#     [4 sqrt2/3, 3], conditional on (O1)-(O6); the all-orders mean is reduced to the analytic
#     averaging lemma N1 (with N2); no sorry
#
@main
def show_the_result():
    print(
        "sorry C: order E = Z0 + O(R^-9/2) and e = |Z0|(1 + O(R^-3/2)), "
        "|Z0|/(mu3 (a/R)^3) in [4 sqrt2/3, 3], conditional on (O1)-(O6); "
        "the all-orders mean is reduced to the analytic averaging lemma N1 (with N2); no sorry"
    )
