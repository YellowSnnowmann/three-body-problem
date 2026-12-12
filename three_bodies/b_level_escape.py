"""Rational velocity reflections at fixed positions, energy and angular momentum.

See note 44 for the hand joins. Each witness gives integer weights on pairs
01, 02, 12 in that order. I read b_departure, any_start_map and the replay
steps of b_transit_sample and settled_by. The generator
uses floats to choose exact fractions. A separate float search suggested
weights, which are rechecked here with exact arithmetic. The proof of
permanent escape and the distance floor from b_departure is by hand.
The certificates concern the new velocities only. For positive step counts
the soundness of the existing ellipsoid enclosure is also a hand join.
Run with --replay to include these certificates.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations

import any_start_map
import b_departure
import b_match_level
import b_transit_sample
import what_could_be_kept_map as kept

WITNESSES = {
    61: (2, -1, -3),
    68: (1, -7, 2),
    89: (3, -3, -1),
    98: (4, -11, -38),
    262: (1, -1, 0),
    341: (1, 2, -1),
    350: (0, 0, 1),
    376: (5, 0, 1),
    380: (1, -1, -1),
    524: (1, 1, 5),
    680: (1, -1, -2),
    707: (0, 1, -1),
    726: (1, -1, 0),
    798: (0, 1, -5),
    799: (1, 0, 0),
    837: (1, -2, 4),
    858: (0, 1, 2),
    862: (0, 2, -1),
    882: (1, -2, -1),
    1101: (0, 1, 1),
    1185: (0, 2, -1),
    1288: (2, -2, 1),
    1292: (1, 12, 1),
    1319: (0, 1, -1),
    1390: (1, -2, 1),
    1426: (1, 0, -3),
    1481: (1, 1, 0),
    1489: (3, -2, 1),
    1505: (62, 4, -5),
    1557: (0, 1, 4),
    1569: (0, 2, -1),
    1614: (1, 0, 2),
    1619: (0, 1, -2),
    1641: (0, 1, -1),
    1664: (1, -2, 2),
    1694: (1, -4, -1),
    1721: (0, 3, -2),
    1739: (0, 1, -2),
    1749: (2, -1, 0),
    1790: (0, 1, -2),
    1862: (0, 2, -1),
    1916: (1, -1, 4),
    1944: (0, 1, -1),
    1965: (0, 0, 1),
    1987: (0, 1, -1),
}


# Accepted steps, then three reflection weights. Always replay from time zero.
PREFIXES = {
    35: (70, 0, 7, -5),
    71: (3, 7, 1, 5),
    100: (180, -212, 13, -500),
    101: (95, 500, 41, 107),
    124: (5, 0, 1, -1),
    179: (3, 0, 1, 3),
    192: (9, 1, 0, 1),
    199: (3, 3, 2, -1),
    220: (150, 273, -177, 500),
    237: (2, 3, -2, 4),
    263: (65, 2, 5, 1),
    280: (9, 0, 4, -1),
    292: (65, 3, -4, -4),
    299: (35, 9, -3, 5),
    300: (30, 4, 9, -3),
    306: (6, 1, 2, 3),
    317: (50, 1, -1, -9),
    318: (40, 9, -3, 2),
    379: (50, 1, -3, -5),
    386: (70, 6, -7, 0),
    394: (30, 5, 5, -3),
    403: (9, 1, -5, 2),
    415: (60, 9, -4, -1),
    421: (5, 1, -3, 0),
    422: (45, -106, -500, 82),
    431: (25, 4, 3, -7),
    443: (130, -500, 45, 134),
    470: (2, 2, -1, -2),
    473: (3, 1, 0, 3),
    479: (1, 0, 4, 1),
    489: (5, 0, 5, -2),
    497: (85, 9, -9, -1),
    530: (4, 1, 3, 4),
    551: (2, 1, 2, 0),
    554: (2, 3, -1, 3),
    595: (7, 0, 2, -1),
    599: (4, 0, 1, 0),
    646: (7, 4, 1, 1),
    660: (125, 2, -9, -5),
    663: (70, 7, -6, -8),
    689: (45, 5, 4, 0),
    722: (185, -4, 50, 1),
    805: (45, 5, -8, 3),
    816: (50, 4, -1, -4),
    829: (90, 1, 9, 2),
    845: (140, 500, 61, -117),
    893: (9, 2, -6, 7),
    900: (65, 4, 5, -5),
    906: (90, 3266, 641, 10000),
    909: (85, 1, 8, -5),
    912: (8, 1, 3, -6),
    939: (20, 3, 4, 2),
    963: (110, 3160, -10000, -3616),
    979: (30, 3, -5, 0),
    992: (3, 2, -2, -1),
    1004: (5, 1, 0, 1),
    1029: (30, 5, -3, 6),
    1072: (1, 2, 1, -1),
    1086: (70, 5, -5, -9),
    1098: (25, 1, 9, 0),
    1102: (70, -15, 8, -50),
    1129: (65, 6, -1, -1),
    1144: (8, 4, -1, 0),
    1146: (40, 7, -3, 4),
    1147: (2, 2, 0, 1),
    1149: (10, 1, 1, 0),
    1152: (3, 2, 1, -1),
    1154: (6, 1, 1, 2),
    1171: (40, 7, -6, 5),
    1181: (35, 8, -2, 5),
    1206: (45, 3, -8, 0),
    1209: (80, 7, 3, 2),
    1211: (7, 5, -1, -4),
    1238: (8, 2, -3, -2),
    1242: (25, 0, 2, 1),
    1252: (35, 7, -9, -3),
    1265: (5, 1, -2, -1),
    1278: (35, 2, -2, 3),
    1296: (45, 6, 1, -1),
    1306: (75, -66, 500, -188),
    1307: (30, 7, -4, 5),
    1329: (18, 1, 1, 5),
    1334: (30, 9, -5, 1),
    1360: (45, 1, -4, -9),
    1377: (5, 0, 3, -2),
    1394: (1, 1, -3, -4),
    1400: (5, 4, -2, -1),
    1425: (6, 2, -1, -2),
    1452: (5, 2, -2, 1),
    1455: (50, 2, 9, -7),
    1460: (3, 1, 2, 2),
    1479: (50, 4, -3, 2),
    1484: (80, 3, 0, -7),
    1492: (4, 1, 0, -3),
    1500: (4, 2, 4, -1),
    1522: (110, 1, -9, 6),
    1532: (40, 5, -6, -1),
    1544: (3, 9, 0, -1),
    1558: (80, -23, -50, 31),
    1564: (25, 2, -5, 5),
    1593: (110, 3, -5, -9),
    1609: (4, 5, 1, 1),
    1620: (90, 5, -4, 4),
    1625: (140, 2, 8, -1),
    1639: (3, 2, 1, 0),
    1649: (60, 4, -4, 9),
    1652: (145, 496, 500, -485),
    1665: (40, 7, -8, 1),
    1680: (125, 57, 148, -500),
    1710: (6, 0, 1, -2),
    1720: (3, 1, 0, 4),
    1725: (10, 4, 5, -2),
    1743: (100, 130, 500, -309),
    1746: (55, 2, 2, 9),
    1769: (3, 2, 1, 0),
    1772: (16, 4, 2, 1),
    1777: (6, 3, 0, 2),
    1783: (90, 9, -8, -50),
    1798: (290, 41, -13, 50),
    1799: (3200, 1901, 10000, -6831),
    1806: (45, 4, 9, -9),
    1835: (50, 4, 9, 9),
    1852: (315, 5350, -2739, 10000),
    1867: (35, 4, 7, 9),
    1880: (30, 2, 9, 6),
    1903: (50, 945, -3166, -10000),
    1917: (35, 4, 3, 9),
    1922: (13, 5, -4, 5),
    1925: (7, 3, -2, -2),
    1949: (9, 3, 0, 2),
    1951: (60, 7, -4, -9),
    1955: (1, 4, -1, -2),
    1967: (30, 0, 0, 1),
    1996: (1, 1, 0, 2),
}


def _invariants(rows):
    """Twice kinetic energy, total momentum and all components of angular momentum."""
    axes = range(len(rows[0][1]))
    speed = sum(m * sum(t**2 for t in v) for m, _, v in rows)
    momentum = [sum(m * v[i] for m, _, v in rows) for i in axes]
    spin = [
        sum(m * (x[i] * v[j] - x[j] * v[i]) for m, x, v in rows) for i, j in combinations(axes, 2)
    ]
    return speed, momentum, spin


def reflect(rows, weights):
    """Reflect velocities in the mass metric along a sum of radial pair impulses."""
    if len(rows) != 3 or len(weights) != 3:
        raise ValueError("expected three bodies and three pair weights")
    dims = {len(v) for _, p, u in rows for v in (p, u)}
    if len(dims) != 1 or not dims <= {2, 3}:
        raise ValueError("expected a common dimension of two or three")
    values = [*weights, *(x for m, p, u in rows for x in (m, *p, *u))]
    if any(type(x) not in (int, F) for x in values):
        raise TypeError("use integers or fractions")
    if any(m <= 0 for m, _, _ in rows):
        raise ValueError("expected positive masses")
    axes = range(len(rows[0][1]))
    delta = [[F(0) for _ in axes] for _ in rows]
    for (i, j), w in zip(kept.PAIRS, weights, strict=True):
        for t in axes:
            impulse = F(w) * (rows[i][1][t] - rows[j][1][t])
            delta[i][t] += impulse / rows[i][0]
            delta[j][t] -= impulse / rows[j][0]
    dot = norm = F(0)
    for (m, _, v), d in zip(rows, delta, strict=True):
        dot += m * sum(x * y for x, y in zip(v, d, strict=True))
        norm += m * sum(x * x for x in d)
    if not norm:
        raise ValueError("zero reflection direction")
    scale = 2 * dot / norm
    changed = [
        (m, p, [x - scale * y for x, y in zip(v, d, strict=True)])
        for (m, p, v), d in zip(rows, delta, strict=True)
    ]
    if _invariants(changed) != _invariants(rows):
        raise ArithmeticError("reflection changed kinetic energy, momentum or spin")
    return changed


def _box(rows, steps, bits):
    if not steps:
        return [[[(x, x) for x in row[i]] for row in rows] for i in (1, 2)]
    if "any" not in any_start_map.LOADED:
        any_start_map.load()
    mod = any_start_map.LOADED["any"]
    start, _, near = mod._read(rows, None, "1/1000", mod._G)
    with mod._ell._keep(bits):
        run = mod._settled._Watched(start.bodies, start.strength, bits)
        close = (near / run.length).value
        for _ in range(steps):
            run, hit = mod._settled._advance(run, None, close, near, lambda: None)
            if hit is not None:
                raise ArithmeticError(f"uncertified separation at step {run.steps}")
        now = run.now()
        return [b_transit_sample._bounds(now, key) for key in ("place", "velocity")]


def verify(number, weights, steps=0):
    """Check the reflected launch up to the stated step and from then on."""
    if type(steps) is not int or steps < 0:
        raise ValueError("expected a nonnegative integer step count")
    rows = any_start_map.draw("litmas", number)
    changed = reflect(rows, weights)
    if rows == changed or kept.energy(changed).hi >= 0:
        raise ArithmeticError("expected a new launch below zero energy")
    box = _box(changed, steps, 160 if number == 1799 else 96)
    proof = b_departure.departure(changed, *box)
    if proof is None:
        raise ArithmeticError(f"unconfirmed escape on draw {number}")
    return proof


def main():
    """Print lower bounds after each prefix and mark levels satisfying note 42."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    args = parser.parse_args()
    sample = b_match_level.scan()
    print(
        "draw, previous answer, level match, steps, leaver, speed and gap lower x 1000 after prefix"
    )
    trials = {n: (0, *w) for n, w in WITNESSES.items()}
    if args.replay:
        trials.update(PREFIXES)
    for number, (steps, *weights) in sorted(trials.items()):
        answer, matches = sample[number]
        proof = verify(number, weights, steps)
        floor = min(proof.pair_min, proof.far_min)
        print(
            number,
            answer,
            bool(matches),
            steps,
            proof.leaver,
            (1000 * proof.speed) // 1,
            (1000 * floor) // 1,
        )
    print(f"{len(trials)} verified reflected launches")


if __name__ == "__main__":
    main()
