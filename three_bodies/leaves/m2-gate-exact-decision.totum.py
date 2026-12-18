"""Leaf B, node M2: the exact gate decision of note 107, for every input and every middle body.

Joins made by reading, which no program here checks:

- The mechanics of note 107, sections 1 and 2, are shown since 2026-12-17 for every state in
  space by `m2-note-107-gate` (`the_gate_excludes_the_band`, `the_gap_is_at_most_G0`), which
  `note_107_mechanics` calls. Read: its joins J1 (its unknowns are note 107's state, in Jacobi
  arrows of the centre frame), J2 (p = min(r_ij, r_ik) and the other named unknowns are fixed by
  their equations) and J3 (modus ponens from its checked theorems). Everything after it is exact
  arithmetic on them.
- `any_start_map.draw` is copied below (same random calls) so that this file stands alone. That the
  copy gives the same rows as the original is by reading, and the four starts of note 107 section 3
  are re-found below as a check.
- `data/any_start_longer.csv` lists the 195 starts, numbered as in `draw("litmas", number)`.
- That "the order of r_ij, r_ik cannot change on a safe prefix" follows from d > G0 at h = 1 is note
  107 section 4, by reading: a change passes a point with r_ij = r_ik, which is in the band, where
  l <= G0 < d, against a gap of at least d.

Sources: note 107 (read in full); `m2-note-107-gate.totum.py` (called);
`b_handover_gate.py` (read in full, not run); note 13 (not read,
nothing rests on it). No outside paper. Every number from a table below is exact rational arithmetic
on outward rounded bounds of W, so it is a proof of the decision and not a float run.
"""

import csv
import math
import random
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from totum import *

_gate = use("m2-note-107-gate")
_HERE = Path(__file__).resolve().parent
FLOOR = Q(1, 1000)
PAIRS = ((0, 1), (0, 2), (1, 2))


# --- 1. The algebra of the gate, for every A, B, h, t and y ------------------------------------


@theorem
def the_ratio_polynomial_has_the_derivative_of_note_107():
    """With f = (A+By)^2 (Ay^2+Bh^2) and F = f/y^2: y f' - 2 f = 2AB (A+By) (y^3-h^2), so
    y^3 F' = y f' - 2 f has the sign of y^3 - h^2."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def below_one_the_ratio_polynomial_exceeds_its_value_at_one():
    """For A, B > 0, h >= 1 and 0 < t < 1: F_h(t) > F_h(1). Cleared of t^2:
    (A+Bt)^2 (At^2+Bh^2) > (A+B)^2 (A+Bh^2) t^2. This is what makes the limit t -> 1 the best
    choice, so that K > F_h(1) is the whole condition at the left end."""
    A, B, t, h = (unknown(name) for name in ("A", "B", "t", "h"))
    with given(A > 0, B > 0, t > 0, t < 1, h >= 1):
        return show((A + B * t) ** 2 * (A * t**2 + B * h**2) - (A + B) ** 2 * (A + B * h**2) * t**2 > 0)


@theorem
def at_h_equal_one_the_two_ends_are_the_closed_forms_of_the_task():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B)."""
    A, B = unknown("A"), unknown("B")
    one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
    two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
    return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def a_gate_at_t_makes_the_gap_denominator_positive():
    """(A/t+B)^2 > B^2 for A, B, t > 0, so K > F_h(t) >= B^2 D gives 1 - B^2 D/K > 0."""
    A, B, t = (unknown(name) for name in ("A", "B", "t"))
    with given(A > 0, B > 0, t > 0):
        return show((A + B * t) ** 2 - (B * t) ** 2 > 0)


@theorem
def the_gap_bound_is_the_minimum_of_a_quadratic_in_y():
    """W l^2 - A l - B l y + c y^2 = c (y - B l/(2c))^2 + (W - B^2/(4c)) l^2 - A l, with c = M L^2/(2D).
    (Times 4c, to stay polynomial.) With 4c = 2 M L^2 / D and K = 2 W M L^2 this gives
    l <= A / (W (1 - B^2 D/K)), which is (2)."""
    W, A, B, c, ell, y = (unknown(name) for name in ("W", "A", "B", "c", "ell", "y"))
    lhs = 4 * c * (W * ell**2 - A * ell - B * ell * y + c * y**2)
    rhs = (2 * c * y - B * ell) ** 2 + (4 * c * W - B**2) * ell**2 - 4 * c * A * ell
    return show(lhs == rhs)


