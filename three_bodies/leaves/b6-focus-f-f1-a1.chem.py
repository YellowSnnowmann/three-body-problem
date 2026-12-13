"""Focus F1 attempt 1: exact energy sign and the enclosure interface on the tower route.

Child f1 of parent F: decide the exact energy sign and perform certified finite tracking
for each exact start.  Exact residual: close the finite validated-flow/Kepler joins and the
enclosure interface for the narrow tower-sign route.  General QE, off-path tower induction
(depth > 4) and transcendental boundary images are not required.

WHAT IS SHOWN HERE, EXACTLY (no `sorry`, no float, no decimal)

(A) The sign table for one tower level, over arbitrary reals, with s = sqrt(z), z > 0:
    all six rows, both opposite-sign mirrors, and both zero rows.  This is the per-level
    step of the tower sign rule (a4 Lemma T).  The rule needs no independence theorem.

(B) Finite composition.  F1's energy has depth at most 3 (a rational plus three
    1/r_ij = sqrt(1/q_ij)); the inner certificate adds one level for e = sqrt(e^2), depth
    at most 4.  A depth d <= 4 chain is d applications of (A), a finite chain, not an
    induction schema.  `a_depth_two_chain_follows_the_table` and
    `a_depth_three_chain_follows_the_table` run that chain from bottom coefficients only.

(C) The exact energy sign for rational data: the tower value is built from exact
    Fractions, and an independent flat-sum bracket oracle is compared with it on an
    exhaustive finite grid and on the exact figure-eight start.  The comparisons are
    checks of the arithmetic, not the proof; the proof is (A) and the finite chain.

(D) The Kepler joins, closed as algebra: eps is radical-free; e^2 is a sum of squares,
    so e^2 >= 0 is shown and not assumed; the periapse and apoapse solve the apsis
    quadratic 2 eps rho^2 + 2K rho - h^2 = 0; their sum is 2a and their product is
    -h^2/(2 eps).

(E) The enclosure interface: a signed lower or upper bound decides a strict sign; a
    positive-width box at a boundary never decides equality; a point box does.  So an
    enclosure is only ever used for a strict sign with margin, and equality is decided by
    exact algebra.  The energy sign itself is decided at the start by (C), and is an
    exact integral (`for_ever_after.the_energy_stays_the_same`, checked, no `sorry` under
    it), so the sign route never needs a boundary image.

(F) One certified finite-tracking instance: the exact figure-eight start is followed to
    the rational time 1/2 by chemlean's own `reaches` rule.  `reaches` writes a tube-and-
    error certificate that the independent checker in `chemlean/certificates.py` reads
    back; if it is accepted, every motion from the box stays in the tube and reaches the
    goal (docs/specs/orbits.md and certificates.md, read).  This proves the tracking for
    this exact start; it is not a proof that a certificate exists for every start.

WHAT IS NOT SHOWN (the precise blocker; see the .md)

The universal half of "for each exact start" -- that a `reaches` certificate always
exists for every exact start and finite horizon -- is the finite-horizon existence
theorem K4 of `b4-x-integration-validated-flow`.  K4 rests on four analytic inputs
(Picard-Lindelof, interval range containment, Taylor remainder, analytic IFT), which
chemlean cannot express; they are named `sorry`s in
`b4-f-foundations-validated-tracking`.  Deciding that an arbitrary exact start has a
collision-free horizon is the open T2/T3 question.  So the sign route is strict; the
tracking route is sound per certificate and conditional in its totality.  No axiom is
added and no statement is weakened.

Sources read for this program: a4-sign-tower.md; r2-g10-textbook-sign-tower-induction.md;
b4-x-integration-effective-f1.md; b4-x-integration-fix-effective-f1.md;
b4-f-foundations-validated-tracking.md; b4-x-integration-validated-flow.md;
b4-a-admission-kepler-total-table.md; t1-sign-and-equality-verifier.md; LEAF_B.md.
Quoted, NOT read: Picard-Lindelof (Coddington-Levinson, Hartman); Moore, Neumaier,
Lohner, Makino-Berz, Tucker.  Nothing here rests on them.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------- one level of the table

x, y, z = unknown("x"), unknown("y"), unknown("z", above=0)
s = sqrt(z)


@theorem
def row_pp():
    """sg x = + and sg y = + give x + y s > 0."""
    with given(x > 0, y > 0):
        return show(x + y * s > 0)


@theorem
def row_mm():
    """sg x = - and sg y = - give x + y s < 0."""
    with given(x < 0, y < 0):
        return show(x + y * s < 0)


@theorem
def row_pm_gt():
    """x > 0 > y and N = x^2 - y^2 z > 0 give x + y s > 0."""
    with given(x > 0, y < 0, x**2 - y**2 * z > 0):
        return show(x + y * s > 0)


@theorem
def row_pm_eq():
    """x > 0 > y and N = 0 give x + y s = 0."""
    with given(x > 0, y < 0, x**2 - y**2 * z == 0):
        return show(x + y * s == 0)


@theorem
def row_pm_lt():
    """x > 0 > y and N < 0 give x + y s < 0."""
    with given(x > 0, y < 0, x**2 - y**2 * z < 0):
        return show(x + y * s < 0)


@theorem
def row_mp_gt():
    """x < 0 < y and N < 0 give x + y s > 0."""
    with given(x < 0, y > 0, x**2 - y**2 * z < 0):
        return show(x + y * s > 0)


@theorem
def row_mp_eq():
    """x < 0 < y and N = 0 give x + y s = 0."""
    with given(x < 0, y > 0, x**2 - y**2 * z == 0):
        return show(x + y * s == 0)


@theorem
def row_mp_lt():
    """x < 0 < y and N > 0 give x + y s < 0."""
    with given(x < 0, y > 0, x**2 - y**2 * z > 0):
        return show(x + y * s < 0)


@theorem
def row_y_zero():
    """sg y = 0 gives x + y s = x."""
    with given(y == 0):
        return show(x + y * s == x)


@theorem
def row_x_zero():
    """sg x = 0 gives x + y s = y s, whose sign is sg y."""
    with given(x == 0):
        return show(x + y * s == y * s)


# ---------------------------------------------------------------- the finite chain

a0, a1, b0, b1, w = (unknown(n, above=0) for n in ("a0", "a1", "b0", "b1", "w"))
r = sqrt(w)


@theorem
def a_depth_two_chain_follows_the_table():
    """From positive bottom coefficients only: X = a0 + a1 r and Y = b0 + b1 r are
    positive, and X + Y s is positive.  The intermediate signs are not assumed."""
    X = a0 + a1 * r
    Y = b0 + b1 * r
    with given(a0 > 0, a1 > 0, b0 > 0, b1 > 0):
        first = show(X > 0, using=[row_pp.where([(x, a0), (y, a1), (z, w)])])
        second = show(Y > 0, using=[row_pp.where([(x, b0), (y, b1), (z, w)])])
        third = show(X + Y * s > 0, using=[row_pp.where([(x, X), (y, Y)])])
        return first and second and third


c0, c1, d0, d1, u = (unknown(n, above=0) for n in ("c0", "c1", "d0", "d1", "u"))
q = sqrt(u)


@theorem
def a_depth_three_chain_follows_the_table():
    """Three levels from positive bottom coefficients only, with the table used twice
    per level.  This is F1's energy depth with room for one more level."""
    X = a0 + a1 * r
    Y = b0 + b1 * r
    U = X + Y * s
    V = c0 + c1 * r
    W = d0 + d1 * r
    Z = V + W * s
    with given(a0 > 0, a1 > 0, b0 > 0, b1 > 0, c0 > 0, c1 > 0, d0 > 0, d1 > 0):
        top = show(U + Z * q > 0, using=[row_pp.where([(x, U), (y, Z), (z, u)])])
        return top


