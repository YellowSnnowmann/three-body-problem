"""Check the note 74 integer count; the link to the series argument is a hand join."""


def _admissible_tuples(p):
    bound = (2 * p + 9) // 6
    found = []
    for r in range(1, bound + 1):
        for b in range(bound - r + 1):
            degree_min = 2 * r + 6 * b
            largest_l = (2 * p + 9 - degree_min) // 2
            for k in range(b + 1):
                for degree in range(2 * r, largest_l + 1):
                    if degree + k < p or (k == 0 and (degree - p) % 2):
                        continue
                    total_degree = 2 * degree + degree_min
                    if b == 0 and total_degree + 3 > 2 * p + 9:
                        continue
                    found.append((r, b, k, degree - p))
    return tuple(found)


def test_admissible_prime_order_tuples():
    # Each prime leaves these eight tuples; this only checks the enumeration.
    expected = (
        (1, 0, 0, 0),
        (1, 0, 0, 2),
        (1, 1, 0, 0),
        (1, 1, 1, -1),
        (1, 1, 1, 0),
        (2, 0, 0, 0),
        (2, 1, 1, -1),
        (3, 0, 0, 0),
    )
    for prime in (11, 17, 23):
        assert _admissible_tuples(prime) == expected
