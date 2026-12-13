"""Lemma b4-o-oscillatory-cycle-pair-histories: the pair history of a first-return rule.

Serves the O group of `LEAF_B.md` (rows O1, O2, O3) as the reduction that turns "certify an
infinite itinerary" into a finite pair-history bookkeeping at the compact transfers. It is the
sibling of `b4-o-oscillatory-cycle-calculus.md` (the time/binding calculus) and assembles the
gate / Jacobi / routing pieces that the O fleet needs, keeping the note-107 source join separate
from the 12-of-195 table.

What this program checks, exactly and with no `sorry`:

  1. the gate algebra of note 107 re-derived: the derivative identity, the monotonicity that
     makes `K > F_h(1)` the whole left condition, the h = 1 closed forms, the positivity of the
     gap denominator, and the monotonicity of G0 in t;
  2. the forbidden-exchange arithmetic: on a gated level a tie through the gated body with the
     third pair at or above the shared distance is impossible;
  3. the Jacobi determinant identity behind the "one isometry factor" restart;
  4. the tie arithmetic behind the routing (a tie is never certified with a positive margin);
  5. the 12-of-195 arithmetic table, recomputed from the exact start rows of
     `data/any_start_longer.csv` (the count and the class of every cell are checked).

The program names two open cores as `sorry` (the ungated label-free certificate, and the closure
of the passage map). Everything else rests on the arithmetic and on read-only joins the `.md`
lists.

Mechanics of note 107 sections 1 and 2 (that (1) excludes the band and that (2) bounds the gap)
are NOT re-derived here: the `.md` carries that as a named read-only join (`note-107-mechanics`),
as the sibling leaves do. The re-derivation here is the arithmetic around them.
"""

import csv
import math
import random
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
FLOOR = Q(1, 1000)
PAIRS = ((0, 1), (0, 2), (1, 2))


# --- 1. The gate algebra of note 107, for every A, B, h, t --------------------------------------


@theorem
def the_gate_ratio_has_the_derivative_of_note_107():
    """With f = (A+B y)^2 (A y^2 + B h^2) and F_h = f / y^2: y f' - 2 f = 2 A B (A+B y)(y^3 - h^2),
    so y^3 F_h' = y f' - 2 f has the sign of y^3 - h^2. The turn is at y = h^(2/3)."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_gate_ratio_decreases_where_the_numerator_is_negative():
    """For A, B, y, h > 0 with y^3 < h^2 the derivative numerator is negative, so F_h' < 0."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    with given(A > 0, B > 0, y > 0, h > 0, y**3 < h**2):
        return show(2 * A * B * (A + B * y) * (y**3 - h**2) < 0)


@theorem
def below_one_the_gate_ratio_exceeds_its_value_at_one():
    """For A, B > 0, h >= 1 and 0 < t < 1: F_h(t) > F_h(1). Cleared of t^2:
    (A+B t)^2 (A t^2 + B h^2) > (A+B)^2 (A + B h^2) t^2. This makes t -> 1 the best left choice,
    so `K > F_h(1)` is the whole condition at the left end."""
    A, B, t, h = (unknown(name) for name in ("A", "B", "t", "h"))
    with given(A > 0, B > 0, t > 0, t < 1, h >= 1):
        return show(
            (A + B * t) ** 2 * (A * t**2 + B * h**2) - (A + B) ** 2 * (A + B * h**2) * t**2 > 0
        )