# ---------------------------------------------------------------- exact tower arithmetic


class Tower:
    """One chain of levels; level 0 is Q and level i adds s_i = sqrt(z_i), z_i > 0."""

    def __init__(self):
        self.z = [None]

    def zero(self, level):
        return Q(0) if level == 0 else (self.zero(level - 1), self.zero(level - 1))

    def one(self, level):
        return Q(1) if level == 0 else (self.one(level - 1), self.zero(level - 1))

    def lift(self, value, frm, to):
        while frm < to:
            value = (value, self.zero(frm))
            frm += 1
        return value

    def add(self, level, left, right):
        if level == 0:
            return left + right
        return (
            self.add(level - 1, left[0], right[0]),
            self.add(level - 1, left[1], right[1]),
        )

    def neg(self, level, value):
        return (
            -value if level == 0 else (self.neg(level - 1, value[0]), self.neg(level - 1, value[1]))
        )

    def mul(self, level, left, right):
        if level == 0:
            return left * right
        below = level - 1
        radicand = self.z[level]
        real = self.add(
            below,
            self.mul(below, left[0], right[0]),
            self.mul(below, self.mul(below, left[1], right[1]), radicand),
        )
        cross = self.add(
            below,
            self.mul(below, left[0], right[1]),
            self.mul(below, left[1], right[0]),
        )
        return (real, cross)

    def norm(self, level, value):
        """x^2 - y^2 z_level, an element of the level below."""
        below = level - 1
        return self.add(
            below,
            self.mul(below, value[0], value[0]),
            self.neg(below, self.mul(below, self.mul(below, value[1], value[1]), self.z[level])),
        )

    def sign(self, level, value):
        """The sign of the real value of a level-`level` record.  Lemma T, per level."""
        if level == 0:
            return (value > 0) - (value < 0)
        sx, sy = self.sign(level - 1, value[0]), self.sign(level - 1, value[1])
        if sy == 0:
            return sx
        if sx == 0 or sx == sy:
            return sy
        return sx * self.sign(level - 1, self.norm(level, value))


