"""Exact limiting escape shares and rational sampling errors from note 32.

The phase distribution, parameter limits and counting argument are hand
joins. These routines do not predict a specific launch. The sampling
estimate concerns fractions in a supplied finite union of intervals.
"""

from fractions import Fraction
from math import comb

from b_return_code import _exact_fraction


def survival(passages: int) -> Fraction:
    """Limiting share that returns once more after this many close passages."""
    if type(passages) is not int or passages < 0:
        raise ValueError("passages must be a nonnegative integer")
    return Fraction(comb(2 * passages, passages), 4**passages)


def first_escape(passage: int) -> Fraction:
    """Limiting share that escapes immediately after the specified passage, from one."""
    if type(passage) is not int or passage < 1:
        raise ValueError("passage must be a positive integer")
    return survival(passage - 1) / (2 * passage)


def sampling_error(length: int | Fraction, pieces: int, limit: int) -> Fraction:
    """Bound the change in share on sampling distinct reduced fractions up to limit.

    Compare relative length in a launch interval of the stated length with
    relative fraction count in the same interval. The subset consists of
    at most pieces disjoint subintervals. Any endpoint convention works.
    Raise if the lower estimate cannot guarantee a nonempty sample.
    """
    width = _exact_fraction(length, "length")
    if width <= 0:
        raise ValueError("length must be positive")
    if type(pieces) is not int or pieces < 1 or type(limit) is not int or limit < 1:
        raise ValueError("pieces and limit must be positive integers")
    error = limit * limit.bit_length()
    lower = width * limit**2 / 8 - error
    if lower <= 0:
        raise ValueError("sampling bound cannot guarantee a nonempty interval")
    return min(Fraction(1), (pieces + 1) * error / lower)


def sampling_cutoff(length_lower: int | Fraction, pieces: int, tolerance: int | Fraction) -> int:
    """Sufficient dyadic cutoff for every larger denominator limit.

    Supply a positive lower bound on the launch interval length. On each
    dyadic block the ratio bit_length(Q)/Q is largest at the left end.
    Those maxima decrease weakly. See note 32 section 7.
    """
    width = _exact_fraction(length_lower, "length")
    error = _exact_fraction(tolerance, "tolerance")
    if width <= 0 or not 0 < error < 1:
        raise ValueError("require positive length and tolerance strictly between zero and one")
    if type(pieces) is not int or pieces < 1:
        raise ValueError("pieces must be a positive integer")
    cutoff = 1
    while 8 * (pieces + 1 + error) * cutoff.bit_length() >= error * width * cutoff:
        cutoff *= 2
    return cutoff
