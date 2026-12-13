"""Second-order spatial survivor test in Gram variables, note 173.

The Newton reduction, spectral argument, all-time bounds and integrals
are hand joins in note 173. The annihilating polynomial is checked on
each mass triple over Q(sqrt(3)). No external sources are used.
"""

from fractions import Fraction as F
from functools import lru_cache

from b_clock_interval import Interval
from b_gram_complex import Complex
from b_gram_field import field, matrix
from b_gram_start import prepare

_N = 10


def _powers(masses, rho2):
    """Powers of A in the two rational components of Q(sqrt(3))."""
    # The first derivative of the field is affine in the base Gram entries.
    a = matrix(masses, F(0))
    b = tuple(
        tuple(y - x for x, y in zip(u, v, strict=True))
        for u, v in zip(a, matrix(masses, F(1)), strict=True)
    )
    ops = tuple(
        tuple((j, u, v) for j, (u, v) in enumerate(zip(p, q, strict=True)) if u or v)
        for p, q in zip(a, b, strict=True)
    )
    powers = [tuple(tuple((F(i == j), F(0)) for j in range(_N)) for i in range(_N))]
    for _ in range(9):
        cols = tuple(zip(*powers[-1], strict=True))
        powers.append(
            tuple(
                tuple(
                    (
                        sum(u * col[j][0] + 3 * v * col[j][1] for j, u, v in row),
                        sum(v * col[j][0] + u * col[j][1] for j, u, v in row),
                    )
                    for col in cols
                )
                for row in ops
            )
        )
    # m(z) = z (z^2+1) (z^2+4) (z^4+z^2+rho^2).
    poly = (0, 4 * rho2, 0, 4 + 5 * rho2, 0, 9 + rho2, 0, 6, 0, 1)
    if any(
        sum(c * power[i][j][k] for c, power in zip(poly, powers, strict=True))
        for i in range(_N)
        for j in range(_N)
        for k in (0, 1)
    ):
        return None
    return powers[:-1], poly


def _projector(root, poly, powers):
    """Interpolate the spectral projection at one simple root."""
    one = Complex(Interval(1, root.real.bits), Interval(0, root.real.bits))
    quotient = [one]
    for c in poly[-2:0:-1]:
        quotient.append(quotient[-1] * root + c)
    derivative = one
    for c in quotient[1:]:
        derivative = derivative * root + c
    coeff = tuple(x / derivative for x in reversed(quotient))

    def entry(i, j):
        return Complex(
            sum(c.real * p[i][j] for c, p in zip(coeff, powers, strict=True)),
            sum(c.imag * p[i][j] for c, p in zip(coeff, powers, strict=True)),
        )

    return tuple(tuple(entry(i, j) for j in range(_N)) for i in range(_N))


def _conj(mat):
    return tuple(tuple(z.conjugate() for z in row) for row in mat)


@lru_cache(maxsize=8)
def _spectrum(masses, bits):
    a, b, c = masses
    rho2 = 27 * (a * b + a * c + b * c) / (4 * (a + b + c) ** 2)
    result = _powers(masses, rho2)
    if result is None:
        return None
    exact, poly = result
    r3 = Interval(3, bits).root()
    powers = tuple(tuple(tuple(u + r3 * v for u, v in row) for row in mat) for mat in exact)
    rho = Interval(rho2, bits).root()
    alpha = ((rho - F(1, 2)) / 2).root()
    beta = ((rho + F(1, 2)) / 2).root()
    zero = Interval(0, bits)
    roots = [Complex(zero, Interval(i, bits)) for i in range(3)]
    roots.extend([Complex(-alpha, beta), Complex(alpha, beta)])
    modes = []
    total = 0
    for i, root in enumerate(roots):
        proj = _projector(root, poly, powers)
        total += (2 if i else 1) * max(sum(z.bound() for z in row) for row in proj)
        modes.append((root, proj))
        if i:
            modes.append((root.conjugate(), _conj(proj)))
    if total > 1000:
        return None
    return tuple(modes)


def _apply(mat, vector):
    return tuple(sum(a * x for a, x in zip(row, vector, strict=True)) for row in mat)


def _add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def _quadratic_integral(masses, bits, rate, modes):
    """Integral of exp(-rate t) Q(sum(exp(mu t) v_mu)) on the half line."""
    root3 = Complex(Interval(3, bits).root(), Interval(0, bits))

    def quad(x):
        return field(masses, root3, x)[1]

    terms = [(mu, v, quad(v)) for mu, v in modes]
    result = [0] * _N
    for i, (mu, v, q) in enumerate(terms):
        for j, (nu, w, r) in enumerate(terms[: i + 1]):
            value = (
                q
                if i == j
                else tuple(a - b - c for a, b, c in zip(quad(_add(v, w)), q, r, strict=True))
            )
            inv = 1 / (rate - mu - nu)
            for k, y in enumerate(value):
                result[k] += y * inv
    return tuple(result)


def classify(rows, gravity=1, floor=F(1, 1000), bits=512):
    """Prove a strict hit in the high-binding band or return None.

    The caller may increase bits to reduce arithmetic uncertainty.
    """
    if type(bits) is not int or bits < 128:
        raise ValueError("at least 128 bits required")
    data = prepare(rows, gravity, floor, bits)
    if data is None:
        return "hit"
    masses, x = data
    masses = tuple(map(F, masses))
    try:
        spectrum = _spectrum(masses, bits)
        if spectrum is None:
            return None
        initial = tuple(Complex(v, Interval(0, bits)) for v in x)
        size = max(z.bound() for z in initial)
        rate, proj = spectrum[-2]
        modes = [(mu, _apply(p, initial)) for mu, p in spectrum[:-2]]
        correction = _quadratic_integral(masses, bits, rate, modes)
        residual = _apply(proj, _add(initial, correction))
    except ZeroDivisionError:
        return None
    return "hit" if max(z.lower() for z in residual) > 4 * 10**24 * size**3 else None
