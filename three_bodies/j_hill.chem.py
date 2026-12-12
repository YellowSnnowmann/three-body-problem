"""Hill stability for the 195 starts, exactly: which pair it keeps, and what that gives toward J.

Leaf B of `the_end_state` asks for a set J that the motion carries from turn to turn. Hill
stability is the one wall that energy and spin do give: it keeps *one pair* apart from the third
body for ever, and the third may still leave. Here it is computed exactly for all 195 starts, and
its reach is measured. Run `uv run python examples/three_bodies/j_hill_map.py` for the table
(`data/j_hill/table.csv`, 3.5 minutes); this program checks its theorems and prints the counts.

**Sources.** The idea is Marchal and Saari (1975) and Marchal and Bozis (1982): the integrals E
and c close off regions of shape. Szebehely and Gladman (1993) use it for planets. I read none of
these; I read Barnes and Greenberg (arXiv:astro-ph/0607210), whose statement is in note 7, and the
repo's own `tree_who_can_leave`. Moulton (1910, one Euler shape for each order, **not read**) and
the Morse count of critical points (**textbook**, not read) are used where marked.

**The criterion, in the words of this repo.** G = g, M all mass, P = m1 m2 + m1 m3 + m2 m3.
f = U^2 I of a shape (U the stored energy, I = sum of m_i m_j d_ij^2 / M) does not change if all
lengths grow alike. Sundman: f >= K = -2 E c^2 at every time (`tree_who_can_leave`). So the shape
stays where f >= K. The least f is the triangle, g^2 P^3 / M (`the_triangle_is_the_least_shape`).
The Euler shapes (three on a line, body i between) are saddles: f there is the least of f on the
line, a
root of Euler's quintic (`euler_polynomial`), found as a fraction pair that encloses it.
The set f >= K has three pieces round the three pair collisions when K is above all three Euler
values, and pair (i, j) is cut off from the others when K is above the values of i and j. This
is the Hill test. The rough test of `tree_who_can_leave` (K > 4 f of the triangle) and its sharp
test (f at equal spacing on the line,
`the_line_number_in_the_middle_is_the_number_of_the_sharp_test`)
are weaker. The exact Euler value is the lower: 25/2 against 25/2 for equal masses, and 307.53
against 309.33 for masses 1, 2, 3 (body 0 between). The rough test is 2.9 times above for equal
masses.

**A certificate without the topology.** `hill_circle` needs no Morse theory. Let rho be the
distance of the third body from the middle of the pair, and s a fraction. On the circle "pair =
s rho" the number f is largest when the three are on a line (the pulls are convex in the cosine of
the angle, **by hand**), and that is a fraction (`circle_number`). If K is above it and the start is
inside (pair < s rho, exact), then **pair < s rho at every time**, until the pair hits: the ratio is
continuous and cannot reach s, where f < K (**by hand**: first time of reaching). K above the circle
number is an exact test of a sum of square roots (`spin_number_sign`, by `the_tree._spare`).

**Findings, from a real run** (the numbers are below).

1. **Hill keeps a pair for 8 of the 195, not 7.** The 7 of "one energy" and start 1320, which is in
   "one energy, of any pair" and fails the sharp test. The Euler test and the circle agree on all 8:
   K is above all three Euler values, and one circle holds the start. The pair is (0,1), (0,2)
   or (1,2) in 3, 4 and 1 of them: it is any pair, as the masses are drawn. No other start has two
   Euler values below K. Four have one (101, 551, 1059, 1561) and 183 have none.
2. **For 183 of the 195 the test fails at its root, not by a little.** K is below the triangle's f
   for 181: the integrals then forbid no shape at all. The pair that comes nearest needs K larger
   by a factor
   of 1.012 to 1918 (half by 2.75). 13 are within 20%: K is a number of E c^2, so E would have to
   be that much deeper at the same c. The 165 starts "one energy, of any pair" have no kept
   pair for this reason, and not because of how the test is made.
3. **What a kept pair gives** (`a_pair_within_s_of_the_far_body_is_at_most_Gamma_over_w`, proved):
   the pair is never wider than Gamma / w, from 0.29 to 1.6 (G = 1, in the units of the start).
   And only the third body can be far from the others
   (`a_pair_within_s_of_the_far_body_is_never_the_far_one_itself`
   with 8 (1 - a s) > s, true on all 8): so the far body is the same on every trip, as the
   reduction of
   `the_end_state` for "one energy" needs. These are upper bounds on the pair.
4. **What it does not give.** *No lower bound on the pair*: the pair's own collision is in the
   region (start 314 is one of the 8 and the long run found a hit). *No margin e of the pair's
   energy*: that needs a lower bound on E_pair - E at the turns of the third. The wall allows a
   pair as tight as
   it likes, and a tight pair is what lets the third leave.
   `a_start_that_hill_holds_can_still_lose_its_third`
   of `what_staying_rests_on` shows it with an exact start (not re-run here: it takes 3 minutes).
   Hill and staying pull against each other: Hill is a wall on the tight side, and C needs the wall
   on the loose side.
5. **The ratio is not small.** The circle that holds is at s from 0.64 to 0.83, and the starts are
   at
   0.06 to 0.31. A wall at 0.6 is not the nested pair with a tiny ratio that Fejoz's theorem
   needs (note 9). It does not improve on that road.

**Status.** Proved: the 6 theorems here, with the two by-hand steps above and the Morse count
(for the Euler test only). Exact: all yes and no of the table. Float: only the printed ratios, and
the
"circle" scan uses no float. Open: B for the 8, as before.

**What a reader has to check.** That `circle_number` is the largest f on its circle (convexity, by
hand), and that `euler_polynomial` is the slope of f (`the_circle_is_never_below_the_saddle` and the
equal-mass value 25/2 test it, not the derivation). That `rows()` is the table of `j_hill_map.py`.
"""

