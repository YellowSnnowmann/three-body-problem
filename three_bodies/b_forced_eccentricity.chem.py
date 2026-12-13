"""Scalar identities for the forced eccentricity calculation in note 95.

The joins by reading are the dynamics giving the displayed force components,
the identification of their average with the forced eccentricity, and the
integral represented by the planar primitive below. No outside sources are
used.
"""

from chemlean import *


@theorem
def the_circular_octupole_mean_has_the_stated_y_component():
    """Simplify the circular octupole mean using x^2+z^2=1."""
    x, z = unknown("x"), unknown("z")
    expression = x / 2 * (-15 * x**2 * (1 / 2 + 1 / 8) + 3 * (1 + 1 / 2) + 3)
    with given(x**2 + z**2 == 1, example=[x == 0, z == 1]):
        return show(expression == 15 * x * (5 * z**2 - 1) / 16)


@theorem
def the_projected_force_has_the_stated_component():
    """Use c^2+s^2=1 in the two-stage projection formula."""
    x, z, c, s = (unknown(name) for name in ("x", "z", "c", "s"))
    ell = x * c
    tx = ((15 * ell**2 - 3) * x) / 2 - 3 * ell * c
    ty = -3 * ell * s
    projected = -tx + s * (-s * tx + c * ty)
    with given(c**2 + s**2 == 1, example=[x == 1, z == 0, c == 1, s == 0]):
        return show(projected == -x * (15 * ell**2 - 3) * (1 + s**2) / 2 + 3 * x * c**2)


@theorem
def the_planar_primitive_differentiates_to_the_integrand():
    """Differentiate the primitive along s'=c, c'=-s, and t'=1."""
    t, s, c = (unknown(name) for name in ("t", "s", "c"))
    primitive = t + s + s * c + s - s**3 / 3
    integrand = (1 + c) ** 2 * c
    with given(
        s**2 + c**2 == 1,
        example=[t == 0, s == 0, c == 1],
    ):
        return show(change(primitive, [(s, c), (c, -s), (t, 1)]) == integrand)


@theorem
def the_resonant_cancellation_has_the_correct_signs():
    """Check the identities for arbitrary c, leaving the resonance residual."""
    a, b, x, y, c, w = (unknown(name) for name in ("a", "b", "x", "y", "c", "w"))
    F = (1 - 5 * c**2) / 4
    H = (11 - 15 * c**2) / 4
    rates = [
        (a, c * b),
        (b, -c * a),
        (x, -2 * y - w * F * b),
        (y, (5 * c**2 - 3) * x - w * c * H * a),
    ]
    resonant = 2 * y * a + c * x * b
    corrected = resonant - w * (2 * H - F) / 2 * a * b
    resonance_residual = (9 * c**2 - 6) * x * a
    return show(
        change(resonant, rates) == w * c * (-F * b**2 - 2 * H * a**2) + resonance_residual
    ) and show(
        change(corrected, rates) == -w * c * (2 * H + F) / 2 * (a**2 + b**2) + resonance_residual
    )
