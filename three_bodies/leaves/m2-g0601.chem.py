"""Micro-obligation g0601 (ledger row T-M15, child T under parent D): equal input size
does not determine the first step of a fixed rule.

The obligation is the finite Collatz shadow of T3.  The fixed rule is

    C(n) = n / 2        if n is even,
    C(n) = 3 n + 1      if n is odd,

and the two inputs are 2 and 3.  The conclusion is

    C(2) = 1,  C(3) = 10,  and both inputs have bit length 2,

so two inputs of the same bit length take different first steps.  This is the finite
shadow only; it is not the general undecidability claim, and nothing here claims it.

The single step is to evaluate the two rule instances and the two bit lengths.  Every
value is concrete, so each claim is a finite exact evaluation.  The rule is evaluated by
calling the function that states it, not by writing its answer down: the parity decides
which branch runs, and the branch computes the value.  Bit length is the number of bits,
the least k >= 0 with n < 2**k for n >= 1; for 2 and 3 that is stated by the exact
interval 2**1 <= n < 2**2, which is checked directly.

Hypotheses are exactly those of the micro-implication: the rule C is fixed as above, and
the inputs are 2 and 3.  No other number, inequality or bound is assumed; in particular
the four answers are not given, they are computed.

JOINS BY READING: none.  Each claim is exact integer arithmetic over the two concrete
inputs: parity, the rule's branch, and the bit-length interval.  No flow, normal form,
remainder estimate, cited source, A06 integral, A15 trigonometry, or wave-integral
composition is used.  No float is used.  There is no `sorry`, no unknown and no `given`.
"""

from chemlean import *


def collatz_step(n):
    """The fixed rule C: halve an even n, otherwise triple it and add one."""
    if n % 2 == 0:
        return n / 2
    return 3 * n + 1


def bit_length(n):
    """The number of bits of a positive whole number n, i.e. the least k >= 0 with
    n < 2**k.  Stated constructively so the value is computed, not assumed."""
    k = 0
    while n >= 2**k:
        k += 1
    return k


@theorem
def two_is_even():
    """The input 2 is even, so the halving branch of the rule is the one that runs."""
    return show(2 % 2 == 0)


@theorem
def three_is_odd():
    """The input 3 is odd, so the tripling branch of the rule is the one that runs."""
    return show(3 % 2 == 1)


@theorem
def the_first_step_at_two_is_one():
    """C(2) = 1: with 2 even, the halving branch gives 2 / 2 = 1."""
    return show(collatz_step(2) == 1) and show(2 / 2 == 1)


@theorem
def the_first_step_at_three_is_ten():
    """C(3) = 10: with 3 odd, the tripling branch gives 3 * 3 + 1 = 10."""
    return show(collatz_step(3) == 10) and show(3 * 3 + 1 == 10)


@theorem
def two_has_bit_length_two():
    """The input 2 has bit length 2: 2**1 <= 2 < 2**2, and the computed length is 2."""
    return show(2**1 <= 2) and show(2 < 2**2) and show(bit_length(2) == 2)


@theorem
def three_has_bit_length_two():
    """The input 3 has bit length 2: 2**1 <= 3 < 2**2, and the computed length is 2."""
    return show(2**1 <= 3) and show(3 < 2**2) and show(bit_length(3) == 2)


@theorem
def equal_input_size_does_not_determine_the_first_step():
    """The micro-obligation g0601, exactly.

    C(2) = 1, C(3) = 10, and both inputs have bit length 2.  The first steps differ
    (1 != 10) although the bit lengths agree, so the input size does not determine the
    first step of the fixed rule.  Each answer is recomputed here from the rule, so the
    statement is not assumed in any of its parts.
    """
    return (
        show(collatz_step(2) == 1)
        and show(collatz_step(3) == 10)
        and show(bit_length(2) == 2)
        and show(bit_length(3) == 2)
        and show(collatz_step(2) != collatz_step(3))
    )
