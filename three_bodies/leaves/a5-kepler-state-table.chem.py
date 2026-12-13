"""Leaf a5-kepler-state-table: the scalars of the start, for each far body, as exact numbers.

Joins by reading (no program checks them):
  1. The centre-frame energy split E = (n/2)|u|^2 + (f/2)|V|^2 - G(m_i m_j/r + m_k m_i/r_ik
     + m_k m_j/r_jk) is the one of `what_could_be_kept_map.energy` (read). Here its kinetic part is
     checked exactly (theorem 1); the potential is the definition.
  2. The Kepler facts: eps = |u|^2/2 - K/r, apsides are the roots of 2 eps rho^2 + 2 K rho - h^2 = 0,
     |e|^2 = |u x h / K - q/r|^2. Textbook, not looked up. Theorem 3 checks the algebra of |e|^2 exactly.
  3. `radical_sign` is sound only if Lemma a1 holds (a2-radical-sign-sound.md, sorry there).
     Lemma a3 of LEAF_B is not in this worktree; the linear-radical sign of a2 stands in for it,
     and the tower sign of a4-sign-tower stands in for the depth-2 numbers.
  4. Decimal numbers below are evidence, never proof (theorem 5).
No outside source was read.
"""

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import permutations
from math import isqrt
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign  # noqa: E402

getcontext().prec = 80


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


class Qr:
    """a + b sqrt(s) with s a positive rational: the field Q(r) for r^2 = s."""

    def __init__(self, a, b, s):
        self.a, self.b, self.s = Q(a), Q(b), Q(s)

    def __add__(self, o):
        o = o if isinstance(o, Qr) else Qr(o, 0, self.s)
        return Qr(self.a + o.a, self.b + o.b, self.s)

    __radd__ = __add__

    def __neg__(self):
        return Qr(-self.a, -self.b, self.s)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Qr) else Qr(-Q(o), 0, self.s))

    def __mul__(self, o):
        o = o if isinstance(o, Qr) else Qr(o, 0, self.s)
        return Qr(self.a * o.a + self.b * o.b * self.s, self.a * o.b + self.b * o.a, self.s)

    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - self.b * self.b * self.s
        return Qr(self.a / n, -self.b / n, self.s)

    def __eq__(self, o):
        return (self.a, self.b) == (o.a, o.b)

    def sign(self):
        return radical_sign([(self.a, Q(1)), (self.b, self.s)])

    def dec(self):
        return (
            Decimal(self.a.numerator) / Decimal(self.a.denominator)
            + (Decimal(self.b.numerator) / Decimal(self.b.denominator))
            * (Decimal(self.s.numerator) / Decimal(self.s.denominator)).sqrt()
        )


