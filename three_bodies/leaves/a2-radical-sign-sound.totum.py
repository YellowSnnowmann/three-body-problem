"""Leaf A2: `radical_sign` in b_radical_sign.py is sound.

Joins made by reading (no program checks them):
  J1  Lemma a1: rationals x_i pairwise not in square ratio give sqrt(x_i) linearly
      independent over Q. Hand join (Besicovitch 1940; not read, only named). It was the
      `sorry` below until 2026-12-17; now it is a1's `sqrt_independence` (J3). Only the
      claim "value 0 iff all merged coefficients 0" and the termination rest on it. The
      stop test does not.
  J2  The Python `isqrt` returns floor(sqrt(n)) for n >= 0 (standard library, read the docs).
  J3  (2026-12-17) a1's `sqrt_independence` stands for the statement of
      a1-sqrt-independence.md section 1 (positive rationals, no ratio a rational square:
      J1 here) with its reduction to squarefree integers (section 2) and its zero test, which
      with md part 1 (the merged representatives are pairwise not in square ratio) gives
      "V = 0 iff all merged coefficients are 0". The per-b facts of
      `a_stop_test_that_never_fires_leaves_the_value_zero` are md part 3's bracket
      |2^b V - S_b| <= D and the test not firing, |S_b| <= D, at each b = 16, 32, 64, ...

What this file checks exactly: the integer inequality behind the stop test on a grid, the
merge on square-class cases, and the sign on cancellation cases against hand-known signs.
A grid is a check, not the proof; the proof for all x and b is in the .md file.
"""

import sys
from math import isqrt
from pathlib import Path

from totum import *
from fractions import Fraction as Q  # F is fluorine in totum

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign  # noqa: E402

_a1 = use("a1-sqrt-independence")