import csv
from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from types import SimpleNamespace

from chemlean import *
from chemlean.library import check_once

_HERE = Path(__file__).resolve().parent
use("the_tree")  # Checked once, and kept. Its private names are reached from here.
_tree = SimpleNamespace(**check_once(_HERE / "the_tree.chem.py").names)

_PAIRS = ((0, 1), (0, 2), (1, 2))


# --- The numbers of a shape, exactly. ---
# G is g, and the shape number of a shape of the three is f = U^2 I, with U = the stored energy and
# I = the sum over pairs of m_i m_j d_ij^2 / M. Sundman: f >= K = -2 E c^2 at every time.


def lagrange_number(masses, g):
    """f of the equilateral triangle, any size: g^2 P^3 / M. The least f of all shapes."""
    products = masses[0] * masses[1] + masses[0] * masses[2] + masses[1] * masses[2]
    return g**2 * products**3 / sum(masses)


def line_number(masses, i, a, b, g):
    """f of three on a line with body i in the middle, a from the next body j and b from k."""
    j, k = (n for n in range(3) if n != i)
    p, q, r = masses[i] * masses[j], masses[i] * masses[k], masses[j] * masses[k]
    stored = g * (p / a + q / b + r / (a + b))
    return stored**2 * (p * a**2 + q * b**2 + r * (a + b) ** 2) / sum(masses)


def _times(one, other):
    """The product of two polynomials, as lists of coefficients from the constant up."""
    out = [Fraction(0)] * (len(one) + len(other) - 1)
    for n, x in enumerate(one):
        for m, y in enumerate(other):
            out[n + m] += x * y
    return out


def _plus(one, other):
    size = max(len(one), len(other))
    return [
        (one[n] if n < len(one) else 0) + (other[n] if n < len(other) else 0) for n in range(size)
    ]


def _at(poly, t):
    total = Fraction(0)
    for x in reversed(poly):
        total = total * t + x
    return total


def euler_polynomial(masses, i):
    """Q(t), whose sign is that of the slope of f along the line, with t = d_ij / d_ik.

    With U(t) = p/t + q + r/(t+1) and M I(t) = p t^2 + q + r (t+1)^2, the slope of f = U^2 I has
    the sign of 2 U' I + U I'. Times M t^2 (t+1)^2 that is Q = B t (t+1) (M I)' - 2 A (M I), with
    A = p (t+1)^2 + r t^2 and B = U t (t+1) = p (t+1) + q t (t+1) + r t. It is of degree 5, and it
    is Euler's quintic. Its coefficients are fractions, from t^0 up.
    """
    j, k = (n for n in range(3) if n != i)
    p, q, r = masses[i] * masses[j], masses[i] * masses[k], masses[j] * masses[k]
    area = _plus([p, 2 * p, p], [0, 0, r])
    bee = _plus(_plus([p, p], [0, q, q]), [0, r])
    size = _plus(_plus([0, 0, p], [q]), _times([r], [1, 2, 1]))
    slope = _plus([0, 2 * p], [2 * r, 2 * r])
    line = _times([0, 1], [1, 1])
    return _plus(_times(_times(bee, line), slope), [-2 * x for x in _times(area, size)])