@theorem
def at_h_equal_one_the_two_ends_are_the_closed_forms():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B). So the gate at h = 1 is exactly
    K > max((A+B)^3, (A/2+B)^2 (4A+B))."""
    A, B = unknown("A"), unknown("B")
    one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
    two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
    return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def a_gate_at_t_makes_the_gap_denominator_positive():
    """(A/t + B)^2 > B^2 for A, B, t > 0, so K > F_h(t) >= B^2 D gives 1 - B^2 D / K > 0, and G0
    is well defined whenever the gate holds. (D = B h^2 + A t^2 at h = 1 is B + A t^2.)"""
    A, B, t = (unknown(name) for name in ("A", "B", "t"))
    with given(A > 0, B > 0, t > 0):
        return show((A + B * t) ** 2 - (B * t) ** 2 > 0)


@theorem
def g0_grows_with_t_so_the_smallest_feasible_t_is_best():
    """D = B + A t^2 (h = 1) rises with t, and G0 = A / (W - B^2 D / (2 M L^2)) rises with D.
    So the best choice of t is the smallest feasible one, t -> t*."""
    A, B, s, t = (unknown(name) for name in ("A", "B", "s", "t"))
    with given(A > 0, B > 0, s > 0, t > s):
        return show((B + A * t**2) - (B + A * s**2) > 0)


@theorem
def the_gap_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared():
    """W (1 - B^2 D / K) = W - B^2 D / (2 M L^2) when K = 2 W M L^2. Cleared:
    K (W - B^2 D / (2 M L^2)) = W (K - B^2 D)."""
    W, B, D, M, L = (unknown(name) for name in ("W", "B", "D", "M", "L"))
    K = 2 * W * M * L**2
    return show(2 * M * L**2 * (W * (K - B**2 * D)) == K * (2 * M * L**2 * W - B**2 * D))


# --- 2. The forbidden exchange on a gated level -------------------------------------------------


@theorem
def a_third_pair_below_t_p_cannot_be_the_nearest():
    """For 0 < t < 1 and p > 0: r3 < t p and r >= p give r3 < r. So a state in the gate band with
    the third pair below t p cannot also have the third pair at or above the shared distance p.
    This is the arithmetic of Theorem A: a tie through the gated body (r = p) is impossible, so the
    pairs ij and ik never exchange nearest status on a gated level."""
    t, p, r, r3 = (unknown(name) for name in ("t", "p", "r", "r3"))
    with given(t > 0, t < 1, p > 0, r3 < t * p, r >= p):
        return show(r3 < r)


@theorem
def the_gate_band_contains_every_equality_state():
    """At h = 1 the band is max(r_ij, r_ik) <= p; an equality r_ij = r_ik = p lies in it, and so
    does the symmetric state with r_ij = h p. So the gate applies to every candidate exchange."""
    p, h = unknown("p"), unknown("h")
    with given(p > 0, h >= 1):
        return show(p <= h * p)


# --- 3. The Jacobi restart: one isometry factor, once ------------------------------------------


@theorem
def the_jacobi_change_determinant_is_minus_one():
    """kappa = mi+mj, kappa' = mi+mk, M = mi+mj+mk. Then mj mk + mi M = kappa kappa', so the change
    matrix A = [[mj/kappa, 1], [mi M/(kappa kappa'), -mk/kappa']] has det A = -1. Hence A^{-1} is
    the same change with j and k swapped, and applying the change twice costs no new constant."""
    mi, mj, mk = (unknown(name) for name in ("mi", "mj", "mk"))
    with given(mi > 0, mj > 0, mk > 0):
        return show(mj * mk + mi * (mi + mj + mk) == (mi + mj) * (mi + mk))


@theorem
def the_jacobi_weights_carry_the_inertia_form():
    """n = mi mj/kappa, f = kappa mk/M, n' = mi mk/kappa', f' = kappa' mj/M. The metric identity
    A^T W' A = W is the polynomial identity  (mj mk) kappa' ... in mass terms; here the (1,2)
    entry n' a - f' b c = 0, cleared of denominators. It is what makes the weighted norm an
    isometry (operator norm exactly 1)."""
    mi, mj, mk = (unknown(name) for name in ("mi", "mj", "mk"))
    with given(mi > 0, mj > 0, mk > 0):
        kappa, kappap, M = mi + mj, mi + mk, mi + mj + mk
        a, b, c = mj / kappa, mi * M / (kappa * kappap), mk / kappap
        np, fp = mi * mk / kappap, kappap * mj / M
        return show(np * a - fp * b * c == 0)


# --- 4. The tie arithmetic of the routing -------------------------------------------------------


@theorem
def a_tie_is_never_certified_with_a_positive_margin():
    """If two squared gaps are equal (sqp == sqo) then no positive margin mu certifies sqp < sqo:
    sqp + mu > sqo for every mu > 0. So `decide` outputs "undecided" at every tie, for every box."""
    sqp, sqo, mu = (unknown(name) for name in ("sqp", "sqo", "mu"))
    with given(mu > 0, sqp == sqo):
        return show(sqp + mu > sqo)


@theorem
def a_positive_margin_gives_the_pair_order():
    """If sqp + mu <= sqo with mu >= 0 then sqp <= sqo: a certified margin at the squared level is
    sound for the gap order. (The step from squares to gaps needs the distances nonnegative, which
    they are.)"""
    sqp, sqo, mu = (unknown(name) for name in ("sqp", "sqo", "mu"))
    with given(mu >= 0, sqp + mu <= sqo):
        return show(sqp <= sqo)


# --- 5. The 12-of-195 arithmetic table, recomputed ---------------------------------------------

# `draw` is the exact start with this number, the same random calls as `any_start_map.draw`,
# copied here (as the sibling `m2-gate-exact-decision` does) so this file stands alone.


def draw(seed, number):
    """Copy of `any_start_map.draw`: the start with this number, as exact rows."""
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
    """Rational (W_low, W_high) around W = -E; E has square roots, so W is not rational."""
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
    """Class of middle body i for the value W: (class, ratio, eta, G0 low, G0 high).

    Gate holds iff ratio > 1. Then t_min is found by bisection; G0 is increasing in t, so G0(t_high)
    bounds the infimum above. Same arithmetic as `m2-gate-exact-decision`; the numbers in the table
    below are recomputed here from the start rows.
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
    if top >= K:
        return "neither", ratio, None, None, None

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
    kind = "frozen" if gap(high) < d else "gate" if gap(low) >= d else "open"
    return kind, ratio, eta, gap(low), gap(high)


def numbers():
    """The 195 start numbers, read from the table."""
    with (_HERE.parent / "data" / "any_start_longer.csv").open(encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def table():
    """For each start: the decision for each middle body i (both ends of the W interval)."""
    out = []
    for number in numbers():
        rows = draw("litmas", number)
        ms = [r[0] for r in rows]
        w_low, w_high = w_bounds(rows)
        L2 = angular_momentum_squared(rows)
        cells = []
        for i in range(3):
            lo = decide(ms, i, w_low, L2)
            hi = decide(ms, i, w_high, L2)
            cells.append((lo, hi))
        out.append({"number": number, "dim": len(rows[0][1]), "cells": cells})
    return out


_TABLE = []


def rows_of_table():
    if not _TABLE:
        _TABLE.extend(table())
    return _TABLE


def _agreed(cell):
    lo, hi = cell
    return lo[0] if lo[0] == hi[0] else "undecided"


@theorem
def the_gate_table_reproduces_the_12_of_195_count():
    """585 cases (195 starts, 3 middle bodies): the answers at the two ends of W agree, 26 cases on
    12 starts have a gate, the other 559 are neither. Matches `m2-gate-exact-decision`."""
    cells = [
        (r["number"], i, _agreed(c)) for r in rows_of_table() for i, c in enumerate(r["cells"])
    ]
    gates = [(n, i) for n, i, k in cells if k == "gate"]
    starts = sorted({n for n, _ in gates})
    return (
        len(rows_of_table()) == 195
        and len(cells) == 585
        and all(k in ("gate", "neither", "frozen") for _, _, k in cells)
        and "undecided" not in [k for _, _, k in cells]
        and "open" not in [k for _, _, k in cells]
        and len(gates) == 26
        and starts == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]
    )


@theorem
def most_starts_are_ungated_and_need_the_label_free_argument():
    """183 of the 195 starts have no gate for any middle body. On exactly these the gate says
    nothing, and the transfer must use label-free all-gap boxes."""
    ungated = [r for r in rows_of_table() if all(_agreed(c) == "neither" for c in r["cells"])]
    return len(ungated) == 183


@theorem
def the_gate_never_freezes_the_order_at_the_floor():
    """d > G0 (which would freeze the pair order outright) holds for no cell at d = 1/1000."""
    cells = [c for r in rows_of_table() for c in r["cells"]]
    return all(_agreed(c) != "frozen" for c in cells)


# --- 6. The open cores --------------------------------------------------------------------------


@theorem
def the_ungated_transition_certificate_is_not_shown():
    """On the 183 ungated levels the reduction needs a finite collection of label-free boxes
    covering the phase-saturated re-entry set, each bounding all three gaps and crossing the exit
    section once and transversally. This is (HN2) of `r2-g8-o-close-encounter-transitions`, and it
    may fail for deep encounters (a phase circle can meet a collision set). Not shown here."""
    return sorry(
        "a finite label-free box certificate over the phase-saturated re-entry set of a level"
    )


@theorem
def the_passage_map_returns_to_the_rule_set():
    """The exit state of one compact passage must lie in the rule set N again, with the launch
    margin restored and the peak growing. This is (HN3) / F(N) in N, the closure of the passage
    map, and it is node M1 (same inner pair) or the orbit-level pair carry of `m2-band-transfer`
    (change of pair). The state-level carry is refuted there; nothing here supplies the other."""
    return sorry(
        "closure of the passage map: next launch admitted, fresh margin, after a pair change"
    )


@main
def show_table():
    print(
        "b4-o pair history: 12 gated starts, 183 neither; gate = note-107 arithmetic test K > top"
    )
    gated = [r["number"] for r in rows_of_table() if any(_agreed(c) == "gate" for c in r["cells"])]
    print(f"gated starts: {gated}")
    print("every ungated start: label-free all-gap boxes + one Jacobi factor at any genuine change")
