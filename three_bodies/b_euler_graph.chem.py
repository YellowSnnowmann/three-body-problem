"""Scalar identities for the rotating chart in note 67.

I read note 67, *A whole region of decisions up to the critical energy*.
The coordinate reconstruction and the connection of this chart to the full
three-body flow are hand joins in notes 67 and 68.
"""

from chemlean import *


@theorem
def the_chart_has_unit_spin():
    r, eta, x, y, z, v, t, k, position_rate = [
        unknown(name) for name in ("r", "eta", "x", "y", "z", "v", "t", "k", "P")
    ]
    numerator = 1 - eta * (x * t - y * v)
    with given(r > 0, numerator > 0):
        j = numerator / r
        height = eta * (y * k - z * t) / j
        vertical_rate = (height * position_rate + eta * (z * v - x * k)) / r

        spin_x = -height * j + eta * (y * k - z * t)
        spin_y = height * position_rate - r * vertical_rate + eta * (z * v - x * k)
        spin_z = r * j + eta * (x * t - y * v)
        return show(spin_x == 0) and show(spin_y == 0) and show(spin_z == 1)


@theorem
def the_horizontal_shape_equations():
    omega, x, y, v, t, force_x, force_y = [
        unknown(name) for name in ("Omega", "x", "y", "v", "t", "F", "G")
    ]
    p, q = v + y, t - x
    x_rate, y_rate = v + omega * y, t - omega * x
    v_rate, t_rate = force_x + omega * t, force_y - omega * v
    p_rate, q_rate = v_rate + y_rate, t_rate - x_rate
    return show(p_rate == force_x + x + 2 * q + (omega - 1) * q) and show(
        q_rate == force_y + y - 2 * p - (omega - 1) * p
    )
