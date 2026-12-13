"""Generic polynomial identities for the coalesced Euler pole, note 145.

These routines use only addition, subtraction and multiplication in a
commutative coefficient ring. The joins from the identities below to the
pole and twist dynamics are hand joins in note 145.
"""


def _determinant(matrix):
    """Compute a small determinant by subset dynamic programming."""
    size = len(matrix)
    values = {0: 1}
    for row in range(size):
        following = {}
        for mask, value in values.items():
            for column in range(size):
                bit = 1 << column
                if mask & bit:
                    continue
                inversions = (mask >> (column + 1)).bit_count()
                term = value * matrix[row][column]
                if inversions & 1:
                    term = -term
                new_mask = mask | bit
                following[new_mask] = following.get(new_mask, 0) + term
        values = following
    return values[(1 << size) - 1]


def charpoly(matrix):
    """Return ascending coefficients of det(T I - matrix), for a 4x4 matrix."""
    if len(matrix) != 4 or any(len(row) != 4 for row in matrix):
        raise ValueError("charpoly requires a 4x4 matrix")
    coefficients = [1]
    for order in range(1, 5):
        total = 0
        for rows_mask in range(1 << 4):
            if rows_mask.bit_count() != order:
                continue
            rows = [i for i in range(4) if rows_mask & (1 << i)]
            cols = rows
            minor = [[matrix[i][j] for j in cols] for i in rows]
            total += _determinant(minor)
        coefficients.append(-total if order & 1 else total)
    return list(reversed(coefficients))


def _poly_add(left, right):
    result = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += value
    return result


def _poly_scale(poly, scalar):
    return [scalar * value for value in poly]


def _poly_multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def _poly_determinant(matrix):
    """Compute a polynomial-matrix determinant without division."""
    size = len(matrix)
    values = {0: [1]}
    for row in range(size):
        following = {}
        for mask, value in values.items():
            for column in range(size):
                bit = 1 << column
                if mask & bit:
                    continue
                term = _poly_multiply(value, matrix[row][column])
                if (mask >> (column + 1)).bit_count() & 1:
                    term = _poly_scale(term, -1)
                new_mask = mask | bit
                following[new_mask] = _poly_add(following.get(new_mask, [0]), term)
        values = following
    return values[(1 << size) - 1]


def _require_monic(poly, name):
    if not poly:
        raise ValueError(f"{name} must be a nonempty ascending polynomial")


def _multiply_by_x_mod(poly, modulus):
    degree = len(modulus) - 1
    result = [0, *poly]
    lead = result.pop()
    for i in range(degree):
        result[i] -= lead * modulus[i]
    return result


def _reduce_x_polynomial(poly, modulus):
    """Reduce X-polynomial with polynomial-in-Z coefficients modulo modulus."""
    degree = len(modulus) - 1
    result = [list(coefficient) for coefficient in poly]
    while len(result) > degree:
        lead = result.pop()
        shift = len(result) - degree
        for i in range(degree):
            index = shift + i
            result[index] = _poly_add(result[index], _poly_scale(lead, -modulus[i]))
    return result


def poly_product_roots(p, q):
    """Return monic ascending polynomial with roots x*y for roots of p and q.

    ``p`` is monic of degree at most four and ``q`` is monic of degree at
    most 16.
    The calculation is the resultant of p(X) and X^m q(Z/X), formed as the
    determinant of multiplication in the quartic quotient.
    """
    _require_monic(p, "p")
    _require_monic(q, "q")
    if len(p) > 5 or len(p) < 2 or len(q) > 17:
        raise ValueError("poly_product_roots requires 1<=deg(p)<=4 and deg(q)<=16")

    degree_p = len(p) - 1
    degree_q = len(q) - 1
    powers = [[1] + [0] * (degree_p - 1)]
    for _ in range(degree_q):
        powers.append(_multiply_by_x_mod(powers[-1], p))

    # Form g(X,Z)=X^m q(Z/X) in the basis 1,X,X^2,X^3 modulo p.
    g = [[0] for _ in range(degree_p)]
    for k, coefficient in enumerate(q):
        x_power = powers[degree_q - k]
        for i, value in enumerate(x_power):
            while len(g[i]) <= k:
                g[i].append(0)
            g[i][k] += value * coefficient

    # Columns are the remainders of g(X,Z) X^j modulo p(X).
    multiplication = []
    for basis_power in range(degree_p):
        shifted = [[0]] * basis_power + g
        column = _reduce_x_polynomial(shifted, p)
        multiplication.append(column)
    matrix = [
        [multiplication[column][row] for column in range(degree_p)] for row in range(degree_p)
    ]
    return _poly_determinant(matrix)


def resultant(p, q):
    """Return resultant(p,q) for monic quartic p and degree(q) at most 64."""
    _require_monic(p, "p")
    if len(p) != 5 or not q or len(q) > 65:
        raise ValueError("resultant requires monic deg(p)=4 and deg(q)<=64")

    remainder = [0, 0, 0, 0]
    for coefficient in reversed(q):
        shifted = [coefficient, *remainder]
        lead = shifted.pop()
        for i in range(4):
            shifted[i] -= lead * p[i]
        remainder = shifted

    # Multiplication by q in Z[X]/(p); its determinant is the resultant.
    columns = []
    for basis_power in range(4):
        product = [0] * (len(remainder) + basis_power)
        for i, value in enumerate(remainder):
            product[i + basis_power] += value
        for degree in range(len(product) - 1, 3, -1):
            lead = product[degree]
            for i in range(4):
                product[degree - 4 + i] -= lead * p[i]
        columns.append(product[:4])
    matrix = [[columns[column][row] for column in range(4)] for row in range(4)]
    return _determinant(matrix)
