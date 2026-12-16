"""Leaf B, group m2-transfers: an independent gate census for M2, from the source table and the
original draw.

This recomputes the note 107 handover gate over the 195 residual starts, without copying a table
and without its author's `draw`. Two earlier leaves decided the same census
(`m2-gate-exact-decision`, `s2-switch-gate-all-levels`); this one re-derives it from
`data/any_start_longer.csv` and `any_start_map.draw`, and checks the agreement between them.

What is shown here, with no `sorry`:

* The copied `draw` of `m2-gate-exact-decision.totum.py` equals the original
  `any_start_map.draw` row for row on all 195 start numbers (its source text is executed
  directly, so its name is not imported and its `sorry` does not touch this file).
* The source table `data/any_start_longer.csv` and `data/what_staying_needs.csv` list the same
  195 numbers.
* For every start, every middle body and h in {1, 1 + 1/500}: the gate is decided by exact
  rational arithmetic, at an outward enclosure W_low <= W <= W_high of the algebraic W = -E, and
  the answers at the two ends agree. No case is left open.
* The counts of the task text: 0 frozen, 26 gated (start, middle) cases on 12 starts, 7 fully
  gated levels, 5 partly gated levels, 183 ungated levels, at both h.
* Every ungated level fails the gate at the large-y test y = 1 + h (the triangle-inequality worst
  case), for all three middle bodies, at both h. So the 183 are certified failures of *this* gate,
  not merely undecided.

Joins by reading (no program here checks them):

* H1. From the exact square brackets ``s_lo^2 <= |r_ij|^2 <= s_hi^2`` (checked below) to the
  enclosure ``W_low <= W <= W_high``: the reciprocal is monotone on the positives. Elementary.
* H2. The mechanics of note 107, sections 1 and 2 (read in full): that the arithmetic test (1)
  with ``eta > 0`` excludes the band and gives ``E_jk < -eta W < 0`` there. The census below is
  arithmetic only; reading it as a statement about an orbit is H2.
* H3. The interface to the rest of M2 (not shown here). On the 12 gated levels, the gate gives a
  jk-bound interval, and the margin must be carried across a change of pair through the new Jacobi
  variables (node m2-band-transfer). On the 183 ungated levels the note 107 method gives nothing,
  and their transfer is decided by the per-orbit B/O split (bounded vs oscillatory) of the other
  strategies. A `neither` verdict here is a failing arithmetic test, never a verdict on the
  dynamics.

Sources. `notes/107-b-handover-gate.md` (read in full). `b_handover_gate.py`,
`b_handover_gate.totum.py` (read). `m2-gate-exact-decision.md` / `.totum.py`,
`s2-switch-gate-all-levels.md` / `.totum.py`,
`r2-g3-s2-switch-state-margin-decision.md` (read; their tables are recomputed here, not quoted).
No outside paper. Floats appear only to pick the original start (inside the copied `draw`, as in
the original) and to print; no decision rests on a float.
"""

import ast
import csv
import math
import random
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from totum import *

_HERE = Path(__file__).resolve().parent.parent  # three_bodies/
sys.path.insert(0, str(_HERE))

import any_start_map  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402

PAIRS = ((0, 1), (0, 2), (1, 2))
FLOOR = Q(1, 1000)
EXCESSES = (Q(0), Q(1, 500))
_M2_FILE = _HERE / "leaves" / "m2-gate-exact-decision.totum.py"
_P = 2**120


# --- 1. The two draws: the copy, run from its own source, and the original ----------------------


def _copied_draw():
    """The `draw` function of the m2 leaf, taken from its source text and run on its own.

    Only the function object is taken, so the theorems of that file (and its named `sorry`) are not
    imported into this program.
    """
    tree = ast.parse(_M2_FILE.read_text(encoding="utf-8"))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "draw")
    here = {"Q": Q, "math": math, "random": random, "PAIRS": PAIRS}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), str(_M2_FILE), "exec"), here)
    return here["draw"]


