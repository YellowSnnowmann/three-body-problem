"""Scalar checks for the planar elliptic Delaunay one-form.

Joins by reading: the coordinate definitions describe a planar Kepler ellipse,
and the differential rules are the stated moving-periapse frame rules. This
file checks only the scalar coefficient algebra. The geometric identification
and the join to note 20 are by reading.
"""

from chemlean import *


@theorem
def the_delaunay_one_form_coefficients():
    """The p dot dq coefficients are those of L d(E-e sin E)+d(2Le sin E)."""
    a, L, e, b, s, c = (unknown(name) for name in ("a", "L", "e", "b", "s", "c"))
    with given(
        a > 0,
        L > 0,
        b > 0,
        b**2 == 1 - e**2,
        s**2 + c**2 == 1,
        example=[a == 2, L == 3, e == 3 / 5, b == 4 / 5, s == 3 / 5, c == 4 / 5],
    ):
        denominator = 1 - e * c
        qx, qy = a * (c - e), a * b * s
        px, py = (L / a) * (-s) / denominator, (L / a) * b * c / denominator

        # The derivative columns are ordered dL, de, dE. The frame rotation
        # contributes q cross p to the dg coefficient.
        qx_dL, qy_dL = 2 * a * (c - e) / L, 2 * a * b * s / L
        qx_de, qy_de = -a, -a * e * s / b
        qx_dE, qy_dE = -a * s, a * b * c

        return (
            show(px * qx_dL + py * qy_dL == 2 * e * s)
            and show(px * qx_de + py * qy_de == L * s)
            and show(px * qx_dE + py * qy_dE == L * (1 + e * c))
            and show(qx * py - qy * px == L * b)
        )


@theorem
def the_generating_one_form_has_the_same_coefficients():
    """Expand L d(E-e sin E)+d(2Le sin E) by differential coefficient."""
    L, e, s, c = (unknown(name) for name in ("L", "e", "s", "c"))
    with given(L > 0):
        return (
            show(2 * L * e * s / L == 2 * e * s)
            and show(-L * s + 2 * L * s == L * s)
            and show(L * (1 - e * c) + 2 * L * e * c == L * (1 + e * c))
        )