def euler_bounds(masses, i, g, halvings=60):
    """(low, high), fractions with the value of f at the Euler shape that has body i between.

    The value is the least of f on the line (Moulton, 1910: one such shape for each order, which
    here is `exactly one sign change in Q`, by Descartes' rule, and is checked). It is found by
    halving a bracket of the root of Q with exact signs. f falls in t for U and grows in t for I,
    so the two ends of the bracket enclose f. For each shape of the three, f is at least this.
    """
    j, k = (n for n in range(3) if n != i)
    poly = euler_polynomial(masses, i)
    signs = [x > 0 for x in poly if x != 0]
    if sum(1 for a, b in pairwise(signs) if a != b) != 1:
        raise ChemError("Euler's quintic has not exactly one sign change: the masses are unusual")
    low, high = Fraction(1), Fraction(1)
    while _at(poly, low) >= 0:
        low /= 2
    while _at(poly, high) <= 0:
        high *= 2
    for _ in range(halvings):
        middle = (low + high) / 2
        sign = _at(poly, middle)
        if sign == 0:
            low = high = middle
            break
        low, high = (middle, high) if sign < 0 else (low, middle)
    p, q, r = masses[i] * masses[j], masses[i] * masses[k], masses[j] * masses[k]

    def stored(t):
        return g * (p / t + q + r / (t + 1))

    def size(t):
        return (p * t**2 + q + r * (t + 1) ** 2) / sum(masses)

    return stored(high) ** 2 * size(low), stored(low) ** 2 * size(high)


def circle_number(masses, i, j, s, g):
    """The most f has when pair (i, j) is s times as wide as the far body is from its middle.

    Let rho be the distance of body k from the centre of the pair, and the pair r = s rho. Then
    I = (m_i m_j / (m_i + m_j)) r^2 + (m_k (m_i + m_j) / M) rho^2 is fixed. The pulls of k are
    sums of m / d with d^2 = rho^2 + (a r)^2 + 2 a r rho x, x the cosine of the angle, which is
    convex in x. So the most is at x = 1 or x = -1, when the three are on a line, and both are
    worked out here. `None` if the circle is not inside the shapes at all (s a >= 1).
    """
    k = 3 - i - j
    mi, mj, mk, every = masses[i], masses[j], masses[k], sum(masses)
    a, b = mj / (mi + mj), mi / (mi + mj)
    if max(a, b) * s >= 1:
        return None
    size = mi * mj / (mi + mj) * s**2 + mk * (mi + mj) / every
    best = Fraction(0)
    for way in (1, -1):
        stored = g * (mi * mj / s + mk * mi / (1 + way * a * s) + mk * mj / (1 - way * b * s))
        best = max(best, stored**2 * size)
    return best


def pair_size_bound(masses, i, j, s, g, w):
    """Gamma / w, with Gamma = g (m_i m_j + s m_k m_i / (1 - a s) + s m_k m_j / (1 - b s)).

    A pair that is within s of the far body is never wider than this, by
    `a_pair_within_s_of_the_far_body_is_at_most_Gamma_over_w` and w = -E.
    """
    k = 3 - i - j
    mi, mj, mk = masses[i], masses[j], masses[k]
    a, b = mj / (mi + mj), mi / (mi + mj)
    gamma = g * (mi * mj + s * mk * mi / (1 - a * s) + s * mk * mj / (1 - b * s))
    return gamma / w


# --- What a start gives, decided exactly. ---


def spin_squared(start):
    """c^2, the squared size of the spin about the centre, exactly."""
    masses, places, speeds = start.masses, start.places, start.velocities
    every = sum(masses)
    total = Fraction(0)
    for a in range(len(places[0])):
        for b in range(a):
            part = Fraction(0)
            for i, j in _PAIRS:
                across = places[j][a] - places[i][a]
                other = places[j][b] - places[i][b]
                pace_a, pace_b = speeds[j][a] - speeds[i][a], speeds[j][b] - speeds[i][b]
                part += masses[i] * masses[j] * (across * pace_b - other * pace_a) / every
            total += part**2
    return total


def spin_number_sign(start, bound):
    """The sign of K - bound, K = -2 E c^2, for a fraction `bound`, decided exactly.

    E = (kinetic) - sum of sqrt(u), so K - bound has the sign of
    sqrt(u1) + sqrt(u2) + sqrt(u3) - kinetic - bound / (2 c^2).
    """
    moving, roots = _tree._energy_parts(start.masses, start.places, start.velocities, start.g)
    spin = spin_squared(start)
    if spin == 0:
        return -1 if bound >= 0 else 1
    return _tree._spare(-(moving + bound / (2 * spin)), roots, True)


