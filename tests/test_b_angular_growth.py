"""Exact polar starts for note 97's angular-growth examples.

Joins by reading: the Jacobi decomposition of the physical rows, the Kepler
eccentricity and spin formulas, and the leading projection used in note 97.
This test checks only the initial data. No outside sources are used.
"""

from fractions import Fraction as F
from math import isqrt


def _dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), F(0))


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _scale(k, vector):
    return tuple(k * x for x in vector)


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _eccentricity(q, u, central_mass):
    radius_squared = _dot(q, q)
    radius = F(isqrt(radius_squared.numerator), isqrt(radius_squared.denominator))
    assert radius**2 == radius_squared
    h = _cross(q, u)
    return _subtract(
        _scale(F(1, central_mass), _cross(u, h)),
        _scale(1 / radius, q),
    )


def _rows(m1, m2, q, u, Y, V):
    """Put Jacobi vectors into centre of mass positions and velocities."""
    pair_centre_share = F(1, 4)  # m3 / (m1 + m2 + m3)
    rows = [
        (
            m1,
            _subtract(_scale(-m2, q), _scale(pair_centre_share, Y)),
            _subtract(_scale(-m2, u), _scale(pair_centre_share, V)),
        ),
        (
            m2,
            _subtract(_scale(m1, q), _scale(pair_centre_share, Y)),
            _subtract(_scale(m1, u), _scale(pair_centre_share, V)),
        ),
        (F(1, 3), _scale(F(3, 4), Y), _scale(F(3, 4), V)),
    ]
    return rows


def _kinetic_energy(rows):
    return sum((m * _dot(v, v) / 2 for m, _, v in rows), F(0))


def _pair_gap_squared(rows, i, j):
    return _dot(_subtract(rows[j][1], rows[i][1]), _subtract(rows[j][1], rows[i][1]))


def test_exact_polar_starts_have_the_stated_jacobi_data():
    q = (F(0), F(0), F(1))
    u = (F(0), F(-1), F(0))
    n_axis = (F(0), F(0), F(1))
    spin_axis = _cross(q, u)
    assert spin_axis == (1, 0, 0)
    assert _dot(q, n_axis) == 1
    assert _dot(_cross(spin_axis, q), n_axis) == 0

    for n in (3, 10, 10**5):
        P = F(4 * n**2, 3)
        Y = (P, F(0), F(0))
        for m1, m2, V, outer_eccentricity in (
            (F(3, 4), F(1, 4), (F(-1, 2 * n), F(1, n), F(0)), (F(0), F(1, 2), F(0))),
            (F(1, 2), F(1, 2), (F(0), F(1, n), F(0)), (F(0), F(0), F(0))),
        ):
            rows = _rows(m1, m2, q, u, Y, V)
            assert sum((row[0] for row in rows), F(0)) == F(4, 3)
            assert tuple(
                sum((mass * position[axis] for mass, position, _ in rows), F(0))
                for axis in range(3)
            ) == (0, 0, 0)
            assert tuple(
                sum((mass * velocity[axis] for mass, _, velocity in rows), F(0))
                for axis in range(3)
            ) == (0, 0, 0)

            inner_q = _subtract(rows[1][1], rows[0][1])
            inner_u = _subtract(rows[1][2], rows[0][2])
            assert inner_q == q
            assert inner_u == u
            assert _eccentricity(inner_q, inner_u, m1 + m2) == (0, 0, 0)

            pair_position = _scale(
                1 / (m1 + m2), _add(_scale(m1, rows[0][1]), _scale(m2, rows[1][1]))
            )
            pair_velocity = _scale(
                1 / (m1 + m2), _add(_scale(m1, rows[0][2]), _scale(m2, rows[1][2]))
            )
            outer_q = _subtract(rows[2][1], pair_position)
            outer_u = _subtract(rows[2][2], pair_velocity)
            assert outer_q == Y
            assert outer_u == V
            assert _cross(outer_q, outer_u) == (0, 0, F(4 * n, 3))
            assert _eccentricity(outer_q, outer_u, F(4, 3)) == outer_eccentricity

            # A points opposite j=-y in the unequal-mass case.
            A = _eccentricity(outer_q, outer_u, F(4, 3))
            assert _dot(A, (F(0), F(-1), F(0))) == -outer_eccentricity[1]

            # The total potential includes the inner attraction m1*m2/|q|.
            assert _kinetic_energy(rows) < m1 * m2
            assert _pair_gap_squared(rows, 0, 1) > F(1, 1000) ** 2
            assert all(_pair_gap_squared(rows, i, j) > F(1, 1000) ** 2 for i, j in ((0, 2), (1, 2)))
