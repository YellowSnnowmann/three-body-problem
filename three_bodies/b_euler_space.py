"""An exact sufficient local test in space, note 66.

I read b_euler_exit and the branch checks in b_branch_box. The second order
comparison, nonvanishing argument, orbit enclosure and scaling are hand
joins in notes 65 and 66. The solver boxes are replayed separately.
"""

from fractions import Fraction as F

from b_euler_exit import GAP, MODE, _cubic, _modes, _vectors, branch_box

BETA = F(10133399396, 2613876075)


def spatial_box(sign):
    """Thicken the planar branch box in all three directions."""
    if sign not in (-1, 1):
        raise ValueError("branch sign required")
    radius = F(1, 10**32)
    boxes = branch_box(F(sign, 10**24), radius)
    return tuple([(*row, (-radius, radius)) for row in box] for box in boxes)


def _product(*factors):
    """Multiply modulo the growing quartic, in ascending coefficient order."""
    d = MODE
    out = [1]
    for factor in factors:
        new = [0] * (len(out) + len(factor) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(factor):
                new[i + j] += a * b
        while len(new) > 4:
            last = new.pop()
            new[-2] += (d - 2) * last
            new[-4] += (d - 1) * (1 + 2 * d) * last
        out = new
    return out + [0] * (4 - len(out))


def _corrected(horizontal, vertical):
    """Numerator including the Laplace transform of the vertical forcing."""
    d = MODE
    x, y, p, q = horizontal
    a, b, z, u = vertical
    linear = ((d - 1) * (p - 2 * y), (3 + d) * x + 2 * q, p, x)
    l1 = ((d - 1) ** 2, 0, 2 * (d + 1), 0, 1)
    l2 = (0, 4 * d, 0, 1)
    cross = ((d - 1) * (a * u - b * z), (d + 1) * a * z + 2 * b * u, a * u + b * z, a * z)
    square = (2 * d * z**2 + 2 * u**2, 2 * z * u, z**2)
    weight = (d - 1, 0, 1)
    return tuple(
        r + 3 * d * s + 3 * BETA / 2 * t
        for r, s, t in zip(
            _product(linear, l1, l2),
            _product(weight, cross, l2),
            _product(weight, square, l1),
            strict=True,
        )
    )


def _vertical(rows):
    _, w = _vectors()
    g = w[1] - w[0]
    out = []
    for index, scale in ((1, 484), (2, F(1, 22))):
        a, b, c = (row[index][2] * scale for row in rows)
        shape = (c - b - GAP * (b - a)) / (1 - GAP * g)
        out.append((b - a - g * shape, shape))
    return tuple(x for col in zip(*out, strict=True) for x in col)


def classify(rows):
    """Decide near the spatial Euler start at floor 1/1000 or return None."""
    if any(len(z) != 3 for _, r, v in rows for z in (r, v)):
        raise ValueError("spatial data required")
    if any(type(z[2]) not in (F, int) for _, r, v in rows for z in (r, v)):
        raise TypeError("exact rationals required")
    u, w = _modes([(m, r[:2], v[:2]) for m, r, v in rows])
    vertical = _vertical(rows)
    size = max(map(abs, (*u, *w, *vertical)))
    if size > F(1, 10**46):
        return None
    if not any((*w, *vertical[2:])):
        return "stay"
    coeff = _corrected(w, vertical)
    if not any(coeff):
        return None
    sign, lower = _cubic(coeff)
    lower /= 20000
    h = max(1, lower.denominator.bit_length() - lower.numerator.bit_length() + 2)
    b = 1000 * (1 + h) * size
    c = 1000 * max(map(abs, w)) + 10**7 * (4 + h) * b**2
    if b > F(1, 10**42) or b * h**2 > F(1, 10**25):
        return None
    if b * c + b**3 > lower / 10**30:
        return None
    return "escape" if sign > 0 else "hit"
