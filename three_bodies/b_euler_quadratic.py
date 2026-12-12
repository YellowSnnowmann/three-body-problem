"""Exact second-order horizontal shape force at the Euler configuration.

I read notes 65 and 66 and the stable-direction calculation in note 68. The
pairwise Taylor expansion and mass-mode projection are hand joins; this module
uses their reduced formula with exact rational or quartic-field inputs.
"""

from fractions import Fraction as F

from b_euler_exit import MODE
from b_euler_field import Element
from b_euler_space import BETA


def force(common, shape, vertical):
    """Return the quadratic shape acceleration ``(F, G)``.

    ``common`` is ``(X, Y, P, Q)``, ``shape`` is ``(x, y, p, q)``, and
    ``vertical`` is ``(T, T_prime, Z, Z_prime)``. The expression depends on
    positions only; it accepts ints, Fractions, and ``b_euler_field.Element``.
    """
    values = (*common, *shape, *vertical)
    if len(common) != 4 or len(shape) != 4 or len(vertical) != 4:
        raise ValueError("common, shape, and vertical coordinates need four entries")
    if any(type(value) not in (int, F) and not isinstance(value, Element) for value in values):
        raise TypeError("exact rationals or quartic-field elements required")

    common_x, common_y = common[:2]
    shape_x, shape_y = shape[:2]
    vertical_common, _, vertical_shape, _ = vertical
    mixed = (
        3 * MODE * (-2 * common_x * shape_x + common_y * shape_y + vertical_common * vertical_shape)
    )
    pure_shape_x = F(3, 2) * BETA * (-2 * shape_x**2 + shape_y**2 + vertical_shape**2)
    pure_shape_y = 3 * BETA * shape_x * shape_y
    return mixed + pure_shape_x, 3 * MODE * (common_x * shape_y + common_y * shape_x) + pure_shape_y