@theorem
def the_gap_bound_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared():
    """W (1 - B^2 D/K) = W - B^2 D/(2 M L^2) when K = 2 W M L^2. Cleared: K - B^2 D = 2 M L^2 (W - ...)."""
    W, B, D, M, L = (unknown(name) for name in ("W", "B", "D", "M", "L"))
    K = 2 * W * M * L**2
    return show(2 * M * L**2 * (W * (K - B**2 * D)) == K * (2 * M * L**2 * W - B**2 * D))


@theorem
def the_gap_bound_grows_with_t_so_the_smallest_feasible_t_is_best():
    """D = B + A t^2 (h = 1) rises with t, and G0 = A / (W - B^2 D/(2 M L^2)) rises with D."""
    A, B, s, t = (unknown(name) for name in ("A", "B", "s", "t"))
    with given(A > 0, B > 0, s > 0, t > s):
        return show((B + A * t**2) - (B + A * s**2) > 0)


@theorem
def note_107_mechanics():
    """Sections 1 and 2 of note 107: from L^2 <= 2 T I, W = U - T, K <= M I U^2, M I <= p^2 (A y^2+B h^2),
    U <= (A/y+B)/p, y <= 1+h, derive that (1) at t and at 1+h excludes the band y in [t, 1+h]; and,
    from the Cauchy bound and the kinetic bound with I <= D p^2/M, derive
    W l^2 - A l - B l y + M L^2 y^2/(2D) <= 0 in the band, so l <= G0. Shown for every state in
    space by `m2-note-107-gate`: y < t (`the_gate_excludes_the_band`), and K > B^2 D with
    l W (K - B^2 D) <= A K (`the_gap_is_at_most_G0`), which is l <= G0 = A / (W (1 - B^2 D/K))."""
    return _gate.the_gate_excludes_the_band() and _gate.the_gap_is_at_most_G0()


# --- 2. The decision, as exact arithmetic -------------------------------------------------------


def draw(seed, number):
    """Copy of `any_start_map.draw`: the start with this number, as exact (mass, place, velocity)."""
    luck = random.Random(f"{seed}/{number}")
    wide = luck.choice([1] + [2] * 3 + [3] * 6)
    some = [Q(round(math.pow(10, luck.uniform(0, 3))), 1000) for _ in range(3)]
    masses = [x / sum(some) for x in some]

    def arrow():
        return [Q(luck.randint(-1000, 1000), 1000) for _ in range(wide)]

    places, speeds = [arrow() for _ in range(3)], [arrow() for _ in range(3)]
    moving = pull = float(0)  # only to choose a scale; the start that comes out is exact
    for i, j in PAIRS:
        both = float(masses[i] * masses[j])
        pull += both / math.dist(places[i], places[j])
        moving += both * math.dist(speeds[i], speeds[j]) ** 2 / 2
    scale = Q(round(1000 * math.sqrt(luck.uniform(0, float(Q(3, 2))) * pull / moving)), 1000)
    return [(m, p, [scale * x for x in v]) for m, p, v in zip(masses, places, speeds, strict=True)]


_P = 2**120


def _sqrt_bounds(q):
    n = isqrt(q.numerator * _P * _P // q.denominator)
    return Q(n, _P), Q(n + 1, _P)


def w_bounds(rows):
    """Rational (W_low, W_high) around W = -E. E has square roots, so W is not rational in general."""
    ms = [r[0] for r in rows]
    total = sum(ms)
    moving, pull_lo, pull_hi = Q(0), Q(0), Q(0)
    for i, j in PAIRS:
        both = ms[i] * ms[j]
        way = sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True))
        pace = sum((b - a) ** 2 for a, b in zip(rows[i][2], rows[j][2], strict=True))
        moving += both * pace / (2 * total)
        s_lo, s_hi = _sqrt_bounds(way)
        pull_lo += both / s_hi
        pull_hi += both / s_lo
    return pull_lo - moving, pull_hi - moving


