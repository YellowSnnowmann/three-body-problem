"""Signed planar velocity comparison for note 133.

I read notes 80, 83, 86 and 117. The dynamical estimate, change of
frame and family exclusion are hand joins in note 133. The arithmetic
uses the square-class comparison in b_radical_sign. No outside source.
"""

from fractions import Fraction as F

from b_radical_sign import radical_sign

_ONE = F(1)


def _shape_matrix(masses, orientation):
    """Return the matrix induced by B₀ under L, in the basis 1,√3."""
    a, b, c = masses
    scale = F(1, 4 * (a + b + c))
    off = (F(0), orientation * (a - b) * scale)
    return (
        (((a + b + 4 * c) * scale, F(0)), off),
        (off, (3 * (a + b) * scale, F(0))),
    )


def _scale(terms, factor, root=_ONE):
    return [(a * factor, b * root) for a, b in terms if a and factor]


def _multiply(left, right):
    grouped = {}
    for a, b in left:
        for c, d in right:
            grouped[b * d] = grouped.get(b * d, 0) + a * c
    return [(a, b) for b, a in grouped.items() if a]


def _nested_sign(real, coefficient, alpha2):
    """Sign of real + coefficient * √alpha2 for strictly positive alpha2."""
    u, v = radical_sign(real), radical_sign(coefficient)
    if not u or not v or u == v:
        return u or v
    diff = _multiply(real, real) + _scale(
        _multiply(alpha2, _multiply(coefficient, coefficient)), -1
    )
    return u * radical_sign(diff)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    x, y, z = a
    u, v, w = b
    return y * w - z * v, z * u - x * w, x * v - y * u


def _difference(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _project(vectors, side, spin, orientation):
    """Multiply L by the first side's length and remove its argument."""
    columns = []
    for v in vectors[1:]:
        w = _difference(v, vectors[0])
        columns.append(
            ([(_dot(side, w), _ONE)], [(_dot(spin, _cross(side, w)), _ONE / _dot(spin, spin))])
        )
    (x, y), (u, v) = columns
    half = F(1, 2)
    return (
        u + _scale(x, -half) + _scale(y, orientation * half, F(3)),
        v + _scale(y, -half) + _scale(x, -orientation * half, F(3)),
    )


def violation(masses, positions, velocities, spin, omega2, delta):
    """Test the signed residual after the planar high-binding gates of note 133.

    All vectors are padded to dimension three. Arguments are exact fractions,
    with delta a list of (coefficient, radicand) pairs. Only call with nonzero
    spin, in-plane positions and velocities, and the stated mass bounds.
    """
    side = _difference(positions[1], positions[0])
    signed_area = _dot(spin, _cross(side, _difference(positions[2], positions[0])))
    if not signed_area:
        return True
    orientation = 1 if signed_area > 0 else -1
    x = _project(positions, side, spin, orientation)
    v = _project(velocities, side, spin, orientation)
    y = (
        _scale(v[0], 1, _ONE / omega2) + x[1],
        _scale(v[1], 1, _ONE / omega2) + _scale(x[0], -1),
    )
    a, b, c = masses
    rho2 = 27 * (a * b + a * c + b * c) / (4 * sum(masses) ** 2)
    alpha2 = [(F(1, 2), rho2), (-F(1, 4), _ONE)]
    size = _scale(x[0], radical_sign(x[0])) + _scale(x[1], radical_sign(x[1]))
    tolerance = _scale(_multiply(delta, size), 10**18)
    for i, row in enumerate(_shape_matrix(masses, orientation)):
        # Signed residual (3B + rho I)x + 2(alpha I - J)y.
        real = _scale(x[i], 1, rho2) + _scale(y[1 - i], 2 if i == 0 else -2)
        for (r, s), component in zip(row, x, strict=True):
            real.extend(_scale(component, 3 * r))
            real.extend(_scale(component, 3 * s, F(3)))
        coef = _scale(y[i], 2)
        if _nested_sign(real + tolerance, coef, alpha2) < 0:
            return True
        if _nested_sign(real + _scale(tolerance, -1), coef, alpha2) > 0:
            return True
    return False
