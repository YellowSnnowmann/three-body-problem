"""Scalar checks for the phase and true-anomaly expansion in note 113.

Read notes 65 and 67. The monodromy argument and Taylor jet estimates are
joined by hand; this file checks only the displayed scalar identities. No
outside sources are used.
"""

from chemlean import *


@theorem
def the_rational_velocity_sphere_identity_holds():
    """Check the velocity-sphere numerator after clearing its denominator."""
    a = unknown("a")
    return show((1 - a) ** 2 + 4 * a == (1 + a) ** 2)


@theorem
def the_kepler_energy_expression_reduces_to_eccentricity_squared():
    """Use P=e*sin to rewrite the energy expression in anomaly coordinates."""
    e, c, sine = (unknown(name) for name in ("e", "c", "sin"))
    P = e * sine
    return show(P**2 + (1 + e * c) ** 2 - 2 * (1 + e * c) == e**2 * (sine**2 + c**2) - 1)


@theorem
def the_two_phase_rows_have_the_stated_determinant():
    """Expand the determinant for rows with opposite signed second entries."""
    lam, D = unknown("lambda"), unknown("D")
    return show(
        (lam**2 + D - 1) * (-2 * lam) - 2 * lam * (lam**2 + D - 1) == -4 * lam * (lam**2 + D - 1)
    )


@theorem
def the_rotating_true_anomaly_second_derivative_expands():
    """Differentiate r*Rot(theta)*u twice using the product rule."""
    r, rd, rdd, alpha, alphad, c, s, ux, uy, upx, upy, uppx, uppy = (
        unknown(name)
        for name in (
            "r",
            "r dot",
            "r double dot",
            "alpha",
            "alpha dot",
            "cos theta",
            "sin theta",
            "ux",
            "uy",
            "ux prime",
            "uy prime",
            "ux double prime",
            "uy double prime",
        )
    )
    rates = [
        (r, rd),
        (rd, rdd),
        (alpha, alphad),
        (c, -alpha * s),
        (s, alpha * c),
        (ux, alpha * upx),
        (uy, alpha * upy),
        (upx, alpha * uppx),
        (upy, alpha * uppy),
    ]
    Wx = r * (c * ux - s * uy)
    Wy = r * (s * ux + c * uy)

    radial = rdd - r * alpha**2
    mixed = 2 * rd * alpha + r * alphad
    angular = r * alpha**2
    inside_x = radial * ux + mixed * (upx - uy) + angular * (uppx - 2 * upy)
    inside_y = radial * uy + mixed * (upy + ux) + angular * (uppy + 2 * upx)
    rhs_x = c * inside_x - s * inside_y
    rhs_y = s * inside_x + c * inside_y
    return show(change(change(Wx, rates), rates) == rhs_x) and show(
        change(change(Wy, rates), rates) == rhs_y
    )
