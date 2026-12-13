"""Exact quadratic-form check for the conjugate products in notes 117 and 119.

The identification of the four field coefficients with rational forms, and
their use in the hand argument, are joined by reading.
"""

from fractions import Fraction as F


def _poly_add(a, b):
    result = dict(a)
    for monomial, coefficient in b.items():
        result[monomial] = result.get(monomial, F(0)) + coefficient
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def _poly_scale(a, scalar):
    return {monomial: scalar * coefficient for monomial, coefficient in a.items() if scalar}


def _poly_mul(a, b):
    result = {}
    for left, x in a.items():
        for right, y in b.items():
            monomial = tuple(sorted((*left, *right)))
            result[monomial] = result.get(monomial, F(0)) + x * y
    return {monomial: coefficient for monomial, coefficient in result.items() if coefficient}


def _field_add(a, b):
    return tuple(_poly_add(x, y) for x, y in zip(a, b, strict=True))


def _field_scale(a, scalar):
    return tuple(_poly_scale(x, scalar) for x in a)


def _field_mul(a, b, nu_squared):
    # Basis order: 1, sqrt(3), nu, sqrt(3)*nu.
    result = [{} for _ in range(4)]
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            sqrt_power = (i % 2) + (j % 2)
            nu_power = (i // 2) + (j // 2)
            factor = F(1)
            if sqrt_power == 2:
                factor *= 3
            if nu_power == 2:
                factor *= nu_squared
            target = (sqrt_power % 2) + 2 * (nu_power % 2)
            result[target] = _poly_add(result[target], _poly_scale(_poly_mul(left, right), factor))
    return tuple(result)


def _complex_add(a, b):
    return _field_add(a[0], b[0]), _field_add(a[1], b[1])


def _complex_neg(a):
    return _field_scale(a[0], -1), _field_scale(a[1], -1)


def _complex_sub(a, b):
    return _complex_add(a, _complex_neg(b))


def _complex_mul(a, b, nu_squared):
    real = _field_add(
        _field_mul(a[0], b[0], nu_squared),
        _field_scale(_field_mul(a[1], b[1], nu_squared), -1),
    )
    imag = _field_add(
        _field_mul(a[0], b[1], nu_squared),
        _field_mul(a[1], b[0], nu_squared),
    )
    return real, imag


def _conjugate(a):
    return a[0], _field_scale(a[1], -1)


def _constant(value, basis=0):
    result = [{} for _ in range(4)]
    if value:
        result[basis] = {(): F(value)}
    return tuple(result)


def _variable(index):
    return ({(index,): F(1)}, {}, {}, {})


def _complex_variable(real_index, imag_index):
    return _variable(real_index), _variable(imag_index)


def _complex_i_times(a):
    return _field_scale(a[1], -1), a[0]


def _forms(nu_squared, zeta_sign):
    x1, y1, x2, y2, z1, w1, z2, w2 = range(8)
    X1, X2 = _complex_variable(x1, y1), _complex_variable(x2, y2)
    Z1, Z2 = _complex_variable(z1, w1), _complex_variable(z2, w2)
    half = F(1, 2)
    zeta = (_constant(half), _constant(F(zeta_sign, 2), basis=1))
    zeta_bar = (_constant(half), _constant(F(-zeta_sign, 2), basis=1))
    one_nu = _constant(1, basis=2), _constant(0)

    def linear_shape(z, x, root):
        return _complex_sub(z, _complex_mul(root, x, nu_squared))

    def shape_pair(root):
        zshape = linear_shape(Z2, Z1, root)
        xshape = linear_shape(X2, X1, root)
        return zshape, xshape

    zshape, xshape = shape_pair(zeta)
    zshape_bar, xshape_bar = shape_pair(zeta_bar)
    nu_z = _complex_mul(one_nu, zshape, nu_squared)
    nu_z_bar = _complex_mul(one_nu, zshape_bar, nu_squared)
    A = _complex_sub(nu_z, _complex_i_times(xshape))
    B = _complex_add(nu_z, _complex_i_times(xshape))
    Fform = _complex_add(nu_z_bar, _complex_i_times(xshape_bar))

    products = (
        _complex_mul(Fform, _conjugate(A), nu_squared),
        _complex_mul(Fform, _conjugate(B), nu_squared),
    )
    return tuple(poly for product in products for part in product for poly in part)


def _rank(forms):
    monomials = sorted({monomial for form in forms for monomial in form})
    matrix = [[form.get(monomial, F(0)) for monomial in monomials] for form in forms]
    rank = pivot_row = 0
    for column in range(len(monomials)):
        pivot = next((row for row in range(pivot_row, len(matrix)) if matrix[row][column]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        divisor = matrix[pivot_row][column]
        matrix[pivot_row] = [entry / divisor for entry in matrix[pivot_row]]
        for row in range(len(matrix)):
            if row != pivot_row and matrix[row][column]:
                factor = matrix[row][column]
                matrix[row] = [
                    x - factor * y for x, y in zip(matrix[row], matrix[pivot_row], strict=True)
                ]
        rank += 1
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return rank


def test_eight_rational_quadratic_forms_have_denominator_four_and_full_rank():
    for nu_squared in (2, 5):
        for zeta_sign in (-1, 1):
            forms = _forms(nu_squared, zeta_sign)
            assert len(forms) == 16
            assert _rank(forms) == 8
            assert all(
                4 % coefficient.denominator == 0 for form in forms for coefficient in form.values()
            )
