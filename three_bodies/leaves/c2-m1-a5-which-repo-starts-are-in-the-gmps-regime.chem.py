"""c2-m1 a5: which of the 195 starts of any_start_map.py could lie in the regime of GMPS?

GMPS is Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (read: sections 1, 3.1, 3.2, 4.1 to 4.3,
the statements of Prop 4.2 and Thm 4.3, 4.5, 4.7; sections 5 to 13 not read).

Joins made by reading, which no program checks (each is a named sorry below):

- `gmps_size_is_the_energy_level_invariant` (J-level). GMPS work on one energy level
  K = -nu/(2 L0^2) of the scaled Hamiltonian (14)/(16), with L0 fixed in [1/2, 2], and the total angular
  momentum Theta = G + Gamma (13) as a parameter. The scaling of section 3.1 leaves Gamma and G alone and
  divides H by c = mu2 m2^2 (m0+m1)^2. The physical scaling x -> lam x, t -> lam^(3/2) t carries one
  level to another. So an orbit lies on an X built at (L0, Theta) only if L0 * TE >= Theta*(L0), where
  TE^2 = 2 |E| Theta^2 / (mu^3 M^2) is fixed by the start (mu, M: reduced and total mass of the pair).
  This uses c nu = mu1 (m0 m1)^2, derived by hand from (6) and the scaling. Eq (8) as printed has
  nu = mu1 m0 m1 / (mu2 m2 (m0+m1)), without the squares: read as a misprint (J-nu in the .md).
- `gmps_statements_have_no_effective_theta_star` (J-star). Prop 4.2, Thm 4.3, 4.5 assert "there
  exists Theta* >> 1"; Thm 4.7 says "take Theta >> 1 large enough". No number is given, the constants
  C(i, j), C(i, j, k) of Prop 4.2 are "independent of Theta" with no value, and Theta* may depend on L0
  and on the masses. Proofs not read.
- `osculating_eccentricity_stays_small_on_X` (J-ecc). On an orbit of X the osculating pair stays
  bound and |eta| Theta^(3/2) <= rho* at every time, not only on the domain D~ of Thm 4.5. Not read.
- J-rho (no sorry, it is in the statement of A2): "0 < rho* << 1" is read as rho* <= 1.
- `repo_answers_and_float_far_bodies` (J-tab). The answers (hit, leaves, late, waiting) and the float
  far bodies are columns of data/any_start_longer.csv and data/b_anypair_cases.csv. Not rerun.

Checked here by exact arithmetic (no float decides anything): the start of each number, drawn by
`any_start_map.draw("litmas", n)`; planarity (rank); E < 0; the equal pairs; for each far body k the
pair data (bound or not, e^2, That^2) and the conserved size TE^2. Square roots are enclosed by
rational intervals whose ends are checked by squaring. Theorems A1 and A2 are computed checks over the
195 starts, resting on the joins named above.
"""

import csv
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from chemlean import *

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import any_start_map  # noqa: E402

DIGITS = 10**30


# --- 0. Exact intervals ----------------------------------------------------------------------------


