"""Constants for the planar shooting family of note 16, with G=1 and masses 1,3,2.

Joins by reading are the estimates for the force, the variation of eccentricity
and angle, the change of variables in the angle integral, and using each bound
inside the next one. Note 16 gives them in detail. The large-section calculation
checks a sufficient threshold. It says nothing about uniqueness at S=100.
"""

from chemlean import *


@theorem
def the_whole_shooting_interval_is_safe():
    """Check at S=100 using W=13/10. Larger S only improves the inequalities.
    Use S w^2 <= 24 for the initial energy, and scaled radial speed <= 2."""
    S, W, n, A, B, K, f = 100, 13 / 10, 3 / 4, 3, 8, 6, 4 / 3
    a = 2 * A / W
    spin = 3 / 2
    return (
        -3 / 2 + f * 24 / (2 * S) < -W
        and 4 * a <= S
        and a + 2 * B / W <= S
        and n * A**2 / W < 3**2
        and (spin + 3) ** 2 / f**2 < 3 * K * S / 8
        and K * S >= 24**2
        and 2 * n * A / 1000 < (1 / 14) ** 2
        and spin > 1 / 14 + 56 / 3 * n * 2 * a**2 / (S * 24)
        and 3 * (1 / 4) * (3 / 4) / (1 - a / S) ** 4 < 1
    )


@theorem
def the_osculating_elements_keep_the_pair_compact():
    """h is signed specific angular momentum and c=e dot radial unit vector."""
    h, c = unknown("h", above=0), unknown("c")
    with given(h >= 199 / 100, h <= 201 / 100, c >= -1 / 100, c <= 1 / 100):
        r = h**2 / (4 * (1 + c))
        return show(r >= 9 / 10) and show(r <= 11 / 10) and show(4 * (1 + 1 / 100) / h < 3)


@theorem
def the_lifted_angle_bound():
    """The energy, eccentricity and angle estimates after integration.
    All position and speed differences are in the original units of note 15."""
    D, Z, root = (unknown(n, above=0) for n in ("pair gap", "longitudinal gap", "sqrt(S)"))
    theta, phi, ecc, spin = (
        unknown(n) for n in ("mean angle gap", "angle gap", "ecc gap", "spin gap")
    )
    with given(
        root >= 10**8,
        ecc <= 400 * (Z + D) / root**3,
        spin <= 400 * (Z + D) / root**3,
        theta <= 400 * (Z + D) / root + 40000 * (Z + D) / root**3,
        phi <= 2 * (theta + 21 * ecc),
        10 * (phi + ecc + spin) >= D,
        example=[root == 10**8, D == 1, Z == 10**8, ecc == 0, spin == 0, phi == 1, theta == 1],
    ):
        return show(
            D <= Z / 1000,
            using=[
                8000 * (Z + D) / root + 1000000 * (Z + D) / root**3 >= D,
                8000 * (Z + D) / root <= 8000 * (Z + D) / 10**8,
                1000000 * (Z + D) / root**3 <= 1000000 * (Z + D) / 10**24,
            ],
        )


@theorem
def the_grid_step_precedes_the_turn():
    """R'^2>3/R and R>=100 give R'>12/R^2. Before the first turn the
    acceleration stays above -12/R^2 with R taken at the start of the step."""
    R, v = unknown("R", above=0), unknown("speed", above=0)
    with given(R >= 100, v**2 * R > 3):
        return show(v > 12 / R**2, using=[3 * R**3 > 144, (v * R**2) ** 2 > 144])


@theorem
def a_small_denominator_cannot_reach_the_critical_interval():
    """For S an integer square, N = S p² - 12 q² is a nonzero integer
    for rational p/q. Its integrality and the irrationality of sqrt(3)
    are joined by reading. Here check the magnitude against the work bound."""
    S, q, magnitude = (unknown(n, above=0) for n in ("S", "denominator", "absolute numerator"))
    with given(27 * q <= S, magnitude >= 1):
        return show(
            magnitude / (12 * q**2) > 17 / 6 * (60 / (13 * S)) ** 2, using=[729 * q**2 <= S**2]
        )
