"""Regression checks for the degree count in note 75; the analytic link is hand joined."""


def _orders(p, offset):
    degree = 2 * p + offset
    bound = degree // 6
    found = []
    for r in range(1, bound + 1):
        for tide_count in range(bound - r + 1):
            terms = r + tide_count
            for small_degree in range(tide_count + 1):
                least_l = max(2 * r, p - small_degree)
                greatest_l = (degree - 2 * r - 6 * tide_count) // 2
                for multipole_degree in range(least_l, greatest_l + 1):
                    if small_degree == 0 and (multipole_degree - p) % 2:
                        continue
                    minimum_degree = 2 * multipole_degree + 2 * r + 6 * tide_count
                    if minimum_degree > degree:
                        continue
                    if tide_count == 0 and minimum_degree + 3 > degree:
                        continue

                    least_m = 2 * tide_count
                    greatest_m = (
                        (degree - 2 * multipole_degree - 2 * terms) // 2 if tide_count else 0
                    )
                    for multipole_sum in range(least_m, greatest_m + 1):
                        if (multipole_degree + multipole_sum) % 2:
                            continue
                        remainder = degree - 2 * (multipole_degree + multipole_sum) - 2 * terms
                        for outer_energy_count in range(remainder // 3 + 1):
                            remainder_degree = remainder - 3 * outer_energy_count
                            if remainder_degree > terms - 1:
                                continue
                            if outer_energy_count == 0 and remainder_degree != 0:
                                continue
                            if tide_count == 0 and outer_energy_count < 1:
                                continue
                            found.append(
                                (
                                    r,
                                    tide_count,
                                    small_degree,
                                    multipole_degree - p,
                                    multipole_sum,
                                    outer_energy_count,
                                    remainder_degree,
                                )
                            )
    return tuple(found)


def test_spin_order_enumeration_samples():
    expected = {
        10: (
            (1, 1, 0, 0, 3, 0, 0),
            (1, 1, 1, -1, 2, 1, 1),
            (1, 1, 1, -1, 4, 0, 0),
            (1, 1, 1, 0, 3, 0, 0),
            (1, 1, 1, 1, 2, 0, 0),
            (3, 1, 1, -1, 2, 0, 0),
        ),
        8: ((2, 1, 1, -1, 2, 0, 0),),
        6: ((1, 1, 1, -1, 2, 0, 0),),
    }
    for prime in (101, 103):
        for offset, tuples in expected.items():
            assert _orders(prime, offset) == tuples
