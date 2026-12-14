"""Scalar algebra in the finite-time escape law of note 32.

The physical distribution limit, the first-minimum argument, the formal
power series and its coefficient extraction are hand joins. These checks
are for the resulting recurrence and the bounds used to count fractions.
"""

from chemlean import *


@theorem
def the_square_identity_gives_the_linear_equation():
    """Differentiate (1-x)U²=1 and factor U by hand in formal series."""
    x, u, du = unknown("x"), unknown("U"), unknown("U'")
    rate = change((1 - x) * u**2, [(x, 1), (u, du)])
    return show(rate == u * (2 * (1 - x) * du - u))


@theorem
def the_survival_ratio_solves_the_coefficient_equation():
    """The coefficient equation is 2(n+1) a_next - 2n a = a."""
    n, a = unknown("n", above=0), unknown("a")
    next_value = (2 * n + 1) * a / (2 * n + 2)
    return show(2 * (n + 1) * next_value - 2 * n * a == a)


@theorem
def the_survival_envelope_decreases():
    """The exact deficit in (n+1)a_n² across a step is nonnegative."""
    n, a = unknown("n", above=0), unknown("a")
    next_value = (2 * n + 1) * a / (2 * n + 2)
    drop = (n + 1) * a**2 - (n + 2) * next_value**2
    return show(drop == (3 * n + 2) * a**2 / (4 * (n + 1) ** 2)) and show(
        (3 * n + 2) * a**2 / (4 * (n + 1) ** 2) >= 0
    )


@theorem
def the_common_divisor_tail_telescopes():
    """Sum over d = k+1 >= 3 to bound the bad-pair share after divisor two."""
    k = unknown("d minus 1", above=0)
    return show(1 / k - 1 / (k + 1) - 1 / (k + 1) ** 2 == 1 / (k * (k + 1) ** 2)) and show(
        1 / (k * (k + 1) ** 2) > 0
    )