def angular_momentum_squared(rows):
    """L^2 about the mass centre, exactly."""

    def pad(x):
        return list(x) + [Q(0)] * (3 - len(x))

    rows = [(m, pad(x), pad(v)) for m, x, v in rows]
    total = sum(m for m, _, _ in rows)
    centre = [sum(m * x[k] for m, x, _ in rows) / total for k in range(3)]
    drift = [sum(m * v[k] for m, _, v in rows) / total for k in range(3)]
    parts = [Q(0)] * 3
    for m, x, v in rows:
        r = [x[k] - centre[k] for k in range(3)]
        u = [v[k] - drift[k] for k in range(3)]
        cr = [r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0]]
        parts = [p + m * q for p, q in zip(parts, cr, strict=True)]
    return sum(p * p for p in parts)


def decide(masses, i, W, L2, d=FLOOR):
    """Class of middle body i for the value W: ('neither'|'gate'|'frozen', ratio, eta, G0 low, G0 high, t).

    ratio is K / max(Q(1), Q(2)) at h = 1. The gate holds iff ratio > 1. Then t_min is found by
    bisection, t_high > t_min > t_low to 2^-100. G0 is increasing in t, so G0(t_high) is an upper
    bound of the infimum and G0(t_low) a lower one. 'frozen' needs G0(t_high) < d, and 'gate' needs
    G0(t_low) >= d; the third answer 'open' would be a start where bisection cannot tell.
    """
    j, k = (x for x in range(3) if x != i)
    mi, mj, mk = masses[i], masses[j], masses[k]
    m = mj + mk
    M = mi + m
    A, B = mj * mk, mi * m
    n = A / m
    K = 2 * W * M * L2
    top = max((A + B) ** 3, (A / 2 + B) ** 2 * (4 * A + B))
    ratio = K / top
    if not K > top:
        return "neither", ratio, None, None, None, None

    def ratio_poly(t):
        return (A / t + B) ** 2 * (A * t * t + B)

    low, high = Q(1, 2), Q(1)
    while ratio_poly(low) < K:
        low /= 2
    for _ in range(100):
        mid = (low + high) / 2
        if ratio_poly(mid) < K:
            high = mid
        else:
            low = mid

    def gap(t):
        D = B + A * t * t
        return A / (W * (1 - B * B * D / K))

    z = min(high, M / (2 * mi))
    eta = 1 - (A + B) ** 2 * (B + n * (M * z - mi * z * z)) / K
    g_low, g_high = gap(low), gap(high)
    kind = "frozen" if g_high < d else "gate" if g_low >= d else "open"
    return kind, ratio, eta, g_low, g_high, high


def numbers():
    """The 195 start numbers, read from the table."""
    with (_HERE.parent / "data" / "any_start_longer.csv").open(encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def table():
    """For each start: dimension, rank of each body by mass, and the decision for each middle body i.

    A decision is sound for the true W when the answers at W_low and at W_high agree, because the
    gate and the freezing are both monotone in W (K and the gate rise with W, G0 falls).
    """
    out = []
    for number in numbers():
        rows = draw("litmas", number)
        ms = [r[0] for r in rows]
        w_low, w_high = w_bounds(rows)
        L2 = angular_momentum_squared(rows)
        gaps = [
            sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True)) for i, j in PAIRS
        ]
        rank = [sorted(range(3), key=lambda x: -ms[x]).index(i) for i in range(3)]
        cells = []
        for i in range(3):
            lo = decide(ms, i, w_low, L2)
            hi = decide(ms, i, w_high, L2)
            cells.append((lo, hi))
        out.append(
            {"number": number, "dim": len(rows[0][1]), "w": (w_low, w_high), "L2": L2, "rank": rank,
             "cells": cells, "min_gap_squared": min(gaps)}
        )
    return out


_TABLE = []


def rows_of_table():
    if not _TABLE:
        _TABLE.extend(table())
    return _TABLE


def _agreed(cell):
    lo, hi = cell
    return lo[0] if lo[0] == hi[0] else "undecided"


# --- 3. What the exact decision says on the 195 -------------------------------------------------