@theorem
def floor_root_brackets_the_root():
    """s = isqrt(floor(x 4^b)) has s^2 <= x 4^b < (s+1)^2, so 0 <= sqrt(x) 2^b - s < 1.

    Checked exactly on a grid. For all x, b: s^2 <= floor(N) <= N, and floor(N) < (s+1)^2
    as an integer, so N < floor(N) + 1 <= (s+1)^2.
    """
    for p in range(1, 40):
        for q in range(1, 12):
            x = Q(p, q)
            for b in range(0, 24):
                n = x * 4**b
                s = isqrt((x.numerator << (2 * b)) // x.denominator)
                if not (s * s <= n < (s + 1) ** 2):
                    return False
    return True


@theorem
def the_stop_test_is_never_wrong_on_a_grid():
    """If |sum a s| > sum |a| at some b, the sign of sum a sqrt(x) agrees, for small cases.

    The oracle compares two radicals by squaring. It is independent of the loop.
    """
    for x in (Q(2), Q(3), Q(5), Q(1, 2)):
        for y in (Q(2), Q(3), Q(5), Q(7), Q(1, 3)):
            for a in range(-4, 5):
                for b in range(-4, 5):
                    got = radical_sign([(Q(a), x), (Q(b), y)])
                    lhs = a * a * x  # (a sqrt x)^2
                    rhs = b * b * y
                    if a == 0 and b == 0:
                        want = 0
                    elif a == 0:
                        want = 1 if b > 0 else -1
                    elif b == 0:
                        want = 1 if a > 0 else -1
                    elif (a > 0) == (b > 0):
                        want = 1 if a > 0 else -1
                    else:
                        big = a if lhs > rhs else b
                        want = 0 if lhs == rhs else (1 if big > 0 else -1)
                    if got != want:
                        return False
    return True


@theorem
def merging_finds_square_ratios():
    """sqrt 2 + sqrt 8 - 3 sqrt 2 = 0 and sqrt 12 - 2 sqrt 3 = 0, via the merge alone."""
    zero_a = radical_sign([(Q(1), Q(2)), (Q(1), Q(8)), (Q(-3), Q(2))])
    zero_b = radical_sign([(Q(1), Q(12)), (Q(-2), Q(3))])
    zero_c = radical_sign([(Q(1), Q(1, 2)), (Q(-1, 2), Q(2))])  # sqrt(1/2) = sqrt(2)/2
    return zero_a == 0 and zero_b == 0 and zero_c == 0


@theorem
def cancellation_cases_have_the_right_sign():
    """3 + sqrt 5 vs 5, and 3 sqrt 2 + 2 sqrt 3 vs sqrt 30."""
    # 3 + sqrt 5 - 5 = sqrt 5 - 2 > 0 (a rational is a coefficient of sqrt 1).
    a = radical_sign([(Q(3), Q(1)), (Q(1), Q(5)), (Q(-5), Q(1))])
    # (3 sqrt 2 + 2 sqrt 3)^2 = 30 + 12 sqrt 6 > 30, so 3 sqrt 2 + 2 sqrt 3 - sqrt 30 > 0.
    b = radical_sign([(Q(3), Q(2)), (Q(2), Q(3)), (Q(-1), Q(30))])
    # sqrt 2 + sqrt 3 - sqrt 5: (sqrt 2 + sqrt 3)^2 = 5 + 2 sqrt 6 > 5, so positive.
    c = radical_sign([(Q(1), Q(2)), (Q(1), Q(3)), (Q(-1), Q(5))])
    # The reverse: sqrt 30 - 3 sqrt 2 - 2 sqrt 3 < 0.
    d = radical_sign([(Q(-3), Q(2)), (Q(-2), Q(3)), (Q(1), Q(30))])
    # Close call: 99 sqrt 2 vs 140 (140^2 = 19600, 99^2 * 2 = 19602), so positive.
    e = radical_sign([(Q(99), Q(2)), (Q(-140), Q(1))])
    # Close call, negative: 70^2 * 2 = 9800 < 99^2 = 9801, so 70 sqrt 2 - 99 < 0.
    f = radical_sign([(Q(70), Q(2)), (Q(-99), Q(1))])
    return (a, b, c, d, e, f) == (1, 1, 1, -1, 1, -1)


# The termination of md part 4: V is the true value, D the sum of |a_i| over the merged terms,
# and at each stop test b the code's S_b and 2^b, which passes every number as b doubles.
_value, _slack = unknown("V"), unknown("D")
_sum_at_b, _scale = unknown("S_b"), unknown("2^b", above=0)


@theorem
def a_stop_test_that_never_fires_leaves_the_value_zero():
    """Md part 4, checked: if at each b the test does not fire, |S_b| <= D, while
    |2^b V - S_b| <= D (the bracket of md part 3), then 2^b |V| <= 2 D for each b, and as 2^b
    passes every number, V = 0. So a nonzero V makes the loop return."""
    stays = [_sum_at_b <= _slack, -_sum_at_b <= _slack]
    bracket = [_scale * _value - _sum_at_b <= _slack, _sum_at_b - _scale * _value <= _slack]
    with given(_slack >= 0):
        if _value > 0:
            return for_each_n(
                _scale,
                _value <= 0,
                each=stays + bracket,
                varying=[_sum_at_b],
                large=[_value * _scale - 4 * _slack >= 0],
            )
        if _value < 0:
            return for_each_n(
                _scale,
                _value >= 0,
                each=stays + bracket,
                varying=[_sum_at_b],
                large=[-_value * _scale - 4 * _slack >= 0],
            )
        return show(_value == 0)


@theorem
def a_nonzero_sum_halts_and_zero_returns_zero():
    """Every merged coefficient zero gives 0; the only 0 return is that case (needs a1).

    A sorry until 2026-12-17, which stood for Lemma a1 and the two steps of the md that rest on
    it. Now: Lemma a1 is a1's `sqrt_independence` (join J3: its statement for positive
    rationals and its zero test), and the loop halts on a nonzero value by the checked theorem
    above (md part 4)."""
    # Zero coefficients and empty lists return 0 without the loop.
    trivial = radical_sign([]) == 0 and radical_sign([(Q(0), Q(7))]) == 0
    return (
        trivial and _a1.sqrt_independence() and a_stop_test_that_never_fires_leaves_the_value_zero()
    )
