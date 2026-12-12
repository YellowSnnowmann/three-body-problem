"""Exact scan of excursion sizes at recorded turns in the 71 late or waiting starts.

The input is `data/b_anypair_cases.csv` and its exact turn rows in `data/b_anypair/`. The join
between a case number and its turn file is by filename; the answer comes from the case table.
Rebuild each start with the litmas seed and recompute the old S1 lower bounds. Read
notes/15-b-excursion.md for how the maximum in each window gives a fixed-pair turn.
This scan reports numerical consequences of those exact interval rows, not a proof
that a trajectory eventually has such a turn. The exact start tests also use the
hand estimates in notes 15 and 18 and the interval operations of what_could_be_kept_map.
"""

import csv
from fractions import Fraction
from pathlib import Path

import b_anypair_map
import b_spins_map
import what_could_be_kept_map as kept

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
CASES = DATA / "b_anypair_cases.csv"
TURNS = DATA / "b_anypair"
D = Fraction(1, 1000)


def _read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def _root(x):
    return kept._Iv(x).root()


def excursion_size(rows, pair, energy, spin2):
    """Return exact bounds and thresholds for one possible near pair (G = 1)."""
    i, j = pair
    k = 3 - i - j
    masses = [Fraction(m) for m, _, _ in rows]
    mi, mj, mk = masses[i], masses[j], masses[k]
    total = sum(masses)
    pair_mass = mi + mj
    A, B = mi * mj, mk * pair_mass
    n, f = A / pair_mass, B / total
    W = -energy.hi
    if W <= 0:
        raise ValueError("total energy is not surely negative")
    a = 2 * A / W
    h2 = (_root(spin2).hi + _root(n * A**2 / W).hi) ** 2 / f**2
    S = max(4 * a, a + 2 * B / W, 8 * h2 / (3 * total))
    return {"a": a, "S": S, "gap": S - a, "A": A, "n": n, "M": total, "mk": mk}


def _mean_trip(q, u, position, section, energy, kappa, nu, K, limit):
    """Note 18, after the size and spin checks. Energy here is S*B/K.

    Joins by reading include the Kepler tensor, integrated error on the
    unresolved ascent and strict signs at the turn and escape boundaries.
    The semimajor axis stays below limit by the exterior energy bound.
    """
    dot = kept._dot
    b = limit / section
    z = (K / kappa * b.square() * b).root()
    if section.square().lo <= 0 or b.hi > Fraction(1, 8) or z.hi > Fraction(1, 100):
        return None
    r = dot(q, q).root()
    if r.lo <= 0:
        return None
    inverse_axis = 2 / r - dot(u, u) / kappa
    if inverse_axis.lo <= 0:
        return None
    axis = 1 / inverse_axis
    mixed = axis * dot(q, u) / kappa
    offset = [(axis / r - 1) * x - mixed * v for x, v in zip(q, u, strict=True)]
    X = [x + c for x, c in zip(q, offset, strict=True)]
    e = [x / section for x in position]

    def shape(vector):
        return 3 * dot(e, vector).square() - dot(vector, vector)

    # Z = r sqrt(axis/kappa) u, so use its squared scale directly.
    mean = (shape(X) + r.square() * axis / kappa * shape(u)) / 2 + 2 * shape(offset)
    corrected = energy - nu * mean / (2 * section.square())
    error = nu * b.square() * (14400 * b + 43000 * z)
    if corrected.lo > error.hi:
        return {"kind": "escape"}
    gap = -corrected.hi - error.hi
    if gap > 0:
        return {"kind": "return", "radius_upper": 2 * section.hi / gap}
    return None


