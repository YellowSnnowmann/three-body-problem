"""Modular quadratic tensor operators used in note 151.

The connection between the quadratic homological operator and the Euler
normal form is joined by hand in note 151. Coordinates list each output
component first, then the sorted input pair in ``PAIRS`` order. Coefficients
are ordinary polynomial coefficients, with no factors of two. Modular
division assumes the modulus is prime; primality is a caller precondition.
"""

PAIRS = tuple((i, j) for i in range(4) for j in range(i, 4))
_PAIR_INDEX = {pair: index for index, pair in enumerate(PAIRS)}
_COORDINATES = 4 * len(PAIRS)


def _prime(prime):
    if type(prime) is not int:
        raise TypeError("prime must be an integer")
    if prime < 2:
        raise ValueError("prime must be at least two")


def _integer(value, name):
    if type(value) is not int:
        raise TypeError(f"{name} entries must be integers")


def _matrix(matrix, *, columns=None, name="matrix"):
    try:
        rows = [list(row) for row in matrix]
    except TypeError as error:
        raise TypeError(f"{name} must be a sequence of rows") from error
    if columns is None:
        columns = len(rows[0]) if rows else 0
    if any(len(row) != columns for row in rows):
        raise ValueError(f"{name} must be rectangular")
    for row in rows:
        for value in row:
            _integer(value, name)
    return rows, columns


def action(A, prime):
    """Return the 40x40 matrix of ``H -> A H(X)-DH(X)[A X]`` modulo prime.

    ``A`` must be a 4x4 integer matrix and ``prime`` must be prime.
    """
    _prime(prime)
    rows, _ = _matrix(A, columns=4, name="A")
    if len(rows) != 4:
        raise ValueError("A must be 4x4")
    A = [[value % prime for value in row] for row in rows]

    result = [[0] * _COORDINATES for _ in range(_COORDINATES)]
    for output in range(4):
        for pair_index, (i, j) in enumerate(PAIRS):
            column = output * len(PAIRS) + pair_index

            # The term A H(X) multiplies this output component by each row
            # coefficient of A.
            for target_output in range(4):
                row = target_output * len(PAIRS) + pair_index
                result[row][column] = (result[row][column] + A[target_output][output]) % prime

            # Subtract the directional derivative along AX.
            if i == j:
                for variable in range(4):
                    target_pair = tuple(sorted((i, variable)))
                    row = output * len(PAIRS) + _PAIR_INDEX[target_pair]
                    contribution = 2 * A[i][variable]
                    result[row][column] = (result[row][column] - contribution) % prime
            else:
                for variable in range(4):
                    first_pair = tuple(sorted((variable, j)))
                    first_row = output * len(PAIRS) + _PAIR_INDEX[first_pair]
                    result[first_row][column] = (result[first_row][column] - A[i][variable]) % prime

                    second_pair = tuple(sorted((i, variable)))
                    second_row = output * len(PAIRS) + _PAIR_INDEX[second_pair]
                    result[second_row][column] = (
                        result[second_row][column] - A[j][variable]
                    ) % prime

    return result


def solve(matrix, rhs, prime, require_unique=False):
    """Solve a rectangular modular system, or return ``None`` if inconsistent.

    The modulus must be prime. Free variables are set to zero, so a consistent
    system returns one solution as a list of residues. If ``require_unique``
    is true, raise ``ValueError`` when the coefficient rank is deficient.
    """
    _prime(prime)
    if type(require_unique) is not bool:
        raise TypeError("require_unique must be a boolean")
    rows, columns = _matrix(matrix)
    try:
        right = list(rhs)
    except TypeError as error:
        raise TypeError("rhs must be a sequence of integers") from error
    if len(right) != len(rows):
        raise ValueError("rhs length must match the number of matrix rows")
    for value in right:
        _integer(value, "rhs")

    augmented = [
        [value % prime for value in row] + [right_value % prime]
        for row, right_value in zip(rows, right, strict=True)
    ]
    pivot_columns = []
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, len(augmented)) if augmented[row][column]), None
        )
        if pivot is None:
            continue
        augmented[pivot_row], augmented[pivot] = augmented[pivot], augmented[pivot_row]
        inverse = pow(augmented[pivot_row][column], -1, prime)
        augmented[pivot_row] = [(value * inverse) % prime for value in augmented[pivot_row]]
        for row in range(len(augmented)):
            if row == pivot_row:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [
                    (value - factor * pivot_value) % prime
                    for value, pivot_value in zip(augmented[row], augmented[pivot_row], strict=True)
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(augmented):
            break

    for row in augmented:
        if not any(row[:columns]) and row[columns]:
            return None
    if require_unique and len(pivot_columns) < columns:
        raise ValueError("the modular solution is not unique")

    solution = [0] * columns
    for row, column in enumerate(pivot_columns):
        solution[column] = augmented[row][columns]
    return solution