def sample(seed):
    rng = random.Random(seed)
    m = [Q(rng.randint(1, 9), rng.randint(1, 5)) for _ in range(3)]
    x = [[Q(rng.randint(-20, 20), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    v = [[Q(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    return m, x, v, Q(rng.randint(1, 5), rng.randint(1, 5))


def table(m, x, v, G, k):
    """The rational part of the state table for far body k. Inner pair is the other two, i < j."""
    i, j = [b for b in range(3) if b != k]
    Mp, M = m[i] + m[j], m[0] + m[1] + m[2]
    n, f = m[i] * m[j] / Mp, m[k] * Mp / M
    al, be = m[j] / Mp, m[i] / Mp
    q, u = sub(x[j], x[i]), sub(v[j], v[i])
    cx = [(m[i] * a + m[j] * b) / Mp for a, b in zip(x[i], x[j], strict=True)]
    cv = [(m[i] * a + m[j] * b) / Mp for a, b in zip(v[i], v[j], strict=True)]
    Y, V = sub(x[k], cx), sub(v[k], cv)
    s_r = dot(q, q)  # r_ij^2
    s_i = dot(
        [a + al * b for a, b in zip(Y, q, strict=True)] * 1,
        [a + al * b for a, b in zip(Y, q, strict=True)],
    )
    s_j = dot(
        [a - be * b for a, b in zip(Y, q, strict=True)],
        [a - be * b for a, b in zip(Y, q, strict=True)],
    )
    h2 = dot(cross(q, u), cross(q, u))  # |q x u|^2
    K = G * Mp
    T = n * dot(u, u) / 2 + f * dot(V, V) / 2  # kinetic energy in the centre frame
    return dict(
        i=i,
        j=j,
        k=k,
        Mp=Mp,
        M=M,
        n=n,
        f=f,
        al=al,
        be=be,
        q=q,
        u=u,
        Y=Y,
        V=V,
        s_r=s_r,
        s_ik=s_i,
        s_jk=s_j,
        h2=h2,
        K=K,
        T=T,
        YV=dot(Y, V),
        YY=dot(Y, Y),
    )


@theorem
def the_rational_scalars_are_rational_for_all_three_labellings():
    """r_ij^2, r_ik^2, r_jk^2 are the squared gaps of the input, whatever the labelling;
    the kinetic energy of the centre frame is (n/2)|u|^2 + (f/2)|V|^2 exactly; and
    L = n q x u + f Y x V is the angular momentum of the input about the centre of mass."""
    ok = True
    for seed in range(40):
        m, x, v, G = sample(seed)
        M = sum(m)
        vc = [sum(m[b] * v[b][c] for b in range(3)) / M for c in range(3)]
        xc = [sum(m[b] * x[b][c] for b in range(3)) / M for c in range(3)]
        t_direct = sum(m[b] * dot(sub(v[b], vc), sub(v[b], vc)) for b in range(3)) / 2
        L_direct = [
            sum(m[b] * cross(sub(x[b], xc), sub(v[b], vc))[c] for b in range(3)) for c in range(3)
        ]
        gaps = {
            frozenset((a, b)): dot(sub(x[a], x[b]), sub(x[a], x[b]))
            for a in range(3)
            for b in range(a)
        }
        for k in range(3):
            t = table(m, x, v, G, k)
            i, j = t["i"], t["j"]
            ok &= t["T"] == t_direct
            ok &= t["s_r"] == gaps[frozenset((i, j))]
            ok &= t["s_ik"] == gaps[frozenset((i, k))] and t["s_jk"] == gaps[frozenset((j, k))]
            Lin, Lout = cross(t["q"], t["u"]), cross(t["Y"], t["V"])
            L = [t["n"] * a + t["f"] * b for a, b in zip(Lin, Lout, strict=True)]
            ok &= L == L_direct
    return ok


@theorem
def u_has_no_inner_distance():
    """u = E_in - E = -(f/2)|V|^2 + G m_k (m_i/r_ik + m_j/r_jk). Zero test is exact (radical_sign)."""
    ok = True
    for seed in range(40):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            i, j = t["i"], t["j"]
            e_in = [
                (t["n"] * dot(t["u"], t["u"]) / 2, Q(1)),
                (-G * m[i] * m[j] / t["s_r"], t["s_r"]),
            ]
            e_tot = [
                (t["T"], Q(1)),
                (-G * m[i] * m[j] / t["s_r"], t["s_r"]),
                (-G * m[k] * m[i] / t["s_ik"], t["s_ik"]),
                (-G * m[k] * m[j] / t["s_jk"], t["s_jk"]),
            ]
            claimed = [
                (-t["f"] * dot(t["V"], t["V"]) / 2, Q(1)),
                (G * m[k] * m[i] / t["s_ik"], t["s_ik"]),
                (G * m[k] * m[j] / t["s_jk"], t["s_jk"]),
            ]
            diff = e_in + [(-a, x_) for a, x_ in e_tot] + [(-a, x_) for a, x_ in claimed]
            ok &= radical_sign(diff) == 0
    return ok


@theorem
def the_eccentricity_squared_lies_in_Q_of_r():
    """e^2 = |(u x h)/K - q/r|^2 equals 1 + h2 (|u|^2 - 2K/r)/K^2, exactly in Q(r), h = q x u."""
    ok = True
    for seed in range(60):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            s, K, q, u = t["s_r"], t["K"], t["q"], t["u"]
            h = cross(q, u)
            w = cross(u, h)  # u x h, rational vector
            invr = Qr(0, 1 / s, s)  # 1/r = sqrt(s)/s
            vec = [Qr(w[c] / K, 0, s) - invr * q[c] for c in range(3)]
            e2 = Qr(0, 0, s)
            for c in range(3):
                e2 = e2 + vec[c] * vec[c]
            formula = Qr(1, 0, s) + Qr(t["h2"] / K**2, 0, s) * (
                Qr(dot(u, u), 0, s) - Qr(2 * K, 0, s) * invr
            )
            ok &= e2 == formula
    return ok


def apsis_data(t, d):
    """eps<0 case. Returns (a, q(d)) as elements of Q(r), with eps = |u|^2/2 - K/r."""
    s, K, uu, h2 = t["s_r"], t["K"], dot(t["u"], t["u"]), t["h2"]
    invr = Qr(0, 1 / s, s)
    eps = Qr(uu / 2, 0, s) - Qr(K, 0, s) * invr
    a = Qr(-K / 2, 0, s) * eps.inv()
    qd = Qr(2 * d * d, 0, s) * eps + Qr(2 * K * d - h2, 0, s)
    return eps, a, qd


@theorem
def periapse_floor_test_needs_only_depth_one():
    """For eps < 0: periapse >= d  iff  d <= a  and  q(d) <= 0, q(rho) = 2 eps rho^2 + 2 K rho - h^2.

    Checked on random bound pairs: the depth-1 test (signs in Q(r)) against a(1-e) >= d computed
    with 80 digits. Evidence only. The proof is in the .md file (section 6). Cases within 1e-30 of
    a tie are skipped, and the count of cases checked must be large."""
    checked, ok = 0, True
    for seed in range(400):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, [[c / 6 for c in b] for b in v], G, k)
            for d in (Q(1, 2), Q(2), Q(5, 3), Q(7)):
                eps, a, qd = apsis_data(t, d)
                if eps.sign() >= 0:
                    continue
                e2 = Qr(1, 0, t["s_r"]) + Qr(2, 0, t["s_r"]) * eps * Qr(
                    t["h2"] / t["K"] ** 2, 0, t["s_r"]
                )
                e = e2.dec().sqrt()
                peri = a.dec() * (1 - e)
                if abs(peri - Decimal(d.numerator) / Decimal(d.denominator)) < Decimal("1e-30"):
                    continue
                fast = (a - d).sign() >= 0 and qd.sign() <= 0
                ok &= fast == (peri >= Decimal(d.numerator) / Decimal(d.denominator))
                checked += 1
    return ok and checked > 100


@theorem
def radial_speed_sign_is_the_sign_of_YV():
    """Rdot = (Y.V)/sqrt(Y.Y) has the sign of Y.V when Y.Y > 0; Rdot^2 = (Y.V)^2/(Y.Y) is rational.
    At Y = 0 the radial speed is undefined: the table must say 'no far body' there."""
    ok = True
    for seed in range(40):
        m, x, v, G = sample(seed)
        for k in range(3):
            t = table(m, x, v, G, k)
            if t["YY"] > 0:
                rd = (
                    Decimal(t["YV"].numerator)
                    / Decimal(t["YV"].denominator)
                    / (Decimal(t["YY"].numerator) / Decimal(t["YY"].denominator)).sqrt()
                )
                ok &= (rd > 0) == (t["YV"] > 0) and (rd < 0) == (t["YV"] < 0)
    return ok


@theorem
def the_critical_speed_is_not_in_the_table():
    """The critical outward speed of note 16 is a limit of a flow, not a scalar of the start."""
    return sorry(
        "P2 compares Rdot with the critical speed v* of note 16. v* is defined by a limit of "
        "the motion, may be irrational and is not shown to be algebraic; no formula is given here"
    )
