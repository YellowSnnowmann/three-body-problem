"""Scalar algebra for an outer separation cone.

Joins by reading: the fixed-coordinate difference of the two outer positions has
radial component z and transverse vector p, with magnitudes P=|p| and
P2=|p''|. Dividing the projected force difference by beta from note 16
gives radial component 2z+e and transverse vector -p+E, where |e|<=z/16 and
|E|<=z/16. The triangle inequalities turn these vector statements into scalar
bounds. Also joined by reading: integrating the acceleration cone preserves
the stated bounds on w, p', p, and z; the algebraic consequences are proved
below. No force or integration identity is proved here.
"""

from chemlean import *


@theorem
def scaled_acceleration_is_inside_strict_cone():
    """The scaled radial acceleration is >=31z/16 and the transverse norm <=5z/16."""
    z, p_size = unknown("z", above=0), unknown("|p|")
    radial_error, transverse_error, transverse_accel = (
        unknown(name) for name in ("radial error", "transverse error size", "|p'' scaled|")
    )
    with given(
        p_size >= 0,
        p_size <= z / 4,
        radial_error >= -z / 16,
        radial_error <= z / 16,
        transverse_error >= 0,
        transverse_error <= z / 16,
        transverse_accel <= p_size + transverse_error,
    ):
        radial_accel = 2 * z + radial_error
        radial_lower = show(radial_accel >= 31 * z / 16)
        transverse_upper = show(transverse_accel <= 5 * z / 16)
        ratio = show(5 * z / 16 <= radial_accel / 5)
        strict = show(
            transverse_accel < radial_accel,
            using=[radial_lower, transverse_upper, show(5 * z / 16 < 31 * z / 16)],
        )
        return radial_lower and transverse_upper and ratio and strict


@theorem
def radial_growth_from_initial_speed():
    """If w>=w0>0, integration from z(0)>=0 gives z>=w0*t."""
    z, w0, elapsed = (unknown(name, above=0) for name in ("z", "w0", "elapsed"))
    z0 = unknown("z0")
    with given(z0 >= 0, z >= z0 + w0 * elapsed):
        return show(z >= w0 * elapsed)


@theorem
def transverse_speed_and_position_stay_in_cone():
    """Integrated cone bounds imply |p'|<=w/5 and |p|<=z/5."""
    w, w0, z = (unknown(name, above=0) for name in ("w", "w0", "z"))
    p_size, z0, p_rate = unknown("|p|"), unknown("z0"), unknown("|p'|")
    with given(z0 >= 0, w0 <= w, p_rate <= (w - w0) / 5, p_size <= (z - z0) / 5):
        return show(p_rate <= w / 5) and show(p_size <= z / 5)


@theorem
def linear_separation_conflicts_with_two_thirds_growth():
    """At the stated t, cubing z>=w0*t exceeds the two-thirds growth envelope."""
    A, c, w0, elapsed = (
        unknown(name, above=0) for name in ("A equals S^ 3 over 2", "c", "w0", "t")
    )
    with given(elapsed >= A / c, elapsed > 32 * c**2 / w0**3):
        A_below = show(c * elapsed >= A)
        sum_below = show(A + c * elapsed <= 2 * c * elapsed, using=[A_below])
        envelope_cubed = show(
            8 * (A + c * elapsed) ** 2 <= 32 * c**2 * elapsed**2,
            using=[sum_below],
        )
        linear_cubed = show(32 * c**2 * elapsed**2 < w0**3 * elapsed**3)
        return envelope_cubed and linear_cubed
