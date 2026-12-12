"""Check the energy and spin hypotheses of note 42 on the original 195 draws.

The units have G and total mass one. The hand joins are the normalization of
length by the limiting binary semimajor axis b and the argument that these
inequalities give a matched motion on the level. No conclusion about the
drawn orbit follows. In space the construction can take its orbital plane
normal to L, so only its norm enters. The generator uses floats only to
select fractions. Changing the thresholds just screens inequalities, with
no claim of a dynamical result outside the hypotheses of note 42.
I read the arithmetic in j_monotone_map and what_could_be_kept_map. The
historical labels from any_start_longer are for reporting only.
"""

import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

import any_start_map
import what_could_be_kept_map as kept
from j_monotone_map import angular_momentum_squared

DATA = Path(__file__).parent / "data"


@dataclass(frozen=True)
class Level:
    """Parameters for one possible asymptotic pair, with outward bounds on b and h."""

    pair: tuple[int, int]
    c: F
    f_over_n: F
    b: kept._Iv
    h_min: kept._Iv

    def qualifies(self, min_spin=25, max_ratio=1):
        """Check thresholds using only sufficient lower bounds."""
        if any(type(x) not in (int, F) for x in (min_spin, max_ratio)):
            raise TypeError("thresholds must be integers or fractions")
        if min_spin <= 0 or max_ratio <= 0:
            raise ValueError("thresholds must be positive")
        return (
            self.b.lo >= F(1, 300)
            and self.c <= F(1, 10)
            and self.h_min.lo >= min_spin
            and self.f_over_n <= max_ratio
        )


def levels(rows, *, expected_l2=None):
    """Recompute the level in centre coordinates and try all three pairs."""
    if len(rows) != 3:
        raise ValueError("expected three bodies")
    dims = {len(v) for _, p, u in rows for v in (p, u)}
    if len(dims) != 1 or not dims <= {2, 3}:
        raise ValueError("expected a common dimension of two or three")
    if any(type(x) not in (int, F) for m, p, u in rows for x in (m, *p, *u)):
        raise TypeError("use integers or fractions")
    masses = [F(m) for m, _, _ in rows]
    if min(masses) <= 0 or sum(masses) != 1:
        raise ValueError("expected positive masses summing to one")
    energy = kept.energy(rows)
    if energy.hi >= 0:
        raise ValueError("need strictly negative energy")
    l2 = angular_momentum_squared(rows)
    if expected_l2 is not None and l2 != expected_l2:
        raise ArithmeticError("angular momentum disagrees with the table")
    spin = kept._Iv(l2).root()
    result = []
    for i, j in kept.PAIRS:
        kappa = masses[i] + masses[j]
        c = masses[3 - i - j]
        n, f = masses[i] * masses[j] / kappa, c * kappa
        b = masses[i] * masses[j] / (-2 * energy)
        ell = spin / b.root()
        h_min = (ell + F(17, 20) * n * kept._Iv(kappa).root()) / f
        result.append(Level((i, j), c, f / n, b, h_min))
    return result


def scan(min_spin=25, max_ratio=1):
    """Return each draw's previous answer and every qualifying pair."""
    with (DATA / "any_start_longer.csv").open() as file:
        answers = {int(r["number"]): r["answer"] for r in csv.DictReader(file)}
    result = {}
    with (DATA / "kam_for_the_195.csv").open() as file:
        for row in csv.DictReader(file):
            number = int(row["number"])
            rows = any_start_map.draw("litmas", number)
            if [m for m, _, _ in rows] != list(map(F, row["masses"].split())):
                raise ArithmeticError(f"masses disagree on draw {number}")
            bounds = levels(rows, expected_l2=F(row["c^2"]))
            accepted = [x for x in bounds if x.qualifies(min_spin, max_ratio)]
            result[number] = answers[number], accepted
    if result.keys() != answers.keys() or len(result) != 195:
        raise ArithmeticError("expected the same 195 draws in both tables")
    return result


def main():
    """Print lower bounds rounded down and historical labels for each accepted draw."""
    results = scan()
    counts = Counter()
    print("draw, previous answer, pair, floor(1000 b lower), floor(1000 h_min lower)")
    for number, (answer, matches) in results.items():
        if matches:
            counts[answer] += 1
        for x in matches:
            i, j = x.pair
            print(number, answer, f"{i}{j}", (1000 * x.b.lo) // 1, (1000 * x.h_min.lo) // 1)
    print(f"{counts.total()} of {len(results)} draws", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
