"""Polynomial checks for the normalized handover gate in note 107.

The joins by reading are the normalized distance ratio and its derivative,
the energy expression used in the square completion, and the mass-weighted
quadratic D(z) used in the gate comparison. No outside sources are used.
"""

from chemlean import *


@theorem
def the_distance_ratio_polynomial_has_the_stated_derivative():
    """Differentiate f and factor y*f'-2*f."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_energy_expression_clears_and_completes_its_square():
    """Check the cleared polynomial and its completion after multiplication by 2W."""
    C, p, W, A, B, M, L = (unknown(name) for name in ("C", "p", "W", "A", "B", "M", "L"))
    cleared = 2 * W * C * p**2 - 2 * C * (A + B) * p + M * L**2
    completed = C * (2 * W * p - (A + B)) ** 2 + 2 * W * M * L**2 - C * (A + B) ** 2
    return show(cleared == 2 * C * p**2 * W - 2 * C * (A + B) * p + M * L**2) and show(
        2 * W * cleared == completed
    )


@theorem
def the_gate_quadratic_difference_factors():
    """Factor D(t)-D(z) as a difference of squares."""
    B, n, M, m_i, t, z = (unknown(name) for name in ("B", "n", "M", "m_i", "t", "z"))
    D_t = B + n * (M * t - m_i * t**2)
    D_z = B + n * (M * z - m_i * z**2)
    return show(D_t - D_z == n * (t - z) * (M - 2 * m_i * t + m_i * (t - z)))


@theorem
def the_gate_quadratic_completes_its_square():
    """Complete the y-dependent square in the cleared gate polynomial."""
    W, ell, A, B, M, L, C, y = (
        unknown(name) for name in ("W", "ell", "A", "B", "M", "L", "C", "y")
    )
    twice_C_q = 2 * C * W * ell**2 - 2 * C * A * ell - 2 * C * B * ell * y + M * L**2 * y**2
    return show(
        M * L**2 * twice_C_q
        == (M * L**2 * y - B * C * ell) ** 2
        + (2 * W * M * L**2 - B**2 * C) * C * ell**2
        - 2 * C * M * L**2 * A * ell
    )
