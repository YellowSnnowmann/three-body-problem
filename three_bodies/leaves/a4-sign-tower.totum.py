"""Exact sign and zero test for nested square roots (leaf a4-sign-tower of LEAF_B.md).

Joins by reading (no program checks them):
  1. The general correctness of `Tower.sign` for every tower is the hand proof in
     a4-sign-tower.md, section 4. The rule of one level (the table of section 3) is
     checked for all reals, every case (2026-12-16); the induction over the levels,
     which applies it at each level of the code, is a named sorry. The program also
     checks the two local identities it uses, and runs the procedure on cases.
  2. E_in lies in Q(r_12), L_in^2 is rational, and e^2 = |Laplace-Runge-Lenz
     vector|^2 >= 0 are physics read from the repo notes, not rechecked here.
  3. Float or Decimal numbers below are evidence only, never proof.
No outside source was read.
"""

from fractions import Fraction as Q
from itertools import product

from totum import *


class Tower:
    """One chain of levels. Level 0 is Q. Level i adds s_i = sqrt(z_i), z_i > 0 in level i-1.

    An element of level i is a pair (x, y) of elements of level i-1, with value x + y s_i.
    The pair is not unique: z_i may be a square in level i-1. Nothing here needs it to be.
    """

    def __init__(self):
        self.z = [None]  # z[i] is stored as an element of level i-1

    @property
    def top(self):
        return len(self.z) - 1

    def zero(self, l):
        return Q(0) if l == 0 else (self.zero(l - 1), self.zero(l - 1))

    def one(self, l):
        return Q(1) if l == 0 else (self.one(l - 1), self.zero(l - 1))

    def lift(self, a, frm, to):
        while frm < to:
            a = (a, self.zero(frm))
            frm += 1
        return a

    def add(self, l, a, b):
        if l == 0:
            return a + b
        return (self.add(l - 1, a[0], b[0]), self.add(l - 1, a[1], b[1]))

    def neg(self, l, a):
        return -a if l == 0 else (self.neg(l - 1, a[0]), self.neg(l - 1, a[1]))

    def mul(self, l, a, b):
        if l == 0:
            return a * b
        m, p = l - 1, self.z[l]
        x = self.add(m, self.mul(m, a[0], b[0]), self.mul(m, self.mul(m, a[1], b[1]), p))
        y = self.add(m, self.mul(m, a[0], b[1]), self.mul(m, a[1], b[0]))
        return (x, y)

    def norm(self, l, a):
        """x^2 - y^2 z_l, an element of level l-1."""
        m = l - 1
        xx = self.mul(m, a[0], a[0])
        yyz = self.mul(m, self.mul(m, a[1], a[1]), self.z[l])
        return self.add(m, xx, self.neg(m, yyz))

    def sign(self, l, a):
        if l == 0:
            return (a > 0) - (a < 0)
        sx, sy = self.sign(l - 1, a[0]), self.sign(l - 1, a[1])
        if sy == 0:
            return sx
        if sx == 0 or sx == sy:
            return sy
        return sx * self.sign(l - 1, self.norm(l, a))

    def inv(self, l, a):
        if self.sign(l, a) == 0:
            raise ZeroDivisionError
        if l == 0:
            return 1 / a
        m = l - 1
        n = self.norm(l, a)
        if self.sign(m, n) != 0:
            k = self.inv(m, n)
            return (self.mul(m, a[0], k), self.neg(m, self.mul(m, a[1], k)))
        # n = 0 and a != 0: then sign x = sign y and the value is 2x, an element of level m.
        v = self.add(m, a[0], a[0])
        return (self.inv(m, v), self.zero(m))


