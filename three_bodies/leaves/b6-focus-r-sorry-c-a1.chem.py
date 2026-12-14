"""Exact checks for b6-focus-r-sorry-c-a1 (attempt 1/3 at sorry C of node R).

The child: the equal-mass circular order.  The all-orders form (r6's sorry C) says the mean
eccentricity vector is O(R^-M) for every M, so e(R) = |E_osc| (1 + O(R^-3/2)) with
E_osc = mu3 (a/R)^3 g(phi - theta) and 4 sqrt2/3 <= |g| <= 3.  The `.md` audits the N1/N2
reduction, the finite-order alternative, and the equality and degenerate cases.

Checked here (exact Fractions, no floats, no sorry):
A. the modulus identity, the completed square, the sharp range and its equality cases;
B. the parity/cubic-smallness input to the normal form;
C. the backward Gronwall closure and its equality cases, and the exponent bookkeeping;
D. the assembly of the lower and upper bounds from a small mean;
E. the equal-mass necessity (the octupole constant term) and orders;
F. the non-resonance threshold;
G. the spatial degeneracies (the plane is not covered, and the spatial oscillation can vanish).
Joins by reading, named in the `.md`: r6's J1-J3, the symmetry action, the outer inputs of
sorry A, and the analytic N1/N2 content.  Nothing analytic is checked here.
"""

from fractions import Fraction

from chemlean import *

# =====================================================================================
# A.  The forced oscillation: identity, sharp range, equality and degenerate cases.
# =====================================================================================

x, y = unknown("x"), unknown("y")
c = unknown("c")
X = unknown("X")


@theorem
def the_quadrupole_modulus_squared_is_a_quadratic_in_cos_2u():
    """z = x + i y, x^2 + y^2 = 1, c = x^2 - y^2: |g|^2 = (9 c^2 - 10 c + 17)/4."""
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
    return show((9 * c**2 - 10 * c + 17) / 4 == 9 * (c - Fraction(5, 9)) ** 2 / 4 + Fraction(32, 9))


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
    """|g|^2 >= 32/9 > 0 on [-1, 1]: the lower bound is usable at every phase."""
    with given(c >= -1, c <= 1):
        return show((9 * c**2 - 10 * c + 17) / 4 >= Fraction(32, 9)) and show(Fraction(32, 9) > 0)


@theorem
def the_old_constant_is_valid_but_not_sharp():
    """(3/2)^2 = 9/4 < 32/9 = (4 sqrt2/3)^2 < 9 = 3^2."""
    return show(Fraction(9, 4) < Fraction(32, 9)) and show(Fraction(32, 9) < 9)


@theorem
def the_parameter_interval_is_covered():
    """Every c in [-1, 1] has (1 + c)/2 >= 0 and (1 - c)/2 >= 0, so c = x^2 - y^2 is
    attained on x^2 + y^2 = 1 (the choice of roots is the hand join)."""
    with given(c >= -1, c <= 1):
        return (
            show((1 + c) / 2 >= 0)
            and show((1 - c) / 2 >= 0)
            and show((1 + c) / 2 + (1 - c) / 2 == 1)
        )


# =====================================================================================
# B.  Parity and smallness: the normal form is linear plus a cubic that is dominated.
# =====================================================================================

a, b, k = unknown("a"), unknown("b"), unknown("k")


@theorem
def the_constant_harmonic_is_even_and_forbidden_for_the_e_component():
    """Under lambda -> lambda + pi and E -> -E a term z^k E^a conj(E)^b gains
    (-1)^(k+a+b).  The E-component needs an odd sign.  At k = 0 and a = b = 0 the sign is
    +1, so the constant term of the E-component is forbidden; the first allowed total
    degree a + b is 1, and the next is 3.  The parity arithmetic is exact here."""
    return (
        show((-1) ** (0 + 0 + 0) == 1)
        and show((-1) ** (0 + 1 + 0) == -1)
        and show((-1) ** (0 + 0 + 1) == -1)
        and show((-1) ** (0 + 1 + 1) == 1)
        and show((-1) ** (0 + 2 + 1) == -1)
        and show((-1) ** (0 + 3 + 0) == -1)
        and show(1 % 2 == 1)
        and show(3 % 2 == 1)
        and show(0 % 2 == 0)
        and show(2 % 2 == 0)
    )


