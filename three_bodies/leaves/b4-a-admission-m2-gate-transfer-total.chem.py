"""Lemma b4-a-admission-m2-gate-transfer-total (node A, residual a-admission-r14).

Three exact-arithmetic jobs, plus what is honestly not shown:

1. Section 1 of note 107, re-derived.  The mechanics says: on the band max(r_ij, r_ik) <= h p,
   K = 2 W M L^2 is at most F_h(y) = (A/y+B)^2 (A y^2 + B h^2), y = l/p.  Its proof is an
   elementary chain, and every algebraic step of it is checked here for every value:
   (i) K <= M I U^2 from L^2 <= 2 T I and W = U - T (the step 4 T(U-T) <= U^2 is (U-2T)^2 >= 0);
   (ii) M I <= p^2 (A y^2 + B h^2) from max(r_ij, r_ik) <= h p;
   (iii) U <= (A/y + B)/p from min(r_ij, r_ik) = p;
   the derivative identity of F_h, and the two closed forms F_1(1) = (A+B)^3, F_1(2) = (A/2+B)^2 (4A+B);
   and the two polynomial steps of section 2 (the quadratic-in-y minimum and the G0 formula).
   The one step NOT mechanised is the monotone/maximum step (turn at h^{2/3}): standard calculus,
   by hand, named below.

2. An independent recomputation of the repository table of note 107 over the 195 starts of
   data/any_start_longer.csv, at 200 bits of W (the old program used 120).  It confirms
   0 frozen, 26 gate cases on 12 starts, 183 ungated, at the floor d = 1/1000.

3. An independent recomputation of the state-level counterexample of m2-band-transfer: an exact
   isosceles state with the gate holding and u_ij > 0, u_ik < 0.

The band TRANSFER, and a verdict for the 183 ungated starts, are NOT shown.  They are refuted or
open elsewhere in the repository; see the .md.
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


# ==================================================================================================
# 1. The mechanics of note 107 section 1, as algebra for every value
# ==================================================================================================


@theorem
def the_band_potential_is_at_most_the_far_pull():
    """(iii): U = mi mj/rij + mi mk/rik + mj mk/ell <= (A/y + B)/p, y = ell/p, A = mj mk, B = mi (mj+mk),
    given rij >= p, rik >= p, p > 0.  The mj mk/ell term is A/y over p; the other two are at most
    mi (mj+mk)/p because rij, rik >= p."""
    mi, mj, mk = unknown("mi"), unknown("mj"), unknown("mk")
    rij, rik, ell, p = unknown("rij"), unknown("rik"), unknown("ell"), unknown("p")
    with given(mi > 0, mj > 0, mk > 0, p > 0, ell > 0, rij >= p, rik >= p,
               example=[mi == 1, mj == 1, mk == 1, p == 1, ell == 1, rij == 1, rik == 1]):
        return show(
            mi * mj / rij + mi * mk / rik + mj * mk / ell
            <= (mj * mk / (ell / p) + mi * (mj + mk)) / p,
            using=[mi * mj * (1 / p - 1 / rij) + mi * mk * (1 / p - 1 / rik) >= 0],
        )


@theorem
def the_band_moment_of_inertia_is_bounded():
    """(ii): M I = mi mj rij^2 + mi mk rik^2 + mj mk ell^2 <= p^2 (A y^2 + B h^2), y = ell/p,
    A = mj mk, B = mi (mj+mk), given max(rij, rik) <= h p and h >= 1, p > 0.
    Both p^2 A y^2 = mj mk ell^2 and p^2 B h^2 = mi (mj+mk) h^2 p^2; the first cancels, and
    mi mj rij^2 + mi mk rik^2 <= mi (mj+mk) h^2 p^2 because each distance is at most h p.  The
    moment-of-inertia identity M I = sum of m_a m_b r_ab^2 is the Lagrange form (named join Lamb)."""
    mi, mj, mk = unknown("mi"), unknown("mj"), unknown("mk")
    rij, rik, ell, p, h = unknown("rij"), unknown("rik"), unknown("ell"), unknown("p"), unknown("h")
    with given(
        mi > 0, mj > 0, mk > 0, p > 0, ell > 0, h >= 1,
        rij >= p, rik >= p, rij <= h * p, rik <= h * p,
        example=[mi == 1, mj == 1, mk == 1, p == 1, ell == 1, h == 1, rij == 1, rik == 1],
    ):
        return show(
            mi * mj * rij**2 + mi * mk * rik**2 + mj * mk * ell**2
            <= p**2 * (mj * mk * (ell / p) ** 2 + mi * (mj + mk) * h**2),
            using=[
                mi * mj * (h**2 * p**2 - rij**2) >= 0,
                mi * mk * (h**2 * p**2 - rik**2) >= 0,
            ],
        )


@theorem
def the_energy_gives_k_at_most_m_i_u_squared():
    """(i): with K = 2 W M L^2 = 2 (U-T) M L^2, L^2 <= 2 T I, U > 0, T > 0, M > 0, I > 0: K <= M I U^2.
    The gap is 2 (U-T) M (2 T I - L^2) + M I (U-2T)^2, both terms at least zero."""
    M, Iner, U, T, L2, W, K = (unknown(n) for n in ("M", "I", "U", "T", "L2", "W", "K"))
    with given(
        M > 0, Iner > 0, T > 0, L2 >= 0,
        W == U - T, K == 2 * W * M * L2, L2 <= 2 * T * Iner, U > 2 * T,
        example=[M == 1, Iner == 1, T == 1, U == 3, L2 == 1, W == 2, K == 4],
    ):
        return show(
            K <= M * Iner * U**2,
            using=[2 * (U - T) * M * (2 * T * Iner - L2) >= 0, M * Iner * (U - 2 * T) ** 2 >= 0],
        )


@theorem
def the_mechanics_puts_k_at_most_the_band_function():
    """Sections 1 of note 107, chained for every value: from (i), (ii) and (iii),
    K <= M I U^2 <= p^2 (A y^2 + B h^2) * ((A/y+B)/p)^2 = (A/y+B)^2 (A y^2 + B h^2) = F_h(y).
    Assumes the physical facts as given; the three lemmas above are the algebra of them."""
    A, B, M, Iner, U, p, y, h, K = (unknown(n) for n in ("A", "B", "M", "Iner", "U", "p", "y", "h", "K"))
    with given(
        A > 0, B > 0, M > 0, Iner > 0, U > 0, p > 0, y > 0, h >= 1,
        K <= M * Iner * U**2,
        M * Iner <= p**2 * (A * y**2 + B * h**2),
        A + B * y - U * p * y >= 0,
        example=[A == 1, B == 1, M == 1, Iner == 1, U == 1, p == 1, y == 1, h == 1, K == 1],
    ):
        # K <= M I U^2 <= p^2 Q * U^2 <= p^2 Q R^2/(p^2 y^2) = Q R^2 / y^2, with Q = A y^2 + B h^2,
        # R = A + B y, using U p y <= R.  Cleared of y^2 (y > 0): K y^2 <= Q R^2.
        return show(
            K * y**2 <= (A + B * y) ** 2 * (A * y**2 + B * h**2),
            using=[
                U**2 * y**2 * (p**2 * (A * y**2 + B * h**2) - M * Iner) >= 0,
                (A * y**2 + B * h**2) * ((A + B * y) ** 2 - U**2 * p**2 * y**2) >= 0,
                y**2 * (M * Iner * U**2 - K) >= 0,
            ],
        )


@theorem
def the_band_function_has_the_note_107_derivative():
    """With f = (A+By)^2 (A y^2 + B h^2) and F_h = f/y^2: y f' - 2 f = 2 A B (A+By)(y^3 - h^2), so
    y^3 F_h' has the sign of y^3 - h^2 and F_h turns at y = h^{2/3}."""
    A, B, y, h = (unknown(n) for n in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    return show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))