class Num:
    """A number of the tower, always stored at the current top level when used."""

    def __init__(self, tower, level, data):
        self.t, self.l, self.d = tower, level, data

    @staticmethod
    def const(tower, q):
        return Num(tower, 0, Q(q))

    def _both(self, other):
        if not isinstance(other, Num):
            other = Num.const(self.t, other)
        l = max(self.l, other.l)
        return l, self.t.lift(self.d, self.l, l), self.t.lift(other.d, other.l, l)

    def __add__(self, o):
        l, a, b = self._both(o)
        return Num(self.t, l, self.t.add(l, a, b))

    __radd__ = __add__

    def __neg__(self):
        return Num(self.t, self.l, self.t.neg(self.l, self.d))

    def __sub__(self, o):
        return self + (-o if isinstance(o, Num) else Num.const(self.t, -Q(o)))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        l, a, b = self._both(o)
        return Num(self.t, l, self.t.mul(l, a, b))

    __rmul__ = __mul__

    def inverse(self):
        return Num(self.t, self.l, self.t.inv(self.l, self.d))

    def __truediv__(self, o):
        o = o if isinstance(o, Num) else Num.const(self.t, o)
        return self * o.inverse()

    def __rtruediv__(self, o):
        return Num.const(self.t, o) * self.inverse()

    def sign(self):
        return self.t.sign(self.l, self.d)

    def sqrt(self):
        """Square root of a number proved >= 0. A negative one is an error."""
        s = self.sign()
        if s < 0:
            raise ValueError("square root of a negative number")
        if s == 0:
            return Num.const(self.t, 0)
        top = self.t.top
        self.t.z.append(self.t.lift(self.d, self.l, top))
        n = top + 1
        return Num(self.t, n, (self.t.zero(top), self.t.one(top)))

    def cmp(self, o):
        """Sign of self - o."""
        return (self - o).sign()


def depth(x):
    return x.t.top


# ---------------------------------------------------------------- local identities


@theorem
def the_conjugate_product_is_the_norm():
    """(x + y s)(x - y s) = x^2 - y^2 s^2: the identity behind inversion and the sign rule."""
    x, y, s = (unknown(n) for n in ("x", "y", "s"))
    return show((x + y * s) * (x - y * s) == x**2 - y**2 * s**2)


@theorem
def the_product_rule_of_pairs():
    """(a + b s)(c + d s) = (ac + bd s^2) + (ad + bc) s."""
    a, b, c, d, s = (unknown(n) for n in ("a", "b", "c", "d", "s"))
    return show((a + b * s) * (c + d * s) == (a * c + b * d * s**2) + (a * d + b * c) * s)


@theorem
def the_collapsed_value_is_twice_x():
    """If x^2 = y^2 s^2 with s > 0 and y > 0, then x + y s is 0 or 2x.

    The two roots of x^2 = (y s)^2 are x = y s and x = -y s. Each is checked here.
    """
    y, s = unknown("y"), unknown("s")
    same = (y * s) + y * s == 2 * (y * s)
    opposite = (-(y * s)) + y * s == 0
    return show(same) and show(opposite)


# ---------------------------------------------------------------- the general claim


@theorem
def the_sign_rule_is_right_at_one_level():
    """The table of md section 3, for all reals x, y and every s > 0 (s = sqrt z, N = x^2 - y^2 z).

    Tower.sign returns sign x if y = 0; sign y if x = 0 or sign x = sign y; and sign x * sign N
    if the signs differ. Each `if` takes cases, so every real x, y is on one of the nine paths,
    and on each the sign of x + y s is the one that the rule returns.
    """
    x, y, s = unknown("x"), unknown("y"), unknown("s", above=0)
    value, norm = x + y * s, x**2 - y**2 * s**2
    conjugate = [value * (x - y * s) == norm]
    if y == 0:
        return show(value == x)
    if y > 0:
        if x >= 0:
            return show(value > 0)
        # x < 0 < y: the rule gives sign x * sign N = -sign N.
        if norm > 0:
            return show(value < 0, using=conjugate)
        if norm == 0:
            return show(value == 0, using=conjugate)
        return show(value > 0, using=conjugate)
    if x <= 0:
        return show(value < 0)
    # y < 0 < x: the rule gives sign x * sign N = sign N.
    if norm > 0:
        return show(value > 0, using=conjugate)
    if norm == 0:
        return show(value == 0, using=conjugate)
    return show(value < 0, using=conjugate)


@theorem
def the_induction_over_the_levels():
    """What is left of md section 4 once the rule of one level is shown: the induction itself."""
    return sorry(
        "induction on the level of the tower: Tower.add, neg, mul and norm keep the real values, "
        "and each call of Tower.sign at level l applies the one-level rule to x, y and N at level "
        "l - 1, with every stored radicand above 0; totum has no induction over a data structure "
        "(r2-g10-textbook-sign-tower-induction, off the tree, checks the step on the code bodies "
        "for l = 1 to 5)"
    )


