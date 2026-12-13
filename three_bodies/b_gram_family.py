"""Second order obstruction for the mixed cancellation family in note 174.

The substitution into the Gram system, independence argument and asymptotic
hit conclusion are hand joins to notes 170, 172, 173 and 174. The program
only encloses the two coefficients and their minors. No outside sources.
"""

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_gram_complex import Complex
from b_gram_field import PAIRS
from b_gram_graph import _add, _apply, _quadratic_integral, _spectrum
from b_gram_jet import Jet
from b_tilt_angle import rate_geometry
from b_tilt_shift import turn_coefficient


def _dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def _expansion(masses, heights, bits):
    """Gram entries to degree two in epsilon and r = tilt squared."""
    inner, apply_b, _, rho2 = rate_geometry(masses)
    h, k = heights
    squares = (h * h, k * k, (k - h) * (k - h))
    mean = inner(squares, (1, 1, 1))
    centered = tuple(z - mean for z in squares)
    # W = -B^-1 H_0 / C, X W as in note 170.
    w = tuple(6 * (b - z) / (rho2 + 12) for z, b in zip(centered, apply_b(centered), strict=True))
    xw = tuple(9 * b / rho2 - z for z, b in zip(w, apply_b(w), strict=True))
    u, v = (w[0] - w[1]) / 6, (w[1] - w[2]) / 6
    e, r = Jet.epsilon(bits), Jet.r(bits)
    d = Jet(2, bits).root() / (1 + e)
    # q1 = x+r(u x+v y), q2 = y+r((u+v)x-u y)
    q1 = (1 + r * (u + v), 1 + r * u, r * v)
    q2 = (1 + r * v, r * (u + v), 1 - r * u)
    a, b, c = _dot(q1, q1), _dot(q1, q2), _dot(q2, q2)
    det = a * c - b * b
    t1, t2, t3 = (6 * z * r / (d * d) for z in turn_coefficient(masses, xw, 1))
    cross = (t1 + t2 - t3) / 2

    def velocity(q, l1, l2):
        s = (c * l1 - b * l2) / det
        t = (a * l2 - b * l1) / det
        x, y, z = q
        spin = (y - z, -x - z, x + y)
        return tuple((1 + e / 2) * j + s * i + t * k for j, i, k in zip(spin, q1, q2, strict=True))

    vectors = (q1, q2, velocity(q1, t1, cross), velocity(q2, cross, t2))
    inertia = inner((a, c, a + c - 2 * b), (1, 1, 1)) / (d * d)
    unit = d * (1 + inertia) / 2
    speed = (unit * d / 12).root()
    scales = (1 / unit, 1 / unit, speed, speed)

    def entry(i, j):
        value = _dot(vectors[i], vectors[j])
        if i >= 2:
            value += 12 * r * heights[i - 2] * heights[j - 2] / (d * d * d * d)
        return value * scales[i] * scales[j]

    return tuple(entry(i, j) for i, j in PAIRS)


def coefficients(masses, heights, bits=192, *, reverse=False):
    """Enclose the projected epsilon*r and r^2 coefficients of note 174."""
    masses = tuple(map(_fraction, masses))
    heights = tuple(map(_fraction, heights))
    spectrum = _spectrum(masses, bits)
    if spectrum is None:
        raise ValueError("spectral check failed")
    if reverse:
        # Substitute -alpha for alpha, preserving the imaginary signs.
        spectrum = spectrum[:-4] + spectrum[-2:] + spectrum[-4:-2]
    gram = _expansion(masses, heights, bits)

    def extract(i, j):
        return tuple(Complex(z.coeff(i, j), 0) for z in gram)

    rate, proj = spectrum[-2]
    modes = [(mu, _apply(p, extract(0, 1))) for mu, p in spectrum[:-2]]
    integral = _quadratic_integral(masses, bits, rate, modes)
    return _apply(proj, extract(1, 1)), _apply(proj, _add(extract(0, 2), integral))


def minor(masses, heights, bits=192, *, reverse=False):
    """Enclose the real determinant on the first complex component."""
    b, c = coefficients(masses, heights, bits, reverse=reverse)
    return (b[0].conjugate() * c[0]).imag


def _sextic(masses, bits, reverse):
    # Homogeneous coefficients at heights (1,z), in ascending z degree.
    nodes = range(-3, 4)
    out = [Interval(0, bits) for _ in nodes]
    for j in nodes:
        value = minor(masses, (1, j), bits, reverse=reverse)
        basis = [1]
        for k in nodes:
            if j != k:
                value = value / (j - k)
                basis = [a - k * b for a, b in zip([0, *basis], [*basis, 0], strict=True)]
        out = [x + y * value for x, y in zip(out, basis, strict=True)]
    return out


def resultant(masses=(1, 2, 3), bits=256):
    """Bound the determinant for the two binary sextics in note 174.

    See note 174 for the conjugation argument on rational masses.
    """
    rows = []
    zero = Interval(0, bits)
    for reverse in (False, True):
        poly = _sextic(masses, bits, reverse)
        for j in range(6):
            rows.append([zero] * j + poly + [zero] * (5 - j))
    det = Interval(1, bits)
    for j in range(12):
        pivot = max(range(j, 12), key=lambda k: max(rows[k][j].lo, -rows[k][j].hi))
        if j != pivot:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = -det
        p = rows[j][j]
        if p.lo <= 0 <= p.hi:
            return None
        det = det * p
        for k in range(j + 1, 12):
            factor = rows[k][j] / p
            for i in range(j + 1, 12):
                rows[k][i] -= factor * rows[j][i]
    return det