@theorem
def a_small_cubic_is_below_the_linear_term():
    """For |u| <= 1, |u|^3 <= |u|; so the odd cubic terms are bounded by the linear term
    once the orbit coordinate is small, and |F_N(u)| <= L |u|."""
    u = unknown("u")
    with given(u >= -1, u <= 1):
        return show(abs(u) ** 3 <= abs(u))


# =====================================================================================
# C.  Backward Gronwall, its equality cases, and the exponent bookkeeping.
# =====================================================================================

M, theta, bb = unknown("M"), unknown("theta"), unknown("b")


@theorem
def the_backward_closure_step_gives_twice_the_forcing():
    """M <= theta M + b, 0 <= theta <= 1/2, M >= 0 gives M <= 2 b."""
    with given(M >= 0, theta >= 0, theta <= Fraction(1, 2), theta * M + bb >= M):
        return show(2 * bb >= M)


@theorem
def the_closure_equality_case_is_attained():
    """At theta = 1/2, M = 2b (b >= 0) the hypothesis holds with equality: the constant 2
    is sharp, not an artefact of a strict inequality."""
    with given(theta == Fraction(1, 2), 2 * bb == M, bb >= 0):
        return show(theta * M + bb >= M) and show(2 * bb == M)


@theorem
def the_zero_share_case_is_stronger():
    """If the linear share is zero, M <= b, and so M <= 2b."""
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
    """The linear share of the backward Gronwall is theta = C/t; theta <= 1/2 holds for
    every t >= 2C.  This is the exact threshold used in the reduction."""
    with given(t > 0, K >= 0, t >= 2 * K):
        return show(K / t <= Fraction(1, 2))


@theorem
def the_remainder_integral_gains_one_power():
    """int_t^inf s^-(2+N) ds = t^-(1+N)/(1+N): the integrated remainder is one power
    smaller than the forcing.  Checked on the exponent: 2 + N minus 1 is 1 + N."""
    with given(N >= 0):
        return show((2 + N) - 1 == 1 + N) and show(1 + N >= 1)


@theorem
def the_time_radius_conversion_gives_three_halves():
    """R ~ t^(2/3), so t^-(1+N) = R^(-(3/2)(1+N)).  Exact values at the four bookkeeping
    orders N = 0, 1, 2, 3; N is an integer in the proof, so these are the first cases."""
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
def the_oscillation_exponent_is_three():
    """The forced oscillation E_osc is of order R^-3: this is the exponent all mean bounds
    are compared with."""
    return show(Fraction(3, 2) * 2 == 3)


@theorem
def order_zero_and_one_do_not_beat_the_oscillation():
    """N = 0 gives R^-3/2, which is larger than R^-3; N = 1 gives exactly R^-3, the
    degenerate equality case.  Neither determines the leading constant."""
    with given(N == 0):
        worse = show(Fraction(3, 2) * (1 + N) < 3)
    with given(N == 1):
        equal = show(Fraction(3, 2) * (1 + N) == 3)
    return worse and equal


@theorem
def order_two_is_the_first_that_beats_the_oscillation():
    """N = 2 gives R^-9/2 = R^-3 * R^-3/2: the first order whose mean is a relative
    O(R^-3/2) correction.  For every N >= 2 the relative exponent is at least 3/2."""
    with given(N == 2):
        first = show(Fraction(3, 2) * (1 + N) - 3 == Fraction(3, 2))
    with given(N >= 2):
        every = show(Fraction(3, 2) * (1 + N) - 3 >= Fraction(3, 2))
    return first and every


# =====================================================================================
# D.  From a small mean to the two-sided bound on |E|.
# =====================================================================================

A, m, L, r, U = unknown("A"), unknown("m"), unknown("L"), unknown("r"), unknown("U")


@theorem
def a_small_mean_gives_the_lower_bound():
    """|E| >= A - m, A >= L, m <= L r/2, L >= 0, 0 <= r <= 1, give |E| >= L(1 - r)."""
    with given(A >= L, m <= L * r / 2, L >= 0, r >= 0, r <= 1):
        return show(A - m >= L * (1 - r))