@theorem
def the_decision_is_correct_for_every_tower():
    """For every tower and every element, Tower.sign is the sign of the real value.

    Induction on the level. Hand proof in a4-sign-tower.md section 4. The sign rule for
    x + y sqrt(z) at one level is shown above, for every case; the induction is a named sorry.
    """
    return the_sign_rule_is_right_at_one_level() and the_induction_over_the_levels()


# ---------------------------------------------------------------- exact checks on rational squares


@theorem
def the_sign_rule_agrees_with_rational_roots():
    """When z = w^2 is a rational square, the rule must give the sign of x + y w.

    Exhaustive over a grid of 1/2-steps in x, y and w from 1/2 to 3. All in exact fractions.
    """
    vals = [Q(k, 2) for k in range(-12, 13)]
    ws = [Q(k, 2) for k in range(1, 7)]
    for x, y, w in product(vals, vals, ws):
        t = Tower()
        s = Num.const(t, w * w).sqrt()
        got = (x + y * s).sign()
        want = (x + y * w > 0) - (x + y * w < 0)
        if got != want:
            return False
    return True


@theorem
def the_zero_test_sees_collapsing_radicals():
    """Cases where a new radicand is a square in the old field: sqrt 8 = 2 sqrt 2, and so on."""
    t = Tower()
    r2 = Num.const(t, 2).sqrt()
    r8 = Num.const(t, 8).sqrt()
    c1 = (r8 - 2 * r2).sign() == 0
    c2 = (r8 * r2 - 4).sign() == 0
    c3 = ((r2 + r8) * (r2 + r8) - 18).sign() == 0
    z = 3 + 2 * r2  # = (1 + sqrt 2)^2
    nest = z.sqrt()
    c4 = (nest - 1 - r2).sign() == 0
    c5 = (nest - 2).sign() > 0 and (nest - 5 / 2).sign() < 0
    c6 = (1 / (r8 + r2)).cmp(Q(1, 5)) > 0 and (1 / (r8 + r2)).cmp(Q(1, 4)) < 0
    # sqrt(2)+sqrt(3) against sqrt(5+2 sqrt 6): equal.
    t2 = Tower()
    a = Num.const(t2, 2).sqrt()
    b = Num.const(t2, 3).sqrt()
    c = Num.const(t2, 6).sqrt()
    d = (5 + 2 * c).sqrt()
    c7 = (d - a - b).sign() == 0
    # sqrt(2)+sqrt(3) < sqrt(10), but the gap is under 1/50.
    c8 = (a + b - Num.const(t2, 10).sqrt()).sign() < 0 and (a + b - Num.const(t2, 10).sqrt() + Q(1, 50)).sign() > 0
    return all([c1, c2, c3, c4, c5, c6, c7, c8])


@theorem
def a_negative_radicand_is_refused():
    t = Tower()
    r2 = Num.const(t, 2).sqrt()
    try:
        (1 - r2 * r2).sqrt()  # 1 - 2 < 0
    except ValueError:
        return True
    return False


# ---------------------------------------------------------------- Kepler quantities


def kepler(m1, m2, rel, vel, G=Q(1)):
    """Inner pair of masses m1, m2 with rational relative position and velocity.

    Returns the tower and a dict of exact numbers: r12, E, a, e, periapse, apoapse.
    """
    m1, m2, G = Q(m1), Q(m2), Q(G)
    t = Tower()
    mu = m1 * m2 / (m1 + m2)
    k = G * m1 * m2
    dot = lambda u, v: sum(Q(p) * Q(q) for p, q in zip(u, v, strict=True))
    cross = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    r12 = Num.const(t, dot(rel, rel)).sqrt()  # level 1 when r12^2 is not a rational square
    L = tuple(mu * c for c in cross(rel, vel))
    L2 = dot(L, L)
    E = Num.const(t, mu * dot(vel, vel) / 2) - k / r12
    out = {"r12": r12, "E": E}
    if E.sign() >= 0:
        return t, out  # unbound: a, e are not defined by these formulas
    e2 = 1 + 2 * E * Q(L2) / (mu * k * k)
    a = -k / (2 * E)
    e = e2.sqrt()  # level 2: sqrt of an element of Q(r12)
    out.update(a=a, e2=e2, e=e, peri=a * (1 - e), apo=a * (1 + e))
    return t, out