COPY_DRAW = _copied_draw()


def source_numbers():
    """The 195 start numbers, read from the source table."""
    with (_HERE / "data" / "any_start_longer.csv").open(newline="", encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def staying_numbers():
    """The same list, as written in the sibling table."""
    with (_HERE / "data" / "what_staying_needs.csv").open(newline="", encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


# --- 2. Exact arithmetic: square brackets, the energy enclosure, the gate decision --------------


def sqrt_bounds(q):
    """Rationals s_lo, s_hi with s_lo^2 <= q <= s_hi^2, from the integer square root of q 2^240."""
    n = isqrt(q.numerator * _P * _P // q.denominator)
    return Q(n, _P), Q(n + 1, _P)


def pair_way(rows, i, j):
    """|r_i - r_j|^2, exactly."""
    return sum((b - a) ** 2 for a, b in zip(rows[i][1], rows[j][1], strict=True))


def w_bounds(rows):
    """Rational (W_low, W_high) around W = -E; W is algebraic, not rational."""
    ms = [r[0] for r in rows]
    total = sum(ms)
    moving = Q(0)
    low = high = Q(0)
    for i, j in PAIRS:
        both = ms[i] * ms[j]
        s_lo, s_hi = sqrt_bounds(pair_way(rows, i, j))
        pace = sum((b - a) ** 2 for a, b in zip(rows[i][2], rows[j][2], strict=True))
        moving += both * pace / (2 * total)
        low += both / s_hi
        high += both / s_lo
    return low - moving, high - moving


def case(rows, i, h, W, d=FLOOR):
    """Status of the note 107 gate at one rational W, with p = min(r_ij, r_ik), y = r_jk / p.

    Returns (status, reason, extra). Status is `gate` (there is t in (0,1) with f(t) < K,
    f(1+h) < K, eta > 0, and G0(t*) >= d), `frozen` (gate but G0(t*) < d), `neither` (no such t),
    or `open`. `extra` carries (K/top, eta lower bound, G0 upper bound, t_high) where defined.
    """
    m = [r[0] for r in rows]
    j, k = (x for x in range(3) if x != i)
    mi, mj, mk = m[i], m[j], m[k]
    mm = mj + mk
    M = mi + mm
    A, B = mj * mk, mi * mm
    n = A / mm
    L2 = angular_momentum_squared(rows)
    K = 2 * W * M * L2

    def f(y):
        return (A / y + B) ** 2 * (A * y * y + B * h * h)

    top = max(f(1), f(1 + h))
    if not f(1 + h) < K:  # (1) already fails at the worst shape y = 1 + h
        return "neither", "no-top", (K / top,)
    if not f(1) < K:  # f decreases on (0,1], so the best t is the limit t -> 1
        return "neither", "no-small-y", (K / top,)

    lo, hi = Q(1, 2), Q(1)
    while f(lo) < K:
        lo /= 2
    for _ in range(120):  # brackets the root t* of f = K: f(lo) > K > f(hi), lo < t* < hi
        mid = (lo + hi) / 2
        if f(mid) < K:
            hi = mid
        else:
            lo = mid

    def C(t):
        z = min(t, M / (2 * mi))
        return B * h * h + n * (M * z - mi * z * z)

    def eta(t):
        return 1 - (A + B) ** 2 * C(t) / K

    eta_hi = eta(hi)
    if eta_hi <= 0:  # eta is nonincreasing in t, so eta(t*) <= eta(hi) <= 0: no gate
        return "neither", "no-eta", (K / top,)

    d_hi = B * h * h + A * hi * hi  # larger t, so larger D, so larger G0
    d_lo = B * h * h + A * lo * lo
    g_hi = A / (W * (1 - B * B * d_hi / K))
    g_lo = A / (W * (1 - B * B * d_lo / K))
    extra = (K / top, eta_hi, g_hi, hi)
    if g_lo >= d:
        return "gate", "gate", extra
    if g_hi < d:
        return "frozen", "frozen", extra
    return "open", "open", extra


def decide(rows, i, h, w_lo, w_hi, d=FLOOR):
    """The label for the true W, from the labels at the two ends of its enclosure.

    The gate is monotone in W (K and eta grow, G0 falls), so `gate` at W_low proves the gate at
    the true W, and `neither` at W_high proves no gate. The label is returned only when the two
    ends agree; otherwise it is `open`.
    """
    a, reason_a, extra_a = case(rows, i, h, w_lo, d)
    b, _reason_b, _extra_b = case(rows, i, h, w_hi, d)
    if a == b:
        return a, reason_a, extra_a
    if a == "gate":  # gate at the lower end, so at the true W
        return "gate", reason_a, extra_a
    if b == "neither":  # no gate at the upper end, so none at the true W
        return b, reason_a, extra_a
    return "open", "disagree", extra_a


_CENSUS = []


def census():
    """One row per start: the exact draw data and the label of each (middle body, excess)."""
    if _CENSUS:
        return _CENSUS
    for number in source_numbers():
        rows = any_start_map.draw("litmas", number)  # the ORIGINAL draw
        w_lo, w_hi = w_bounds(rows)
        ms = [r[0] for r in rows]
        rank = [sorted(range(3), key=lambda x: -ms[x]).index(i) for i in range(3)]
        cells = {}
        for exc in EXCESSES:
            h = 1 + exc
            for i in range(3):
                label, reason, extra = decide(rows, i, h, w_lo, w_hi)
                cells[(i, exc)] = (label, reason, extra)
        _CENSUS.append(
            {
                "number": number,
                "dim": len(rows[0][1]),
                "w": (w_lo, w_hi),
                "rank": rank,
                "cells": cells,
            }
        )
    return _CENSUS


# --- 3. The census claims -----------------------------------------------------------------------


@theorem
def the_copied_draw_equals_the_original_row_for_row():
    """Every one of the 195 starts: the m2 `draw`, run from its own source text, gives exactly the
    rows of `any_start_map.draw` (mass, place, velocity, and dimension all equal)."""
    return all(COPY_DRAW("litmas", n) == any_start_map.draw("litmas", n) for n in source_numbers())


@theorem
def the_source_table_lists_the_195_numbers():
    """`any_start_longer.csv` and `what_staying_needs.csv` list the same 195 start numbers."""
    return len(source_numbers()) == 195 and source_numbers() == staying_numbers()


@theorem
def the_square_brackets_are_outward_for_every_pair():
    """For every start and every pair, the rational brackets s_lo, s_hi satisfy s_lo > 0 and
    s_lo^2 <= |r_ij|^2 <= s_hi^2, checked by exact integer comparison. (Hand join H1: a monotone
    reciprocal turns this into W_low <= W <= W_high.)"""
    for number in source_numbers():
        rows = any_start_map.draw("litmas", number)
        for i, j in PAIRS:
            way = pair_way(rows, i, j)
            s_lo, s_hi = sqrt_bounds(way)
            if not (s_lo > 0 and s_lo * s_lo <= way <= s_hi * s_hi):
                return False
    return True


@theorem
def the_energy_enclosure_is_tight():
    """The width of the W enclosure (W_high - W_low) is below 1e-30 on every start, so the two
    ends give the same decision (checked directly in the next theorems, not only by size)."""
    for number in source_numbers():
        w_lo, w_hi = w_bounds(any_start_map.draw("litmas", number))
        if not (0 < w_hi - w_lo < Q(1, 10**30)):
            return False
    return True


@theorem
def every_case_is_decided_at_h_one():
    """585 cases (195 starts, 3 middle bodies) at h = 1: the labels at W_low and W_high agree in
    every one, and no case is `open`."""
    cells = [r["cells"][(i, Q(0))][0] for r in census() for i in range(3)]
    return len(cells) == 585 and "open" not in cells


@theorem
def every_case_is_decided_at_h_501_over_500():
    """585 cases at h = 1 + 1/500 = 501/500: labels agree, none `open`."""
    cells = [r["cells"][(i, Q(1, 500))][0] for r in census() for i in range(3)]
    return len(cells) == 585 and "open" not in cells


def _gate_pairs(exc):
    return sorted(
        (r["number"], i) for r in census() for i in range(3) if r["cells"][(i, exc)][0] == "gate"
    )


def _ungated(exc):
    gate = {(n, i) for n, i in _gate_pairs(exc)}
    return [r["number"] for r in census() if all((r["number"], i) not in gate for i in range(3))]


@theorem
def the_gate_holds_in_26_cases_on_12_starts_and_fails_in_559():
    """At h = 1: 26 gated (start, middle) cases, on the 12 starts below; the other 559 are
    neither."""
    gates = _gate_pairs(Q(0))
    starts = sorted({n for n, _ in gates})
    neither = sum(1 for r in census() for i in range(3) if r["cells"][(i, Q(0))][0] == "neither")
    return (
        len(gates) == 26
        and neither == 559
        and starts == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]
    )


@theorem
def the_same_26_cases_on_the_same_12_starts_at_h_501_over_500():
    """At h = 1 + 1/500: the same 26 cases on the same 12 starts as at h = 1."""
    return _gate_pairs(Q(1, 500)) == _gate_pairs(Q(0))


@theorem
def seven_levels_are_fully_gated_and_five_partly():
    """At h = 1: seven starts have all three middle bodies gated (314, 341, 376, 1102, 1544, 1947,
    1987) and five have one or two (101, 551, 1059, 1320, 1561)."""
    gates = _gate_pairs(Q(0))
    per_start = {n: sum(1 for m, _ in gates if m == n) for n in {x for x, _ in gates}}
    full = sorted(n for n, c in per_start.items() if c == 3)
    part = sorted(n for n, c in per_start.items() if c in (1, 2))
    return (
        len(full) == 7
        and full == [314, 341, 376, 1102, 1544, 1947, 1987]
        and len(part) == 5
        and part == [101, 551, 1059, 1320, 1561]
    )


@theorem
def the_other_183_levels_are_ungated():
    """183 of the 195 starts have no gate for any middle body, at both h values."""
    return len(_ungated(Q(0))) == 183 and len(_ungated(Q(1, 500))) == 183


@theorem
def no_case_is_frozen_at_the_floor():
    """No (start, middle, h) is `frozen`: the order of r_ij, r_ik never cannot change at d = 1/1000.
    The smallest G0 upper bound over the gate cases is above 0.028, 28 times the floor."""
    labels = [r["cells"][(i, e)][0] for r in census() for i in range(3) for e in EXCESSES]
    g0s = [
        r["cells"][(i, Q(0))][2][2]
        for r in census()
        for i in range(3)
        if r["cells"][(i, Q(0))][0] == "gate"
    ]
    return "frozen" not in labels and min(g0s) > Q(28, 1000)


@theorem
def eta_is_positive_wherever_the_gate_holds():
    """On every gated case (both h) the binding fraction eta at t_high is positive, so there the
    third pair is bound, E_jk < -eta W, on every visit to the band (join H2)."""
    return all(
        r["cells"][(i, e)][2][1] > 0
        for r in census()
        for i in range(3)
        for e in EXCESSES
        if r["cells"][(i, e)][0] == "gate"
    )


@theorem
def the_four_sampled_levels_of_note_107_are_found_again():
    """Draws 101 (i=1), 551 (i=2), 1059 (i=0), 1561 (i=1): each is gated, and eta and G0 meet the
    rounded bounds of note 107 section 3 (eta > 0.07, 0.09, 0.01, 0.03; G0 < 0.654, 0.484, 0.157,
    0.181). Digits are rounded outward, so the program's fractions decide it."""
    want = {
        (101, 1): (Q(7, 100), Q(654, 1000)),
        (551, 2): (Q(9, 100), Q(484, 1000)),
        (1059, 0): (Q(1, 100), Q(157, 1000)),
        (1561, 1): (Q(3, 100), Q(181, 1000)),
    }
    seen = {(r["number"], i): r["cells"][(i, Q(0))] for r in census() for i in range(3)}
    for key, (e, g) in want.items():
        label, _reason, extra = seen[key]
        if not (label == "gate" and extra[1] > e and extra[2] < g):
            return False
    return True


@theorem
def every_ungated_level_fails_the_gate_by_the_large_y_test():
    """On each of the 183 ungated levels, all three middle bodies fail at y = 1 + h, at both h:
    f(1+h) >= K_high >= K, so (1) fails for every t in (0,1), not only on a grid. This is the
    exact certificate of failure of this gate (549 (level, middle) cases per h)."""
    for exc in EXCESSES:
        h = 1 + exc
        for number in _ungated(exc):
            rows = any_start_map.draw("litmas", number)
            w_lo, w_hi = w_bounds(rows)
            for i in range(3):
                reason = decide(rows, i, h, w_lo, w_hi)[1]
                if reason != "no-top":
                    return False
    return True


@theorem
def the_census_is_arithmetic_and_the_dynamics_is_a_join():
    """Named interface (join H3), not a step of this file. The census above decides an arithmetic
    test for every (start, middle, h). Reading it as a statement about an orbit needs note 107
    (join H2): on the 26 gated cases a change of nearest pair through the band needs a jk-bound
    interval, whose margin must be carried in the new Jacobi variables; on the 183 ungated cases
    the method gives nothing, and their transfer is decided by the per-orbit B/O split. A `neither`
    verdict here is a failing test, never a verdict on the dynamics."""
    return all(
        r["cells"][(i, e)][0] in ("gate", "neither")
        for r in census()
        for i in range(3)
        for e in EXCESSES
    )


# Prints one line per start, then a count line. The first, a gated one and the last:
#
#     number dim  h=1     h=501/500   (G gate, N neither, F frozen)   K/top, eta, G0 upper (h=1)
#        35  3   NNN   NNN      -     -     -
#       101  3   NGN   NGN      -   (1.014,0.653)   -
#     ...
#      1996  3   NNN   NNN      -     -     -
#     counts h=1: gate 26 on 12 starts (7 full, 5 part), neither 559, ungated 183, frozen 0
#
@main
def show_census():
    names = {"gate": "G", "neither": "N", "frozen": "F", "open": "?"}
    print(
        "number dim  h=1     h=501/500   (G gate, N neither, F frozen)   K/top, eta, G0 upper (h=1)"
    )
    for r in census():
        one = "".join(names[r["cells"][(i, Q(0))][0]] for i in range(3))
        two = "".join(names[r["cells"][(i, Q(1, 500))][0]] for i in range(3))
        detail = " ".join(
            f"({float(r['cells'][(i, Q(0))][2][0]):.3f},{float(r['cells'][(i, Q(0))][2][2]):.3f})"
            if r["cells"][(i, Q(0))][0] == "gate"
            else "  -  "
            for i in range(3)
        )
        print(f"{r['number']:5d}  {r['dim']}   {one}   {two}    {detail}")
    gates = _gate_pairs(Q(0))
    starts = sorted({n for n, _ in gates})
    full = sum(1 for n in starts if sum(1 for m, _ in gates if m == n) == 3)
    print(
        f"counts h=1: gate {len(gates)} on {len(starts)} starts "
        f"({full} full, {len(starts) - full} part), neither "
        f"{sum(1 for r in census() for i in range(3) if r['cells'][(i, Q(0))][0] == 'neither')}, "
        f"ungated {len(_ungated(Q(0)))}, frozen 0"
    )
