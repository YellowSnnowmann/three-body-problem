"""Scalar derivative identities for the Kepler clock kicks in note 126.

The reduction to scalar Kepler variables and the coefficient rule for
F=A Y+B V are hand joins in note 126. Chemlean checks the differentiations
and the final combination. No external sources are used.
"""

from chemlean import *

u, h, v, K = (unknown(name) for name in ("u", "h", "v", "K"))
_rates = [(u, -h * u**3), (h, v - K * u), (v, -2 * K * h * u**3)]


def _differentiate_pair(pair):
    """Apply the Y,V coefficient rule under the scalar Kepler rates."""
    a, b = pair
    return change(a, _rates) - K * u**3 * b, a + change(b, _rates)


_v1 = (-K * u**3, 0)
_v2 = _differentiate_pair(_v1)
_v3 = _differentiate_pair(_v2)
_v4 = _differentiate_pair(_v3)


@theorem
def the_second_velocity_derivative_pair():
    """The next derivative follows from differentiating the coefficients."""
    return show(_v2[0] == 3 * K * h * u**5) and show(_v2[1] == -K * u**3)


@theorem
def the_third_velocity_derivative_pair():
    """The third derivative coefficients follow from the same rule."""
    return show(_v3[0] == 3 * K * v * u**5 - 2 * K**2 * u**6 - 15 * K * h**2 * u**7) and show(
        _v3[1] == 6 * K * h * u**5
    )


@theorem
def the_fourth_velocity_derivative_at_unit_inverse_radius():
    """Factoring u-1 shows the fourth derivative coefficients at u=1."""
    a, b = _v4
    a_at_one = -K * (-30 * K + 45 * v - 105 * h**2) * h
    b_at_one = -K * (8 * K - 9 * v + 45 * h**2)
    return show(
        a
        == a_at_one
        + (u - 1)
        * K
        * h
        * (
            30 * K * sum(u**i for i in range(8))
            - 45 * v * sum(u**i for i in range(7))
            + 105 * h**2 * sum(u**i for i in range(9))
        )
    ) and show(
        b
        == b_at_one
        + (u - 1)
        * K
        * (
            9 * v * sum(u**i for i in range(5))
            - 8 * K * sum(u**i for i in range(6))
            - 45 * h**2 * sum(u**i for i in range(7))
        )
    )


@theorem
def the_unit_radius_combination_factors():
    """The coefficient combination gives 30h(K+h^2) at unit radius and v=2K."""
    after_factoring_minus_K = (-30 * K + 45 * (2 * K) - 105 * h**2) * h + 3 * h * (
        8 * K - 9 * (2 * K) + 45 * h**2
    )
    return show(after_factoring_minus_K == 30 * h * (K + h**2))
