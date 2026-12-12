"""Exact arithmetic for the one-trip threshold search of note 29.

Hand joins include the fixed graph, orientation, lower slope and open
initial bracket. The caller must enclose the next exterior event on the
actual trajectory. No integration or certification of those data occurs
here. The return value leaves equality with a fraction unresolved.
"""

from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction

from b_launch_denominators import possible_threshold
from b_return_code import _exact_fraction


@dataclass(frozen=True)
class EventRequest:
    """Enclose b at a turn below twice the cutoff or an outward cutoff crossing."""

    parameter: Fraction
    cutoff: int
    tolerance: Fraction


@dataclass(frozen=True)
class Bracket:
    """Open launch interval and the only possible fraction up to the limit, if any."""

    left: Fraction
    right: Fraction
    candidate: Fraction | None


def _cutoff(section: Fraction, tolerance: Fraction) -> int:
    """Smallest integer L > S for which 10000/L³ ≤ tolerance."""
    lo = int(section)
    hi = lo + 1
    while hi**3 * tolerance < 10000:
        lo, hi = hi, 2 * hi
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if mid**3 * tolerance >= 10000:
            hi = mid
        else:
            lo = mid
    return hi


def isolate(
    left: int | Fraction,
    right: int | Fraction,
    limit: int,
    *,
    section: int | Fraction,
    lower_slope: int | Fraction,
    increasing: bool,
    observe: Callable[[EventRequest], int | Fraction],
) -> Bracket:
    """Halve a strict bracket until its width is at most 1/limit².

    For each request return an approximation to the scaled binding b with
    error at most request.tolerance at either indicated event. An equal
    allowance covers the remaining tail on an outward crossing. Increasing
    means the binding at the maximum or at infinity increases with the
    original launch parameter. Use only on a graph satisfying note 29.
    """
    lo = _exact_fraction(left, "left endpoint")
    hi = _exact_fraction(right, "right endpoint")
    radius = _exact_fraction(section, "section")
    mu = _exact_fraction(lower_slope, "lower slope")
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    if not 0 <= lo < hi or radius < 16 or mu <= 0:
        raise ValueError("require 0 <= left < right, section >= 16 and lower slope > 0")
    if type(increasing) is not bool or not callable(observe):
        raise TypeError("expected an orientation boolean and an observation function")
    while (hi - lo) * limit**2 > 1:
        mid = (lo + hi) / 2
        quarter = (hi - lo) / 4
        tolerance = mu * (hi - lo) / 32
        request = EventRequest(mid, _cutoff(radius, tolerance), tolerance)
        value = _exact_fraction(observe(request), "observed binding")
        if abs(value) <= 2 * tolerance:
            lo, hi = mid - quarter, mid + quarter
        elif (value > 0) == increasing:
            hi = mid
        else:
            lo = mid
    return Bracket(lo, hi, possible_threshold(lo, hi, limit))
