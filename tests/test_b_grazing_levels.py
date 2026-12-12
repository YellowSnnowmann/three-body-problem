"""Census for note 87. Conditional tail dynamics and input provenance are hand joins.

I read the energy and spin routines in what_could_be_kept_map and b_spins_map.
The seeded generator uses floats to choose the rational inputs.
"""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
import any_start_map
import b_spins_map
from what_could_be_kept_map import PAIRS, energy


def test_limiting_binary_at_the_floor():
    d = F(1, 1000)
    counts = Counter()
    below = set()
    for number in b_spins_map.fates():
        rows = any_start_map.draw("litmas", number)
        dim = len(rows[0][1])
        angular2 = b_spins_map.total_spin_squared(rows)
        binding = -energy(rows)
        assert binding.lo > 0
        for i, j in PAIRS:
            m, n = rows[i][0], rows[j][0]
            kappa = m + n
            reduced = m * n / kappa
            ratio = 2 * d * binding / (m * n)
            if ratio.lo > 1:
                counts[dim, "impossible"] += 1
                continue
            assert ratio.hi < 1
            threshold = reduced**2 * kappa * d * (2 - ratio)
            if angular2 > threshold.hi:
                counts[dim, "above"] += 1
            else:
                assert angular2 < threshold.lo
                counts[dim, "below"] += 1
                below.add((number, i, j))
    assert below == {(799, 1, 2), (1484, 0, 1)}
    assert counts == {
        (2, "impossible"): 4,
        (2, "above"): 84,
        (2, "below"): 2,
        (3, "impossible"): 3,
        (3, "above"): 492,
    }