def outward_trip(rows, pair, d=D):
    """Check one outward start with S equal to its current R, using G = 1.

    Give three exact (mass, position, velocity) rows and two distinct pair indices.
    Return None for an inconclusive test. A return bound applies only until re-entry.
    """
    if len(rows) != 3 or len(pair) != 2 or not set(pair) < {0, 1, 2} or pair[0] == pair[1]:
        raise ValueError("expected three bodies and two distinct indices")
    values = [d, *(x for m, p, u in rows for x in (m, *p, *u))]
    if any(not isinstance(x, int | Fraction) for x in values):
        raise TypeError("use integers or fractions for all inputs")
    if d <= 0 or any(m <= 0 for m, _, _ in rows):
        raise ValueError("expected positive masses and hit distance")
    if len({len(v) for _, p, u in rows for v in (p, u)}) != 1 or len(rows[0][1]) not in (1, 2, 3):
        raise ValueError("all vectors must have the same dimension from 1 to 3")
    energy = kept.energy(rows)
    if energy.hi >= 0:
        return None
    i, j = pair
    k = 3 - i - j
    m = [Fraction(row[0]) for row in rows]
    scales = excursion_size(rows, pair, energy, b_spins_map.total_spin_squared(rows))

    def relative(column):
        p, q, third = (map(Fraction, rows[index][column]) for index in (i, j, k))
        inner, outer = [], []
        for u, v, w in zip(p, q, third, strict=True):
            inner.append(v - u)
            outer.append(w - (m[i] * u + m[j] * v) / (m[i] + m[j]))
        return inner, outer

    r, position = relative(1)
    velocity, rate = relative(2)
    S = kept._dot(position, position).root()
    a, K, n = scales["a"], scales["M"], scales["n"]
    if S.lo < scales["S"] or S.lo - a < d or kept._dot(r, r).hi > a**2:
        return None
    speed_scale = (K * S).root()
    if speed_scale.lo <= 0 or (S * speed_scale).lo <= 0:
        return None
    v = kept._dot(position, rate) / speed_scale
    if v.lo <= 0:
        return None
    spin = n * kept._cross_square(r, velocity).root()
    unit = n * m[k] * a**2 / (S * speed_scale)
    floor = _root(2 * n * scales["A"] * d)
    if spin.lo <= (floor + unit * (14 * v + 28) / 3).hi:
        return None
    if v.lo > 2:
        return {"kind": "escape"}
    e = kept._dot(rate, rate) * S / (2 * K) - 1
    corrected = e + 3 * (a / S).square() * (Fraction(1, 3) + 5 * v / 4)
    gap = max(-corrected.hi, 1 - v.hi**2)
    if gap > 0:
        return {"kind": "return", "radius_upper": S.hi / gap}
    if v.hi > 2:
        return None
    kappa = m[i] + m[j]
    return _mean_trip(r, velocity, position, S, e, kappa, n / kappa, K, a / 2)


def safe_margin(row, energy, scales):
    """Whether the prescribed lower spin bound clears the exact right side."""
    v_lo = Fraction(row["v least"])
    factor = max(Fraction(0), 1 + v_lo)
    spin_lower = _root(factor * scales["n"] * scales["A"] ** 2 / (2 * (-energy.lo))).lo
    left = _root(2 * scales["n"] * scales["A"] * D).hi
    # On descent v^2 <= 4 (1 - S/R_turn). Round the loss up.
    factor = _root(1 - scales["S"] / Fraction(row["R most"])).hi
    rhs = left + Fraction(28, 3) * factor * scales["n"] * scales["mk"] * scales["a"] ** 2 / (
        scales["S"] * _root(scales["M"] * scales["S"]).lo
    )
    return spin_lower, rhs, spin_lower > rhs


def scan():
    """Scan all exact turns for cases marked late or waiting."""
    cases = [r for r in _read(CASES) if r["answer"] in {"late", "waiting"}]
    output = []
    for case in cases:
        number = int(case["number"])
        rows = kept._rows(str(number))
        energy = kept.energy(rows)
        L2 = b_spins_map.total_spin_squared(rows)
        old_sizes = b_anypair_map.scales(rows)
        path = TURNS / f"{number}.csv"
        turns = _read(path) if path.exists() else []
        qualifying, safe = [], []
        for row in turns:
            pair = tuple(map(int, row["pair"]))
            if sorted((*pair, int(row["far"]))) != [0, 1, 2]:
                raise ValueError(f"inconsistent pair and far body in {path}")
            scale = excursion_size(rows, pair, energy, L2)
            if (
                scale["gap"] < D
                or Fraction(row["R least"]) < scale["S"]
                or Fraction(row["r most"]) > scale["a"]
            ):
                continue
            qualifying.append((row, scale))
            spin, rhs, passes = safe_margin(row, energy, scale)
            if passes:
                safe.append((row, scale, spin, rhs))
        output.append(
            {
                "number": number,
                "answer": case["answer"],
                "turns": len(turns),
                "qualifying": qualifying,
                "safe": safe,
                "old_sizes": old_sizes,
            }
        )
    return output


def main():
    """Print counts and the ten turns with the largest safe-spin ratios."""
    results = scan()
    print(f"starts={len(results)} with turns={sum(bool(x['turns']) for x in results)}")
    qualifying_starts = sum(bool(x["qualifying"]) for x in results)
    qualifying_turns = sum(len(x["qualifying"]) for x in results)
    safe_starts = sum(bool(x["safe"]) for x in results)
    safe_turns = sum(len(x["safe"]) for x in results)
    print(f"qualifying starts={qualifying_starts} turns={qualifying_turns}")
    print(f"safe starts={safe_starts} turns={safe_turns}")
    strong = sorted(
        ((item, *q) for item in results for q in item["safe"]),
        key=lambda q: q[3] / q[4],
        reverse=True,
    )[:10]
    print("strongest safe turns (spin lower / required bound; old S1 by far body):")
    for item, row, scale, spin, rhs in strong:
        far = int(row["far"])
        print(
            f"  {item['number']} turn={row['after']} far={far} ratio={float(spin / rhs):.4g} "
            f"S={float(scale['S']):.5g} a={float(scale['a']):.5g} "
            f"oldS1={float(item['old_sizes'][far]):.5g}"
        )


if __name__ == "__main__":
    main()
