"""Micro-obligation g2390 (ledger row T3-12, auxiliary P3(a)): the bit-string encoding
into dyadic rationals is injective.

This is the canonical micro-obligation for consumer T3-12 of child T3. It proves exactly
one finite auxiliary fact of that child: distinct bit strings of one fixed length have
distinct encodings

    e(s) = n + v(s) / 2^n,   v(s) = sum_{i=0}^{n-1} s_i 2^{n-1-i},

so 0 <= v(s) < 2^n and 0 <= v(s)/2^n < 1.

The obligations are the two halves of the single step named in the ledger.

  (Q) Quotient and remainder. With 0 <= v < 2^n the fraction v/2^n lies in [0, 1), so
      the integer part of e(s) is n and its fractional part is v(s)/2^n; the value v(s)
      is recovered from e(s), and the length n is the integer part.

  (B) Bit recovery. At a position whose bit has weight `place`, a value below
      `2 * place` splits uniquely as r = b * place + s, with b in {0, 1} and
      0 <= s < place: the bit b and the remainder s are determined by r. The next
      position's weight is place/2, and there the same bound is 0 <= s < place.
      Running this for every position by induction recovers every bit, so equal
      values give equal strings.

Hypotheses. For (Q): v, w are values in [0, 2^n) and `scale` is 2^n > 0. The bound
0 <= v(s) < 2^n is the obligation's hypothesis; the program takes it as a given and does
not derive it from s in {0,1}^n, since chemlean has no symbolic exponent. For (B): two
strings of the common length n share the weight sequence place = 2^{n-1}, 2^{n-2}, ...,
and their remaining values r1, r2 stay in [0, 2 * place) at every step; each step's bit
is one of 0, 1.

Conclusion. On {0, 1}^n, s |-> e(s) is injective: equal encodings force equal values,
and equal values force equal bits at every position. The empty string (n = 0) has a
one-point domain; injectivity there is vacuous, so the induction starts at n >= 1,
where place = 2^{n-1} > 0.

JOINS BY READING (no program here checks them):
  1. `0 <= v(s) < 2^n` is a given, not derived from s in {0,1}^n; chemlean has no
     symbolic exponent.
  2. `scale` is an opaque positive unknown standing for 2^n, and `place` at step k
     stands for 2^{n-1-k}. The program does not tie either name to an exponent.
  3. `repeats` assumes its `each` facts and does not show them. That the genuine
     expansion satisfies them -- after peeling the bit of weight `place`, the rest is
     at most place - 1, hence below `place` -- is an arithmetic reading of the sum,
     not an instantiation the language checks.
  4. The last step composes the two checked implications: "equal encodings give equal
     values" and "equal values give equal bits at every position" give injectivity of
     s |-> e(s). `show` cannot use a `repeats` theorem, so this composition is prose.
  5. The case split n = 0 (vacuous empty string) and n >= 1 (the induction) is prose;
     the induction's `place_0 > 0` is exactly n >= 1.
  No paper or source is used, and no float. The missing language feature behind joins
  1-3 is whole lengths or strings, as the micro-blocker tally records.

Sources read: the ledger row T3-12 in `three_bodies/leaves/m1-extract-t3.md` and the
exhaustive finite shadow `finite_bit_strings_inject_into_dyadic_rationals` in
`three_bodies/leaves/b4-t-termination-coverage.chem.py` (statement only; nothing is
imported). This leaf is not that finite shadow: it does not stop at a length bound.
"""

from chemlean import *

# --- (Q) Quotient and remainder: the length and the value are recovered from e(s). ---

_v = unknown("v(s)")
_w = unknown("v(t)")
_n = unknown("n")
_scale = unknown("2^n", above=0)  # the scale 2^n, above zero because n is a whole number


@theorem
def the_value_over_the_scale_is_a_fraction_between_zero_and_one():
    """Given 0 <= v(s) < 2^n: 0 <= v(s)/2^n < 1.

    The single quotient/remainder bound of the ledger step. Uses only the hypotheses,
    plus 2^n > 0.
    """
    with given(_v >= 0, _v < _scale):
        return show(_v / _scale >= 0) and show(_v / _scale < 1)


@theorem
def the_length_and_the_value_are_recovered_from_the_encoding():
    """Given 0 <= v(s) < 2^n: n <= e(s) < n + 1 and e(s) - n = v(s)/2^n.

    So the integer part, floor(e(s)), is the length n, and the fractional part is
    v(s)/2^n; both n and v(s) are recovered from e(s). No floor function is needed:
    the two inequalities are its defining property.
    """
    with given(_v >= 0, _v < _scale):
        lower = show(_n <= _n + _v / _scale)
        upper = show(_n + _v / _scale < _n + 1)
        fraction = show((_n + _v / _scale) - _n == _v / _scale)
        return lower and upper and fraction