def ratio_squared(start, i, j):
    """(width of the pair / distance of the third from its centre)^2 at the start, exactly."""
    places, masses = start.places, start.masses
    k = 3 - i - j
    pair = sum((a - b) ** 2 for a, b in zip(places[i], places[j], strict=True))
    one, two = masses[i], masses[j]
    centre = [(one * x + two * y) / (one + two) for x, y in zip(places[i], places[j], strict=True)]
    far = sum((a - b) ** 2 for a, b in zip(centre, places[k], strict=True))
    return pair / far


def hill_circle(start, i, j, steps=512):
    """The best certified s for pair (i, j): K > circle_number(s) and the start has ratio < s.

    The s tried are n / steps. K > circle_number(s) is easiest where the circle number is least, so
    only that one s is tested, exactly. Returns (s, circle number), or None if it fails, in which
    case no s of the list works.
    """
    masses, g = start.masses, start.g
    near = ratio_squared(start, i, j)
    best = None
    for n in range(1, steps):
        s = Fraction(n, steps)
        if s * s <= near:
            continue
        top = circle_number(masses, i, j, s, g)
        if top is None:
            break
        if best is None or top < best[1]:
            best = (s, top)
    if best is not None and spin_number_sign(start, best[1]) > 0:
        return best
    return None


def saddle_signs(start):
    """For each body i between: (low, high, sign) with the sign of K against the Euler value.

    +1 if K is above f of that Euler shape for sure, -1 if below or at it for sure, 0 if the
    enclosure is too wide to say (it is 2^-60 wide, and none was seen).
    """
    out = []
    for i in range(3):
        low, high = euler_bounds(start.masses, i, start.g)
        if spin_number_sign(start, high) > 0:
            out.append((low, high, 1))
        elif spin_number_sign(start, low) <= 0:
            out.append((low, high, -1))
        else:
            out.append((low, high, 0))
    return out


def isolated_pairs(signs):
    """The pairs that K isolates: those whose two Euler shapes both lie under K. (Textbook.)"""
    return [(i, j) for i, j in _PAIRS if signs[i][2] == 1 and signs[j][2] == 1]


def one_far_body_only(masses, i, j, s):
    """8 (1 - a s) > s and 8 (1 - b s) > s: neither of the pair can be 8 times as far as the
    rest."""
    a, b = masses[j] / (masses[i] + masses[j]), masses[i] / (masses[i] + masses[j])
    return 8 * (1 - a * s) > s and 8 * (1 - b * s) > s


# --- The theorems. ---


@theorem
def a_pair_within_s_of_the_far_body_is_at_most_Gamma_over_w():
    """w r <= Gamma, for a pair of width r within s times the far body's distance rho from it.

    p, q, r' are g m_i m_j, g m_k m_i, g m_k m_j. The far body k is at least c1 rho from body i and
    c2 rho from j, with c1 = 1 - a s and c2 = 1 - b s (the triangle: rho less a r, a the share of
    the pair that is body j's). U = p/r + q/d_ik + r'/d_jk is at least w = -E, as T >= 0. Then
    w r <= Gamma = p + s q / c1 + s r' / c2: **an upper bound for ever on the size of the pair.**
    There is no lower bound: nothing here keeps the pair from a hit.
    """
    pair, far, di, dj = (unknown(n, above=0) for n in ("r12", "rho", "d13", "d23"))
    x, y = unknown("x", above=0), unknown("y", above=0)
    p, q, r, w, s = (unknown(n, above=0) for n in ("p", "q", "r", "w", "s"))
    c1, c2, g1, g2 = (unknown(n, above=0) for n in ("c1", "c2", "g1", "g2"))
    stored = unknown("U")
    with given(
        x * di == pair,
        y * dj == pair,
        c1 * g1 == 1,
        c2 * g2 == 1,
        di >= c1 * far,
        dj >= c2 * far,
        pair <= s * far,
        stored * pair == p + q * x + r * y,
        stored >= w,
        example=[
            *[v == 1 for v in (p, q, r, w, s, pair)],
            far == 2,
            di == 2,
            dj == 2,
            x == exact("1/2"),
            y == exact("1/2"),
            c1 == exact("1/2"),
            c2 == exact("1/2"),
            g1 == 2,
            g2 == 2,
            stored == 2,
        ],
    ):
        gamma = p + s * q * g1 + s * r * g2
        wide1 = show(
            s * g1 * di >= pair,
            using=[
                s * g1 * (di - c1 * far) >= 0,
                s * far * (c1 * g1 - 1) == 0,
                s * far - pair >= 0,
            ],
        )
        wide2 = show(
            s * g2 * dj >= pair,
            using=[
                s * g2 * (dj - c2 * far) >= 0,
                s * far * (c2 * g2 - 1) == 0,
                s * far - pair >= 0,
            ],
        )
        one = show(x <= s * g1, using=[wide1, (s * g1 - x) * di >= 0])
        two = show(y <= s * g2, using=[wide2, (s * g2 - y) * dj >= 0])
        return show(
            w * pair <= gamma,
            using=[
                one,
                two,
                q * (s * g1 - x) >= 0,
                r * (s * g2 - y) >= 0,
                (stored - w) * pair >= 0,
            ],
        )


