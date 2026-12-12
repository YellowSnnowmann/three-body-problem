"""Exact rational upper bounds for finite-denominator survivors.

This module covers a normalized graph by return-symbol branches and counts
rational parameters with denominator at most Q. The branch counts, contraction
bounds and tail clustering are supplied hypotheses from the hand joins in
note 31. No trajectory or physical constant is certified here. Interval
lengths are measured in the original rational parameter t. The initial
inverse graph has Lipschitz bound at most 1.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from b_return_code import _exact_fraction


@dataclass(frozen=True, slots=True)
class SurvivorCover:
    """Exact upper count and greatest branch depth used by the cover."""

    Q: int
    count: int
    max_generations: int


def _shell_count(A: int, n: int) -> int:
    """Integer upper bound A*2^ceil(3n/2)."""
    return A * (1 << ((3 * n + 1) // 2))


def _contraction(r: Fraction, n: int) -> Fraction:
    """The shell-n inverse Lipschitz bound r*2^-floor(5n/2)."""
    return r / (1 << (5 * n // 2))


def _tail_start(x: Fraction, r: Fraction) -> int:
    """Least N with x*r*2^-floor(5N/2) <= 1."""
    if x * r <= 1:
        return 0
    # This takes O(log(x)) iterations.
    N = 0
    while x * r > 1 << (5 * N // 2):
        N += 1
    return N


def survivor_cover(
    A: int,
    B: int,
    r: int | Fraction,
    Q: int,
) -> SurvivorCover:
    """Bound survivors of denominator at most Q by an exact finite tree.

    At scale p, set x=p*Q**2. If x<=1, an interval of length p contains at
    most two distinct reduced fractions with denominator at most Q. Otherwise
    choose the least shell N for which every shell-N child has scale at most
    1/Q**2. Recurse on shells n<N and cover all shells n>=N together in the
    single clustered interval of length B*p*2**(-N).
    """
    if type(A) is not int or A < 1 or type(B) is not int or B < 1:
        raise ValueError("A and B must be positive integers")
    if type(Q) is not int or Q < 1:
        raise ValueError("Q must be a positive integer")
    contraction = _exact_fraction(r, "r")
    if not 0 < contraction < 1:
        raise ValueError("r must satisfy 0 < r < 1")
    if 8 * A * contraction >= 1:
        raise ValueError("require 8*A*r < 1")

    root = Fraction(Q * Q)
    memo: dict[Fraction, tuple[int, int]] = {}
    stack = [(root, False)]
    while stack:
        x, expanded = stack.pop()
        if x in memo:
            continue
        if x <= 1:
            memo[x] = (2, 0)
            continue

        N = _tail_start(x, contraction)
        if not expanded:
            stack.append((x, True))
            for n in range(N - 1, -1, -1):
                child_x = x * _contraction(contraction, n)
                if child_x not in memo:
                    stack.append((child_x, False))
            continue

        tail = B * x / (1 << N)
        total = tail.numerator // tail.denominator + 1
        depth = 1  # The clustered tail has passed through one child generation.
        for n in range(N):
            child_x = x * _contraction(contraction, n)
            child_count, child_depth = memo[child_x]
            total += _shell_count(A, n) * child_count
            depth = max(depth, 1 + child_depth)
        memo[x] = total, depth

    count, depth = memo[root]
    return SurvivorCover(Q, count, depth)
