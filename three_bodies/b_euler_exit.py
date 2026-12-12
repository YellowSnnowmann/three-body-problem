"""Exact branch boxes for a rotating collinear solution, note 65.

I read the interval implementation in what_could_be_kept_map and the escape
test in b_departure. The eigenvector interpretation and the approach to
these boxes from a neighbourhood are proved by hand in the note.
"""

from fractions import Fraction as F

from what_could_be_kept_map import _Iv as Iv

MASSES = (F(1657, 2050), F(4193, 18450), F(1, 100))
GAP = F(1, 2)
MODE = F(60224, 27675)


def growth():
    """Positive real growth rate in a frame rotating at unit speed."""
    return ((MODE - 2 + Iv(9 * MODE**2 - 8 * MODE).root()) / 2).root()


def _vectors():
    a, b, c = MASSES
    x = (F(0), F(1), 1 + GAP)
    centre = sum(m * y for m, y in zip(MASSES, x, strict=True)) / sum(MASSES)
    w = (GAP / a, -(1 + GAP) / b, 1 / c)
    return tuple(y - centre for y in x), tuple(z / (w[2] - w[1]) for z in w)


def branch_box(amplitude=F(1, 10**24), radius=F(1, 10**40)):
    """Give interval positions and inertial velocities around the growing mode."""
    if any(type(z) not in (F, int) for z in (amplitude, radius)) or radius <= 0:
        raise ValueError("exact amplitude and positive rational radius required")
    x, w = _vectors()
    rate = growth()
    slope = -2 * rate / (rate.square() - 1 + MODE)
    pos, vel = [], []

    def bounds(z):
        return z.lo - radius, z.hi + radius

    for offset, weight in zip(x, w, strict=True):
        dx = Iv(amplitude * weight)
        dy = dx * slope
        pos.append((bounds(offset + dx), bounds(dy)))
        vel.append((bounds(rate * dx - dy), bounds(rate * dy + offset + dx)))
    return pos, vel


def _amplitude(w):
    """Return the sign and a positive lower bound for the growing coefficient."""
    x, y, p, q = w
    d = MODE
    coeff = ((d - 1) * (p - 2 * y), (3 + d) * x + 2 * q, p, x)
    if not any(coeff):
        raise ValueError("zero shape mode")
    sign, lower = _cubic(coeff)
    return sign, lower / 24


def _cubic(coeff):
    """Sign and magnitude lower bound at the growing root, for a nonzero cubic."""
    d = MODE
    lo, hi = F(3, 2), F(7, 4)
    lip = sum(j * 2 ** (j - 1) * abs(coeff[j]) for j in (1, 2, 3))
    while True:
        mid = (lo + hi) / 2
        value = sum(c * mid**j for j, c in enumerate(coeff))
        lower = abs(value) - lip * (hi - lo) / 2
        # Keep a relative bound even when the direction is close to exceptional.
        if lower > 0 and 2 * lower >= abs(value):
            return (1 if value > 0 else -1), lower
        if mid**4 + (2 - d) * mid**2 + (1 + 2 * d) * (1 - d) > 0:
            hi = mid
        else:
            lo = mid


def _modes(rows):
    if len(rows) != 3 or tuple(row[0] for row in rows) != MASSES:
        raise ValueError("ordered Euler masses required")
    if any(len(z) != 2 for _, r, v in rows for z in (r, v)):
        raise ValueError("planar data required")
    if any(type(z) not in (F, int) for m, r, v in rows for z in (m, *r, *v)):
        raise TypeError("exact rationals required")
    # Undo the 1/22² length scaling and convert to velocities in the rotating frame.
    states = []
    for _, (x, y), (p, q) in rows:
        x, y = 484 * x, 484 * y
        states.append((x, y, F(p) / 22 + y, F(q) / 22 - x))
    _, w = _vectors()
    slope = w[1] - w[0]
    common, shape = [], []
    for i, (a, b, c) in enumerate(zip(*states, strict=True)):
        value = ((c - b) - GAP * (b - a)) / (1 - GAP * slope)
        shape.append(value)
        common.append(b - a - slope * value - int(i == 0))
    return common, shape


def classify(rows):
    """Sufficient local test at floor 1/1000. Return None outside its scope.

    Uses the two branch certificates of note 65, which are replayed separately.
    A hit terminates the problem. No prediction is made after a hit.
    """
    common, shape = _modes(rows)
    w = max(map(abs, shape))
    size = max(w, *map(abs, common))
    if size > F(1, 10**46):
        return None
    if not w:
        return "stay"
    sign, lower = _amplitude(shape)
    # H bounds the time to the branch box, since exp(rate) > 2.
    h = max(1, lower.denominator.bit_length() - lower.numerator.bit_length() + 2)
    b, c = 1000 * (1 + h) * size, 1000 * w
    if b > F(1, 10**43) or 500000 * (6 * b * h**2 + b * c / lower) > F(1, 10**19):
        return None
    return "escape" if sign > 0 else "hit"
