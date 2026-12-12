"""Check the scalar identities in the step and the tail of note 47.

The coefficient estimates and joins to the integer program b_repulsive,
the vector norm bounds and the two continuation arguments are by hand.
I read chemlean's language guide and used no external source.
"""

from chemlean import *


@theorem
def acceleration_of_a_cyclic_difference():
    """For edge jk, a,b,c are the three signed forces without their masses."""
    m, p = unknown("mass_i"), unknown("mass_j")
    q = 1 - m - p
    a, b, c = [unknown(s) for s in ("a", "b", "c")]
    acc_j = q * a - m * c
    acc_k = m * b - p * a
    return show(acc_j - acc_k == a - m * (a + b + c))


@theorem
def the_reciprocal_cube_residual():
    """r² = q and c approximates U⁴ / r³. Differentiate the scaled error."""
    r, u = unknown("radius", above=0), unknown("scale", above=0)
    c, v, w = unknown("coefficient"), unknown("radius_rate"), unknown("coefficient_rate")
    rates = [(r, v), (c, w)]
    q = r**2
    residual = 2 * q * w + 3 * change(q, rates) * c
    return show(change(r**3 * (c - u**4 / r**3), rates) == r * residual / 2)


@theorem
def the_rounding_loss_in_the_second_derivative():
    """A norm error below 2 per coefficient of degree k+2."""
    n = unknown("order")
    total = 2 * (n + 1) * (n + 2) * (n + 3) / 3
    previous = 2 * n * (n + 1) * (n + 2) / 3
    return show(total - previous == 2 * (n + 1) * (n + 2))


@theorem
def the_tube_bound_absorbs_the_lipschitz_error():
    a, d = unknown("initial_error"), unknown("defect")
    gap = unknown("two_minus_lipschitz", above=0)
    bound = (2 * a + d) / gap
    return show(bound == a + (d + (2 - gap) * bound) / 2)


@theorem
def the_remaining_impulse():
    """At distance r increasing at s/2 this budget pays 2/r² per unit time."""
    r, s = unknown("distance", above=0), unknown("speed", above=0)
    impulse = 4 / (r * s)
    return show(change(impulse, [(r, s / 2)]) == -2 / r**2) and show(
        s / 2 - impulse == (r * s**2 - 8) / (2 * r * s)
    )