@theorem
def the_two_ends_at_h_equal_one_are_the_closed_forms():
    """F_1(1) = (A+B)^3 and F_1(2) = (A/2+B)^2 (4A+B): the whole h = 1 gate is
    K > max((A+B)^3, (A/2+B)^2 (4A+B))."""
    A, B = unknown("A"), unknown("B")
    one = (A / 1 + B) ** 2 * (A * 1**2 + B * 1**2)
    two = (A / 2 + B) ** 2 * (A * 2**2 + B * 1**2)
    return show(one == (A + B) ** 3) and show(two == (A / 2 + B) ** 2 * (4 * A + B))


@theorem
def the_gap_bound_is_the_minimum_of_a_quadratic_in_y():
    """Section 2: W ell^2 - A ell - B ell y + c y^2 = c (y - B ell/(2c))^2 + (W - B^2/(4c)) ell^2 - A ell
    with c = M L^2/(2D).  Cleared of 4c, this is the step that turns the band inequality into ell <= G0."""
    W, A, B, c, ell, y = (unknown(n) for n in ("W", "A", "B", "c", "ell", "y"))
    lhs = 4 * c * (W * ell**2 - A * ell - B * ell * y + c * y**2)
    rhs = (2 * c * y - B * ell) ** 2 + (4 * c * W - B**2) * ell**2 - 4 * c * A * ell
    return show(lhs == rhs)


