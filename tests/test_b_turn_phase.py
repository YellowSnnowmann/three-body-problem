"""Exact families for note 90. Asymptotic clearance is a hand join.

I read the Jacobi geometry in b_departure. No outside source is used.
These checks cover the initial fractions and limiting coefficients only.
"""

from fractions import Fraction as F

D = F(2, 5)
KAPPA = F(1, 4)
MU = F(3, 4)
E = F(3, 5)
SPIN = F(2, 5)
C = 15 * MU * SPIN * E**2


def _start(t, c, ray, apo=False):
    """Periapse along +x. Outer spin +1 on the major ray and -1 on the minor."""
    scale = 1 + c / t**3
    q = (-(1 + E) if apo else D) * scale**2
    u = (F(-1, 4) if apo else F(1)) / scale
    x, y = ray
    return (
        (F(1, 12), (-2 * q / 3, 0), (0, -2 * u / 3)),
        (F(1, 6), (q / 3, 0), (0, u / 3)),
        (MU, (t * x, t * y), (F(y, t), F(x, t))),
    )


def _check(rows, t, c):
    (m, (x, _), (_, v)), (n, (y, _), (_, w)), (k, (p, q), (u, z)) = rows
    assert m + n == KAPPA and k == MU
    assert m * x + n * y == m * v + n * w == 0
    assert p**2 + q**2 == t**2 and p * u + q * z == 0
    assert abs(p * z - q * u) == 1
    r, speed = abs(y - x), abs(w - v)
    a = 1 / (2 / r - speed**2 / KAPPA)
    assert a == (1 + c / t**3) ** 2
    assert r > D and min((p - x) ** 2, (p - y) ** 2) + q**2 > D**2
    assert m * n / (2 * a) > k * KAPPA / (2 * t**2)
    spin = (y - x) * (w - v)
    assert spin > 0 and spin**2 == KAPPA * a * (1 - E**2)
    j = spin**2 - KAPPA * D * (2 - D / a)
    assert j == KAPPA * D * (a - 1) * (2 - D - D / a)
    return spin, p * z - q * u, (p - x) ** 2 + q**2, (p - y) ** 2 + q**2


def test_major_axis_phase_penalty():
    c = F(1)
    for t in (100, 10**12):
        for apo in (False, True):
            _check(_start(t, c, (1, 0), apo), t, c)
    limit = 4 * KAPPA * D * E * c
    penalty = MU * 8 * E * (1 - E) * (1 + 3 * E)
    assert limit == F(6, 25) and penalty == F(504, 125)
    assert limit - penalty < 0 < limit


def test_minor_axis_opposite_directions():
    c = F(1, 40)
    for t in (100, 10**12):
        assert _check(_start(t, c, (0, 1)), t, c) == _check(_start(t, c, (0, -1)), t, c)
    limit = 4 * KAPPA * D * E * c
    octupole = MU * F(-1, 3) * SPIN * 15 * E * (8 * E**2 - 1) / 8
    assert F(81, 50) == C and octupole == F(-423, 2000)
    assert limit == F(3, 500)
    assert 0 < limit < octupole**2 / (2 * C)
