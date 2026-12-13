"""Scalar Kepler derivative identities for note 129.

The parabolic-flow reduction and specialization to unit inverse radius are
hand joins to note 129. Chemlean checks the scalar differentiations and sign
factorization. No external sources are used.
"""

from chemlean import *

u, h, K = (unknown(name) for name in ("u", "h", "K"))
_rates = [(u, -h * u**3), (h, K * u)]
_first = change(u, _rates)
_second = change(_first, _rates)
_third = change(_second, _rates)


@theorem
def inverse_radius_rates_match_the_flow():
    """The scalar parabolic Kepler flow has u'=-hu^3 and h'=Ku."""
    return show(_first == -h * u**3) and show(change(h, _rates) == K * u)


@theorem
def the_second_inverse_radius_derivative():
    """Differentiate u' to obtain the second derivative."""
    return show(_second == -K * u**4 + 3 * h**2 * u**5)


@theorem
def the_third_inverse_radius_derivative():
    """Differentiate again to obtain the third derivative."""
    return show(_third == 10 * K * h * u**6 - 15 * h**3 * u**7)


@theorem
def the_unit_radius_third_derivative_is_negative():
    """At u=1, the third derivative is strictly negative under the stated conditions."""
    unit_value = 10 * K * h - 15 * h**3
    with given(K > 0, h >= 0, h**2 >= K):
        positive_h = show(h > 0, using=[h >= 0, h**2 >= K, K > 0])
        positive_factor = show(K + 3 * (h**2 - K) > 0, using=[K > 0, h**2 >= K])
        factorization = show(unit_value == -5 * h * (K + 3 * (h**2 - K)))
        return positive_h and positive_factor and factorization and show(unit_value < 0)
