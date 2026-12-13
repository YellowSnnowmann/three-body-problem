"""Exact sweep of the note 107 handover gate over the 195 residual starts (leaf S2).

Joins by reading (nothing here checks them): the derivation of condition (1), of eta and of G0 in
sections 1 and 2 of `notes/107-b-handover-gate.md`, which I read in full; that `data/what_staying_needs.csv`
lists the 195 residual starts and `any_start_map.draw("litmas", n)` is their exact row; that the
rounded outward energy `-energy(rows).hi` of `what_could_be_kept_map` is a valid lower bound for W.
Source read: note 107 (read). `b_handover_gate.py` (read, `gate` body). No outside source is used.

What it adds: an exact decision, for every start, every middle body and h in {1, 1+1/500}, of
whether a gate exists for SOME t in (0, 1), not only on a grid. The decision uses the monotone
structure proved below, not a search. All numbers are Fractions.
"""

import csv
import sys
from fractions import Fraction as frac
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_HERE))

import any_start_map  # noqa: E402
import b_handover_gate as bg  # noqa: E402
from j_monotone_map import angular_momentum_squared  # noqa: E402
from what_could_be_kept_map import energy  # noqa: E402

EXCESSES = (frac(0), frac(1, 500))
_CACHE = {}


def numbers():
    with (_HERE / "data" / "what_staying_needs.csv").open(newline="") as file:
        return [int(r["number"]) for r in csv.DictReader(file)]


def _data(rows, mid):
    m = [r[0] for r in rows]
    j, k = (i for i in range(3) if i != mid)
    mm = m[j] + m[k]
    A, B, M = m[j] * m[k], m[mid] * mm, mm + m[mid]
    W = -energy(rows).hi
    K = 2 * W * M * angular_momentum_squared(rows)
    return A, B, M, A / mm, m[mid], W, K


def analyse(number, mid, exc):
    """Exact status of the gate at one start, one middle body and one excess (h = 1 + exc)."""
    key = (number, mid, exc)
    if key in _CACHE:
        return _CACHE[key]
    rows = any_start_map.draw("litmas", number)
    A, B, M, n, mi, W, K = _data(rows, mid)
    h = 1 + exc
    res = {"status": None, "K": K}
    if W <= 0:
        res["status"] = "no-energy"
        _CACHE[key] = res
        return res

    def f(y):
        return (A / y + B) ** 2 * (A * y**2 + B * h**2)

    def eta(t):
        z = min(t, M / (2 * mi))
        return 1 - (A + B) ** 2 * (B * h**2 + n * (M * z - mi * z**2)) / K

    res["top"] = f(1 + h) < K
    res["one"] = f(1) < K
    res["top_margin"] = K / f(1 + h)
    res["one_margin"] = K / f(1)
    if not res["top"]:
        res["status"] = "no-top"
    elif not res["one"]:
        res["status"] = "no-small-y"
    else:
        lo = frac(1, 2)
        while f(lo) <= K:
            lo /= 2
        hi = frac(1)
        for _ in range(50):
            mid_t = (lo + hi) / 2
            if f(mid_t) < K:
                hi = mid_t
            else:
                lo = mid_t
        res.update(lo=lo, hi=hi, eta_hi=eta(hi), eta_lo=eta(lo))
        if hi == 1:
            res["status"] = "unresolved"
        elif eta(hi) > 0:
            res["status"] = "gate"
        elif eta(lo) <= 0:
            res["status"] = "no-eta"
        else:
            res["status"] = "unresolved"
    _CACHE[key] = res
    return res


def table():
    """Rows (number, mid, exc, analysis)."""
    return [(n, mid, e, analyse(n, mid, e)) for n in numbers() for mid in range(3) for e in EXCESSES]


@theorem
def the_gate_condition_is_decided_by_two_values_and_one_monotone_root():
    """For h >= 1 the right side f(y) of (1) is strictly decreasing on (0, 1] and the energy
    fraction eta(t) is nonincreasing in t. So a gate exists for some t in (0, 1) exactly when
    f(1+h) < K, f(1) < K and eta at the root t* of f = K is positive. Shown here by polynomial
    algebra: y f' - 2 f = 2AB(A+By)(y^3 - h^2), and C(z) has derivative n(M - 2 mi z) >= 0 below
    z = M/(2 mi). The step from the sign of y f' - 2 f to the sign of f' is a hand step (named)."""
    A, B, y, h = (unknown(name) for name in ("A", "B", "y", "h"))
    f = (A + B * y) ** 2 * (A * y**2 + B * h**2)
    ok = show(y * change(f, [(y, 1)]) - 2 * f == 2 * A * B * (A + B * y) * (y**3 - h**2))
    return ok