class Box:
    """A closed interval [lo, hi] with exact rational ends."""

    def __init__(self, lo, hi=None):
        self.lo, self.hi = Q(lo), Q(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("empty interval")

    def __add__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        return Box(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Box) else Box(o)))

    def __rsub__(self, o):
        return Box(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        p = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return Box(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, Box) else Box(o)
        if not (o.lo > 0 or o.hi < 0):
            raise ZeroDivisionError("interval holds 0")
        return self * Box(1 / o.hi, 1 / o.lo)


def root_below(x):
    """A rational r with r >= 0 and r^2 <= x, for rational x >= 0 (checked by squaring)."""
    x = Q(x)
    r = Q(isqrt(x.numerator * DIGITS * DIGITS // x.denominator), DIGITS)
    if not (r >= 0 and r * r <= x):
        raise ArithmeticError("root_below")
    return r


def root_above(x):
    r = root_below(x) + Q(1, DIGITS)
    if not r * r >= Q(x):
        raise ArithmeticError("root_above")
    return r


def root(box):
    """An interval holding sqrt(t) for every t >= 0 in the box (sqrt is increasing)."""
    return Box(root_below(max(box.lo, Q(0))), root_above(max(box.hi, Q(0))))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), Q(0))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def rank(vectors):
    rows, r = [list(v) for v in vectors], 0
    for c in range(3):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


# --- 1. The 195 starts, exactly -------------------------------------------------------------------


def _rows(name):
    with (HERE / "data" / name).open(newline="") as file:
        return {int(r["number"]): r for r in csv.DictReader(file)}


LONGER = _rows("any_start_longer.csv")
CASES = _rows("b_anypair_cases.csv")
NUMBERS = sorted(LONGER)


def start(n):
    """Masses, places and velocities in the centre-of-mass frame, padded to three directions."""
    drawn = any_start_map.draw("litmas", n)
    m = [row[0] for row in drawn]
    x = [list(row[1]) + [Q(0)] * (3 - len(row[1])) for row in drawn]
    v = [list(row[2]) + [Q(0)] * (3 - len(row[2])) for row in drawn]
    M = sum(m)
    xc = [sum(m[b] * x[b][c] for b in range(3)) / M for c in range(3)]
    vc = [sum(m[b] * v[b][c] for b in range(3)) / M for c in range(3)]
    x = [[a - b for a, b in zip(p, xc, strict=True)] for p in x]
    v = [[a - b for a, b in zip(p, vc, strict=True)] for p in v]
    return m, x, v


def scalars(n):
    """Everything this leaf needs about start n, as exact numbers or exact intervals.

    For far body k the pair is (i, j), mu = m_i m_j / M, M = m_i + m_j, q = x_j - x_i, w = v_j - v_i,
    eps = |w|^2/2 - M/|q| (Kepler energy per reduced mass), h = q x w. Then, with Theta = |angular
    momentum| and E the energy:
      e^2 = 1 + 2 eps |h|^2 / M^2, T^2 = Theta^2 (-2 eps) / (mu^2 M^2)  (Theta over the osculating L),
      TE^2 = 2 |E| Theta^2 / (mu^3 M^2)  (Theta over the L of the energy level: conserved),
      GE^2 = 2 |E| |Lvec - mu h|^2 / (mu^3 M^2)  (outer angular momentum over the same L).
    """
    m, x, v = start(n)
    kinetic = sum((m[b] * dot(v[b], v[b]) for b in range(3)), Q(0)) / 2
    potential = Box(0)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        d = [p - q for p, q in zip(x[a], x[b], strict=True)]
        potential = potential + Box(m[a] * m[b]) / root(Box(dot(d, d)))
    E = kinetic - potential
    L = [sum(m[b] * cross(x[b], v[b])[c] for b in range(3)) for c in range(3)]
    theta2 = dot(L, L)
    pairs = []
    for k in range(3):
        i, j = [b for b in range(3) if b != k]
        M, mu = m[i] + m[j], m[i] * m[j] / (m[i] + m[j])
        q = [b - a for a, b in zip(x[i], x[j], strict=True)]
        w = [b - a for a, b in zip(v[i], v[j], strict=True)]
        h = cross(q, w)
        eps = dot(w, w) / 2 - Box(M) / root(Box(dot(q, q)))
        outer = [L[c] - mu * h[c] for c in range(3)]
        p = dict(k=k, equal=m[i] == m[j])
        p["TE2"] = (-E) * (2 * theta2 / (mu**3 * M**2))
        p["GE2"] = (-E) * (2 * dot(outer, outer) / (mu**3 * M**2))
        p["bound"] = True if eps.hi < 0 else (False if eps.lo >= 0 else None)
        if p["bound"]:
            p["T2"] = (-2 * eps) * (theta2 / (mu**2 * M**2))
            p["e2"] = 1 + 2 * eps * (dot(h, h) / M**2)
        pairs.append(p)
    return dict(n=n, rank=rank(x + v), E=E, theta2=theta2, pairs=pairs)


TABLE = {n: scalars(n) for n in NUMBERS}
PLANAR = [n for n in NUMBERS if TABLE[n]["rank"] == 2]


def unequal_pairs(n):
    return [p for p in TABLE[n]["pairs"] if not p["equal"]]


# --- 2. Algebra of the GMPS domain ----------------------------------------------------------------


@theorem
def one_minus_root_is_at_least_half_the_square():
    """s = 1 - sqrt(1 - u) >= u/2 for 0 <= u < 1 (u = e^2)."""
    u, r = unknown("u"), unknown("r")
    with given(u >= 0, u < 1, r >= 0, r * r == 1 - u):
        return show(1 - r >= u / 2)


@theorem
def the_conserved_size_does_not_change_under_scaling():
    """x -> lam x, t -> lam^(3/2) t sends Theta^2 to lam Theta^2 and E to E / lam, so TE^2 is fixed."""
    lam, th2, E, c = unknown("lam"), unknown("th2"), unknown("E"), unknown("c")
    with given(lam > 0, E < 0, c > 0):
        return show(2 * (-(E / lam)) * (lam * th2) / c == 2 * (-E) * th2 / c)


@theorem
def scaled_theta_is_L0_times_the_conserved_size():
    """On the level of L0: L_E^2 = mu^3 M^2 / (2|E|) becomes L0^2 after scaling, Theta becomes
    Theta L0 / L_E. So Theta_GMPS^2 = L0^2 TE^2, and with L0 <= 2, Theta_GMPS >= Theta* needs
    4 TE^2 >= Theta*^2."""
    L0, TE2, ts = unknown("L0"), unknown("TE2"), unknown("ts")
    with given(L0 > 0, L0 <= 2, TE2 >= 0, ts > 0, L0 * L0 * TE2 >= ts * ts):
        return show(4 * TE2 >= ts * ts)


@theorem
def the_circle_test_in_the_level_units():
    """With kappa = L0 / L_E the action scale, |eta|^2 = kappa L_osc s and Theta_G = kappa Theta,
    so |eta|^2 Theta_G^3 = L0^4 s TE^4 / T. For L0 >= 1/2 this is >= s TE^4 / (16 T). If that
    exceeds rho^2, no L0 in [1/2, 2] passes."""
    L0, s, A, rho = unknown("L0"), unknown("s"), unknown("A"), unknown("rho")
    with given(L0 >= 1 / 2, L0 <= 2, s >= 0, A >= 0, s * A / 16 > rho**2):
        return show(L0**4 * s * A > rho**2)


@theorem
def a_larger_theta_star_only_shrinks_the_set():
    """If Theta* <= Theta** and Theta >= Theta** then Theta >= Theta*."""
    a, b, th = unknown("a"), unknown("b"), unknown("th")
    with given(a <= b, th >= b):
        return show(th >= a)


# --- 3. Joins --------------------------------------------------------------------------------------


@theorem
def gmps_size_is_the_energy_level_invariant():
    return sorry(
        "GMPS sections 3.1, 4.1 (read): X lies on the level K = -nu/(2 L0^2) with Theta = G + Gamma "
        "fixed, and c nu = mu1 (m0 m1)^2 (derived by hand; (8) as printed lacks the squares)"
    )


@theorem
def gmps_statements_have_no_effective_theta_star():
    return sorry(
        "GMPS Prop 4.2, Thm 4.3, 4.5, 4.7 only assert that some Theta* >> 1 exists, with constants "
        "C(i, j) and kappa~0, M(kappa~) given no value; sections 5 to 13 not read"
    )


@theorem
def osculating_eccentricity_stays_small_on_X():
    return sorry(
        "on every orbit of X the osculating pair is bound with |eta| Theta^(3/2) <= rho* at all "
        "times, not only on the domain of Thm 4.5 (not read; cf. c5-s2tail-A1 J-G)"
    )


@theorem
def repo_answers_and_float_far_bodies():
    return sorry("answers and float far bodies are read from the repo tables, not rerun here")


# --- 4. Exact facts about the 195 starts ----------------------------------------------------------


@theorem
def there_are_195_starts_30_planar_165_spatial():
    ranks = [TABLE[n]["rank"] for n in NUMBERS]
    return len(NUMBERS) == 195 and ranks.count(2) == 30 and ranks.count(3) == 165


@theorem
def every_start_has_energy_below_zero():
    """Exact: the upper end of the interval for E is negative (no table is read)."""
    return all(TABLE[n]["E"].hi < 0 for n in NUMBERS)


EQUAL = [n for n in NUMBERS if any(p["equal"] for p in TABLE[n]["pairs"])]


@theorem
def fifteen_starts_hold_an_equal_pair_and_none_two():
    """Exact on the masses. A start with two equal pairs would have all three masses equal."""
    twice = [n for n in NUMBERS if sum(p["equal"] for p in TABLE[n]["pairs"]) > 1]
    return len(EQUAL) == 15 and twice == []


@theorem
def every_pair_is_decided_bound_or_not():
    """The interval for eps never holds 0 at these digits, for all 585 pairs."""
    return all(p["bound"] is not None for n in NUMBERS for p in TABLE[n]["pairs"])


A1 = Q(1653)
A2 = Q(777, 100)


@theorem
def theorem_A1_by_conserved_quantities_only():
    """For every Theta* > 1653 (all L0), no planar start lies on an orbit of X for any unequal pair.

    Needs only J-level: 4 TE^2 < 1653^2 for every planar start and unequal pair. The largest is
    start 726, k = 0 (TE about 826.5). Spatial starts are outside GMPS by rank."""
    small = all(4 * p["TE2"].hi < A1 * A1 for n in PLANAR for p in unequal_pairs(n))
    return (
        small
        and scaled_theta_is_L0_times_the_conserved_size()
        and gmps_size_is_the_energy_level_invariant()
    )


def excluded_by_circle(p):
    """Lower end of s TE^4 / (16 T) > 1, with s = 1 - sqrt(1 - e^2) enclosed exactly."""
    s = 1 - root(1 - p["e2"])
    T = root(p["T2"])
    value = s * p["TE2"] * p["TE2"] / (16 * T)
    return value.lo > 1


def candidates(numbers):
    return [
        (n, p)
        for n in numbers
        for p in unequal_pairs(n)
        if p["bound"] and not excluded_by_circle(p)
    ]


@theorem
def theorem_A2_with_the_circle_test():
    """For every Theta* > 7.77 (all L0) and rho* <= 1, no planar start lies on an orbit of X.

    Adds J-ecc: a pair unbound at the start, or with s TE^4 / (16 T) > 1, is never the pair of X.
    The largest TE of a pair that passes is start 341, k = 1 (TE about 3.88, a late start)."""
    small = all(4 * p["TE2"].hi < A2 * A2 for n, p in candidates(PLANAR))
    return (
        small
        and the_circle_test_in_the_level_units()
        and one_minus_root_is_at_least_half_the_square()
        and theorem_A1_by_conserved_quantities_only()
        and osculating_eccentricity_stays_small_on_X()
    )


# --- 5. The table ---------------------------------------------------------------------------------


def two_places(box):
    """The upper end of a box, rounded up to two decimals, as text."""
    x = box.hi
    c = -((-x.numerator * 100) // x.denominator)
    return f"{c // 100}.{c % 100:02d}"


def cell(p):
    tag = "eq " if p["equal"] else ""
    te = two_places(root(p["TE2"]))
    ge = two_places(root(p["GE2"]))
    if not p["bound"]:
        return f"{tag}unb {te}/{ge}"
    e = two_places(root(p["e2"]))
    t = two_places(root(p["T2"]))
    mark = "C" if not p["equal"] and not excluded_by_circle(p) else "x"
    return f"{tag}{mark} {te}/{ge}/{t}/{e}"


# Prints one line for each of the 195 starts: number, rank, answer, float far bodies, then for
# k = 0, 1, 2 the pair code and TE/GE/T/e (upper ends, two places). See the .md for the codes.
@main
def table():
    for n in NUMBERS:
        far = CASES[n]["float far bodies"] if n in CASES else "-"
        cells = " | ".join(cell(p) for p in TABLE[n]["pairs"])
        print(f"| {n} | {TABLE[n]['rank']} | {LONGER[n]['answer']} | {far or '-'} | {cells} |")
