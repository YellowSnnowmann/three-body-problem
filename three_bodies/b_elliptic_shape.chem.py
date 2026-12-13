"""Scalar product-rule identities for note 136.

The shape projection, common-mode cancellation, and connection to the physical
equations are hand joins in note 136. This file checks the cleared scalar
identities only. No outside sources are used.
"""

from chemlean import *


@theorem
def the_clock_variables_satisfy_their_prime_equations():
    """Use phi_dot=h/r^2 to check X'=2I-Y and Y'=1+X+D+r*u*I/h."""
    r, u, h, D, imag_acc = (unknown(name) for name in ("r", "u", "h", "D", "I"))
    with given(r > 0):
        X = h**2 / r - 1
        Y = h * u
        rates = [
            (r, u),
            (h, imag_acc / r),
            (u, h**2 / r**3 + D / r**2),
        ]
        return show(r**2 * change(X, rates) == h * (2 * imag_acc - Y)) and show(
            r**2 * change(Y, rates) == h * (1 + X + D) + r * u * imag_acc
        )


@theorem
def the_rotating_shape_component_has_the_stated_acceleration():
    """Differentiate one projected component, with Jw and Jp independent."""
    r, u, h, D, imag_acc, c, s, w, jw, p, jp, pp, jpp = (
        unknown(name)
        for name in (
            "r",
            "u",
            "h",
            "D",
            "I",
            "cos phi",
            "sin phi",
            "w x",
            "Jw x",
            "p x",
            "Jp x",
            "p prime x",
            "Jp prime x",
        )
    )
    with given(r > 0), given(c**2 + s**2 == 1):
        phi_dot = h / r**2
        rates = [
            (r, u),
            (h, imag_acc / r),
            (u, h**2 / r**3 + D / r**2),
            (c, -phi_dot * s),
            (s, phi_dot * c),
            (w, phi_dot * p),
            (jw, phi_dot * jp),
            (p, phi_dot * pp),
            (jp, phi_dot * jpp),
        ]
        qx = r * (c * w + s * jw)
        qy = r * (s * w - c * jw)
        qxdd = change(change(qx, rates), rates)
        qydd = change(change(qy, rates), rates)
        X = h**2 / r - 1
        rotated_x = r**2 * (c * qxdd + s * qydd)
        expected = D * w + imag_acc * jw + imag_acc * p + (1 + X) * (pp + 2 * jp)
        return show(rotated_x == expected)