@theorem
def f_is_the_condition_one_function_with_the_note_derivative_sign():
    """Hand join: f(y) = (A/y + B)^2 (A y^2 + B h^2) = (A + B y)^2 (A y^2 + B h^2) / y^2, so
    f' = [y g' - 2 g] / y^3 with g = (A + B y)^2 (A y^2 + B h^2). Hence f' < 0 for 0 < y < 1 <= h,
    because y^3 < 1 <= h^2. Checked here on exact rational samples only, as a sanity check."""
    for A, B, h in ((frac(1, 7), frac(3, 5), frac(1)), (frac(2, 3), frac(1, 9), frac(501, 500))):
        vals = [(A / frac(k, 100) + B) ** 2 * (A * frac(k, 100) ** 2 + B * h**2) for k in range(1, 101)]
        if any(a <= b for a, b in zip(vals, vals[1:], strict=False)):
            return False
    return True


@theorem
def the_exact_decision_agrees_with_the_library_gate_on_a_grid_of_t():
    """At every start, middle body and excess, and each t = k/20, b_handover_gate.gate returns a
    Gate exactly when the exact decision predicts: f(t) < K, f(1+h) < K and eta(t) > 0."""
    for n in numbers():
        rows = any_start_map.draw("litmas", n)
        for mid in range(3):
            A, B, M, nn, mi, W, K = _data(rows, mid)
            for e in EXCESSES:
                h = 1 + e
                for k in range(1, 20):
                    t = frac(k, 20)
                    g = bg.gate(rows, mid, t, excess=e)
                    z = min(t, M / (2 * mi))
                    et = 1 - (A + B) ** 2 * (B * h**2 + nn * (M * z - mi * z**2)) / K
                    fv = lambda y: (A / y + B) ** 2 * (A * y**2 + B * h**2)  # noqa: E731
                    pred = W > 0 and fv(t) < K and fv(1 + h) < K and et > 0
                    if (g is not None) != pred:
                        return False
    return True


@theorem
def exactly_12_of_195_levels_have_a_gate_for_some_t_at_h_one():
    """At h = 1: levels with some middle body having a gate for some t in (0,1)."""
    got = sorted({n for n, _, e, r in table() if e == 0 and r["status"] == "gate"})
    return got == [101, 314, 341, 376, 551, 1059, 1102, 1320, 1544, 1561, 1947, 1987]


@theorem
def the_same_12_levels_and_26_pairs_at_h_1_002():
    rows = [(n, m) for n, m, e, r in table() if e == frac(1, 500) and r["status"] == "gate"]
    return len({n for n, _ in rows}) == 12 and len(rows) == 26


@theorem
def no_start_is_unresolved_or_without_energy():
    return all(r["status"] not in ("unresolved", "no-energy") for _, _, _, r in table())


@theorem
def levels_with_no_gate_fail_the_exact_inequality_for_every_t():
    """The other 183 levels: for every middle body and both excesses f(1+h) >= K (status no-top),
    so (1) fails at y = 1+h for every t. The statuses no-small-y and no-eta are never met. The
    whole table is also free of unresolved and no-energy rows (previous theorem)."""
    gated = {n for n, _, _, r in table() if r["status"] == "gate"}
    rest = set(numbers()) - gated
    return (
        len(numbers()) == 195
        and len(rest) == 183
        and all(r["status"] == "no-top" for n, _, _, r in table() if n in rest)
    )


@theorem
def the_gate_does_not_control_a_transfer_beyond_the_band():
    """Hand join, named sorry. Even with a gate, note 107 says (section 2) the energy bound E_jk <
    -eta W is instantaneous inside the band and 'nothing ensures it remains negative after leaving
    the band', and repeated passages through the band are left open (section 3). So the gate
    reduces S2's transfer case only to: E_jk < 0 at each band visit. Closing S2's transfer case
    needs more."""
    return sorry(
        "open: from E_jk < -eta W at each band visit, carry the margin to the next launch across a"
        " change of nearest binary, with new Jacobi variables"
    )


if __name__ == "__main__":
    for n, mid, e, r in table():
        if e == 0:
            print(n, mid, r["status"], float(r["top_margin"]), float(r["one_margin"]))
