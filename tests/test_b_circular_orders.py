"""Finite tuple enumeration for the prime-order bound in note 129.

The integer inequalities encode the denominator count from notes 74 and 75.
Their connection to the formal orbit argument is joined by reading.
"""


def _candidates(prime, j, taylor_degree=0):
    bound = 2 * prime + 6 + 3 * j - 3 * taylor_degree
    result = []
    # L >= 2r implies 6r <= bound. The wider B range is harmless and finite.
    for r in range(1, bound // 6 + 1):
        for B in range(bound // 4 + 1):
            n = r + B
            for k in range(B + taylor_degree + 1):
                low_L = max(2 * r, prime - k)
                high_L = (bound - 2 * r - 6 * B) // 2
                for L in range(low_L, high_L + 1):
                    if k == 0 and (L - prime) % 2:
                        continue
                    remaining = bound - 2 * L - 2 * r - 6 * B
                    for J in range(remaining // 3 + 1):
                        loss = int((r == 1 and prime >= L) or (r == 2 and prime == L and k == 0))
                        if j + loss > J + B:
                            continue
                        for d in range(min(n - 1, remaining - 3 * J) + 1):
                            if J == 0 and d != 0:
                                continue
                            result.append((r, B, k, L - prime, J, d, loss))
    return tuple(sorted(result))


def _expected_with_positive_B(j):
    first = (1, 1, 1, -1, j, 0, 1)
    second = (2, 1, 1, -1, j - 1, 0, 0)
    if j == 1:
        return (first, second)
    return (
        first,
        second,
        (2, 1, 1, -1, j - 1, 1, 0),
        (2, 2, 2, -2, j - 2, 0, 0),
    )


def test_finite_circular_order_candidates_at_three_primes():
    for prime in (17, 23, 31):
        for j in (1, 2, 3, 4):
            candidates = _candidates(prime, j)
            with_B_zero = tuple(candidate for candidate in candidates if candidate[1] == 0)
            positive_B = tuple(candidate for candidate in candidates if candidate[1] > 0)
            assert with_B_zero == (
                (1, 0, 0, 0, j + 1, 0, 1),
                (1, 0, 0, 2, j, 0, 0),
                (3, 0, 0, 0, j, 0, 0),
            )
            assert positive_B == _expected_with_positive_B(j)


def test_positive_taylor_degree_candidates_at_three_primes():
    for prime in (17, 23, 31):
        for j in (1, 2, 3, 4):
            base_bound = 2 * prime + 6 + 3 * j
            positive_taylor = tuple(
                (a, *candidate)
                for a in range(1, base_bound // 3 + 1)
                for candidate in _candidates(prime, j, a)
            )
            assert positive_taylor == (
                (1, 1, 0, 1, -1, j + 1, 0, 1),
                (1, 2, 0, 1, -1, j, 0, 0),
                (1, 2, 0, 1, -1, j, 1, 0),
                (1, 2, 1, 2, -2, j - 1, 0, 0),
                (2, 2, 0, 2, -2, j, 0, 0),
            )
