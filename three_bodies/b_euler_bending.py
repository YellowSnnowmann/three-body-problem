"""Quadratic shape correction on a complex line in note 151.

The change of time, normalization of the quadratic force, and the passage
from the modular obstruction to characteristic zero are by hand in note 151.
The projectors are joined by reading to note 148. No external sources used.
"""

from b_euler_tensor import PAIRS, action, solve


def _projector(c, d, unit, root, prime):
    # Note 148 evaluated at C=c, P=-i c. E=C^2+P^2 vanishes.
    m = 3 * d + 1
    half = pow(2, -1, prime)
    b = (1 + c) * (m + c)
    diff = 3 * d * m * half**2 + d * c - c * c
    a = ((2 - d) * m + (3 * m + 1 - d) * c) * half
    p, s = b + diff, b - diff
    q = unit * c * (m + 1 + d) * half
    r = -unit * c * (m + 1 - d + 4 * c) * half
    skew = [[0, -a, p, q], [a, 0, r, s], [-p, -r, 0, -b], [-q, -s, b, 0]]
    ji = [[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, -2], [0, 1, 2, 0]]
    scale = pow(m * root, -1, prime) * 4
    return [
        [
            (int(i == j) + scale * sum(ji[i][k] * skew[k][j] for k in range(4))) * half % prime
            for j in range(4)
        ]
        for i in range(4)
    ]


def _force(c, d, unit, root, prime):
    plus = _projector(c, d, unit, root, prime)
    x, y = [[int(i == j) - value for j, value in enumerate(plus[i])] for i in range(2)]
    # Original forcing divided by 3 beta / 2: (-2x^2+y^2,2xy).
    out = []
    for row in plus:
        for i, j in PAIRS:
            first = -2 * x[i] * x[j] + y[i] * y[j]
            second = x[i] * y[j] + x[j] * y[i]
            out.append((1 if i == j else 2) * (row[2] * first + row[3] * second) % prime)
    return out


def _coefficients(d, unit, root, prime):
    values = [_force(c, d, unit, root, prime) for c in range(7)]
    vandermonde = [[pow(c, j, prime) for j in range(7)] for c in range(7)]
    columns = [
        solve(vandermonde, col, prime, require_unique=True) for col in zip(*values, strict=True)
    ]
    return list(zip(*columns, strict=True))


def _step_matrix(n, unit, linear, prime):
    return [
        [(n * unit * int(i == j) - a) % prime for j, a in enumerate(row)]
        for i, row in enumerate(linear)
    ]


def obstruction(prime, unit, root):
    """Compute the order-seven residual, checking uniqueness at orders 0 to 6.

    The caller supplies a prime above seven, and the reductions of i and
    sqrt(9D²-8D). Both signs are allowed.
    """
    if prime <= 7:
        raise ValueError("prime must exceed seven")
    d = 60224 * pow(27675, -1, prime) % prime
    if (unit * unit + 1) % prime or (root * root - 9 * d * d + 8 * d) % prime:
        raise ValueError("incorrect field elements")
    # (1+C) A(C) = A0 + C A1.
    a1 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 2], [0, 0, -2, 0]]
    a0 = [row.copy() for row in a1]
    a0[2][0] = 1 + 2 * d
    a0[3][1] = 1 - d
    linear0, linear1 = action(a0, prime), action(a1, prime)
    carry = [0] * 40
    for n, force in enumerate(_coefficients(d, unit, root, prime)):
        rhs = [(f - v) % prime for f, v in zip(force, carry, strict=True)]
        h = solve(_step_matrix(n, unit, linear0, prime), rhs, prime, require_unique=True)
        if h is None:
            raise ArithmeticError("unexpected inconsistent square system")
        carry = [
            sum(a * b for a, b in zip(row, h, strict=True)) % prime
            for row in _step_matrix(n, unit, linear1, prime)
        ]
    return carry


if __name__ == "__main__":
    print(obstruction(181, 19, 28))
