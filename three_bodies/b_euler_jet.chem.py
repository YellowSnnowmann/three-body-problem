"""Scalar algebra checks used by the order-two series in note 72.

I read note 72 and the chemlean language specification. The link from these
polynomial identities to the force expansion and resolvent factors is a hand
join; this file checks only their exact algebra.
"""

from chemlean import *


@theorem
def the_first_force_component_splits_by_degree():
    a, b, x_common, x_shape, y_common, y_shape, t_common, z_shape = [
        unknown(name) for name in ("a", "b", "X", "x", "Y", "y", "T", "Z")
    ]
    full = -3 * (a * x_common + b * x_shape) ** 2 + 3 / 2 * (
        (a * y_common + b * y_shape) ** 2 + (a * t_common + b * z_shape) ** 2
    )
    expanded = (
        a**2 * (-3 * x_common**2 + 3 / 2 * (y_common**2 + t_common**2))
        + 2 * a * b * (-3 * x_common * x_shape + 3 / 2 * (y_common * y_shape + t_common * z_shape))
        + b**2 * (-3 * x_shape**2 + 3 / 2 * (y_shape**2 + z_shape**2))
    )
    return show(full == expanded)


@theorem
def the_second_force_component_splits_by_degree():
    a, b, x_common, x_shape, y_common, y_shape = [
        unknown(name) for name in ("a", "b", "X", "x", "Y", "y")
    ]
    full = 3 * (a * x_common + b * x_shape) * (a * y_common + b * y_shape)
    expanded = (
        a**2 * 3 * x_common * y_common
        + 2 * a * b * (3 / 2 * (x_common * y_shape + x_shape * y_common))
        + b**2 * 3 * x_shape * y_shape
    )
    return show(full == expanded)


@theorem
def the_horizontal_frequency_product():
    radius, omega = unknown("r"), unknown("omega")
    return show(
        (radius**2 + omega**2 + 1) ** 2 - 4 * omega**2
        == (radius**2 + (omega + 1) ** 2) * (radius**2 + (omega - 1) ** 2)
    )


@theorem
def the_vertical_frequency_product():
    radius, mode, root = unknown("r"), unknown("D"), unknown("sqrt_D")
    with given(root**2 == mode):
        return show(
            (radius**2 + mode + 1) ** 2 - 4 * mode
            == (radius**2 + (root + 1) ** 2) * (radius**2 + (root - 1) ** 2)
        )
