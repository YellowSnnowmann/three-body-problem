"""Finite exact codes for bounded return symbols and rational shadows.

The finite symbol at stage ``j`` is the least ``n <= j`` for which the
predicate holds at every ``t <= j``; if there is no such n, it is ``j+1``.
Each symbol names the radius band ``[4**n R0, 2*4**n R0]``.  Infinite
streams are exposed as generators that make only finite predicate calls.

For a finite word and one terminal exit, this module also computes the
stated rational lower bound on interval length and a sufficient dyadic bit
precision.  Choosing a dyadic point uses the actual rational interval passed
by the caller.  These operations do not certify any physical orbit interval,
inverse-branch bound, or dynamics threshold; those are hand joins in note 27.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from fractions import Fraction

Q = Fraction
Predicate = Callable[[int, int], bool]


def _exact_fraction(value: int | Q, name: str) -> Q:
    if not isinstance(value, int | Q):
        raise TypeError(f"{name} must be an integer or Fraction")
    return Q(value)


@dataclass(frozen=True, slots=True)
class ReturnSymbol:
    """A finite-stage symbol and its exact radius band."""

    stage: int
    n: int
    reference_radius: Q

    def __post_init__(self) -> None:
        if type(self.stage) is not int or self.stage < 0 or type(self.n) is not int or self.n < 0:
            raise ValueError("stage and symbol must be nonnegative integers")
        if not isinstance(self.reference_radius, Fraction) or self.reference_radius <= 0:
            raise ValueError("reference radius must be a positive Fraction")

    @property
    def radius_band(self) -> tuple[Q, Q]:
        """Return ``[4**n R0, 2*4**n R0]`` exactly."""
        low = self.reference_radius * 4**self.n
        return low, 2 * low


def return_symbol(predicate: Predicate, stage: int, reference_radius: int | Q) -> ReturnSymbol:
    """Compute one least-parameter symbol using finitely many predicate calls."""
    if type(stage) is not int or stage < 0:
        raise ValueError("stage must be a nonnegative integer")
    radius = _exact_fraction(reference_radius, "reference radius")
    if radius <= 0:
        raise ValueError("reference radius must be positive")
    if not callable(predicate):
        raise TypeError("predicate must be callable")
    selected = stage + 1
    for n in range(stage + 1):
        if all(bool(predicate(n, t)) for t in range(stage + 1)):
            selected = n
            break
    return ReturnSymbol(stage, selected, radius)


def return_symbols(predicate: Predicate, reference_radius: int | Q) -> Iterator[ReturnSymbol]:
    """Yield the infinite symbol stream, evaluating each stage finitely."""
    stage = 0
    while True:
        yield return_symbol(predicate, stage, reference_radius)
        stage += 1


@dataclass(frozen=True, slots=True)
class ShadowBudget:
    """Exact length and precision data for a finite word plus one exit."""

    c: Q
    word: tuple[int, ...]
    lower_length: Q
    bits: int

    def __post_init__(self) -> None:
        if not isinstance(self.c, Fraction) or not 0 < self.c < 1:
            raise ValueError("c must be a Fraction with 0 < c < 1")
        if not isinstance(self.lower_length, Fraction) or self.lower_length <= 0:
            raise ValueError("lower length must be a positive Fraction")
        if any(type(n) is not int or n < 0 for n in self.word):
            raise ValueError("word symbols must be nonnegative integers")
        if type(self.bits) is not int or self.bits < 0:
            raise ValueError("bits must be a nonnegative integer")


def _word_indices(word: Iterable[int | ReturnSymbol]) -> tuple[int, ...]:
    values = tuple(item.n if isinstance(item, ReturnSymbol) else item for item in word)
    if any(type(n) is not int or n < 0 for n in values):
        raise ValueError("word symbols must be nonnegative integers")
    return values


def shadow_budget(c: int | Q, word: Iterable[int | ReturnSymbol]) -> ShadowBudget:
    """Compute ``c**(k+1) * 2**(-5*sum(n_j))`` and a safe dyadic precision.

    ``bits`` is chosen so ``2**(-bits) < lower_length``.  The length claim is
    conditional on the supplied c really being a lower inverse-branch length
    constant for the physical construction.
    """
    constant = _exact_fraction(c, "c")
    if not 0 < constant < 1:
        raise ValueError("c must satisfy 0 < c < 1")
    indices = _word_indices(word)
    lower = constant ** (len(indices) + 1) / 2 ** (5 * sum(indices))
    bits = (lower.denominator // lower.numerator).bit_length()
    return ShadowBudget(constant, indices, lower, bits)


def choose_dyadic_interior(
    left: int | Q,
    right: int | Q,
    budget: ShadowBudget,
) -> Q:
    """Choose a dyadic point strictly inside rational endpoints using ``budget``.

    The actual interval must be at least the budget's lower length.  No claim
    is made that any physical interval has those endpoints or that length.
    """
    lo = _exact_fraction(left, "left endpoint")
    hi = _exact_fraction(right, "right endpoint")
    if hi <= lo:
        raise ValueError("interval endpoints must be strictly ordered")
    if hi - lo < budget.lower_length:
        raise ValueError("actual interval is shorter than the stated lower bound")
    denominator = 2**budget.bits
    numerator = lo.numerator * denominator // lo.denominator + 1
    point = Fraction(numerator, denominator)
    if not lo < point < hi:
        raise ArithmeticError("dyadic precision did not produce an interior point")
    return point