@theorem
def a_pair_within_s_of_the_far_body_is_never_the_far_one_itself():
    """If 8 c1 > s, body 2 is not 8 times as far from 1 and 3 as they are from each other, and
    if 8 c2 > s the same holds for body 1 and the pair 2, 3.

    Here the pair is (1, 2) and the far body 3, within s: r12 <= s rho, d23 >= c2 rho, d13 >= c1
    rho.
    Were body 1 far from the pair 2, 3, then 8 d23 <= r12 <= s rho < 8 c2 rho <= 8 d23. So **when
    both hold, only the third body can ever be far**, which is what the reduction of
    `the_end_state` needs for "the far body is the same on every trip".
    """
    pair, far, di, dj = (unknown(n, above=0) for n in ("r12", "rho", "d13", "d23"))
    s, c1, c2 = (unknown(n, above=0) for n in ("s", "c1", "c2"))
    with given(
        di >= c1 * far,
        dj >= c2 * far,
        pair <= s * far,
        8 * c1 > s,
        8 * c2 > s,
        example=[
            far == 2,
            pair == 1,
            di == 2,
            dj == 2,
            s == 1,
            c1 == exact("1/2"),
            c2 == exact("1/2"),
        ],
    ):
        one = show(
            8 * dj > pair,
            using=[8 * (dj - c2 * far) >= 0, (8 * c2 - s) * far > 0, s * far - pair >= 0],
        )
        two = show(
            8 * di > pair,
            using=[8 * (di - c1 * far) >= 0, (8 * c1 - s) * far > 0, s * far - pair >= 0],
        )
        return one and two


@theorem
def the_line_number_in_the_middle_is_the_number_of_the_sharp_test():
    """f of three on a line with body i between, at equal distances, is (S + C/2)^2 (S + 4C) / M.

    This is the number in `the_sharp_test_keeps_the_closest_pair` of `tree_who_can_leave`, with
    C = m_j m_k, the pair that is not next to i, and S = the other two weights. It is a value of f
    on the line, so it is at least the least value there, which is f at the Euler shape. Shown
    for masses 1, 2, 3 and for equal masses.
    """
    ok = True
    for masses in ([Fraction(1), Fraction(2), Fraction(3)], [Fraction(1)] * 3):
        for i in range(3):
            j, k = (n for n in range(3) if n != i)
            rest = masses[i] * masses[j] + masses[i] * masses[k]
            wide = masses[j] * masses[k]
            sharp = (rest + wide / 2) ** 2 * (rest + 4 * wide) / sum(masses)
            low, high = euler_bounds(masses, i, 1)
            ok = ok and line_number(masses, i, Fraction(1), Fraction(1), 1) == sharp
            ok = ok and low <= high and low <= sharp
    return ok


@theorem
def equal_masses_have_the_euler_value_25_over_2_and_the_triangle_9():
    """Three masses of 1 with G = 1: f of the triangle is 9, and of the Euler shape 12.5.

    The Euler shape is the three on a line, equally spaced, and 12.5 is `the_sharp_test_keeps_...`
    of `tree_who_can_leave` too. The enclosure of `euler_bounds` has 12.5 inside it, and is 1e-17
    wide. The rough test of that file is 4 * 9 = 36, so the saddle is 2.9 times lower.
    """
    masses = [Fraction(1)] * 3
    low, high = euler_bounds(masses, 1, 1)
    return (
        lagrange_number(masses, 1) == 9
        and low <= Fraction(25, 2) <= high
        and high - low < Fraction(1, 10**15)
    )