@theorem
def the_gap_bound_denominator_is_w_minus_b_squared_d_over_twice_m_l_squared():
    """G0 = A / (W (1 - B^2 D/K)) with K = 2 W M L^2.  Cleared of the denominator:
    2 M L^2 (W (K - B^2 D)) = K (2 M L^2 W - B^2 D), i.e. W (1 - B^2 D/K) = (K - B^2 D)/(2 M L^2)."""
    W, B, D, M, L = (unknown(n) for n in ("W", "B", "D", "M", "L"))
    K = 2 * W * M * L**2
    return show(2 * M * L**2 * (W * (K - B**2 * D)) == K * (2 * M * L**2 * W - B**2 * D))


# ==================================================================================================
# 2. The exact interval gate and the decision, recomputed independently over the 195 starts
# ==================================================================================================

_BITS = 200
_SCALE = 1 << _BITS


def _sqrt_bounds(q):
    """Rational (lo, hi) with lo <= sqrt(q) <= hi, from integer square roots at 2^200."""
    n = isqrt(q.numerator * _SCALE * _SCALE // q.denominator)
    return Q(n, _SCALE), Q(n + 1, _SCALE)


def draw(seed, number):
    """The start with this number, as exact (mass, place, velocity).  Same random calls as
    any_start_map.draw / data/any_start_longer.csv; a float chooses the scale only."""
    luck = random.Random(f"{seed}/{number}")
    wide = luck.choice([1] + [2] * 3 + [3] * 6)
    some = [Q(round(math.pow(10, luck.uniform(0, 3))), 1000) for _ in range(3)]
    masses = [x / sum(some) for x in some]

    def arrow():
        return [Q(luck.randint(-1000, 1000), 1000) for _ in range(wide)]

    places, speeds = [arrow() for _ in range(3)], [arrow() for _ in range(3)]
    moving = pull = float(0)
    for i, j in PAIRS:
        both = float(masses[i] * masses[j])
        pull += both / math.dist(places[i], places[j])
        moving += both * math.dist(speeds[i], speeds[j]) ** 2 / 2
    scale = Q(round(1000 * math.sqrt(luck.uniform(0, float(Q(3, 2))) * pull / moving)), 1000)
    return [(m, p, [scale * x for x in v]) for m, p, v in zip(masses, places, speeds, strict=True)]


def w_interval(rows):
    """(W_lo, W_hi) with W_lo <= W = -E <= W_hi.  W = T - U; U has square roots, outward rounded."""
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


def classify(masses, i, W, L2, d=FLOOR):
    """('neither'|'gate'|'frozen'|'open', ratio, eta, G0_lo, G0_hi) for one middle body at one W.

    The gate holds iff K > F_1(1) and K > F_1(2) (Lemma 1, closed forms).  Then t_min is the root of
    F_1(t) = K in (0,1), bracketed to 2^-100, and G0 is increasing in t, so G0(t_low) <= G0(t_min)
    <= G0(t_high).  'frozen' needs G0(t_high) < d, 'gate' needs G0(t_low) >= d.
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
        return "neither", ratio, None, None, None

    def f1(t):
        return (A / t + B) ** 2 * (A * t * t + B)

    low, high = Q(1, 2), Q(1)
    while f1(low) < K:
        low /= 2
    for _ in range(100):
        mid = (low + high) / 2
        if f1(mid) < K:
            high = mid
        else:
            low = mid

    def gap(t):
        D = B + A * t * t
        return A / (W * (1 - B * B * D / K))

    z = min(high, M / (2 * mi))
    eta = 1 - (A + B) ** 2 * (B + n * (M * z - mi * z * z)) / K
    g_lo, g_hi = gap(low), gap(high)
    kind = "frozen" if g_hi < d else "gate" if g_lo >= d else "open"
    return kind, ratio, eta, g_lo, g_hi


def numbers():
    """The 195 start numbers, from the repository table."""
    with (_HERE.parent / "data" / "any_start_longer.csv").open(encoding="utf-8") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


_TABLE = []


def table():
    """One row per start: dim, the class of each middle body i at W_lo and at W_hi (they must agree)."""
    if _TABLE:
        return _TABLE
    for number in numbers():
        rows = draw("litmas", number)
        ms = [r[0] for r in rows]
        w_lo, w_hi = w_interval(rows)
        L2 = angular_momentum_squared(rows)
        cells = []
        for i in range(3):
            lo = classify(ms, i, w_lo, L2)
            hi = classify(ms, i, w_hi, L2)
            cells.append((lo, hi))
        _TABLE.append({"number": number, "dim": len(rows[0][1]), "cells": cells})
    return _TABLE


def _agreed(cell):
    lo, hi = cell
    return lo[0] if lo[0] == hi[0] else "undecided"


# --- what the exact decision says (recomputed) ----------------------------------------------------


@theorem
def every_start_and_middle_body_is_classified():
    """585 cases (195 starts, 3 middle bodies): the class at W_lo and at W_hi agrees in each, since
    the gate rises with W and G0 falls, so the answer is the exact one for the true W."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    return len(table()) == 195 and len(cells) == 585 and "undecided" not in cells and "open" not in cells


@theorem
def no_start_is_frozen_at_the_floor_one_thousandth():
    """0 frozen cases at d = 1/1000."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    return all(k != "frozen" for k in cells) and sum(1 for k in cells if k == "frozen") == 0


@theorem
def the_gate_holds_in_26_cases_on_12_starts():
    """26 'gate' cases, on exactly these 12 starts."""
    cells = [(r["number"], i, _agreed(c)) for r in table() for i, c in enumerate(r["cells"])]
    gates = [(n, i) for n, i, k in cells if k == "gate"]
    starts = sorted({n for n, _ in gates})
    return (
        len(gates) == 26
        and starts == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]
    )


@theorem
def the_other_183_starts_are_ungated_for_every_middle_body():
    """183 starts have no gate for any i (559 'neither' cases), and 26 + 559 = 585."""
    cells = [_agreed(c) for r in table() for c in r["cells"]]
    ungated = [r for r in table() if all(_agreed(c) == "neither" for c in r["cells"])]
    return (
        len(ungated) == 183
        and sum(1 for k in cells if k == "neither") == 559
        and sum(1 for k in cells if k == "gate") == 26
    )


@theorem
def the_binding_fraction_is_positive_in_every_gate_case():
    """eta > 0 in all 26 gate cases: on every visit to the band the third pair has E_jk < -eta W."""
    etas = [lo[2] for r in table() for lo, _ in r["cells"] if lo[0] == "gate"]
    return len(etas) == 26 and all(e > 0 for e in etas)


@theorem
def the_gate_cases_are_at_least_twenty_eight_times_the_floor_away_from_freezing():
    """The smallest lower bound of G0 over the 26 gate cases is above 28/1000, 28 times d = 1/1000:
    the freezing route (d > G0) is far from applying to any of them."""
    lows = [lo[3] for r in table() for lo, _ in r["cells"] if lo[0] == "gate"]
    return len(lows) == 26 and min(lows) > Q(28, 1000)


@theorem
def the_note_107_sampled_levels_are_recovered():
    """The four sampled levels of note 107 section 3, with eta and G0 against its table."""
    want = {(101, 1): (Q(7, 100), Q(654, 1000)), (551, 2): (Q(9, 100), Q(484, 1000)),
            (1059, 0): (Q(1, 100), Q(157, 1000)), (1561, 1): (Q(3, 100), Q(181, 1000))}
    seen = {}
    for r in table():
        for i, (lo, _) in enumerate(r["cells"]):
            if lo[0] == "gate":
                seen[(r["number"], i)] = lo
    return all(seen[key][2] > e and seen[key][4] < g for key, (e, g) in want.items())


# ==================================================================================================
# 3. The state-level refutation of a total transfer, recomputed independently
# ==================================================================================================
# Masses and velocities of m2-band-transfer section 3, isosceles geometry a = 100, b = 1.
_M = [Q(7, 20), Q(21, 100), Q(11, 50)]
_V = [(Q(-13, 10), Q(-103, 50)), (Q(53, 100), Q(161, 100)), (Q(-28, 25), Q(-197, 100))]


def _positions():
    s = Q(2 * 100 * 1, 100 * 100 + 1 * 1)
    c = Q(100 * 100 - 1 * 1, 100 * 100 + 1 * 1)
    return [(Q(0), Q(0)), (Q(1), Q(0)), (1 - 2 * s * s, 2 * s * c)], 2 * s


_X, _RJK = _positions()


def _analyse():
    mi, mj, mk = _M
    big_m = mi + mj + mk
    r = {(0, 1): Q(1), (0, 2): Q(1), (1, 2): _RJK}
    vc = [sum(_M[a] * _V[a][c] for a in range(3)) / big_m for c in range(2)]
    v = [(_V[a][0] - vc[0], _V[a][1] - vc[1]) for a in range(3)]
    kin = sum(_M[a] * (v[a][0] ** 2 + v[a][1] ** 2) for a in range(3)) / 2
    pot = mi * mj / r[(0, 1)] + mi * mk / r[(0, 2)] + mj * mk / r[(1, 2)]
    energy = kin - pot

    def pair_energy(a, b):
        mu = _M[a] * _M[b] / (_M[a] + _M[b])
        rel = (v[a][0] - v[b][0]) ** 2 + (v[a][1] - v[b][1]) ** 2
        return mu * rel / 2 - _M[a] * _M[b] / r[(min(a, b), max(a, b))]

    def far_motion(far, a, b):
        mp = _M[a] + _M[b]
        y = [v[far][c] - (_M[a] * v[a][c] + _M[b] * v[b][c]) / mp for c in range(2)]
        return _M[far] * mp / big_m * (y[0] ** 2 + y[1] ** 2) / 2

    cm = [sum(_M[a] * _X[a][c] for a in range(3)) / big_m for c in range(2)]
    xs = [(_X[a][0] - cm[0], _X[a][1] - cm[1]) for a in range(3)]
    L = abs(sum(_M[a] * (xs[a][0] * v[a][1] - xs[a][1] * v[a][0]) for a in range(3)))
    A = mj * mk
    B = mi * (mj + mk)
    return {
        "E": energy, "W": -energy, "L": L, "K": 2 * (-energy) * big_m * L**2,
        "top": max((A + B) ** 3, (A / 2 + B) ** 2 * (4 * A + B)),
        "u_ij": pair_energy(0, 1) - energy, "u_ik": pair_energy(0, 2) - energy,
    }


_S = _analyse()


@theorem
def the_counterexample_is_isoceles_with_a_rational_gap():
    """r_ij = r_ik = 1 and r_jk = 400/10001 (about 0.04), so all three distances are rational.
    k = (1 - 2 s^2, 2 s c) with s = 200/10001, c = 9999/10001; s^2 + c^2 = 1 gives r_ik = 1, r_jk = 2s."""
    s, c = Q(200, 10001), Q(9999, 10001)
    return (
        s * s + c * c == 1
        and _X[0] == (Q(0), Q(0)) and _X[1] == (Q(1), Q(0))
        and _X[2] == (1 - 2 * s * s, 2 * s * c) and _RJK == 2 * s == Q(400, 10001)
        and (1 - 2 * s * s) ** 2 + (2 * s * c) ** 2 == 1
        and (2 * s * s) ** 2 + (2 * s * c) ** 2 == 4 * s * s
    )


@theorem
def the_counterexample_has_the_gate_and_a_negative_new_margin():
    """The gate holds (W > 0 and K > max((A+B)^3, (A/2+B)^2 (4A+B))) and yet u_ij > 0, u_ik < 0:
    the margin of the new pair is not carried by any function of the exact data alone."""
    return _S["W"] > 0 and _S["K"] > _S["top"] and _S["u_ij"] > 0 and _S["u_ik"] < 0


# ==================================================================================================
# 4. What is not shown
# ==================================================================================================


@theorem
def the_band_transfer_across_a_change_of_pair():
    """Open and, at the level of a state, false (section 3 above / m2-band-transfer):
    gate + r_ij = r_ik does not give u_ik >= c for any c with a sign.  At the level of an orbit it is
    node B (a carried certificate).  Not shown here."""
    return sorry("the post-gate band transfer: a margin carried across a change of inner pair")


@theorem
def a_verdict_for_the_183_ungated_starts():
    """Open: the orbit-level M1/M2 trichotomy (c5 S2 tail / CORE-c5) is not available.  Necessary gate
    inequalities are not an admission verdict.  Not shown here."""
    return sorry("the orbit-level M1/M2 trichotomy that would decide the 183 ungated starts")


@main
def report():
    names = {"neither": "N", "gate": "G", "frozen": "F", "open": "?"}
    print("number dim  i=0 i=1 i=2   (G gate, F frozen, N neither)")
    for r in table():
        print(f"{r['number']:5d}  {r['dim']}   " + " ".join(names[_agreed(c)] for c in r["cells"]))
    print("frozen:", sum(1 for r in table() for c in r["cells"] if _agreed(c) == "frozen"))
    print("gate:", sum(1 for r in table() for c in r["cells"] if _agreed(c) == "gate"))
    print("ungated starts:", sum(1 for r in table() if all(_agreed(c) == "neither" for c in r["cells"])))