@theorem
def a_small_mean_gives_the_upper_bound():
    """|E| <= A + m, A <= U, m <= U r/2, U >= 0, give |E| <= U(1 + r)."""
    with given(A <= U, m <= U * r / 2, U >= 0, r >= 0):
        return show(A + m <= U * (1 + r))


@theorem
def the_two_sharp_constants_are_ordered():
    """4 sqrt2/3 < 3, and both are positive."""
    return show(Fraction(32, 9) < 9) and show(Fraction(32, 9) > 0) and show(9 > 0)


# =====================================================================================
# E.  Equal masses are used: the unequal-mass octupole constant term is not zero.
# =====================================================================================

d = unknown("d")


@theorem
def a_nonzero_mass_difference_gives_a_nonzero_constant_term():
    """The averaged octupole rate at E = 0 is -(15 i/16) d mu3 n (a/R)^4 e^(i theta).
    It vanishes exactly at d = 0; hence the all-orders cancellation is an equal-mass fact."""
    with given(d != 0):
        return show(Fraction(15, 16) * d != 0)


@theorem
def the_octupole_tail_order_is_five_halves():
    """The rate is R^-4 and dt = R^(1/2) dR / sqrt(2K), so the tail is R^-5/2.  This is the
    unequal-mass order; it is larger than the equal-mass R^-3."""
    return (
        show(-4 + Fraction(1, 2) == Fraction(-7, 2))
        and show(Fraction(-7, 2) + 1 == Fraction(-5, 2))
        and show(Fraction(-5, 2) > -3)
    )


@theorem
def the_octupole_tail_constant_is_nine_over_128():
    """((15/16)(2/5))^2 / 2 = 9/128, the squared coefficient of the unequal-mass order."""
    return show((Fraction(15, 16) * Fraction(2, 5)) ** 2 / 2 == Fraction(9, 128))


# =====================================================================================
# F.  Non-resonance: the frequencies stay away from zero.
# =====================================================================================

n, Omega = unknown("n"), unknown("Omega")


@theorem
def the_three_frequencies_stay_above_half_the_inner_frequency():
    """n, n - 2 Omega and 3n - 2 Omega stay >= n/2 when |Omega| <= n/4.  This is the
    quantitative form of N1's non-resonance hypothesis, implied by Omega = O(R^-3/2)."""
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
# G.  Spatial degeneracies: the plane is not covered, and the spatial minimum can be zero.
# =====================================================================================

a_iota = unknown("a_iota")


@theorem
def the_planar_polynomial_is_the_spatial_polynomial_at_a_equal_one():
    """a = sin^2 iota = 1 is the plane: the spatial quadratic reduces to 9X^2 - 14X + 9."""
    with given(a_iota == 1):
        return show(
            9 * a_iota * X**2 + (10 * a_iota - 24 * a_iota**2) * X + (1 - 4 * a_iota) ** 2
            == 9 * X**2 - 14 * X + 9
        )


@theorem
def the_spatial_oscillation_can_vanish():
    """At a = 1/4 (sin^2 iota = 1/4) and X = 0 the spatial oscillation is zero.  So the
    planar lower bound is not a spatial lower bound."""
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
# H.  The finite-order alternative: R^-9/2 is already below R^-3.
# =====================================================================================


@theorem
def the_finite_order_remainder_beats_the_oscillation():
    """The finite-order route gives E = Z0 + O(R^-9/2).  Since 9/2 - 3 = 3/2, this is the
    relative O(R^-3/2) correction the child needs, without N1 and N2.  It is a finite-order
    statement, not the all-orders form."""
    return (
        show(Fraction(9, 2) > 3)
        and show(Fraction(9, 2) - 3 == Fraction(3, 2))
        and show(Fraction(9, 2) == Fraction(3, 2) + 3)
    )


# =====================================================================================


# Prints:
#
#     sorry C attempt 1: exact modulus, sharp range [4 sqrt2/3, 3] with both equality cases;
#     parity and backward Gronwall with equality cases; minimal mean order N = 2;
#     equal masses used; non-resonance and spatial degeneracy checked; no sorry
#
@main
def show_it():
    print(
        "sorry C attempt 1: exact modulus, sharp range [4 sqrt2/3, 3] with both equality cases; "
        "parity and backward Gronwall with equality cases; minimal mean order N = 2; "
        "equal masses used; non-resonance and spatial degeneracy checked; no sorry"
    )
