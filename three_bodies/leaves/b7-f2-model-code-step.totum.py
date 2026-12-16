"""Leaf b7: the exact floor of the bit restart, one F2 model-to-code micro-step.

Child f2 of node F of `LEAF_B.md` leaves twelve code/read joins (`b6-focus-f-f2.md` section 7).
This program takes the smallest piece of one of them that is arithmetic and not code: the bit
restart `bits = bits * 3 // 2` at `any_start.what_happens_to` and `settled_by.settled_by`.

What is checked here:

  floor     the exact operation `m = floor(3 b / 2)` strictly grows for every `b >= 2`, and
            keeps the bit count above 2, with the floor written as `3 b = 2 m + r`, `0 <= r < 2`
  mismatch  at `b = 1215` the code's `m` is `1822`, and `1822 < 3 * 1215 / 2`: the real-division
            hypothesis of `b6-focus-f-f2.the_restart_by_three_halves_never_shrinks` is false for
            the executed code at an odd bit count, though its conclusion still holds
  reach     `160 -> 240 -> 360 -> 540 -> 810 -> 1215` by the code's own update, so odd bits are
            reached from `_FIRST_BITS = 160`

What is NOT checked here: that the Python name `bits` holds that integer at those lines, that
`//` on nonnegative integers is the floor, and that no other assignment changes `bits`. Those are
the remaining one-line reads, named in the `.md`. This program does not claim join E1 closed.

No float is used. Every number is an exact integer or fraction.
"""

from fractions import Fraction as Q

from totum import *

# `settled_by.totum.py` line 119: `_FIRST_BITS = 160`; `any_start.totum.py` line 167 and
# `settled_by.totum.py` line 276 start the loop with it. This is the read source fact of the
# reachability theorem below.
_FIRST_BITS = 160


@theorem
def the_floor_restart_grows():
    """If `3 b = 2 m + r` with `0 <= r < 2`, then `m > b` for every `b >= 2`.

    For nonnegative whole `b`, the `m` of this equation is `b * 3 // 2`: the quotient of `3 b`
    by `2` and the remainder `r` are `m` and `0` or `1`. The inequality is exact and uses no
    integrality of `m` or `r`: `m - b = (b - r) / 2 > 0` because `b >= 2 > r`.
    """
    bits, more, rem = (unknown(n) for n in ("bits", "more bits", "remainder"))
    with given(bits >= 2, rem >= 0, rem < 2, 3 * bits == 2 * more + rem):
        return show(more > bits, using=[2 * more == 3 * bits - rem])


@theorem
def the_floor_restart_stays_above_two():
    """If `bits >= 2` and the floor restart grows, the new count is above 2, so it can be used
    again, and the whole-number hypothesis of the theorem above is inherited for ever."""
    bits, more = (unknown(n) for n in ("bits", "more bits"))
    with given(bits >= 2, more > bits):
        return show(more > 2)


@theorem
def the_first_bits_admit_the_floor_restart():
    """`_FIRST_BITS` is 160, which is at least 2, so the floor restart theorem applies at the
    first restart. This is the exact value read from `settled_by.totum.py`."""
    return _FIRST_BITS == 160 and _FIRST_BITS >= 2


@theorem
def the_floor_restart_reaches_an_odd_bit_count():
    """The code's own update, run exactly from 160, gives 240, 360, 540, 810, 1215. The last is
    odd, so the odd case of the mismatch below is reachable, not hypothetical."""
    bits, seen = _FIRST_BITS, []
    while bits < 1215:
        seen.append(bits)
        bits = bits * 3 // 2
    return (
        bits == 1215
        and seen == [160, 240, 360, 540, 810]
        and all(one % 2 == 0 for one in seen)
        and bits % 2 == 1
    )


@theorem
def the_real_division_model_misses_the_code_at_an_odd_bit_count():
    """At `b = 1215` the code gives `m = 1215 * 3 // 2 = 1822`, and `3 b = 2 m + 1`.

    The real-division statement `m >= 3 b / 2` of
    `b6-focus-f-f2.the_restart_by_three_halves_never_shrinks` is then false: `1822 < 1822.5`.
    Its conclusion `m > b` is true. So the model's hypothesis, not its conclusion, is what the
    floor breaks; the theorem above supplies the exact replacement.
    """
    bits = 1215
    more = bits * 3 // 2
    rem = 3 * bits - 2 * more
    return (
        rem == 1
        and 3 * bits == 2 * more + rem
        and more == 1822
        and not more >= Q(3, 2) * bits
        and more > bits
        and more > 2
    )


# Prints:
#
#     b7 floor restart: exact quotient, growth, and odd-bit mismatch checked
#     the real 3/2 model's hypothesis fails at 1215; its conclusion survives
#     remaining: the Python token and the integer floor are a one-line read
@main
def the_floor_restart_checks():
    print("b7 floor restart: exact quotient, growth, and odd-bit mismatch checked")
    print("the real 3/2 model's hypothesis fails at 1215; its conclusion survives")
    print("remaining: the Python token and the integer floor are a one-line read")
