"""Leaf B, node T3-13 (micro-obligation g0949): the Collatz exact shadow.

Exact hypotheses: c(n) = n / 2 for even n (an integer, written n // 2) and 3n + 1 for odd n;
the five pairs (2, 3), (4, 5), (6, 7), (8, 9), (10, 11).
Exact conclusion: for each pair (a, b), a.bit_length() = b.bit_length() and c(a) != c(b).
Single step: exact integer evaluation of the ten arguments. No float is used anywhere.

Joins made by reading, which no program here checks:

- None. Everything below is exact integer evaluation of the two given functions on the ten
  given arguments. The relation used for the bit length is not assumed: for each argument the
  program checks both `n.bit_length()` and the power-of-two bracket
  `2 ** (k - 1) <= n < 2 ** k`, so the reported bit length is pinned by integers alone.
- `n // 2` is the integer `n / 2` for even positive n: for even n there is no remainder. This
  is the definition of floor division, not a claim about the orbit.

Sources: `three_bodies/leaves/m1-extract-t3.md`, section T3-13 (read; it states these exact
hypotheses and conclusion). No outside source. Nothing rests on a source.
"""

from chemlean import *

PAIRS = ((2, 3), (4, 5), (6, 7), (8, 9), (10, 11))


def c(n):
    """The Collatz map of the obligation: n // 2 for even n (the integer n / 2), else 3n + 1."""
    return n // 2 if n % 2 == 0 else 3 * n + 1


def _pair_holds(a, b, bits, image_a, image_b):
    """The exact shadow for one pair, with its bit length and its two images named explicitly.

    It checks the bit length three ways: `a.bit_length()`, `b.bit_length()`, and the
    power-of-two bracket, so the common value `bits` is not taken on trust.
    """
    return (
        a.bit_length() == bits
        and b.bit_length() == bits
        and 2 ** (bits - 1) <= a < 2**bits
        and 2 ** (bits - 1) <= b < 2**bits
        and c(a) == image_a
        and c(b) == image_b
        and c(a) != c(b)
    )


def _all_five_pairs_hold():
    """For each given pair, the bit lengths agree and the two images differ. Exact integers."""
    for a, b in PAIRS:
        if a.bit_length() != b.bit_length():
            return False
        if c(a) == c(b):
            return False
    return True


def _every_image_is_an_exact_integer():
    """The ten evaluations are Python ints; in particular c returns no float on any argument."""
    return all(type(c(n)) is int for pair in PAIRS for n in pair)


# --- The ten evaluations, one pair at a time -------------------------------------------------


@theorem
def pair_two_three_has_equal_bit_lengths_and_different_images():
    """(2, 3): both have bit length 2 (2 <= 2 < 4 and 2 <= 3 < 4), and c(2) = 1 != 10 = c(3)."""
    return _pair_holds(2, 3, 2, 1, 10)


@theorem
def pair_four_five_has_equal_bit_lengths_and_different_images():
    """(4, 5): both have bit length 3 (4 <= 4 < 8 and 4 <= 5 < 8), and c(4) = 2 != 16 = c(5)."""
    return _pair_holds(4, 5, 3, 2, 16)


@theorem
def pair_six_seven_has_equal_bit_lengths_and_different_images():
    """(6, 7): both have bit length 3 (4 <= 6 < 8 and 4 <= 7 < 8), and c(6) = 3 != 22 = c(7)."""
    return _pair_holds(6, 7, 3, 3, 22)


@theorem
def pair_eight_nine_has_equal_bit_lengths_and_different_images():
    """(8, 9): both have bit length 4 (8 <= 8 < 16 and 8 <= 9 < 16), and c(8) = 4 != 28 = c(9)."""
    return _pair_holds(8, 9, 4, 4, 28)


@theorem
def pair_ten_eleven_has_equal_bit_lengths_and_different_images():
    """(10, 11): both have bit length 4 (8 <= 10 < 16 and 8 <= 11 < 16); c(10) = 5 != 34 = c(11)."""
    return _pair_holds(10, 11, 4, 5, 34)


# --- The quantified conclusion and the exactness of the arithmetic ---------------------------


@theorem
def a_g0949_exact_collatz_shadow_holds_for_all_five_pairs():
    """For every pair (a, b) in the list, a.bit_length() = b.bit_length() and c(a) != c(b)."""
    return _all_five_pairs_hold()


@theorem
def the_ten_evaluations_are_exact_integers_not_floats():
    """Each of the ten arguments gives an integer under c, so the check above is exact."""
    return _every_image_is_an_exact_integer()


# Prints:
#
#     n  bit_length  c(n)
#     2       2        1
#     3       2        10
#     4       3        2
#     5       3        16
#     6       3        3
#     7       3        22
#     8       4        4
#     9       4        28
#     10      4        5
#     11      4        34
#
#     pairs:
#            (2,3) bits 2=2, c 1 != 10
#            (4,5) bits 3=3, c 2 != 16
#            (6,7) bits 3=3, c 3 != 22
#            (8,9) bits 4=4, c 4 != 28
#            (10,11) bits 4=4, c 5 != 34
@main
def print_the_exact_shadow():
    print("n  bit_length  c(n)")
    for pair in PAIRS:
        for n in pair:
            print(f"{n:<3d}     {n.bit_length():<3d}      {c(n)}")
    print()
    print("pairs:")
    for a, b in PAIRS:
        print(f"       ({a},{b}) bits {a.bit_length()}={b.bit_length()}, c {c(a)} != {c(b)}")
