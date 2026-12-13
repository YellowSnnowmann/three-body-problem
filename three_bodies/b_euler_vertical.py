"""Quadratic vertical forcing obstruction for the Euler chart.

The projectors are joined by reading to the horizontal bending calculation
in note 151. The vertical mode, forcing interpolation, and recurrence are
hand joins to note 154. Coordinates list output first and then ``(u²,uv,v²)``
with ordinary polynomial coefficients.
"""

from b_euler_bending import _projector, _step_matrix
from b_euler_tensor import solve

_PAIRS = ((0, 0), (0, 1), (1, 1))
_PAIR_INDEX = {pair: index for index, pair in enumerate(_PAIRS)}
_COORDINATES = 12


def action(A, B, prime):
    """Return the 12x12 matrix of ``H -> A H - DH[B Y]`` modulo prime."""
    if type(prime) is not int:
        raise TypeError("prime must be an integer")
    if prime < 2:
        raise ValueError("prime must be at least two")

    def checked(matrix, size, name):
        try:
            rows = [list(row) for row in matrix]
        except TypeError as error:
            raise TypeError(f"{name} must be a sequence of rows") from error
        if len(rows) != size or any(len(row) != size for row in rows):
            raise ValueError(f"{name} must be {size}x{size}")
        if any(type(value) is not int for row in rows for value in row):
            raise TypeError(f"{name} entries must be integers")
        return [[value % prime for value in row] for row in rows]

    A = checked(A, 4, "A")
    B = checked(B, 2, "B")
    result = [[0] * _COORDINATES for _ in range(_COORDINATES)]

    for output in range(4):
        for pair_index, (i, j) in enumerate(_PAIRS):
            column = output * 3 + pair_index
            for target_output in range(4):
                row = target_output * 3 + pair_index
                result[row][column] = (result[row][column] + A[target_output][output]) % prime

            if i == j:
                for variable in range(2):
                    target_pair = tuple(sorted((i, variable)))
                    row = output * 3 + _PAIR_INDEX[target_pair]
                    result[row][column] = (result[row][column] - 2 * B[i][variable]) % prime
            else:
                for variable in range(2):
                    first_pair = tuple(sorted((variable, j)))
                    first_row = output * 3 + _PAIR_INDEX[first_pair]
                    result[first_row][column] = (result[first_row][column] - B[i][variable]) % prime

                    second_pair = tuple(sorted((i, variable)))
                    second_row = output * 3 + _PAIR_INDEX[second_pair]
                    result[second_row][column] = (
                        result[second_row][column] - B[j][variable]
                    ) % prime

    return result


def _forcing(c, d, unit, root, prime):
    projection = _projector(c, d, unit, root, prime)
    return [projection[output][2] for output in range(4)]


def _forcing_coefficients(d, unit, root, prime):
    values = [_forcing(c, d, unit, root, prime) for c in range(3)]
    vandermonde = [[pow(c, degree, prime) for degree in range(3)] for c in range(3)]
    columns = [
        solve(vandermonde, entries, prime, require_unique=True)
        for entries in zip(*values, strict=True)
    ]
    by_degree = list(zip(*columns, strict=True))
    result = []
    for coefficients in by_degree:
        force = [0] * _COORDINATES
        for output, coefficient in enumerate(coefficients):
            force[output * 3] = coefficient
        result.append(force)
    return result


def obstruction(prime, unit, root):
    """Return the 12-entry residual at order five in note 154.

    The caller supplies a prime above seven and reductions of ``i`` and
    ``sqrt(9D²-8D)``. The recurrence solves orders zero through four uniquely.
    """
    if type(prime) is not int or type(unit) is not int or type(root) is not int:
        raise TypeError("prime, unit and root must be integers")
    if prime <= 7:
        raise ValueError("prime must exceed seven")
    d = 60224 * pow(27675, -1, prime) % prime
    if (unit * unit + 1) % prime or (root * root - 9 * d * d + 8 * d) % prime:
        raise ValueError("incorrect field elements")

    # (1+C)A(C)=A0+C A1, as in the horizontal bending calculation.
    a1 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 2], [0, 0, -2, 0]]
    a0 = [row.copy() for row in a1]
    a0[2][0] = 1 + 2 * d
    a0[3][1] = 1 - d
    b0 = [[0, 1], [-d, 0]]
    b1 = [[0, 1], [-1, 0]]
    operator0 = action(a0, b0, prime)
    operator1 = action(a1, b1, prime)

    carry = [0] * _COORDINATES
    forces = _forcing_coefficients(d, unit, root, prime)
    for n in range(5):
        force = forces[n] if n < len(forces) else [0] * _COORDINATES
        rhs = [(value - previous) % prime for value, previous in zip(force, carry, strict=True)]
        h = solve(_step_matrix(n, unit, operator0, prime), rhs, prime, require_unique=True)
        if h is None:
            raise ArithmeticError("unexpected inconsistent square system")
        carry = [
            sum(a * b for a, b in zip(row, h, strict=True)) % prime
            for row in _step_matrix(n, unit, operator1, prime)
        ]
    return carry