@theorem
def equal_encodings_at_one_length_give_equal_values():
    """Given 0 <= v(s), v(t) < 2^n and n + v(s)/2^n = n + v(t)/2^n: v(s) = v(t).

    The length n is common, so it cancels; the common positive scale 2^n cancels too.
    """
    with given(
        _v >= 0,
        _w >= 0,
        _v < _scale,
        _w < _scale,
        _n + _v / _scale == _n + _w / _scale,
    ):
        return show(_v == _w)


@theorem
def distinct_values_at_one_length_give_distinct_encodings():
    """Given 0 <= v(s), v(t) < 2^n and v(s) != v(t): e(s) != e(t).

    The contrapositive of the previous theorem: at one fixed length the encoding is
    strictly increasing in the value.
    """
    with given(_v >= 0, _w >= 0, _v < _scale, _w < _scale, _v != _w):
        return show(_n + _v / _scale != _n + _w / _scale)


# --- (B) Bit recovery: a top bit and its remainder are unique, one position at a time. ---

_place = unknown("place")
_r1 = unknown("r1")
_r2 = unknown("r2")
_b1 = unknown("b1")
_b2 = unknown("b2")
_s1 = unknown("s1")
_s2 = unknown("s2")


@theorem
def a_top_bit_and_its_remainder_are_unique():
    """Given place > 0, r1 = r2, r1 = b1*place + s1, r2 = b2*place + s2, with bits
    b1, b2 in {0, 1} and remainders 0 <= s1, s2 < place: b1 = b2 and s1 = s2.

    This is the one-position step: two values below 2*place that are equal have the same
    top bit and the same remainder. It is pure order arithmetic on [0, place).
    """
    with given(
        _place > 0,
        _r1 == _r2,
        _r1 == _b1 * _place + _s1,
        _r2 == _b2 * _place + _s2,
        _b1 * (1 - _b1) == 0,
        _b2 * (1 - _b2) == 0,
        _s1 >= 0,
        _s2 >= 0,
        _s1 < _place,
        _s2 < _place,
    ):
        return show(_b1 == _b2) and show(_s1 == _s2, using=[_b1 == _b2, _r1 == _r2])


# The weight of the next bit; the remaining values of the two strings; the bit each
# string read at the previous step; and the bit each reads at the step being taken.
_start_place = unknown("place_0")
_start_value = unknown("value_0")
_remain1 = unknown("remainder_1")
_remain2 = unknown("remainder_2")
_bit1 = unknown("bit_1")
_bit2 = unknown("bit_2")
_next1 = unknown("next_bit_1")
_next2 = unknown("next_bit_2")


@theorem
def equal_values_have_equal_bits_at_every_position():
    """Given the common start value and a positive starting weight: at every position the
    two strings read the same bit, and their remaining values stay equal.

    The step reads the next bit of each string, peels it off the remaining value, and
    halves the weight. The `each` facts are remainder = next_bit * place + rest with
    next_bit in {0, 1} and 0 <= rest < place. That is the decomposition of the genuine
    sum at the position whose bit has weight `place`: the rest is at most place - 1.
    `repeats` assumes these facts, and the instantiation to the genuine sum is a
    reading-time join (see the module docstring). The induction is checked by `repeats`:
    the kept claims are bit_1 = bit_2 and remainder_1 = remainder_2 at the start and
    after every step. So the two strings agree at every position. The start bits are
    placeholders and carry no content.
    """
    with given(_start_place > 0):
        return repeats(
            steps=[
                (_remain1, _remain1 - _next1 * _place),
                (_remain2, _remain2 - _next2 * _place),
                (_place, _place / 2),
                (_bit1, _next1),
                (_bit2, _next2),
            ],
            start=[
                (_remain1, _start_value),
                (_remain2, _start_value),
                (_place, _start_place),
                (_bit1, 0),
                (_bit2, 0),
            ],
            keeps=[_bit1 == _bit2, _remain1 == _remain2, _place > 0],
            new=[_next1, _next2],
            each=[
                _next1 * (1 - _next1) == 0,
                _next2 * (1 - _next2) == 0,
                _remain1 - _next1 * _place >= 0,
                _remain1 - _next1 * _place < _place,
                _remain2 - _next2 * _place >= 0,
                _remain2 - _next2 * _place < _place,
            ],
            example=[
                _next1 == 0,
                _next2 == 0,
                _start_value == 0,
                _start_place == 1,
                _remain1 == 0,
                _remain2 == 0,
                _place == 1,
                _bit1 == 0,
                _bit2 == 0,
            ],
        )


# Prints:
#
#     6 theorems proved by exact arithmetic or exact induction.
#     No sorry. No float. No length bound: the induction runs for any number of positions.
@main
def report():
    print("6 theorems proved by exact arithmetic or exact induction.")
    print("No sorry. No float. No length bound: the induction runs for any number of positions.")
