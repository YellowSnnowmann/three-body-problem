from chemlean import *

# Lemma a1-sqrt-independence: exact bookkeeping for the zero test.
#
# JOINS BY READING (no program here checks them):
#   J1. The independence theorem itself is proved by hand in
#       a1-sqrt-independence.md (induction N(n) there). Here it is the sorry
#       `sqrt_independence`.
#   J2. That the exact integer routines below compute what the md says
#       (squarefree part, merge, zero test) is read, not machine-checked.
# Sources: none needed; Besicovitch 1940 and Mordell 1953 are NOT read.


def squarefree_part(n):
    """The squarefree part s of a positive whole number n, where n = s * m * m."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def isqrt_exact(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


def split(num, den):
    """q = num/den > 0 as (s, m) with q = s * m * m, s squarefree, m exact fraction."""
    assert num > 0 and den > 0, "split needs a positive rational"
    s = squarefree_part(num * den)
    # num/den = (num*den)/den^2 = s * k^2 / den^2, k^2 = num*den/s
    k = isqrt_exact((num * den) // s)
    return s, exact(str(k)) / den


def merge(terms):
    """terms: list of (a, num, den) meaning a * sqrt(num/den). Returns {s: coefficient}."""
    out = {}
    for a, num, den in terms:
        s, m = split(num, den)
        out[s] = out.get(s, 0) + a * m
    return out


def is_zero(terms):
    """Exact zero test for a sum of rational multiples of square roots. Uses the sorry."""
    return all(c == 0 for c in merge(terms).values())


assert squarefree_part(8) == 2
assert squarefree_part(12) == 3
assert squarefree_part(18) == 2
assert squarefree_part(30) == 30
assert squarefree_part(1) == 1
assert split(8, 1) == (2, 2)
assert split(1, 2) == (2, exact("1/2"))
assert split(9, 4) == (1, exact("3/2"))

# sqrt 8 - 2 sqrt 2 = 0
assert is_zero([(1, 8, 1), (-2, 2, 1)])
# sqrt(1/2) - (1/2) sqrt 2 = 0
assert is_zero([(1, 1, 2), (exact("-1/2"), 2, 1)])
# sqrt 2 + sqrt 3 - sqrt 5 is not zero; the claim is the sorry below
assert not is_zero([(1, 2, 1), (1, 3, 1), (-1, 5, 1)])
# sqrt 12 - 2 sqrt 3 + sqrt 18 - 3 sqrt 2 = 0
assert is_zero([(1, 12, 1), (-2, 3, 1), (1, 18, 1), (-3, 2, 1)])


@theorem
def merged_zero_implies_value_zero():
    """One instance only (sqrt 8 - 2 sqrt 2 merges to zero). The general fact, that merged-zero
    gives value zero, is pure algebra (sqrt(s m^2) = m sqrt(s)) read from the md, not shown here."""
    return is_zero([(1, 8, 1), (-2, 2, 1)])


# FEATURE RETRY (chemlean 6f04e153, integers and explicit finite sets): the statement below
# still cannot be written as a chemlean claim. There is no set type, no indexed family
# s(1..n), no `forall i < n`, and no induction on n over a symbolic family; `least` and
# `greatest` take one written-out list of fixed length (ADR 40, finite-sets.md). At a fixed
# length the vocabulary is still missing: no squarefree predicate, no rational-valued
# unknowns, no `not in Q`, and a concrete non-square `sqrt(2)` is inexact, so it cannot enter
# a theorem. Nothing was proved, so the sorry stays. See a1-sqrt-independence.feature-retry.md
# for the probes and their exact outputs.
@theorem
def sqrt_independence():
    """Distinct squarefree s_1..s_n give Q-independent sqrt(s_i), so is_zero is exact."""
    return sorry(
        "sqrt_independence: hand proof N(n) in a1-sqrt-independence.md, "
        "for every n and every finite set of squarefree integers"
    )
