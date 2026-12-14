"""Leaf m2-g0600: g0600 / T-M14, the bit-string encoding n + v(s)/2^n is injective.

Exact obligation (shard-1.json, gid g0600, consumer T-M14 under child T):

  Hypotheses: finite bit string s of length n and value v(s);
              encode(s) = n + v(s)/2^n.
  Conclusion: encode is injective: s != s' implies encode(s) != encode(s').
  Single step: floor(encode(s)) = n recovers the length;
               the fractional part v(s)/2^n recovers the bits.

STATUS: this program is candidate evidence, NOT a proof of g0600.  The full
obligation cannot be stated in the current chemlean language; m2-g0600.md
records the blockers.  In short:

  * a finite bit string is not a chemlean value, and a length is a whole
    number, while every `unknown` is a real with only an `above` bound;
  * `2^n` with unknown n is not a term of the claim language, and there is no
    `floor`, so `floor(encode(s)) = n` cannot be written;
  * the recovery of the bits from v(s) needs an induction whose step facts
    `repeats` assumes, and there is no term tying a weight to `2^{n-1-k}`.

The theorems below are the exact real-arithmetic fragments that chemlean can
check today.  They are true statements about reals; none of them is named as
the obligation, because the obligation itself is a gap.

  1. a value in [0, scale) gives a fractional part in [0, 1);
  2. equal encodings at one length give equal values;
  3. distinct values at one length give distinct encodings;
  4. a top bit and its remainder are determined by the value (one position);
  5. without whole lengths the length is not recovered from the integer part,
     i.e. lengths less than one apart have overlapping encoding ranges.

Joins made by reading (no program checks them): `scale` is an opaque positive
real standing for `2^n`, and a bit string is read as a pair `(n, v)` with
`0 <= v < 2^n`.  These readings are part of the gap, not hidden assumptions of
any theorem below; the theorems only use the reals and bounds they state.

No `sorry`, no cited source, no A06, no A15, no wave-integral composition, and
no float.  Every number is a real unknown or an exact rational.
"""

from chemlean import *

v = unknown("v(s)")
w = unknown("v(t)")
n = unknown("n")
scale = unknown("2^n", above=0)


@theorem
def a_value_below_the_scale_has_a_fractional_part_below_one():
    """Given 0 <= v(s) < 2^n with 2^n > 0: 0 <= v(s)/2^n < 1.

    The quotient/remainder half of the single step, stated without a floor:
    the fractional part v(s)/2^n lies in the unit interval.  The identification
    of `scale` with `2^n` is a reading join; the arithmetic is exact.
    """
    with given(scale > 0), given(v >= 0, v < scale):
        return show(v / scale >= 0) and show(v / scale < 1)


@theorem
def equal_encodings_at_one_length_give_equal_values():
    """0 <= v, w < 2^n and n + v/2^n = n + w/2^n imply v = w.

    At one fixed length the length and the positive scale cancel, so the value
    is recovered from the encoding.  This is the arithmetic content behind
    "the fractional part recovers the bits", at one length.
    """
    with (
        given(scale > 0),
        given(v >= 0, w >= 0, v < scale, w < scale, n + v / scale == n + w / scale),
    ):
        return show(v == w)


@theorem
def distinct_values_at_one_length_give_distinct_encodings():
    """0 <= v, w < 2^n and v != w imply n + v/2^n != n + w/2^n.

    The contrapositive of the previous theorem: at a fixed length the encoding
    is strictly increasing in the value, so it separates distinct values.
    """
    with given(scale > 0), given(v >= 0, w >= 0, v < scale, w < scale, v != w):
        return show(n + v / scale != n + w / scale)


place = unknown("place")
r1 = unknown("r1")
r2 = unknown("r2")
b1 = unknown("b1")
b2 = unknown("b2")
s1 = unknown("s1")
s2 = unknown("s2")


@theorem
def a_top_bit_and_its_remainder_are_unique():
    """place > 0, r = b1*place + s1 = b2*place + s2, bits in {0,1},
    0 <= s1, s2 < place imply b1 = b2 and s1 = s2.

    One position of bit recovery, as pure order arithmetic on [0, place).
    This is the checked core of the per-position step; the recurrence over all
    positions is not checked, because chemlean cannot tie `place` to
    `2^{n-1-k}` (see the module docstring and m2-g0600.md).
    """
    with given(
        place > 0,
        r1 == r2,
        r1 == b1 * place + s1,
        r2 == b2 * place + s2,
        b1 * (1 - b1) == 0,
        b2 * (1 - b2) == 0,
        s1 >= 0,
        s2 >= 0,
        s1 < place,
        s2 < place,
    ):
        return show(b1 == b2) and show(s1 == s2, using=[b1 == b2, r1 == r2])


longer = unknown("longer")
shorter = unknown("shorter")


@theorem
def without_whole_lengths_the_length_is_not_recovered():
    """0 < longer - shorter < 1 implies shorter < longer + 1 and longer < shorter + 1.

    The two encoding ranges [shorter, shorter + 1) and [longer, longer + 1)
    overlap.  So if lengths were allowed to be arbitrary reals, the integer
    part would not recover the length.  The obligation's lengths are whole
    numbers, and that integrality is exactly what chemlean cannot state.  This
    theorem records why the missing feature is load-bearing and is not itself
    the obligation.
    """
    with given(longer - shorter > 0, longer - shorter < 1):
        return show(shorter < longer + 1) and show(longer < shorter + 1)
