"""A Krawczyk test for a periodic orbit of the return map P of start B2's family.

**What it is for.** Leaf B of [`the_end_state`](the_end_state.totum.py) needs, for a start that
stays for ever, a wall that the motion cannot cross. [Note 11](notes/11-fixed-points-for-leaf-b.md)
says that the walls come from a KAM curve round an elliptic periodic orbit of P. This is the
first step of that: a proof that the orbit is there, that it is the only one in a box, what its
period is, and that it is elliptic.

**The map.** `P` is the return map of `kam_b2_taylor`, the plane map of B2's mirror family from
"the pair is nearest" to the next such moment, in the numbers (x, Y). Here one disc of
`kam_b2_taylor.disc` stands for it: two Taylor models, `x'` and `Y'`, each a polynomial in
`xi = (z - centre) / radius` and a bound `e` on what the polynomial leaves out, for every complex
start of the disc at once. Everything here is on whole numbers and fractions. The only floats of
the programs behind it are guesses (`kam_b2_taylor` says where) and each is checked.

**The test.** For `g(z) = P^q(z) - z` and a real box X with centre c, take any matrix Y and

    K(X) = c - Y g(c) + (I - Y Jg(X)) (X - c),

where Jg(X) holds the derivative of g at every point of X. The map `N(z) = z - Y g(z)` has a zero
of g exactly where it has a fixed point, and on X its slope is at most `kappa = |I - Y Jg(X)|`
in the max norm. So when `kappa < 1` and K(X) lies inside X, N maps X into itself and shrinks
distances: Banach's contraction mapping theorem (in Lean, `ContractingWith.fixedPoint`) gives
one fixed point of N in X, and it is the one zero of g there. Y is only a guess at the inverse of
the middle of Jg, so it need not be exact: a bad Y only makes the test refuse.

**What it proves, and what that rests on.**

1. Exactly one point of X comes back to itself after `q` returns, if the test passes.
2. Its period is exactly `q`, if the enclosure of the point is disjoint from its images after
   each smaller number of returns that divides `q`.
3. At the orbit, the eigenvalues of DP^q are not real (`tr^2 < 4 det`), so the orbit is elliptic,
   and `|tr/2 - c|` is above 0 for the cosines `c` of the turns 0, 1/2, 1/3, 1/4 (2/3 and 3/4 have
   the cosines of 1/3 and 1/4), so there is no resonance of order 4 or less. `det` is enclosed,
   and is not shown to be 1. P keeps area, which makes it 1, but that is not shown here.

It rests on: the disc (`kam_b2_taylor.disc`, with its checks that the moment found is the next
nearest, and the series of its motion), the Cauchy bound on the rest of a model, and the
arithmetic of this file. P is bounded on the disc and not computed at a point more exactly than
the disc allows: a box of radius r has its image held by a box at most the width of the model's
rest plus the polynomial's range over it, which is why only boxes inside a quarter of the disc
(for the derivative) are asked about.

**What it does not prove.** That the start of Leaf B is inside a wall. For that, a KAM theorem
(a twist theorem, with the constants of its proof checked) has to be applied round the orbit;
the twist is only measured here, and the theorem is not checked. See note 11.

It is research: CI does not run it. Its tests are in `test_kam_b2_krawczyk.py` beside it:

    uv run pytest three_bodies/test_kam_b2_krawczyk.py
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

import kam_b2_fence as fence
import kam_b2_taylor as tm

Box = tuple["Iv", "Iv"]


class Refused(ValueError):
    """The test could not show what was asked, and says why."""


@dataclass(frozen=True)
class Iv:
    """A closed interval of fractions."""

    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        """An interval is not empty."""
        if self.lo > self.hi:
            raise ValueError("an empty interval")

    def __add__(self, other: Iv) -> Iv:
        """Sum."""
        return Iv(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other: Iv) -> Iv:
        """Difference."""
        return Iv(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other: Iv) -> Iv:
        """Product, from the four corners."""
        p = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Iv(min(p), max(p))

    def scaled(self, q: Fraction) -> Iv:
        """Times a fraction."""
        a, b = self.lo * q, self.hi * q
        return Iv(min(a, b), max(a, b))

    def mag(self) -> Fraction:
        """The largest |x| of the interval."""
        return max(abs(self.lo), abs(self.hi))

    def mid(self) -> Fraction:
        """The middle."""
        return (self.lo + self.hi) / 2

    def meets(self, other: Iv) -> bool:
        """Whether the two share a point."""
        return self.lo <= other.hi and other.lo <= self.hi

    def inside(self, other: Iv) -> bool:
        """Whether this lies strictly inside the other."""
        return other.lo < self.lo and self.hi < other.hi

    def contains(self, x: Fraction) -> bool:
        """Whether x is in it."""
        return self.lo <= x <= self.hi

    def hull(self, other: Iv) -> Iv:
        """The smallest interval that holds both."""
        return Iv(min(self.lo, other.lo), max(self.hi, other.hi))


def point(x: Fraction) -> Iv:
    """The interval of one point."""
    return Iv(x, x)


def _pow(x: Iv, n: int) -> Iv:
    """x^n of an interval, exact for even powers across 0."""
    if n == 0:
        return point(Fraction(1))
    if n % 2 == 0 and x.lo < 0 < x.hi:
        return Iv(Fraction(0), x.mag() ** n)
    a, b = x.lo**n, x.hi**n
    return Iv(min(a, b), max(a, b))


Matrix = list[list[Iv]]


def _mat_mul(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][0] * b[0][j] + a[i][1] * b[1][j] for j in range(2)] for i in range(2)]


def _identity() -> Matrix:
    one, zero = point(Fraction(1)), point(Fraction(0))
    return [[one, zero], [zero, one]]


def _inverse_of_middle(m: Matrix) -> list[list[Fraction]]:
    """The inverse of the middle of a matrix, rounded to 2^-60. Any matrix is allowed as Y."""
    a, b, c, d = m[0][0].mid(), m[0][1].mid(), m[1][0].mid(), m[1][1].mid()
    det = a * d - b * c
    if det == 0:
        raise Refused("the middle of the slope is singular, so there is no Y to try")
    rows = [[d / det, -b / det], [-c / det, a / det]]
    unit = 1 << 60
    return [[Fraction(round(x * unit), unit) for x in row] for row in rows]


@dataclass(frozen=True)
class Return:
    """One disc of `kam_b2_taylor`, as the map P on the real box that it covers.

    `x` and `y` are the models of the return in x and Y. Each point of the real box
    |z - centre| <= radius is a real start of the disc.
    """

    centre: tuple[Fraction, Fraction]
    radius: Fraction
    x: tm.Model
    y: tm.Model

    @staticmethod
    def of(disc: tm.Disc) -> Return:
        """The map of a disc, with its etas folded into the rests."""
        return Return(disc.centre, disc.radius, disc.x.folded(), disc.y.folded())

    def _xi(self, box: Box) -> tuple[Iv, Iv]:
        out = []
        for z, c in zip(box, self.centre, strict=True):
            out.append(Iv((z.lo - c) / self.radius, (z.hi - c) / self.radius))
        xi = (out[0], out[1])
        if any(v.mag() > 1 for v in xi):
            raise Refused("the box is not inside the disc that bounds the return")
        return xi

    def _value(self, m: tm.Model, xi: tuple[Iv, Iv]) -> Iv:
        total = Iv(Fraction(0), Fraction(0))
        for c, (i, j, _) in zip(m.c, m.s.powers, strict=True):
            if c:
                total = total + (_pow(xi[0], i) * _pow(xi[1], j)).scaled(Fraction(c, tm.ONE))
        e = Fraction(m.e, tm.ONE)
        return total + Iv(-e, e)

    def image(self, box: Box) -> Box:
        """A box that holds P(z) for every real z of the box."""
        xi = self._xi(box)
        return (self._value(self.x, xi), self._value(self.y, xi))

    def jacobian(self, box: Box) -> Matrix:
        """Intervals that hold DP(z) for every real z of the box, which must lie within |xi| < 1.

        The derivative of the polynomial by its terms, and of the rest by Cauchy: a function of
        size e on the unit polydisc has a derivative at most e / (1 - inner) where |xi| <= inner.
        """
        xi = self._xi(box)
        inner = max(v.mag() for v in xi)
        if inner >= 1:
            raise Refused("the box reaches the edge of the disc, where Cauchy gives no bound")
        rows = []
        for m in (self.x, self.y):
            rest = Fraction(m.e, tm.ONE) / (1 - inner) / self.radius
            row = []
            for which in (0, 1):
                total = Iv(Fraction(0), Fraction(0))
                for c, (i, j, _) in zip(m.c, m.s.powers, strict=True):
                    n = (i, j)[which]
                    if c and n:
                        powers = (i - 1, j) if which == 0 else (i, j - 1)
                        term = _pow(xi[0], powers[0]) * _pow(xi[1], powers[1])
                        total = total + term.scaled(Fraction(c * n, tm.ONE) / self.radius)
                row.append(total + Iv(-rest, rest))
            rows.append(row)
        return rows


@dataclass(frozen=True)
class Orbit:
    """What the test shows about one periodic orbit."""

    period: int
    inside: Box
    kappa: Fraction
    trace: Iv
    det: Iv
    cos_gap: Fraction


def _hull_box(a: Box, b: Box) -> Box:
    return (a[0].hull(b[0]), a[1].hull(b[1]))


def _iterates(p: Return, box: Box, q: int) -> list[Box]:
    """Boxes Z_0 .. Z_q with P^k(box) in Z_k."""
    out = [box]
    for _ in range(q):
        out.append(p.image(out[-1]))
    return out


def _monodromy(p: Return, boxes: list[Box], q: int) -> Matrix:
    m = _identity()
    for k in range(q):
        m = _mat_mul(p.jacobian(boxes[k]), m)
    return m


def krawczyk(p: Return, box: Box, q: int) -> tuple[Box, Fraction]:
    """Show that P^q has exactly one fixed point in the box, or refuse.

    Returns K(X), which holds the point, and kappa, the slope of N in the max norm.
    """
    if q < 1:
        raise Refused("a period is at least 1")
    c = (box[0].mid(), box[1].mid())
    offset = (box[0] - point(c[0]), box[1] - point(c[1]))
    at_c = _iterates(p, (point(c[0]), point(c[1])), q)[-1]
    g_c = (at_c[0] - point(c[0]), at_c[1] - point(c[1]))
    zs = _iterates(p, box, q)
    m = _monodromy(p, zs, q)
    jg = [[m[0][0] - point(Fraction(1)), m[0][1]], [m[1][0], m[1][1] - point(Fraction(1))]]
    y = _inverse_of_middle(jg)
    yy = [[point(y[i][j]) for j in range(2)] for i in range(2)]
    slope = [
        [
            (point(Fraction(int(i == j))) - (yy[i][0] * jg[0][j] + yy[i][1] * jg[1][j]))
            for j in range(2)
        ]
        for i in range(2)
    ]
    kappa = max(sum((s.mag() for s in row), Fraction(0)) for row in slope)
    if kappa >= 1:
        raise Refused(f"the slope of N is {float(kappa):.3g} in the max norm, not below 1")
    k_box = []
    for i in range(2):
        step = point(c[i]) - (yy[i][0] * g_c[0] + yy[i][1] * g_c[1])
        k_box.append(step + slope[i][0] * offset[0] + slope[i][1] * offset[1])
    for i in range(2):
        if not k_box[i].inside(box[i]):
            raise Refused(f"N does not map the box into itself in coordinate {i}")
    return (k_box[0], k_box[1]), kappa


def prove_orbit(p: Return, box: Box, q: int) -> Orbit:
    """Show that the box holds exactly one point of period exactly q, and that it is elliptic."""
    found, kappa = krawczyk(p, box, q)
    for d in range(1, q):
        if q % d:
            continue
        back = _iterates(p, found, d)[-1]
        if back[0].meets(found[0]) and back[1].meets(found[1]):
            raise Refused(f"the point may return after {d} returns: its period is not {q}")
    zs = _iterates(p, found, q)
    m = _monodromy(p, zs, q)
    trace = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    four_det_less_square = det.scaled(Fraction(4)) - trace * trace
    if four_det_less_square.lo <= 0:
        raise Refused("the eigenvalues of the orbit may be real: it is not shown to be elliptic")
    # The turn t has cos(2 pi t) = tr / (2 sqrt(det)); for t = 0, 1/2, 1/3, 1/4 (2/3 and 3/4 give
    # the same cosines as 1/3 and 1/4) that is 1, -1, -1/2, 0. With det within 1 +- d, sqrt(det)
    # is too, so tr / 2 must be more than d away from each of them (and |c| <= 1, so d is enough).
    gap = None
    spread = det.mag() - 1
    spread = max(spread, 1 - det.lo)
    for resonant in (Fraction(1), Fraction(-1), Fraction(-1, 2), Fraction(0)):
        half = Iv(trace.lo / 2, trace.hi / 2)
        distance = max(resonant - half.hi, half.lo - resonant, Fraction(0)) - spread
        gap = distance if gap is None else min(gap, distance)
        if distance <= 0:
            raise Refused("the turn of the orbit may be a rational with denominator 1 to 4")
    assert gap is not None
    return Orbit(q, found, kappa, trace, det, gap)


# --- The disc that stands for P near the middle of B2's family. ---

RADIUS = Fraction(1, 20)
DEGREE, ETA_DEGREE = 8, 4
SETTING = tm.Setting(fence.ENERGY, fence.SCALE, 24, Fraction(1, 5))


def middle_return() -> Return:
    """P on the real box of radius 1/20 round the middle (x, Y) = (0, 0); about 15 seconds.

    At the middle y = 0, so the motion is the pair on its ellipse with the third at rest, whatever
    the energy: (0, 0) is a fixed point of P. The test below does not use that: it finds the point
    from the disc alone.
    """
    centre = (Fraction(0), Fraction(0))
    until = tm.return_time(centre, SETTING)
    disc = tm.disc(centre, RADIUS, SETTING, DEGREE, ETA_DEGREE, until, tm.rotation())
    return Return.of(disc)


def main() -> None:
    """Prove the elliptic fixed point of the middle in a box of radius 1/100, and print it."""
    p = middle_return()
    r = Fraction(1, 100)
    orbit = prove_orbit(p, (Iv(-r, r), Iv(-r, r)), 1)
    print(f"one orbit of period 1 in the box of radius {r}; kappa < {float(orbit.kappa):.4f}")
    print(f"trace in [{float(orbit.trace.lo):.6f}, {float(orbit.trace.hi):.6f}]")
    print(f"det in [{float(orbit.det.lo):.6f}, {float(orbit.det.hi):.6f}]")
    print(f"tr/2 is at least {float(orbit.cos_gap):.4f} from the cosines of turns 0, 1/2, 1/3, 1/4")


if __name__ == "__main__":
    main()