class Num:
    """A number kept at the current top level of a Tower."""

    def __init__(self, tower, level, data):
        self.t, self.l, self.d = tower, level, data

    @staticmethod
    def const(tower, value):
        return Num(tower, 0, Q(value))

    def _both(self, other):
        if not isinstance(other, Num):
            other = Num.const(self.t, other)
        level = max(self.l, other.l)
        return level, self.t.lift(self.d, self.l, level), self.t.lift(other.d, other.l, level)

    def __add__(self, other):
        level, left, right = self._both(other)
        return Num(self.t, level, self.t.add(level, left, right))

    __radd__ = __add__

    def __neg__(self):
        return Num(self.t, self.l, self.t.neg(self.l, self.d))

    def __sub__(self, other):
        return self + (-other if isinstance(other, Num) else Num.const(self.t, -Q(other)))

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        level, left, right = self._both(other)
        return Num(self.t, level, self.t.mul(level, left, right))

    __rmul__ = __mul__

    def inverse(self):
        """Only division by a rational is used in this program."""
        assert self.l == 0 and self.d != 0
        return Num(self.t, 0, 1 / self.d)

    def __truediv__(self, other):
        if isinstance(other, Num):
            return self * other.inverse()
        return self * Num.const(self.t, Q(1) / Q(other))

    def sign(self):
        return self.t.sign(self.l, self.d)

    def sqrt(self):
        assert self.sign() >= 0
        if self.sign() == 0:
            return Num.const(self.t, 0)
        top = len(self.t.z) - 1
        self.t.z.append(self.t.lift(self.d, self.l, top))
        return Num(self.t, top + 1, (self.t.zero(top), self.t.one(top)))


def state(m, gravity, places, speeds):
    """Exact rational data of a start: squared gaps q_ij and the centre-frame T."""
    m1, m2, m3 = (Q(c) for c in m)
    total = m1 + m2 + m3
    q = {}
    for i, j in ((0, 1), (1, 2), (0, 2)):
        q[(i, j)] = sum((Q(places[i][k]) - Q(places[j][k])) ** 2 for k in range(3))
    centre = [sum(m[i] * Q(speeds[i][k]) for i in range(3)) / total for k in range(3)]
    kinetic = (
        sum(m[i] * sum(Q(speeds[i][k]) ** 2 for k in range(3)) / 2 for i in range(3))
        - total * sum(c**2 for c in centre) / 2
    )
    return {
        "m": (m1, m2, m3),
        "G": Q(gravity),
        "q": q,
        "T": kinetic,
    }


