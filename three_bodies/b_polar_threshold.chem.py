"""Scalar checks for notes 101 and 102's polar threshold calculations.

The joins by reading are the scalar reduction and threshold substitutions in
notes 101 and 102, the field coefficients F and H in the chosen frame, and the
fixed-coefficient oscillator interpretation. No outside sources are used.
"""

from chemlean import *


@theorem
def the_signed_threshold_root_solves_the_equation():
    """Check the root and its square when the sign variable squares to one."""
    w, sigma, a = (unknown(name) for name in ("w", "sigma", "a"))
    x = -11 * w * sigma * a / 12
    with given(a**2 == 1, example=[w == 1, sigma == 1, a == 1]):
        return show(-3 * x - 11 * w * sigma * a / 4 == 0) and show(
            x**2 == 121 * w**2 * sigma**2 / 144
        )


@theorem
def the_field_coefficients_have_the_stated_quadratic_identity():
    """Expand the quadratic identity for the two frame coefficients."""
    c, A, B = (unknown(name) for name in ("c", "A", "B"))
    F = (1 - 5 * c**2) / 4
    H = (11 - 15 * c**2) / 4
    return show(
        (H * A) ** 2 + (F * B) ** 2 == F**2 * (A**2 + B**2) + (H - F) * (H + F) * A**2
    ) and show(H - 3 * F == 2)


@theorem
def the_fixed_oscillator_second_derivative_is_minus_c_squared():
    """Differentiate H*a twice under the fixed-coefficient oscillator rates."""
    a, b, c, H = (unknown(name) for name in ("a", "b", "c", "H"))
    rates = [(a, c * b), (b, -c * a)]
    return show(change(change(H * a, rates), rates) == -(c**2) * H * a)