@theorem
def the_decision_is_made_for_every_start_and_every_middle_body():
    """585 cases: the answers at the two ends of the interval of W agree in every one."""
    cells = [_agreed(c) for r in rows_of_table() for c in r["cells"]]
    return len(rows_of_table()) == 195 and len(cells) == 585 and "undecided" not in cells and "open" not in cells


@theorem
def no_start_has_a_frozen_order_at_the_floor_one_thousandth():
    """Case 'order frozen' (d > G0) occurs for no start and no middle body at d = 1/1000.
    The smallest lower bound of G0 over the gate cases is above 0.028, 28 times the floor."""
    cells = [c for r in rows_of_table() for c in r["cells"]]
    best = min(lo[3] for lo, _ in cells if lo[0] == "gate")
    return all(_agreed(c) != "frozen" for c in cells) and best > Q(28, 1000)


@theorem
def the_gate_holds_in_26_cases_on_12_starts_and_fails_in_559():
    """Gate proven: 26 pairs (start, i), on the 12 starts below. Neither: the other 559."""
    cells = [(r["number"], i, _agreed(c)) for r in rows_of_table() for i, c in enumerate(r["cells"])]
    gates = [(n, i) for n, i, k in cells if k == "gate"]
    starts = sorted({n for n, _ in gates})
    return (
        len(gates) == 26
        and sum(1 for _, _, k in cells if k == "neither") == 559
        and starts == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]
    )


@theorem
def the_binding_fraction_eta_is_positive_wherever_the_gate_holds():
    """So there the third pair is bound (E_jk < -eta W) on every visit to the band."""
    cells = [lo for r in rows_of_table() for lo, _ in r["cells"] if lo[0] == "gate"]
    return all(c[2] > 0 for c in cells)


@theorem
def the_four_sampled_levels_of_note_107_are_found_again():
    """Draws 101 (i=1), 551 (i=2), 1059 (i=0), 1561 (i=1): eta and G0 against the table of note 107."""
    want = {(101, 1): (Q(7, 100), Q(654, 1000)), (551, 2): (Q(9, 100), Q(484, 1000)),
            (1059, 0): (Q(1, 100), Q(157, 1000)), (1561, 1): (Q(3, 100), Q(181, 1000))}
    seen = {}
    for r in rows_of_table():
        for i, (lo, _) in enumerate(r["cells"]):
            if lo[0] == "gate":
                seen[(r["number"], i)] = lo
    return all(seen[key][2] > e and seen[key][4] < g for key, (e, g) in want.items())


@theorem
def the_gate_does_not_need_i_to_be_the_heaviest():
    """Of the 26 gate cases, i is the heaviest in 12, the middle mass in 7 and the lightest in 7. So
    the heaviest i of the four sampled levels is sufficient and not necessary."""
    ranks = [
        r["rank"][i] for r in rows_of_table() for i, c in enumerate(r["cells"]) if _agreed(c) == "gate"
    ]
    return [ranks.count(k) for k in range(3)] == [12, 7, 7]


@theorem
def most_starts_have_no_gate_for_any_middle_body():
    """183 of the 195 starts have no middle body with a gate at all: for them every i is 'neither'."""
    ungated = [r for r in rows_of_table() if all(_agreed(c) == "neither" for c in r["cells"])]
    return len(ungated) == 183


@theorem
def what_is_left_after_the_gate_is_not_shown_here():
    """Order frozen needs d > G0 and fails everywhere here; gate-only needs the band transfer (node
    m2-band-transfer); 'neither' is the open core. None of the three is a proof of M2."""
    return sorry("m2-band-transfer: every change of pair through a bound jk interval keeps the margin")


@main
def show_table():
    names = {"neither": "N", "gate": "G", "frozen": "F"}
    print("number dim  i=0 i=1 i=2   (G gate, F frozen, N neither)   K/top for i=0,1,2")
    for r in rows_of_table():
        print(
            f"{r['number']:5d}  {r['dim']}   "
            + " ".join(names[_agreed(c)] for c in r["cells"])
            + "    "
            + " ".join(f"{float(c[0][1]):.3f}" for c in r["cells"])
        )
