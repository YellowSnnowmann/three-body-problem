"""Scalar checks for the tail-work calculation in note 108.

The joins by reading are the Kepler-coordinate representation of the tail
force, the harmonic interpretation of the anomaly derivative, and the radial
coordinate correction used to integrate work. No outside sources are used.
"""

from chemlean import *


@theorem
def the_tail_quadrupole_expands_and_differentiates_into_harmonics():
    """Expand the quadratic form and write its anomaly derivative harmonically."""
    X, Y, g, e, c, s = (unknown(name) for name in ("X", "Y", "g", "e", "c", "s"))
    q1, q2 = c - e, g * s
    F = 3 * (X * q1 + Y * q2) ** 2 - q1**2 - q2**2
    expanded = (
        (3 * X**2 - 1) * (c - e) ** 2 + 6 * X * Y * g * (c - e) * s + (3 * Y**2 - 1) * g**2 * s**2
    )
    A, B = 3 * X**2 - 1, 3 * Y**2 - 1
    rates = [(c, -s), (s, c)]
    derivative_harmonics = (
        (B * g**2 - A) * 2 * c * s
        + 6 * X * Y * g * (c**2 - s**2)
        + 2 * e * A * s
        - 6 * X * Y * g * e * c
    )
    return show(expanded == F) and show(change(F, rates) == derivative_harmonics)


@theorem
def the_product_of_the_shifted_quadrupole_coefficients_is_nine_x2_y2():
    """Remove the offsets in the two shifted quadrupole coefficients."""
    X, Y = unknown("X"), unknown("Y")
    return show(9 * X**2 * Y**2 == ((3 * X**2 - 1) + 1) * ((3 * Y**2 - 1) + 1))


@theorem
def the_corrected_radial_coordinate_has_the_stated_rate():
    """Differentiate Q=v/2-b*x using the encoded rate of r^2."""
    v, b, x, err, u, w, db = (
        unknown(name) for name in ("r squared", "b", "x", "error", "u", "w", "b rate")
    )
    Q = v / 2 - b * x
    rates = [(v, 2 * (b + err) * u), (x, u + w), (b, db)]
    return show(change(Q, rates) == err * u - b * w - db * x)