@theorem
def the_kepler_quantities_have_nesting_depth_two():
    """Sample inner pair: r12 = sqrt 2. E in Q(r12); e = sqrt(element of Q(r12)); depth 2."""
    rel = (Q(1), Q(1), Q(0))
    vel = (Q(-1, 4), Q(1, 4), Q(1, 8))
    t, d = kepler(1, 2, rel, vel)
    bound = d["E"].sign() < 0
    depth_ok = d["r12"].l == 1 and d["E"].l == 1 and d["a"].l == 1 and d["e"].l == 2 and depth(d["e"]) == 2
    e_in = d["e2"].sign() > 0 and (d["e"] - 1).sign() < 0 and d["e"].sign() > 0
    order = d["peri"].sign() > 0 and (d["apo"] - d["peri"]).sign() > 0
    return bound and depth_ok and e_in and order


@theorem
def the_kepler_zero_test_catches_a_circular_orbit():
    """A circular inner pair has e = 0 exactly; the test says 0, not a tiny number.

    Equal masses 1, relative position (2, 0, 0), velocity (0, 1, 0). Then mu = 1/2, k = 1,
    r12 = 2 (a square, so level 0), E = 1/4 - 1/2 = -1/4, a = 2, L = 1, e^2 = 0.
    """
    t, d = kepler(1, 1, (Q(2), Q(0), Q(0)), (Q(0), Q(1), Q(0)))
    return d["E"].sign() < 0 and d["e2"].sign() == 0 and d["e"].sign() == 0 and d["peri"].cmp(d["a"]) == 0


@theorem
def a_rational_threshold_on_the_periapse_is_decided():
    """The use in certificates: compare periapse and apoapse with rationals, exactly.

    The Decimal run below is evidence only; the exact signs are the claim.
    """
    from decimal import Decimal, getcontext

    getcontext().prec = 60
    rel = (Q(1), Q(1), Q(0))
    vel = (Q(-1, 4), Q(1, 4), Q(1, 8))
    t, d = kepler(1, 2, rel, vel)
    # float evidence of the same numbers
    r12 = Decimal(2).sqrt()
    mu, k = Decimal(2) / 3, Decimal(2)
    v2 = Decimal(1) / 16 + Decimal(1) / 16 + Decimal(1) / 64
    E = mu * v2 / 2 - k / r12
    cx = (rel[1] * vel[2] - rel[2] * vel[1], rel[2] * vel[0] - rel[0] * vel[2], rel[0] * vel[1] - rel[1] * vel[0])
    L2 = mu * mu * sum(Decimal(c.numerator) / Decimal(c.denominator) for c in map(lambda c: c * c, cx))
    e = (1 + 2 * E * L2 / (mu * k * k)).sqrt()
    a = -k / (2 * E)
    peri_f, apo_f = a * (1 - e), a * (1 + e)
    thresholds = [Q(1, 10), Q(1, 2), Q(1), Q(2), Q(5, 2), Q(3), Q(4)]
    for th in thresholds:
        for key, f in (("peri", peri_f), ("apo", apo_f)):
            exact = d[key].cmp(th)
            evid = (f > Decimal(th.numerator) / Decimal(th.denominator)) - (f < Decimal(th.numerator) / Decimal(th.denominator))
            if exact != evid:
                return False
    return True


@main
def show_sample():
    rel, vel = (Q(1), Q(1), Q(0)), (Q(-1, 4), Q(1, 4), Q(1, 8))
    t, d = kepler(1, 2, rel, vel)
    print("tower depth:", t.top, "(r12 level 1, e level 2)")
    for th in (Q(1, 10), Q(1, 2), Q(1), Q(2), Q(3)):
        print("peri vs", th, ":", d["peri"].cmp(th), "  apo vs", th, ":", d["apo"].cmp(th))
