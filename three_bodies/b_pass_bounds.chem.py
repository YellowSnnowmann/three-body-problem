"""Rational budgets for the retrograde shooting argument of note 42.

Hand joins are the bounds to substitute, the Kepler identities and
Taylor remainders of b_pass_moments, all integrations, continuation,
topological shooting and the application to the matching problem.
These are worst case comparisons, with H at least 25. No orbit is
integrated here. No external source is used.
"""

from chemlean import *

a = 101 / 100
r = 154 / 100
k = 9 / 10
w = 201 / 100
H = 25
j = 99 / 100
t = 21 / 10
P = 18 / 10
fine = 10001 / 10000


@theorem
def the_launch_equation_changes_sign_and_is_increasing():
    return (
        show(999 * 3 / 4 > 850**2 / 1000)
        and show(H**2 / (2 * 1001 / 1000) > 300)
        and show(k / (2 * 1001) > (1 / 1000 + 2 / 300**2) / 300)
        and show(k / (2 * a**2) > 6 / 300)
    )


@theorem
def the_taylor_bounds_apply_until_first_exit():
    fraction = 1 - r / 300
    return (
        show(a * 152 / 100 < r)
        and show(99 * 48 / 10000 > 47 / 100)
        and show(2 / fraction**3 < t)
        and show(3 / fraction**4 < 32 / 10)
        and show(4 / fraction**5 < 42 / 10)
        and show(32 / 10 * r**2 < 76 / 10)
        and show((j * H) ** 2 / w > 300)
    )


@theorem
def the_elements_change_slowly():
    return (
        show(2 * a**2 * t * a / k < 5)
        and show(t * r**2 < 5)
        and show(2 * a * t * r / k < 8)
        and show(4 * w / j**3 < 84 / 10)
        and show(76 / 10 * 84 / 10 < 64)
        and show(4 * 76 / 10 * 2 * w**2 / j**4 < 260)
        and show(68 / (10 * H**3) < 1 / 2000)
        and show(520 / (4 * H**4) < 35 / 100000)
        and show(64 / (4 * H**4) < 1 / 20000)
        and show(260 / (4 * H**4) < 1 / 1000)
    )


@theorem
def the_primitives_and_tide_errors_fit():
    return (
        show(a * r * a / k < P)
        and show(5 * P / j + a * r**3 * t / k < 18)
        and show(a * r**2 * a / (2 * k) + 5 * a * 52 / 300 * P < 3)
        and show(5 * 3 / j + a * 4 * r**4 * t / (6 * k) + 5 * a / 3 * (8 * P + 52 / 100 * 18) < 70)
        and show((a * 9 * P + 15 / 10 * r**3) / 3 < 8)
        and show((a * 15 * P + 3 * r**3) / 3 < 13)
        and show((5 * 9 * P + a * 9 * 18) / 3 < 82)
        and show(
            (5 * a**2 + 2 * a**2 * 5) / k + 5 * (5 * a * (52 / 100) ** 2 + a**2 * 52 / 100 * 8) < 50
        )
        and show(9 / 2 * (8 * a**2 + 10 * a * 52 / 100) < 61)
    )


@theorem
def the_parabolic_clock_weights_fit():
    e = 35 / 100000
    z = 1 / 10000
    return (
        show((1 - 1 / 20000) * fine > 1)
        and show(fine**8 < 1001 / 1000)
        and show(fine**4 - 1 < 41 / 100000)
        and show(e + w * (fine**3 - 1) < 1 / 1000)
        and show(2 * w * e + w**2 * (fine**4 - 1) < 32 / 10000)
        and show((1 + w) * e + w * a * (fine**4 - 1) < 2 / 1000)
        and show(22 / 7 + 4 * e + w / 1000 < 32 / 10)
        and show(33 / 7 + 4 * 2 * w * e + w**2 / 1000 < 48 / 10)
        and show(55 / 7 + 4 * 3 * w**2 * e + w**3 / 1000 < 8)
        and show(84 / (100 * H**3) < 55 / 10**6)
        and show(z > 64 / (4 * H**4))
    )


@theorem
def the_inner_errors_leave_a_strict_sign():
    drift = 55 / 10**6
    remainder = 32 / 10 * r**2 * (2 * a) * fine**5 * (48 / 10) / H**2
    primitive = (8 + 4 * 13 + 82 * drift) * w**3 * fine**6 / H**3
    mean = 61 * drift * 32 / 10 * fine**3 + 3 * (4 / 1000 + w / 1000)
    return (
        show(9 * a**2 * 52 / 200 < 3)
        and show(remainder + primitive + mean < 1 / 4)
        and show(3 * 3 * (999 / 1000) * (85 / 100) * k / 8 > 4 / 5)
    )


@theorem
def the_outer_errors_leave_a_strict_sign():
    drift = 55 / 10**6
    remainder = 42 / 10 * r**3 * fine**6 * (8 + a * 48 / 10) / H**2
    variation = 3 * 18 + 17 * 4 * 17 + 15 / 10 * 46 + 3 * 4 * 9
    primitive = (3 * (78 + variation) + 70 * 78 * drift) / H**3
    mean = 50 * drift * 16 * 4 + 15 / 10 * (4 * (3 * 32 / 10000 + 15 / 10 * 2 / 1000) + 16 / 1000)
    return (
        show(w**4 * fine**9 < 17)
        and show(w**3 * fine**7 * a < 9)
        and show(9 * (a + 401 / 100) < 46)
        and show(3 * 17 + 15 / 10 * 9 < 78)
        and show((3 * w**2 + 15 / 10 * a * w) * fine**4 < 16)
        and show(a**2 * (1 + 3 / 8) < 15 / 10)
        and show(remainder + primitive + mean < 1)
        and show(3 / 2 * 3 * (999 / 1000) ** 2 * (2 + 3 / 4) / 4 > 3)
    )


@theorem
def corrected_energy_stays_close_through_the_whole_ascent():
    """Section 1 of note 45. Bounded perturbation in units of nu/H^6."""
    remainder = 42 / 10 * r**3 * fine**7 * w * 8 / H**2
    matrix = 50 * 55 / 10**6 * 3 * w * fine**6 * 48 / 10
    oscillation = (3 * (2 * 105 + 3 * 160 + 17 * 35 * 4) + 70 * 105 * 55 / 10**6) / H**3
    return (
        show(w**4 * fine**8 < 17)
        and show(17 * w * fine < 35)
        and show(17 * (w * fine + 401 / 100) < 160)
        and show(remainder + matrix + oscillation < 5 / 4)
        and show((2 * 999 / 1000) ** 3 * (999 / 1000) ** 2 / 4 > 19 / 10)
        and show(10 * 105 * 15 / (10 * H**3) < 1 / 8)
        and show(8 / 10 * 10 / r**2 > 22 / 7)
    )
