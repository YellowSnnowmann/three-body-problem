"""Test the signed motion obtained by flipping all independent gap roots.

The polynomial defect estimate, continuation to infinity and interpretation
of the velocity tests are hand joins in note 47. The integer bounds here
concern the signed equation only. I read the start generator and the
sample checks in any_start_map, b_match_level and b_level_radicals.
Only the choice of the original fractions uses floats.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

import any_start_map
import b_match_level
from b_level_radicals import rank

# The three cyclic relative vectors. Edge i is opposite body i.
EDGES = ((1, 2), (2, 0), (0, 1))
UNIT = 1 << 112


def _ceil(a, b):
    return -(-a // b)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _length(a):
    return isqrt(_dot(a, a))


def _cross(a, b):
    return tuple(a[i] * b[j] - a[j] * b[i] for i, j in EDGES)


def _edges(rows):
    return tuple(tuple(x - y for x, y in zip(rows[i], rows[j], strict=True)) for i, j in EDGES)


def _fixed(rows):
    return tuple(tuple(UNIT * x // 1 for x in row) for row in rows)


@dataclass(frozen=True)
class _State:
    """Relative positions and velocities with uniform Euclidean errors in units 1/UNIT."""

    x: tuple
    v: tuple
    ex: int
    ev: int


def _tail(a, b, order):
    """Bound a product beyond order by absolute coefficient sums."""
    # Both lists have at least order + 1 entries.
    right = sum(b[order + 1 :])
    total = 0
    for i, x in enumerate(a):
        if 1 <= i <= order + 1:
            right += b[order + 1 - i]
        total += x * right
    return total


def _force_error(x, q, c, n):
    """Lower polynomial radius in units 1/UNIT and force defect in units 1/UNIT²."""
    # x and c have indices 0..n+2 and 0..n. q holds 0..n of x.x.
    a = [_length(row) + 1 for row in x]
    delta = sum(a[1:])
    r, upper = a[0] - 1 - delta, a[0] + delta
    if r <= 0:
        raise ArithmeticError("no lower bound on radius")
    # In 2q c' + 3q' c, each product q_i c_j has factor 3i+2j.
    # For i+j <= n the recursion rounds down by less than one.
    b = [abs(y) for y in c]
    rem = _tail([abs(y) for y in q], b, n) + _tail(a, a, n) * sum(b)
    residual = n * (n + 1) * q[0] + (8 * n + 12) * rem
    err = _ceil(2 * a[0] ** 3 + upper * residual, 2 * r**3)
    return r, upper * err + _tail(a, b, n)


def _step(state, m, n, h, signs, *, floor=0):
    """Construct and check one polynomial on t = h s for 0 <= s <= 1."""
    if h <= 0:
        raise ArithmeticError("time step below resolution")
    d = len(state.x[0])
    num, den = h.numerator, h.denominator
    x = [[z, tuple(w * num // den for w in v)] for z, v in zip(state.x, state.v, strict=True)]
    qs, cs = [[] for _ in EDGES], [[] for _ in EDGES]
    for k in range(n + 1):
        f = []
        for p, q, c, sign in zip(x, qs, cs, signs, strict=True):
            q.append(sum(_dot(p[i], p[k - i]) for i in range(k + 1)))
            if k:
                t = sum((2 * k + i) * q[i] * c[k - i] for i in range(1, k + 1))
                c.append(-t // (2 * k * q[0]))
            else:
                c.append(isqrt(UNIT**8 // q[0] ** 3))
            f.append(tuple(sign * sum(p[i][j] * c[k - i] for i in range(k + 1)) for j in range(d)))
        total = tuple(map(sum, zip(*f, strict=True)))
        factor = den**2 * UNIT * (k + 1) * (k + 2)
        for p, force, mass in zip(x, f, m, strict=True):
            u, w = mass.numerator, mass.denominator
            p.append(
                tuple((w * force[j] - u * total[j]) * num**2 // (w * factor) for j in range(d))
            )

    bounds = [_force_error(p, q, c, n) for p, q, c in zip(x, qs, cs, strict=True)]
    r = min(t[0] for t in bounds)
    defect = max(t[1] for t in bounds)
    # A_i = f_i - m_i sum f. Absolute row sums are at most two.
    defect = _ceil(2 * defect * num**2, UNIT * den**2)
    defect += 2 * (n + 1) * (n + 2) * (n + 3) // 3
    # Tube of radius r/10 around the polynomial.
    lip = F(4 * num**2 * (10 * UNIT) ** 3, den**2 * (9 * r) ** 3)
    ev = _ceil(num * state.ev, den) + 2
    if lip >= 2:
        raise ArithmeticError("step too long")
    ex = _ceil(2 * (state.ex + ev) + defect, 2 - lip)
    if 10 * ex >= r:
        raise ArithmeticError("left the tube")
    if r - ex <= floor * UNIT:
        raise ArithmeticError("distance floor not certified")
    ev = _ceil((ev + defect + lip * ex) * den, num) + 2
    pos = tuple(tuple(map(sum, zip(*p, strict=True))) for p in x)
    vel = tuple(
        tuple(sum(k * y for k, y in enumerate(row)) * den // num for row in zip(*p, strict=True))
        for p in x
    )
    return _State(pos, vel, ex, ev)


def _size(state):
    radii = [_length(p) for p in state.x]
    r = min(radii)
    times = [F(a, _length(v) + 1) for a, v in zip(radii, state.v, strict=True)]
    return min(*times, F(isqrt(r**3 // UNIT), UNIT)) / 7


def _infinity(state):
    """Uniform velocity error to infinity in units 1/UNIT, or None."""
    r = min(_length(x) for x in state.x) - state.ex
    if r <= 0:
        return None
    speeds = []
    for x, v in zip(state.x, state.v, strict=True):
        upper = _length(x) + 1 + state.ex
        speeds.append((_dot(x, v) - state.ex * (_length(v) + 1)) // upper - state.ev)
    s = min(speeds)
    if s <= 0 or r * s**2 <= 8 * UNIT**3:
        return None
    return state.ev + _ceil(4 * UNIT**3, r * s)


def _good(v, err, spin):
    """Require scalene, noncollinear velocities and in space a non-normal spin."""
    lengths = [_length(a) for a in v]
    if any(abs(x - y) <= 2 * err + 1 for x, y in combinations(lengths, 2)):
        return False
    area = max(
        abs(v[0][i] * v[1][j] - v[0][j] * v[1][i]) for i, j in combinations(range(len(v[0])), 2)
    )
    if area <= err * (sum(lengths[:2]) + 2 + err):
        return False
    return spin is None or any(_dot(a, spin) ** 2 > _dot(spin, spin) * err**2 for a in v)


@dataclass(frozen=True)
class VelocityBound:
    """Euclidean balls for the limiting relative velocities in EDGES order."""

    centres: tuple
    radius: F
    signs: tuple
    steps: int


def certify(rows, *, order=22, steps=200):
    """Return a signed scattering certificate or None if the test times out.

    Each irrational distance must have an independent square class. Its
    pair repels. Pairs with rational distances still attract. An unchecked
    integration step raises ArithmeticError.
    """
    if type(order) is not int or order < 0 or type(steps) is not int or steps < 0:
        raise ValueError("expected a nonnegative integer order and step budget")
    if len(rows) != 3:
        raise ValueError("expected three bodies")
    m, p, u = zip(*rows, strict=True)
    if any(type(y) not in (int, F) for a, b, c in rows for y in (a, *b, *c)):
        raise TypeError("use integers or fractions")
    if sum(m) != 1 or min(m) <= 0:
        raise ValueError("expected positive masses adding to one")
    if {len(y) for y in (*p, *u)} not in ({2}, {3}):
        raise ValueError("expected two or three dimensions")
    x, v = _edges(p), _edges(u)
    squares = [_dot(z, z) for z in x]
    if min(squares) <= 0:
        raise ValueError("initial collision")
    if squares[0] * squares[1] <= _dot(x[0], x[1]) ** 2:
        raise ValueError("collinear initial positions")
    signs = [1 if rank([d]) else -1 for d in squares]
    if rank(squares) != signs.count(1):
        raise ValueError("dependent irrational distance classes")
    spin = None
    if len(p[0]) == 3:
        w = [m[i] * m[j] for i, j in EDGES]
        spin = tuple(_dot(w, z) for z in zip(*map(_cross, x, v), strict=True))
    state = _State(_fixed(x), _fixed(v), 2, 2)
    for i in range(steps + 1):
        err = _infinity(state)
        if err is not None and _good(state.v, err, spin):
            centres = tuple(tuple(F(z, UNIT) for z in a) for a in state.v)
            return VelocityBound(centres, F(err, UNIT), tuple(signs), i)
        if i < steps:
            state = _step(state, m, order, _size(state), signs)
    return None


def audit():
    """Require the velocity test to pass on every draw of note 45."""
    results = {}
    for number in b_match_level.scan():
        bound = certify(any_start_map.draw("litmas", number))
        if bound is None:
            raise ArithmeticError(f"no velocity certificate on draw {number}")
        results[number] = bound
    return results


if __name__ == "__main__":
    results = audit()
    print("Draws certified", len(results))
    print("With at least one attraction", [n for n, b in results.items() if -1 in b.signs])
    print("Maximum (steps, draw)", max((b.steps, n) for n, b in results.items()))
