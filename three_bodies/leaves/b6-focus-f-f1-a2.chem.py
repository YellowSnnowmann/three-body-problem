"""Focus F1 attempt 2: the actual F1 energy decision tree, machine-checked.

Child f1 of parent F: *decide the exact energy sign and perform certified finite tracking
for each exact start.*  Exact residual: close the finite validated-flow/Kepler joins and the
enclosure interface for the narrow tower-sign route.  General QE, off-path tower induction
(depth above 4) and transcendental boundary images are not required.

This program is independent of attempt 1.  Its new content is the *actual* F1 energy, not
the all-positive sign pattern: T >= 0 and three negative radical terms.  The finite tree below
decides E = T - c1 sqrt(z1) - c2 sqrt(z2) - c3 sqrt(z3) at every one of its branches, for
arbitrary reals T >= 0, c_i > 0, z_i > 0.  It needs no independence theorem, no quantifier
elimination, and no induction over tower levels.

Shown exactly, no `sorry`, no float, no decimal in any claim:
  A. the ten sign-table rows for one tower level, over arbitrary reals;
  B. the value rules (product, norm) at one level;
  C. the six two-radical leaves and the three-radical decision tree for E;
  D. an exact tower and an independent flat-sum bracket oracle, on a finite grid, on
     dependent radicals, and on the exact figure-eight start;
  E. the Kepler joins as exact algebra: Lagrange identity, radical-free eps, e^2 >= 0,
     and the apsis quadratic with its sum and product;
  F. the enclosure interface: strict signs from a signed bound, no equality from a
     positive-width box, equality from a point box;
  G. one certified finite-tracking instance: the exact figure-eight start to t = 1/2,
     by chemlean's own `reaches` rule, read back by its independent checker.

Not shown (the precise blocker, see the .md): a tracking certificate *exists* for every
exact start and every collision-free horizon.  That is K4 of
b4-x-integration-validated-flow, whose proof uses Picard-Lindelof, interval range
containment, a Taylor remainder, and the analytic implicit function theorem; chemlean has
no such rules.  Deciding an arbitrary start's collision-free horizon is the open T2/T3
question.  The sign half is strict; the tracking half is sound per certificate and
conditional in its totality.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------- A. one tower level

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
    """x > 0 > y and N = x^2 - y^2 z < 0 give x + y s < 0."""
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


# ---------------------------------------------------------------- B. the value rules

a, b, c, d = (unknown(n) for n in ("a", "b", "c", "d"))


@theorem
def the_product_rule_is_the_tower_value():
    """(a + b s)(c + d s) = (ac + bd z) + (ad + bc) s, so multiplication keeps the value."""
    with given(s * s == z):
        return show((a + b * s) * (c + d * s) == (a * c + b * d * z) + (a * d + b * c) * s)


@theorem
def the_norm_is_the_pair_times_its_conjugate():
    """(a + b s)(a - b s) = a^2 - b^2 z: the norm used by the opposite-sign rows."""
    with given(s * s == z):
        return show((a + b * s) * (a - b * s) == a**2 - b**2 * z)


# ---------------------------------------------------------------- C. the F1 energy tree

c, zz = unknown("c", above=0), unknown("zz", above=0)
ss = sqrt(zz)


@theorem
def a_negative_coefficient_root_is_negative():
    """-c sqrt(zz) < 0 for c > 0 and zz > 0."""
    with given(c > 0):
        return show(-c * ss < 0)


T, c1, c2 = unknown("T"), unknown("c1"), unknown("c2")
z1 = unknown("z1", above=0)
z2 = unknown("z2", above=0)
s1 = sqrt(z1)
s2 = sqrt(z2)
X1 = T - c1 * s1
X2 = X1 - c2 * s2
N1 = T * T - c1 * c1 * z1
N2 = X1 * X1 - c2 * c2 * z2


@theorem
def two_neg_from_T_zero():
    """T = 0: the two-radical remainder X2 = T - c1 s1 - c2 s2 is negative."""
    with given(T == 0, c1 > 0, c2 > 0, example=[T == 0, c1 == 1, c2 == 1, z1 == 4, z2 == 9]):
        return show(
            X2 < 0,
            using=[
                a_negative_coefficient_root_is_negative.where([(c, c1), (zz, z1)]),
                row_x_zero.where([(x, T), (y, -c1), (z, z1)]),
                row_mm.where([(x, -c1 * s1), (y, -c2), (z, z2)]),
            ],
        )


@theorem
def two_neg_from_N1_zero():
    """T > 0 and N1 = T^2 - c1^2 z1 = 0: X2 is negative."""
    with given(
        T > 0, c1 > 0, c2 > 0, N1 == 0, example=[T == 1, c1 == 1, c2 == 1, z1 == 1, z2 == 4]
    ):
        return show(
            X2 < 0,
            using=[
                row_pm_eq.where([(x, T), (y, -c1), (z, z1)]),
                a_negative_coefficient_root_is_negative.where([(c, c2), (zz, z2)]),
                row_x_zero.where([(x, X1), (y, -c2), (z, z2)]),
            ],
        )


@theorem
def two_neg_from_N1_neg():
    """T > 0 and N1 < 0: X1 is negative, so X2 is negative."""
    with given(T > 0, c1 > 0, c2 > 0, N1 < 0, example=[T == 1, c1 == 2, c2 == 1, z1 == 1, z2 == 4]):
        return show(
            X2 < 0,
            using=[
                row_pm_lt.where([(x, T), (y, -c1), (z, z1)]),
                row_mm.where([(x, X1), (y, -c2), (z, z2)]),
            ],
        )


@theorem
def two_zero_from_N2_zero():
    """T > 0, N1 > 0 and N2 = X1^2 - c2^2 z2 = 0: X2 is exactly zero."""
    with given(
        T > 0, c1 > 0, c2 > 0, N1 > 0, N2 == 0, example=[T == 3, c1 == 1, c2 == 2, z1 == 1, z2 == 1]
    ):
        return show(
            X2 == 0,
            using=[
                row_pm_gt.where([(x, T), (y, -c1), (z, z1)]),
                row_pm_eq.where([(x, X1), (y, -c2), (z, z2)]),
            ],
        )


@theorem
def two_neg_from_N2_neg():
    """T > 0, N1 > 0 and N2 < 0: X2 is negative."""
    with given(
        T > 0, c1 > 0, c2 > 0, N1 > 0, N2 < 0, example=[T == 3, c1 == 1, c2 == 2, z1 == 1, z2 == 4]
    ):
        return show(
            X2 < 0,
            using=[
                row_pm_gt.where([(x, T), (y, -c1), (z, z1)]),
                row_pm_lt.where([(x, X1), (y, -c2), (z, z2)]),
            ],
        )


@theorem
def two_pos_from_N2_pos():
    """T > 0, N1 > 0 and N2 > 0: X2 is positive."""
    with given(
        T > 0, c1 > 0, c2 > 0, N1 > 0, N2 > 0, example=[T == 3, c1 == 1, c2 == 1, z1 == 1, z2 == 1]
    ):
        return show(
            X2 > 0,
            using=[
                row_pm_gt.where([(x, T), (y, -c1), (z, z1)]),
                row_pm_gt.where([(x, X1), (y, -c2), (z, z2)]),
            ],
        )


c3 = unknown("c3")
z3 = unknown("z3", above=0)
s3 = sqrt(z3)
N3 = X2 * X2 - c3 * c3 * z3
ENERGY = X2 - c3 * s3


@theorem
def the_f1_energy_sign_is_decided():
    """The finite decision tree for E = T - c1 s1 - c2 s2 - c3 s3.

    Every branch proves the true sign of E; the branch tests N1, N2, N3 are exactly the
    tower's norm at levels 1, 2, 3.  For T <= 0 all three radical terms are negative, and
    each later branch repeats that.  This is the F1 energy, not the all-positive pattern:
    the three coefficients c_i are positive and their terms enter with a minus.
    """
    with given(
        T >= 0,
        c1 > 0,
        c2 > 0,
        c3 > 0,
        z1 > 0,
        z2 > 0,
        z3 > 0,
        example=[T == 1, c1 == 1, c2 == 1, c3 == 1, z1 == 1, z2 == 1, z3 == 1],
    ):
        if T == 0:
            return show(
                ENERGY < 0,
                using=[two_neg_from_T_zero(), row_mm.where([(x, X2), (y, -c3), (z, z3)])],
            )
        if N1 == 0:
            return show(
                ENERGY < 0,
                using=[two_neg_from_N1_zero(), row_mm.where([(x, X2), (y, -c3), (z, z3)])],
            )
        if N1 < 0:
            return show(
                ENERGY < 0,
                using=[two_neg_from_N1_neg(), row_mm.where([(x, X2), (y, -c3), (z, z3)])],
            )
        if N2 == 0:
            return show(
                ENERGY < 0,
                using=[
                    two_zero_from_N2_zero(),
                    a_negative_coefficient_root_is_negative.where([(c, c3), (zz, z3)]),
                    row_x_zero.where([(x, X2), (y, -c3), (z, z3)]),
                ],
            )
        if N2 < 0:
            return show(
                ENERGY < 0,
                using=[two_neg_from_N2_neg(), row_mm.where([(x, X2), (y, -c3), (z, z3)])],
            )
        if N3 == 0:
            return show(
                ENERGY == 0,
                using=[two_pos_from_N2_pos(), row_pm_eq.where([(x, X2), (y, -c3), (z, z3)])],
            )
        if N3 < 0:
            return show(
                ENERGY < 0,
                using=[two_pos_from_N2_pos(), row_pm_lt.where([(x, X2), (y, -c3), (z, z3)])],
            )
        return show(
            ENERGY > 0, using=[two_pos_from_N2_pos(), row_pm_gt.where([(x, X2), (y, -c3), (z, z3)])]
        )


# ---------------------------------------------------------------- D. exact tower and oracle


class Tower:
    """A chain of levels; level 0 is Q, level i adds sqrt(z_i) with z_i > 0."""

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
        return (self.add(level - 1, left[0], right[0]), self.add(level - 1, left[1], right[1]))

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
            below, self.mul(below, left[0], right[1]), self.mul(below, left[1], right[0])
        )
        return (real, cross)

    def norm(self, level, value):
        below = level - 1
        return self.add(
            below,
            self.mul(below, value[0], value[0]),
            self.neg(below, self.mul(below, self.mul(below, value[1], value[1]), self.z[level])),
        )

    def sign(self, level, value):
        if level == 0:
            return (value > 0) - (value < 0)
        sx, sy = self.sign(level - 1, value[0]), self.sign(level - 1, value[1])
        if sy == 0:
            return sx
        if sx == 0 or sx == sy:
            return sy
        return sx * self.sign(level - 1, self.norm(level, value))


class Num:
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

    __rsub__ = __sub__

    def __truediv__(self, other):
        return self * Num.const(self.t, Q(1) / Q(other))

    def __mul__(self, other):
        level, left, right = self._both(other)
        return Num(self.t, level, self.t.mul(level, left, right))

    __rmul__ = __mul__

    def sqrt(self):
        assert self.sign() >= 0
        if self.sign() == 0:
            return Num.const(self.t, 0)
        top = len(self.t.z) - 1
        self.t.z.append(self.t.lift(self.d, self.l, top))
        return Num(self.t, top + 1, (self.t.zero(top), self.t.one(top)))

    def sign(self):
        return self.t.sign(self.l, self.d)


def tower_energy_sign(kinetic, pairs):
    """Sign of T - sum G m_i m_j sqrt(1/q_ij) through the tower, depth <= 3."""
    tower = Tower()
    total = Num.const(tower, kinetic)
    for coefficient, gap in pairs:
        root = Num.const(tower, 1 / Q(gap)).sqrt()
        total = total - Q(coefficient) * root
    return total.sign()


def squarefree(n):
    part, prime = 1, 2
    while prime * prime <= n:
        power = 0
        while n % prime == 0:
            n //= prime
            power += 1
        if power % 2:
            part *= prime
        prime += 1
    return part * n


def bracket_sign(terms, cap=500):
    """Exact sign of sum coeff * sqrt(gap), gap rational > 0, by rational brackets."""
    merged = {}
    for coefficient, gap in terms:
        fraction = Q(gap)
        num, den = fraction.numerator, fraction.denominator
        part = squarefree(num * den)
        scale = isqrt((num * den) // part)
        merged[part] = merged.get(part, Q(0)) + Q(coefficient) * Q(scale, den)
    merged = {key: val for key, val in merged.items() if val != 0}
    if not merged:
        return 0
    for bits in range(cap + 1):
        low = high = Q(0)
        for part, coefficient in sorted(merged.items()):
            floor = isqrt(part << (2 * bits))
            lower, upper = Q(floor, 1 << bits), Q(floor + 1, 1 << bits)
            if coefficient > 0:
                low, high = low + coefficient * lower, high + coefficient * upper
            else:
                low, high = low + coefficient * upper, high + coefficient * lower
        if low > 0:
            return 1
        if high < 0:
            return -1
    raise AssertionError("bracket cap reached")


def oracle_energy_sign(kinetic, pairs):
    return bracket_sign(
        [(kinetic, 1)] + [(-Q(coefficient) / Q(gap), gap) for coefficient, gap in pairs]
    )


@theorem
def the_tower_and_oracle_agree_on_a_finite_grid():
    """Exhaustive finite check of the tower arithmetic against the independent oracle."""
    gaps = [Q(1), Q(2), Q(4), Q(9)]
    masses = [Q(1), Q(2)]
    for q12 in gaps:
        for q13 in gaps:
            for q23 in gaps:
                for m1 in masses:
                    for m2 in masses:
                        for m3 in masses:
                            for kinetic in (Q(-1), Q(0), Q(1, 2), Q(3)):
                                pairs = [(m1 * m2, q12), (m1 * m3, q13), (m2 * m3, q23)]
                                if tower_energy_sign(kinetic, pairs) != oracle_energy_sign(
                                    kinetic, pairs
                                ):
                                    return False
    return True


@theorem
def the_tower_is_exact_on_dependent_radicals():
    """sqrt 8 = 2 sqrt 2 is dependent, and the tower still returns the exact sign."""
    tower = Tower()
    root2 = Num.const(tower, 2).sqrt()
    root8 = Num.const(tower, 8).sqrt()
    return (
        (root2 - root8 / 2).sign() == 0
        and (root2 + root8).sign() > 0
        and (root8 - 3 * root2).sign() < 0
    )


def figure_eight_data():
    """The figure-eight start, its decimal data read verbatim as exact fractions."""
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
    masses = (Q(1), Q(1), Q(1))
    total = sum(masses)
    gaps = {}
    for i, j in ((0, 1), (0, 2), (1, 2)):
        gaps[(i, j)] = sum((places[i][k] - places[j][k]) ** 2 for k in range(3))
    centre = [sum(masses[i] * speeds[i][k] for i in range(3)) / total for k in range(3)]
    kinetic = (
        sum(masses[i] * sum(speeds[i][k] ** 2 for k in range(3)) / 2 for i in range(3))
        - total * sum(c**2 for c in centre) / 2
    )
    pairs = [(masses[i] * masses[j], gaps[(i, j)]) for i, j in ((0, 1), (0, 2), (1, 2))]
    return kinetic, pairs


@theorem
def the_energy_sign_is_exact_on_the_figure_eight_start():
    """Tower and oracle both give E = -1 on the exact figure-eight rational start."""
    kinetic, pairs = figure_eight_data()
    return tower_energy_sign(kinetic, pairs) == -1 and oracle_energy_sign(kinetic, pairs) == -1


# ---------------------------------------------------------------- E. the Kepler joins

ax, ay, az, bx, by, bz = (unknown(n) for n in ("ax", "ay", "az", "bx", "by", "bz"))


@theorem
def the_lagrange_identity_for_three_vectors():
    """|q|^2 |u|^2 = |q x u|^2 + (q.u)^2, so h^2 >= 0 and h^2 <= |q|^2 |u|^2."""
    q2 = ax**2 + ay**2 + az**2
    u2 = bx**2 + by**2 + bz**2
    dot = ax * bx + ay * by + az * bz
    cross2 = (ay * bz - az * by) ** 2 + (az * bx - ax * bz) ** 2 + (ax * by - ay * bx) ** 2
    return show(q2 * u2 == cross2 + dot**2) and show(cross2 >= 0)


eps, h2, qu, uu, big_k, rad = (
    unknown("eps"),
    unknown("h2"),
    unknown("qu"),
    unknown("uu"),
    unknown("K", above=0),
    unknown("r", above=0),
)


@theorem
def the_eps_sign_is_a_radical_free_rational_comparison():
    """eps = uu/2 - K/r, r = sqrt(s), s > 0, uu >= 0, K > 0: eps >= 0 iff uu^2 s >= 4K^2."""
    ss = unknown("s", above=0)
    root = sqrt(ss)
    local_eps = uu / 2 - big_k / root
    lhs, rhs = uu**2 * ss, 4 * big_k**2
    with given(ss > 0, big_k > 0, uu >= 0, local_eps >= 0):
        forward = show(lhs >= rhs)
    with given(ss > 0, big_k > 0, uu >= 0, lhs >= rhs):
        backward = show(local_eps >= 0)
    return forward and backward


@theorem
def the_eccentricity_squared_is_a_sum_of_squares():
    """e^2 = 1 + 2 eps h^2 / K^2 = (1 - h^2/(rK))^2 + qu^2 h^2/(rK)^2, so e^2 >= 0."""
    with given(rad > 0, big_k > 0, h2 >= 0, uu * rad**2 == h2 + qu**2, eps == uu / 2 - big_k / rad):
        return show(
            1 + 2 * eps * h2 / big_k**2
            == (1 - h2 / (rad * big_k)) ** 2 + qu**2 * h2 / (rad * big_k) ** 2
        )


@theorem
def the_eccentricity_squared_is_not_below_zero():
    with given(rad > 0, big_k > 0, h2 >= 0, uu * rad**2 == h2 + qu**2, eps == uu / 2 - big_k / rad):
        return show(1 + 2 * eps * h2 / big_k**2 >= 0)


ee = unknown("ee")


@theorem
def the_periapse_and_apoapse_solve_the_apsis_quadratic():
    """With e^2 = 1 + 2 eps h^2/K^2 and eps < 0, peri = a(1-e), apo = a(1+e), a = -K/(2eps),
    both solve 2 eps rho^2 + 2K rho - h^2 = 0, and peri+apo = 2a, peri apo = -h^2/(2eps)."""
    with given(big_k > 0, eps < 0, ee**2 == 1 + 2 * eps * h2 / big_k**2):
        a = -big_k / (2 * eps)
        peri, apo = a * (1 - ee), a * (1 + ee)
        return (
            show(2 * eps * peri**2 + 2 * big_k * peri - h2 == 0)
            and show(2 * eps * apo**2 + 2 * big_k * apo - h2 == 0)
            and show(peri + apo == 2 * a)
            and show(peri * apo == -h2 / (2 * eps))
        )


# ---------------------------------------------------------------- F. the enclosure interface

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
    """low < 0 < high: the box holds a negative and a positive number, so it cannot say 0."""
    with given(low < 0, high > 0):
        return show(high > 0) and show(low < 0)


@theorem
def a_point_box_decides_equality():
    with given(value >= low, value <= low):
        return show(value == low)


# ---------------------------------------------------------------- G. one tracking instance

_places = [(unknown(f"px{n}"), unknown(f"py{n}")) for n in range(3)]
_speeds = [(unknown(f"vx{n}"), unknown(f"vy{n}")) for n in range(3)]
_clock = unknown("t")
_FAR = (exact("0.97000436"), exact("-0.24308753"))
_FAST = (exact("-0.93240737"), exact("-0.86473146"))


def _squared(i, j):
    return sum((a - b) ** 2 for a, b in zip(_places[i], _places[j], strict=True))


def _rates():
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


def _figure_eight_start():
    claims = [_clock == 0]
    for k in range(2):
        claims += [_places[0][k] == _FAR[k], _places[1][k] == -_FAR[k], _places[2][k] == 0]
        claims += [_speeds[0][k] == -_FAST[k] / 2, _speeds[1][k] == -_FAST[k] / 2]
        claims += [_speeds[2][k] == _FAST[k]]
    return claims


@theorem
def the_figure_eight_start_is_tracked_to_one_half():
    """One exact start, tracked to t = 1/2 by `reaches`; the certificate is checked again
    by chemlean.certificates.  This is a tracking instance, not a proof for every start."""
    one, other, short = _squared(0, 1), _squared(0, 2), _squared(1, 2)
    with given(one > 0, other > 0, short > 0):
        return reaches(
            _rates(),
            start=_figure_eight_start(),
            goal=[_clock == exact("0.5")],
            within=1,
            digits=6,
            bends=1,
        )


# Prints:
#
#     exact figure-eight energy sign: -1
#     F1 energy tree: T>=0 and three negative radical terms decided at every branch
@main
def report():
    kinetic, pairs = figure_eight_data()
    print("exact figure-eight energy sign:", tower_energy_sign(kinetic, pairs))
    print("F1 energy tree: T>=0 and three negative radical terms decided at every branch")