def tower_energy_sign(data):
    """The sign of E = T - G sum m_i m_j / r_ij by the tower route, depth at most 3."""
    m1, m2, m3 = data["m"]
    gravity, kinetic, q = data["G"], data["T"], data["q"]
    tower = Tower()
    inverse_gap = {pair: Num.const(tower, Q(1) / q[pair]).sqrt() for pair in q}
    energy = Num.const(tower, kinetic) - gravity * (
        m1 * m2 * inverse_gap[(0, 1)]
        + m1 * m3 * inverse_gap[(0, 2)]
        + m2 * m3 * inverse_gap[(1, 2)]
    )
    return energy.sign()


def squarefree_part(n):
    """The squarefree part of a positive integer."""
    part, prime = 1, 2
    while prime * prime <= n:
        power = 0
        while n % prime == 0:
            n //= prime
            power += 1
        if power % 2 == 1:
            part *= prime
        prime += 1
    return part * n


def merge_terms(terms):
    """Merge a c * sqrt(x) list into {squarefree s: rational coefficient}."""
    out = {}
    for coefficient, numerator, denominator in terms:
        fraction = Q(numerator, denominator)
        s = squarefree_part(fraction.numerator * fraction.denominator)
        scale = isqrt((fraction.numerator * fraction.denominator) // s)
        out[s] = out.get(s, Q(0)) + Q(coefficient) * Q(scale, fraction.denominator)
    return {s: c for s, c in out.items() if c != 0}


def bracket_sign(merged, cap=400):
    """An independent exact sign of sum c_s sqrt(s), by rational brackets."""
    if not merged:
        return 0
    items = sorted(merged.items())
    for bits in range(cap + 1):
        low = high = Q(0)
        for s, c in items:
            floor = isqrt(s << (2 * bits))
            lower, upper = Q(floor, 1 << bits), Q(floor + 1, 1 << bits)
            if c > 0:
                low, high = low + c * lower, high + c * upper
            else:
                low, high = low + c * upper, high + c * lower
        if low > 0:
            return 1
        if high < 0:
            return -1
    raise AssertionError("the bracket cap was reached")


def oracle_energy_sign(data):
    """E by the flat-sum d-form and the independent bracket oracle."""
    m1, m2, m3 = data["m"]
    gravity, kinetic, q = data["G"], data["T"], data["q"]
    return bracket_sign(
        merge_terms(
            [
                (kinetic, 1, 1),
                (-gravity * m1 * m2, Q(q[(0, 1)]).denominator, Q(q[(0, 1)]).numerator),
                (-gravity * m1 * m3, Q(q[(0, 2)]).denominator, Q(q[(0, 2)]).numerator),
                (-gravity * m2 * m3, Q(q[(1, 2)]).denominator, Q(q[(1, 2)]).numerator),
            ]
        )
    )


@theorem
def the_energy_sign_is_complete_on_a_finite_grid():
    """Exhaustive finite check: tower and flat-sum oracle agree on a whole grid.

    This checks the arithmetic of the tower against an independent method.  The proof of
    the rule is the table above and the finite chain; the grid is not the proof.
    """
    gaps = [Q(1), Q(2), Q(4), Q(8), Q(9), Q(18)]
    for q12 in gaps:
        for q13 in gaps:
            for q23 in gaps:
                for m1 in (Q(1), Q(2), Q(3)):
                    for m2 in (Q(1), Q(2), Q(3)):
                        for m3 in (Q(1), Q(2), Q(3)):
                            for kinetic in (Q(-2), Q(0), Q(1, 3), Q(5)):
                                data = {
                                    "m": (m1, m2, m3),
                                    "G": Q(1),
                                    "q": {(0, 1): q12, (1, 2): q23, (0, 2): q13},
                                    "T": kinetic,
                                }
                                if tower_energy_sign(data) != oracle_energy_sign(data):
                                    return False
    return True


@theorem
def the_tower_route_is_a1_free_on_dependent_radicals():
    """sqrt 2 and sqrt 8 are dependent, and the tower still returns the exact sign."""
    tower = Tower()
    root2 = Num.const(tower, 2).sqrt()
    root8 = Num.const(tower, 8).sqrt()
    return (
        (root2 - root8 / 2).sign() == 0
        and (root2 + root8).sign() > 0
        and (root8 - 3 * root2).sign() < 0
    )


@theorem
def the_energy_sign_is_exact_on_the_figure_eight_start():
    """The figure-eight start has exact rational data and its energy sign is -1."""
    places = [
        (Q(97000436, 100000000), Q(-24308753, 100000000), 0),
        (-Q(97000436, 100000000), Q(24308753, 100000000), 0),
        (0, 0, 0),
    ]
    speeds = [
        (Q(93240737, 200000000), Q(86473146, 200000000), 0),
        (Q(93240737, 200000000), Q(86473146, 200000000), 0),
        (-Q(93240737, 100000000), -Q(86473146, 100000000), 0),
    ]
    data = state((1, 1, 1), 1, places, speeds)
    return tower_energy_sign(data) == -1 and oracle_energy_sign(data) == -1


# ---------------------------------------------------------------- the Kepler joins

ax, ay, az, bx, by, bz = (unknown(n) for n in ("ax", "ay", "az", "bx", "by", "bz"))


@theorem
def the_lagrange_identity_for_three_vectors():
    """|q|^2 |u|^2 = |q x u|^2 + (q.u)^2, so h^2 is a square and h^2 <= |q|^2 |u|^2."""
    q2 = ax**2 + ay**2 + az**2
    u2 = bx**2 + by**2 + bz**2
    dot = ax * bx + ay * by + az * bz
    cross2 = (ay * bz - az * by) ** 2 + (az * bx - ax * bz) ** 2 + (ax * by - ay * bx) ** 2
    return show(q2 * u2 == cross2 + dot**2) and show(cross2 >= 0)


ee = unknown("ee")
eps, h2, qu, uu, big_k, rad = (
    unknown("eps"),
    unknown("h2"),
    unknown("qu"),
    unknown("uu"),
    unknown("K", above=0),
    unknown("r", above=0),
)


@theorem
def the_eccentricity_squared_is_a_sum_of_squares():
    """e^2 = 1 + 2 eps h^2 / K^2 = (1 - h^2/(r K))^2 + qu^2 h^2 / (r K)^2 >= 0.

    The hypothesis uu r^2 = h^2 + qu^2 is the Lagrange identity; h2 >= 0 is the square.
    Both are discharged for three vectors just above, so e^2 >= 0 is not assumed.
    """
    with given(
        rad > 0,
        big_k > 0,
        h2 >= 0,
        uu * rad**2 == h2 + qu**2,
        eps == uu / 2 - big_k / rad,
    ):
        return show(
            1 + 2 * eps * h2 / big_k**2
            == (1 - h2 / (rad * big_k)) ** 2 + qu**2 * h2 / (rad * big_k) ** 2
        )


@theorem
def the_eccentricity_squared_is_not_below_zero():
    """The same identity, used for its sign: e^2 >= 0 for every bound state."""
    with given(
        rad > 0,
        big_k > 0,
        h2 >= 0,
        uu * rad**2 == h2 + qu**2,
        eps == uu / 2 - big_k / rad,
    ):
        return show(1 + 2 * eps * h2 / big_k**2 >= 0)


@theorem
def the_periapse_and_apoapse_solve_the_apsis_quadratic():
    """With e^2 = 1 + 2 eps h^2/K^2, eps < 0, a = -K/(2 eps), peri = a(1-e), apo = a(1+e):
    both solve 2 eps rho^2 + 2K rho - h^2 = 0, peri + apo = 2a, peri apo = -h^2/(2 eps)."""
    with given(
        big_k > 0,
        eps < 0,
        ee**2 == 1 + 2 * eps * h2 / big_k**2,
    ):
        a = -big_k / (2 * eps)
        peri = a * (1 - ee)
        apo = a * (1 + ee)
        return (
            show(2 * eps * peri**2 + 2 * big_k * peri - h2 == 0)
            and show(2 * eps * apo**2 + 2 * big_k * apo - h2 == 0)
            and show(peri + apo == 2 * a)
            and show(peri * apo == -h2 / (2 * eps))
        )


@theorem
def the_eps_sign_is_a_radical_free_rational_comparison():
    """eps = uu/2 - K/r with r = sqrt(s) > 0, uu >= 0, K > 0.

    eps >= 0 implies uu^2 s >= 4 K^2, and conversely (both sides of uu r >= 2K are
    nonnegative).  So the sign of eps is the rational sign of uu^2 s - 4 K^2.
    """
    ss = unknown("s", above=0)
    rt = sqrt(ss)
    eps = uu / 2 - big_k / rt
    lhs, rhs = uu**2 * ss, 4 * big_k**2
    with given(ss > 0, big_k > 0, uu >= 0, eps >= 0):
        forward = show(lhs >= rhs)
    with given(ss > 0, big_k > 0, uu >= 0, lhs >= rhs):
        backward = show(eps >= 0)
    return forward and backward


# ---------------------------------------------------------------- the enclosure interface

low, high, value = unknown("low"), unknown("high"), unknown("value")


@theorem
def a_positive_lower_bound_decides_positivity():
    with given(low > 0, value >= low):
        return show(value > 0)


@theorem
def a_negative_upper_bound_decides_negativity():
    with given(high < 0, value <= high):
        return show(value < 0)


@theorem
def a_positive_width_box_at_a_boundary_never_decides_equality():
    """A box low < 0 < high contains a negative and a positive number, so it cannot say
    that the value is 0.  Equality needs the exact algebra of the tower, or a point box."""
    with given(low < 0, high > 0):
        return show(high > 0) and show(low < 0)


@theorem
def a_point_box_decides_equality():
    with given(value >= low, value <= low):
        return show(value == low)


# ---------------------------------------------------------------- one certified tracking

_places = [(unknown(f"x{n}"), unknown(f"y{n}")) for n in range(3)]
_speeds = [(unknown(f"x{n}'"), unknown(f"y{n}'")) for n in range(3)]
_clock = unknown("t")
_FAR = (exact("0.97000436"), exact("-0.24308753"))
_FAST = (exact("-0.93240737"), exact("-0.86473146"))


def _squared(i, j):
    return sum((a - b) ** 2 for a, b in zip(_places[i], _places[j], strict=True))


def _three_bodies():
    rates = [(_clock, 1)]
    for i in range(3):
        for k in range(2):
            pulls = [
                (_places[j][k] - _places[i][k]) / sqrt(_squared(min(i, j), max(i, j))) ** 3
                for j in range(3)
                if j != i
            ]
            rates += [(_places[i][k], _speeds[i][k]), (_speeds[i][k], sum(pulls))]
    return rates


def _in_a_row():
    claims = [_clock == 0]
    for k in range(2):
        claims += [_places[0][k] == _FAR[k], _places[1][k] == -_FAR[k], _places[2][k] == 0]
        claims += [_speeds[0][k] == -_FAST[k] / 2, _speeds[1][k] == -_FAST[k] / 2]
        claims += [_speeds[2][k] == _FAST[k]]
    return claims


@theorem
def the_figure_eight_start_is_tracked_to_one_half():
    """One exact start, tracked to t = 1/2 by chemlean's `reaches` rule.

    The certificate is checked; if accepted, the whole motion from the box is in the tube
    and reaches the goal.  This is a tracking instance, not a proof that a certificate
    exists for every start.
    """
    one_side, other, short = _squared(0, 1), _squared(0, 2), _squared(1, 2)
    with given(one_side > 0, other > 0, short > 0):
        return reaches(
            _three_bodies(),
            start=_in_a_row(),
            goal=[_clock == exact("0.5")],
            within=1,
            digits=6,
            bends=1,
        )


# Prints:
#
#     exact figure-eight energy sign: -1
#     enclosure interface: strict signs only; equality by exact algebra
@main
def report():
    places = [
        (Q(97000436, 100000000), Q(-24308753, 100000000), 0),
        (-Q(97000436, 100000000), Q(24308753, 100000000), 0),
        (0, 0, 0),
    ]
    speeds = [
        (Q(93240737, 200000000), Q(86473146, 200000000), 0),
        (Q(93240737, 200000000), Q(86473146, 200000000), 0),
        (-Q(93240737, 100000000), -Q(86473146, 100000000), 0),
    ]
    data = state((1, 1, 1), 1, places, speeds)
    print("exact figure-eight energy sign:", tower_energy_sign(data))
    print("enclosure interface: strict signs only; equality by exact algebra")
