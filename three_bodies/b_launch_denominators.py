"""Find small-denominator parameters in open intervals on the launch curve.

The branch lengths and spacing in note 27 are hand joins. These routines
apply to actual supplied rational intervals, or to a proved width, span
and count. They do not certify that a trajectory follows an itinerary.
See notes 28 and 40 for the determinant argument and covering estimates.
"""

from fractions import Fraction
from math import ceil, floor

from b_return_code import _exact_fraction


def simplest_inside(left: int | Fraction, right: int | Fraction) -> Fraction:
    """Return a least-denominator fraction strictly between nonnegative endpoints."""
    lo = _exact_fraction(left, "left endpoint")
    hi = _exact_fraction(right, "right endpoint")
    if not 0 <= lo < hi:
        raise ValueError("expected 0 <= left < right")
    p, q = lo.numerator, lo.denominator
    r, s = hi.numerator, hi.denominator
    # Adjacent bounds a/b and c/d, with 1/0 representing positive infinity.
    a, b, c, d = 0, 1, 1, 0
    while True:
        if (a + c) * q <= (b + d) * p:
            # Skip all consecutive mediants at or below the left endpoint.
            count = (p * b - q * a) // (q * c - p * d)
            a, b = a + count * c, b + count * d
        elif (a + c) * s >= (b + d) * r:
            count = (s * c - r * d) // (r * b - s * a)
            c, d = c + count * a, d + count * b
        else:
            return Fraction(a + c, b + d)


def guaranteed_hits(
    count: int, half_width: int | Fraction, span: int | Fraction, limit: int
) -> int:
    """Lower bound on disjoint intervals containing a fraction of denominator ≤ limit.

    Assume each interval has length at least twice half_width, and all
    midpoints lie in one interval of length span. Count intervals, allowing
    each midpoint to use any approximating denominator up to the limit.
    """
    if type(count) is not int or count < 1 or type(limit) is not int or limit < 1:
        raise ValueError("count and limit must be positive integers")
    w = _exact_fraction(half_width, "half width")
    length = _exact_fraction(span, "span")
    if w <= 0 or length < (count - 1) * 2 * w:
        raise ValueError("inconsistent interval width or span")
    # A missed midpoint lies within 1/(q limit) of p/q for some q ≤ k.
    k = floor(1 / (w * limit))
    if not k:
        return count
    # Sum (length*q+3) * (1 + 1/(q*limit*w)), rounding the harmonic
    # sum up by grouping q in dyadic blocks.
    missed = length * k * (k + 1) / 2 + 3 * k + (length * k + 3 * k.bit_length()) / (limit * w)
    return max(0, count - floor(missed))


def denominator_for_majority(count: int, half_width: int | Fraction, span: int | Fraction) -> int:
    """Return a sufficient denominator limit to hit at least half of the intervals."""
    if type(count) is not int or count < 1:
        raise ValueError("count must be a positive integer")
    target = ceil(Fraction(count, 2))
    hi = 1
    while guaranteed_hits(count, half_width, span, hi) < target:
        hi *= 2
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if guaranteed_hits(count, half_width, span, mid) >= target:
            hi = mid
        else:
            lo = mid
    return hi


def possible_threshold(left: int | Fraction, right: int | Fraction, limit: int) -> Fraction | None:
    """Find the only possible fraction up to the limit in a strict threshold bracket.

    A physical interpretation requires a certified open bracket around the
    transition between return and escape, as in note 29. A candidate can
    lie on either side or at the threshold. This routine never asserts
    that the candidate escapes at zero speed.
    """
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    lo = _exact_fraction(left, "left endpoint")
    hi = _exact_fraction(right, "right endpoint")
    if (hi - lo) * limit**2 > 1:
        raise ValueError("threshold bracket must have width at most 1/limit²")
    candidate = simplest_inside(lo, hi)
    return candidate if candidate.denominator <= limit else None


def clustered_hits(
    count: int,
    half_width: int | Fraction,
    covers: list[tuple[int, int | Fraction]],
    limit: int,
) -> int:
    """Lower count using several covers of the same midpoints, as in note 40.

    Assume disjoint open intervals of length at least twice half_width.
    Each (m, length) asserts that at most m closed intervals of this length
    cover all midpoints. Their locations and the dynamics are hand inputs.
    """
    if type(count) is not int or count < 1 or type(limit) is not int or limit < 1:
        raise ValueError("count and limit must be positive integers")
    w = _exact_fraction(half_width, "half width")
    if w <= 0 or not covers:
        raise ValueError("expected positive half width and nonempty covers")
    bounds = [(m, _exact_fraction(length, "length")) for m, length in covers]
    for m, length in bounds:
        if type(m) is not int or m < 1 or length < 0 or m * (1 + floor(length / (2 * w))) < count:
            raise ValueError("inconsistent midpoint cover")
    missed = 0
    t = 1
    while t <= min(limit, 1 / (w * limit)):
        # Reduced approximants with denominators in [t,2t) are 1/(4t²) apart.
        radius = Fraction(1, t * limit)
        rationals = min(m * (1 + floor(4 * t**2 * (length + 2 * radius))) for m, length in bounds)
        missed += rationals * (1 + floor(radius / w))
        if missed >= count:
            return 0
        t *= 2
    return count - missed