@theorem
def the_circle_is_never_below_the_saddle():
    """On a circle of s, the largest f is at least the Euler value of each body that it touches.

    For masses 1, 2, 3 and s from 1/8 to 4/5, each circle number is above the high end of the
    Euler enclosure of the pair's two bodies. A circle that is below the saddle would have a
    shape in it that the Euler number says is not there, so this checks the code against itself.
    """
    masses = [Fraction(1), Fraction(2), Fraction(3)]
    ok = True
    for i, j in _PAIRS:
        for n in range(1, 11):
            s = Fraction(n, 12)
            top = circle_number(masses, i, j, s, 1)
            if top is None:
                continue
            low = min(euler_bounds(masses, i, 1)[0], euler_bounds(masses, j, 1)[0])
            ok = ok and top >= low
    return ok


@theorem
def the_triangle_is_the_least_shape():
    """f of the triangle, g^2 P^3 / M, is at most f of the Euler shape, for masses 1, 2, 3 and
    equal."""
    ok = True
    for masses in ([Fraction(1), Fraction(2), Fraction(3)], [Fraction(1)] * 3):
        for i in range(3):
            ok = ok and lagrange_number(masses, 1) <= euler_bounds(masses, i, 1)[0]
    return ok


# --- The table, and what is said of it. ---

_TABLE = _HERE / "data" / "j_hill" / "table.csv"


def rows():
    """The rows of `data/j_hill/table.csv`, as dictionaries of strings."""
    with _TABLE.open(newline="") as file:
        return list(csv.DictReader(file))


# Prints:
#
#     195 starts with E < 0, none with a symmetry
#     K above f of the triangle (else Hill says nothing at all): 14
#     K above 0 of the 3 Euler values: 183
#     K above 1 of the 3 Euler values: 4
#     K above 2 of the 3 Euler values: 0
#     K above 3 of the 3 Euler values: 8
#     K above the rough test 4 g^2 P^3 / M: 0
#     K above the sharp test of tree_who_can_leave: 7
#     a pair kept by a certified circle: 8
#        314: pair 02, s  165/256, K/circle 1.1898, ratio 0.1864, width <= 1.021, hit
#        341: pair 02, s   87/128, K/circle 1.1252, ratio 0.2999, width <= 1.313, open
#        376: pair 01, s  175/256, K/circle 1.2102, ratio 0.0623, width <= 0.2893, open
#       1102: pair 12, s  335/512, K/circle 1.3000, ratio 0.2622, width <= 1.585, open
#       1320: pair 02, s  425/512, K/circle 1.1771, ratio 0.2650, width <= 1.405, open
#       1544: pair 01, s  353/512, K/circle 1.1456, ratio 0.2903, width <= 1.538, open
#       1947: pair 02, s  345/512, K/circle 1.1602, ratio 0.1880, width <= 0.8251, open
#       1987: pair 01, s  365/512, K/circle 1.2482, ratio 0.1512, width <= 0.5548, open
#     the others need K larger by a factor of at least 1.012, half by 2.75
@main
def what_hill_stability_gives_the_195():
    """Counts from the table, and the starts that Hill isolates a pair for."""
    table = rows()
    total = len(table)
    print(f"{total} starts with E < 0, none with a symmetry")
    above = sum(int(r["above triangle"]) for r in table)
    print(f"K above f of the triangle (else Hill says nothing at all): {above}")
    for count in "0123":
        found = [r for r in table if r["euler shapes under K"] == count]
        print(f"K above {count} of the 3 Euler values: {len(found)}")
    print(f"K above the rough test 4 g^2 P^3 / M: {sum(int(r['rough test']) for r in table)}")
    print(
        f"K above the sharp test of tree_who_can_leave: {sum(int(r['sharp test']) for r in table)}"
    )
    held = [r for r in table if r["circle pair"]]
    print(f"a pair kept by a certified circle: {len(held)}")
    for r in held:
        print(
            f"  {r['number']:>4}: pair {r['circle pair']}, s {r['circle s']:>8},"
            f" K/circle {r['K/circle']}, ratio {r['start ratio']},"
            f" width <= {r['pair size bound']}, {r['fate']}"
        )
    short = sorted(float(r["least shortfall (Euler / K)"]) for r in table if not r["circle pair"])
    print(
        f"the others need K larger by a factor of at least {short[0]:.3f},"
        f" half by {short[len(short) // 2]:.2f}"
    )
