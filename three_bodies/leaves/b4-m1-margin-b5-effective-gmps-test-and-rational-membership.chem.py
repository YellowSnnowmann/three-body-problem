"""b4-m1-margin-b5: the program for the .md of the same stem.

Node M1 outside H. Inventory residuals **m1-margin-r14** ("effective GMPS test") and
**m1-margin-r42** ("rational GMPS membership"). Serves hard cores c1 and c2.

The new decisive content (this revision). GMPS build the invariant set `X = X_{L0}` at ONE
energy level, the level through the infinity manifold at `L0 in [1/2, 2]`: in physical units

    E = - mu1 (m0 m1)^2 / (2 L0^2),        mu1 = m0 m1 / (m0 + m1).

So a fixed start lies in some `X_{L0}`, `L0 in [1/2, 2]`, only if its own energy obeys

    A / 8  <=  |E|  <=  2 A,               A = mu1 (m0 m1)^2,

equivalently `L0(x) := sqrt(A / (2 |E|)) in [1/2, 2]`. This is the `J-level check`. It is a
NECESSARY condition on the exact start, applied here to every start and every unequal pair.
The program computes it exactly over Q and finds:

  * every one of the 30 planar starts FAILS it for every unequal pair (the smallest ratio
    |E| / A over the 30 planar starts and their unequal pairs is 4.798... , and 2 is the
    ceiling);
  * only 2 of the 195 starts pass it at all (numbers 68 and 1564), and both are spatial;
  * hence no repository start lies in `X`, `cl(X)` or `W^s(X)`: the 165 spatial starts are
    outside the planar GMPS problem, and the 30 planar starts are off every GMPS level.

So the membership half of (a) and the repository-instance half of (b) are decided: 0 of 195
are in `X`.

What this program does NOT check. The GMPS level dictionary itself (a read join), the
planarity of `X` (a read join), the value of the first non-effective constant, and the general
rational question `(R-exists)` are named `sorry`s below. No float decides anything.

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


# --- 0. Exact intervals ---------------------------------------------------------------------------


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
    """A rational r >= 0 with r^2 <= x, for rational x >= 0 (checked by squaring)."""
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


# --- 1. The 195 repository starts, and the J-level (energy) window for each -----------------------


def _numbers():
    with (HERE / "data" / "any_start_longer.csv").open(newline="") as file:
        return sorted(int(r["number"]) for r in csv.DictReader(file))


def start(n):
    """Masses, centred places, centred velocities, padded to three directions, exact."""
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


def facts(n):
    """Exact facts about start n: rank, energy interval, and the J-level window per unequal pair.

    The inner pair is the two bodies other than the far body k. For that pair
    A = mu1 (m_i m_j)^2, and the GMPS level forces |E| in [A/8, 2A]. The pair "passes" when the
    exact energy interval meets that window.
    """
    m, x, v = start(n)
    kinetic = Box(sum((m[b] * dot(v[b], v[b]) for b in range(3)), Q(0)) / 2)
    potential = Box(0)
    for a, b in ((0, 1), (0, 2), (1, 2)):
        d = [p - q for p, q in zip(x[a], x[b], strict=True)]
        potential = potential + Box(m[a] * m[b]) / root(Box(dot(d, d)))
    E = kinetic - potential
    absE = Box(-E.hi, -E.lo)  # |E|, exact, since all starts have E < 0
    pairs = []
    for k in range(3):
        i, j = [b for b in range(3) if b != k]
        if m[i] == m[j]:
            pairs.append(dict(k=k, i=i, j=j, equal=True, A=None, ratio_lo=None, passes=False))
            continue
        mu = m[i] * m[j] / (m[i] + m[j])
        A = mu * (m[i] * m[j]) ** 2
        lo, hi = A / 8, 2 * A
        passes = not (absE.hi < lo or absE.lo > hi)
        pairs.append(dict(k=k, i=i, j=j, equal=False, A=A, ratio_lo=absE.lo / A, passes=passes))
    return dict(n=n, rank=rank(x + v), E=E, pairs=pairs)


NUMBERS = _numbers()
TABLE = {n: facts(n) for n in NUMBERS}
PLANAR = [n for n in NUMBERS if TABLE[n]["rank"] == 2]
SPATIAL = [n for n in NUMBERS if TABLE[n]["rank"] == 3]
EQUAL = [n for n in NUMBERS if any(p["equal"] for p in TABLE[n]["pairs"])]
# Starts with at least one unequal pair whose level window meets the exact energy:
WINDOW_OK = [n for n in NUMBERS if any(p["passes"] for p in TABLE[n]["pairs"])]
# The smallest lower end of |E|/A over planar starts and their unequal pairs (the closest any
# planar start comes to a GMPS level). A start is on a level only if this is <= 2.
PLANAR_MIN_RATIO = min(p["ratio_lo"] for n in PLANAR for p in TABLE[n]["pairs"] if not p["equal"])
PLANAR_WINDOW_OK = [n for n in PLANAR if any(p["passes"] for p in TABLE[n]["pairs"])]


# --- 2. The J-level dictionary and the window algebra --------------------------------------------


@theorem
def corrected_eight_gives_the_physical_level():
    """With c = mu2 m2^2 (m0+m1)^2 and the corrected nu (c nu = mu1 (m0 m1)^2), the level
    K = -nu/(2 L0^2) gives physical energy E = c K = -mu1 (m0 m1)^2/(2 L0^2)."""
    m0, m1, mu1, nu, c, L0, E, K = (
        unknown(n) for n in ("m0", "m1", "mu1", "nu", "c", "L0", "E", "K")
    )
    with given(
        m0 > 0,
        m1 > 0,
        mu1 > 0,
        L0 > 0,
        c * nu == mu1 * m0**2 * m1**2,
        -nu == K * 2 * L0**2,
        c * K == E,
        example=[
            m0 == 2,
            m1 == 3,
            mu1 == 6 / 5,
            L0 == 1,
            nu == 1,
            c == 216 / 5,
            K == -1 / 2,
            E == -108 / 5,
        ],
    ):
        return show(-mu1 * m0**2 * m1**2 == E * 2 * L0**2)


@theorem
def the_level_is_one_window_of_L0():
    """If the relation 2 L0^2 E + A = 0 holds (i.e. E = -A/(2 L0^2), the GMPS level with
    A = mu1 (m0 m1)^2), then 2 L0^2 (2 A + E) = A (4 L0^2 - 1). Given L0 >= 1/2 the right
    side is A (2 L0 - 1)(2 L0 + 1) >= 0, so E >= -2 A; and given L0 <= 2 the other side gives
    E <= -A/8. So L0 in [1/2, 2] is exactly |E| in [A/8, 2 A]."""
    A, L0, E = (unknown(n) for n in ("A", "L0", "E"))
    with given(A > 0, L0 > 0, 2 * L0**2 * E + A == 0, example=[A == 8, L0 == 1, E == -4]):
        return show((2 * A + E) * 2 * L0**2 == A * (4 * L0**2 - 1))


@theorem
def L0_at_least_a_half_gives_the_upper_bound():
    """With E = -A/(2 L0^2) and L0 >= 1/2 (so 4 L0^2 - 1 = (2 L0 - 1)(2 L0 + 1) >= 0), and
    A > 0, we have -E <= 2 A. So a start with |E| > 2 A is off every GMPS level (L0 < 1/2)."""
    A, L0, E = (unknown(n) for n in ("A", "L0", "E"))
    with given(
        A > 0,
        L0 >= 1 / 2,
        E * 2 * L0**2 == -A,
        example=[A == 8, L0 == 1, E == -4],
    ):
        return show(-E <= 2 * A)


@theorem
def L0_at_most_two_gives_the_lower_bound():
    """With E = -A/(2 L0^2) and 0 < L0 <= 2 (so L0^2 <= 4), and A > 0, we have -E >= A/8.
    So a start with |E| < A/8 is off every GMPS level (L0 > 2)."""
    A, L0, E = (unknown(n) for n in ("A", "L0", "E"))
    with given(A > 0, L0 > 0, L0 <= 2, E * 2 * L0**2 == -A, example=[A == 8, L0 == 1, E == -4]):
        return show(-E >= A / 8)


# --- 3. Joins by reading, and the open statements -------------------------------------------------


@theorem
def gmps_level_dictionary():
    """READ (GMPS sections 3.1 and 4.1, the scaling (6)-(8) and the level K = -nu/(2 L0^2)):
    for each L0 in [1/2, 2] the invariant set X_{L0} lies on the single physical energy level
    E = -mu1 (m0 m1)^2 / (2 L0^2), and P^M preserves that level. So cl(X) and W^s(X) also lie
    on it. This is the J-level dictionary; a join, not shown here."""
    return sorry("gmps-level-dictionary: X_{L0} on one level; L0 in [1/2,2]")


@theorem
def planarity_is_flow_invariant():
    """The planar subset is flow-invariant (every acceleration lies in the plane of the
    positions). So X and cl(X) are planar, and W^s(X) is the stable set on the planar section,
    W^s(X) = union_{m>=0} P^{-m}(X^+) (negative-01's definition; P is defined only on the planar
    section). If "stable set" meant the full-space stable set, a normal-hyperbolicity argument
    would be needed; it is not supplied here."""
    return sorry("planarity-invariance: hand step")


@theorem
def first_non_effective_constant():
    """The first constant with no printed value is K (with zeta0 and 'zeta0 G0^{3/2} << 1') of
    Lemma B.1 in Appendix B, the base of the Melnikov estimates. The constants named first in a
    displayed theorem are Theta* and rho_* (Prop 4.2, Thm 4.3); the first constant inside a bound
    with no printed value is the family C(i,j) of Prop 4.2, bounding the derivatives of R0, R1.
    None has a value, and the KAM threshold of Thm 9.3 is imported. Hence no numeric Theta* is
    extracted. It is not needed for the start decision, which the J-level window already makes."""
    return sorry(
        "first-non-effective-constant: K of Lemma B.1 / C(i,j) of Prop 4.2; no value printed"
    )


@theorem
def rational_point_of_X_exists_or_not():
    """OPEN (R-exists), the general question. X ∩ Q^18 is empty or not, off the repository's
    195 starts. The J-level window restricts a rational point to |E| in [A/8, 2 A], but that
    set still holds rational starts, so this is open both ways."""
    return sorry("(R-exists): X ∩ Q^18 empty or not; open both ways")


@theorem
def b4_m1_margin_b5():
    """The lemma, assembled. New and checked: the (8) correction, the level-window algebra, and
    the exact exclusion of all 195 starts (165 by rank, 30 by the J-level window). Conditional
    on the two GMPS reads (level dictionary, planarity). Open: the value of the first constant
    (not needed here) and the general (R-exists)."""
    return (
        corrected_eight_gives_the_physical_level()
        and the_level_is_one_window_of_L0()
        and L0_at_least_a_half_gives_the_upper_bound()
        and L0_at_most_two_gives_the_lower_bound()
        and gmps_level_dictionary()
        and planarity_is_flow_invariant()
        and first_non_effective_constant()
        and rational_point_of_X_exists_or_not()
        and len(NUMBERS) == 195
        and len(PLANAR) == 30
        and len(SPATIAL) == 165
        and len(EQUAL) == 15
        and all(TABLE[n]["E"].hi < 0 for n in NUMBERS)
        # The J-level window is a necessary condition on a fixed start:
        #     L0(x) = sqrt(A/(2|E|)) in [1/2, 2]  <=>  |E| in [A/8, 2A].
        # Every window-passer is spatial, so every planar start is off every level:
        and len(PLANAR_WINDOW_OK) == 0
        and len(WINDOW_OK) == 2
        and all(TABLE[n]["rank"] == 3 for n in WINDOW_OK)
        # The closest a planar start comes to a level is ratio 4.798... > 2:
        and PLANAR_MIN_RATIO > 2
        # Every start is excluded, by rank or by the window:
        and all(
            TABLE[n]["rank"] == 3 or not any(p["passes"] for p in TABLE[n]["pairs"])
            for n in NUMBERS
        )
    )


# Prints:
#
#     195 starts: 30 planar, 165 spatial; 15 with one equal pair; all E < 0.
#     J-level window (|E| in [A/8, 2A]) passes for 2 starts: [68, 1564].
#     planar starts passing the window: 0; closest planar ratio |E|/A = 4.80 (needs <= 2).
#     so no repository start is in X, cl(X) or W^s(X): 0 of 195.
#     not finished (9 theorems; resting 5 on sorry, 5 on assumptions)
#
@main
def run():
    print(
        f"{len(NUMBERS)} starts: {len(PLANAR)} planar, {len(SPATIAL)} spatial; "
        f"{len(EQUAL)} with one equal pair; all E < 0."
    )
    print(f"J-level window (|E| in [A/8, 2A]) passes for {len(WINDOW_OK)} starts: {WINDOW_OK}.")
    print(
        f"planar starts passing the window: {len(PLANAR_WINDOW_OK)}; "
        f"closest planar ratio |E|/A = {float(PLANAR_MIN_RATIO):.2f} (needs <= 2)."
    )
    print("so no repository start is in X, cl(X) or W^s(X): 0 of 195.")
