"""Determinant and mass identities for the rate planes in note 118.

The joins by reading are the metric and quarter turn in note 86,
the complex shape map and norm arithmetic in note 117, and the 3-adic valuation
and interpretation of rate planes in note 118. Those arguments are by hand; this file checks
only the scalar polynomial identities. No outside sources are used.
"""

from chemlean import *


def _det2(v, w):
    """Return the determinant of two planar column vectors."""
    return v[0] * w[1] - v[1] * w[0]


def _mat_vec(matrix, vector):
    """Multiply a two by two matrix by a planar column vector."""
    return (
        matrix[0][0] * vector[0] + matrix[0][1] * vector[1],
        matrix[1][0] * vector[0] + matrix[1][1] * vector[1],
    )


def _add2(v, w):
    """Add two planar vectors."""
    return v[0] + w[0], v[1] + w[1]


def _scale2(a, v):
    """Scale a planar vector."""
    return a * v[0], a * v[1]


@theorem
def the_mixed_determinant_separates_by_powers_of_alpha_and_u():
    """Expand the determinant of two mixed A and (alpha I-uJ) columns."""
    a00, a01, a10, a11, alpha, u = (
        unknown(name) for name in ("a00", "a01", "a10", "a11", "alpha", "u")
    )
    g1x, g1y, g2x, g2y, k1x, k1y, k2x, k2y = (
        unknown(name) for name in ("g1x", "g1y", "g2x", "g2y", "k1x", "k1y", "k2x", "k2y")
    )
    matrix = ((a00, a01), (a10, a11))
    g1, g2, k1, k2 = (g1x, g1y), (g2x, g2y), (k1x, k1y), (k2x, k2y)

    j00, j01, j10, j11 = (unknown(name) for name in ("j00", "j01", "j10", "j11"))
    j = ((j00, j01), (j10, j11))
    ag1, ag2 = _mat_vec(matrix, g1), _mat_vec(matrix, g2)
    uk1, uk2 = (_scale2(-1, _mat_vec(j, k)) for k in (k1, k2))
    mixed1 = _add2(ag1, _scale2(4, _add2(_scale2(alpha, k1), _scale2(u, uk1))))
    mixed2 = _add2(ag2, _scale2(4, _add2(_scale2(alpha, k2), _scale2(u, uk2))))
    determinant = _det2(mixed1, mixed2)

    det_a = a00 * a11 - a01 * a10
    det_g = _det2(g1, g2)
    det_k = _det2(k1, k2)
    alpha_term = 4 * (_det2(ag1, k2) + _det2(k1, ag2))
    u_term = 4 * (_det2(ag1, uk2) + _det2(uk1, ag2))
    pure = (alpha - u * j00) * (alpha - u * j11) - u**2 * j01 * j10
    separated = det_a * det_g + alpha * alpha_term + u * u_term + 16 * pure * det_k
    return show(determinant == separated)


@theorem
def the_scaled_shifted_determinant_expands():
    """Check det(3B+rho I) for a generic two by two B."""
    b00, b01, b10, b11, rho = (unknown(name) for name in ("b00", "b01", "b10", "b11", "rho"))
    matrix = ((3 * b00 + rho, 3 * b01), (3 * b10, 3 * b11 + rho))
    det_b = b00 * b11 - b01 * b10
    trace_b = b00 + b11
    determinant = _det2(
        (matrix[0][0], matrix[1][0]),
        (matrix[0][1], matrix[1][1]),
    )
    return show(determinant == 9 * det_b + 3 * rho * trace_b + rho**2)


@theorem
def the_mass_discriminant_identity_holds_after_substitution():
    """Replace 4*M^2*rho^2 by 27*P and expand the mass expression."""
    m1, m2, m3 = (unknown(name) for name in ("m1", "m2", "m3"))
    M = m1 + m2 + m3
    P = m1 * m2 + m1 * m3 + m2 * m3
    replaced_left = 9 * M**2 - 27 * P
    mass_squares = 9 * ((m1 - m2 / 2 - m3 / 2) ** 2 + 3 * ((m2 - m3) / 2) ** 2)
    return show(replaced_left == mass_squares)
