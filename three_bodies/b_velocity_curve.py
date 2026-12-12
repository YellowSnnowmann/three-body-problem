"""Generate exact starts with common positions, energy and spin for note 58.

I read the mass decomposition in note 53. The translation from Jacobi
coordinates, analytic bounds, measure and denominator estimates are hand
joins. This generator certifies no individual orbit.
"""

from fractions import Fraction as F


def rows(scale, parameter):
    """Return (mass, position, velocity) triples at S = scale² in the centre frame."""
    if type(scale) is not int or scale < 1:
        raise ValueError("positive integer scale required")
    if type(parameter) not in (int, F):
        raise TypeError("exact rational parameter required")
    if abs(parameter) > F(1, 10):
        raise ValueError("parameter outside the interval of note 58")
    first, second, third = F(1, 6), F(1, 2), F(1, 3)
    m, eps = first + second, F(1, scale)
    n, f = first * second / m, m * third
    a, b, k = F(1, 5), F(4, 5), F(1, 10)
    direction = -b / a + eps**3 * k / a + parameter
    cost = direction**2 + 1 + eps**2 * f / n * (1 + (eps * n / f) ** 2)
    step = -2 * a * parameter / cost
    u = (a + direction * step, b + step)
    outer = (eps * (-k + eps * n / f * step), eps * step)

    def velocities(share):
        return tuple(share * x - third * y for x, y in zip(u, outer, strict=True))

    return (
        (first, (-second / m, -third * scale**2), velocities(-second / m)),
        (second, (first / m, -third * scale**2), velocities(first / m)),
        (third, (F(0), m * scale**2), tuple(m * y for y in outer)),
    )
