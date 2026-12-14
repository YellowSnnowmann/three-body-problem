"""Leaf m2-g1505: the first partial sum S_1 equals one half.

Micro-obligation g1505, consumer R7-E11 under child r7-soft-exclusion-impossible of parent R
(three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md, the R7-E11 row).

Exact hypothesis, which is a definition and not a free assumption: S_1 := 2^(-1).
Exact conclusion: S_1 = 1 - 2^(-1) = 1/2.
Single step: evaluate both sides as the same rational.

There are no free unknowns: the hypothesis binds S_1 to one exact rational. So the claim is a
single closed computation, and exact rational evaluation settles its only case. No float is
used; chemlean rewrites `/` and a negative power to exact fractions before the program runs.

Joins made by reading (no program checks them):

- None. `2 ** -1` is the exact fraction 1/2, and `1 - 2 ** -1` is the exact fraction 1/2, both
  computed by chemlean's exact operators. Equality of the two fractions is checked by the
  program. No source, no float, no `sorry`, no hand join.

Sources: three_bodies/leaves/m1-extract-r7-soft-exclusion-impossible.md, the R7-E11 row (read;
it states these exact hypotheses and conclusion). No outside source. Nothing rests on a source.
"""

from fractions import Fraction

from chemlean import *

# The hypothesis is a definition: S_1 is bound to the exact rational 2^(-1).
# It is not a `given`, so the theorem below assumes nothing and hides nothing.
S_1 = 2**-1


@theorem
def s_one_equals_one_minus_a_half():
    """S_1 = 1 - 2^(-1) and S_1 = 1/2, both sides evaluated as the same rational.

    The left side is S_1 = 2^(-1). The right side is 1 - 2^(-1). Each is evaluated exactly to
    the fraction 1/2, so the three numbers S_1, 1 - 2^(-1) and 1/2 are equal.
    """
    return show(S_1 == 1 - 2**-1) and show(S_1 == 1 / 2) and show(1 - 2**-1 == 1 / 2)


@theorem
def s_one_is_the_exact_rational_one_half():
    """S_1 is the exact Fraction 1/2, not a rounded float.

    This pins the value to the rational 1/2 itself, so the equality above is an exact fact
    about rationals and not a comparison of rounded numbers.
    """
    return type(S_1) is Fraction and Fraction(1, 2) == S_1 and type(S_1) is not float
