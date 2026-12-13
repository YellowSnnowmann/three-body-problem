"""Sparse homogeneous linear solves for the triangle normal form, note 161.

The polynomial operator and its use in the normal-form argument are hand
joins in note 161. Coefficients are enclosed with ``b_clock_interval`` and
may return an inconclusive pivot when an interval contains zero. No outside
sources are used.
"""

from b_clock_interval import Interval

_J = ((0, -1), (1, 0))
_DEFAULT_BITS = 128


def _as_interval(value, bits):
    if isinstance(value, Interval):
        return value
    return Interval(value, bits)


def _bits(matrix, rhs):
    precisions = [value.bits for row in matrix for value in row if isinstance(value, Interval)]
    precisions.extend(
        value.bits
        for polynomial in rhs
        for value in polynomial.values()
        if isinstance(value, Interval)
    )
    return max(precisions, default=_DEFAULT_BITS)


def _monomials(order, shape_degree):
    planar_degree = order - shape_degree
    return tuple(
        (x1, planar_degree - x1, w1, shape_degree - w1)
        for x1 in range(planar_degree + 1)
        for w1 in range(shape_degree + 1)
    )


def _operator_block(T, monomials, bits):
    """Assemble DB[diag(J,T)z]-V B for one shape-degree block."""
    coordinates = tuple((component, exponent) for component in range(2) for exponent in monomials)
    index = {coordinate: i for i, coordinate in enumerate(coordinates)}
    size = len(coordinates)
    matrix = [[Interval(0, bits) for _ in range(size)] for _ in range(size)]

    # V=-2J-T acts on the two polynomial output components.
    V = [[Interval(-2 * _J[i][j], bits) for j in range(2)] for i in range(2)]
    for i in range(2):
        for j in range(2):
            V[i][j] = V[i][j] - _as_interval(T[i][j], bits)

    def add(row, column, value):
        matrix[row][column] = matrix[row][column] + value

    for source_component in range(2):
        for source_exponent in monomials:
            column = index[(source_component, source_exponent)]

            # Differentiate only the source component of B.
            for variable, exponent in enumerate(source_exponent):
                if not exponent:
                    continue
                reduced = list(source_exponent)
                reduced[variable] -= 1
                if variable < 2:
                    columns = (
                        (target_variable, _J[variable][target_variable])
                        for target_variable in range(2)
                        if _J[variable][target_variable]
                    )
                else:
                    columns = (
                        (target_variable + 2, T[variable - 2][target_variable])
                        for target_variable in range(2)
                    )
                for target_variable, coefficient in columns:
                    target = reduced.copy()
                    target[target_variable] += 1
                    row = index[(source_component, tuple(target))]
                    add(row, column, _as_interval(coefficient, bits) * exponent)

            # Subtract V times B, preserving the monomial.
            for target_component in range(2):
                row = index[(target_component, source_exponent)]
                add(row, column, -V[target_component][source_component])
    return coordinates, matrix


def _pivot_score(value):
    if value.lo > 0:
        return value.lo
    if value.hi < 0:
        return -value.hi
    return None


def _solve_square(matrix, rhs):
    """Gauss-Jordan elimination with interval pivots bounded away from zero."""
    size = len(rhs)
    augmented = [[*row, value] for row, value in zip(matrix, rhs, strict=True)]
    for column in range(size):
        candidates = [(_pivot_score(augmented[row][column]), row) for row in range(column, size)]
        candidates = [(score, row) for score, row in candidates if score is not None]
        if not candidates:
            raise ZeroDivisionError("no pivot interval is separated from zero")
        _, pivot_row = max(candidates)
        augmented[column], augmented[pivot_row] = augmented[pivot_row], augmented[column]
        pivot = augmented[column][column]
        augmented[column] = [value / pivot for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            factor = augmented[row][column]
            if factor.lo == factor.hi == 0:
                continue
            augmented[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(augmented[row], augmented[column], strict=True)
            ]
    return [row[-1] for row in augmented]


def solve(T, rhs, n):
    """Solve ``DB[A z] - V B = rhs`` for homogeneous degree ``n``.

    ``T`` is a 2x2 matrix of rational numbers or ``Interval`` values. ``rhs``
    is a pair of sparse dictionaries keyed by four nonnegative exponents in
    ``(X1,X2,w1,w2)``. Return a pair of sparse coefficient dictionaries.
    Shape-degree blocks with no supplied right-hand-side entries are skipped.
    An unresolved pivot raises ``ZeroDivisionError``.
    """
    if (
        not isinstance(T, (tuple, list))
        or len(T) != 2
        or any(not isinstance(row, (tuple, list)) or len(row) != 2 for row in T)
    ):
        raise ValueError("T must be a 2x2 matrix")
    if (
        not isinstance(rhs, (tuple, list))
        or len(rhs) != 2
        or any(not isinstance(poly, dict) for poly in rhs)
    ):
        raise ValueError("rhs must be a pair of sparse dictionaries")
    if type(n) is not int or n < 0:
        raise ValueError("homogeneous degree must be a nonnegative integer")

    for polynomial in rhs:
        for exponent in polynomial:
            if (
                not isinstance(exponent, tuple)
                or len(exponent) != 4
                or any(type(power) is not int or power < 0 for power in exponent)
                or sum(exponent) != n
            ):
                raise ValueError("rhs keys must be nonnegative four-tuples of total degree n")

    bits = _bits(T, rhs)
    output = [{}, {}]
    for shape_degree in range(n + 1):
        monomials = _monomials(n, shape_degree)
        if not any(
            exponent[2] + exponent[3] == shape_degree
            for polynomial in rhs
            for exponent in polynomial
        ):
            continue

        coordinates, operator = _operator_block(T, monomials, bits)
        block_rhs = [
            _as_interval(rhs[component].get(exponent, 0), bits)
            for component, exponent in coordinates
        ]
        solution = _solve_square(operator, block_rhs)
        for (component, exponent), coefficient in zip(coordinates, solution, strict=True):
            output[component][exponent] = coefficient

    return tuple(output)
