"""Leaf m2-g0243: the larger of |x+y| and |x-y| is |x| + |y|.

Micro-obligation g0243, consumer H77R-11 under child `h77-degenerate-apsidal-cases`.
Ledger entry: undefined.

The obligation is the real identity

    max(|x + y|, |x - y|) = |x| + |y|

for every pair of reals x and y.  The single step is the case split on the sign
of the product:

    if x y >= 0:  |x + y| = |x| + |y|  and  |x - y| <= |x| + |y|;
    if x y <  0:  |x - y| = |x| + |y|  and  |x + y| <= |x| + |y|.

In the first case the sum is the larger of the two; in the second the
difference is.  `max` in chemlean is itself a case split on which argument is
larger, so the program's paths cover both sign cases and both sides of that
comparison.

Joins made by reading (no program checks them): none.  `abs(t)` is the
chemlean square root of `t**2`, and every step below is exact rational algebra
on the two unknowns.  No source is used, no float is used, and nothing is
composed with another leaf.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: x and y are real, with no
# bound.  Nothing else is assumed.
x = unknown("x")
y = unknown("y")


@theorem
def same_sign_sum_is_exact_and_difference_is_no_larger():
    """If x y >= 0 then |x + y| = |x| + |y| and |x - y| <= |x| + |y|.

    The product is not negative, so x and y have the same sign (or one is
    zero).  Moving from x to x + y keeps the sign of x, and the sizes add; the
    difference x - y moves the other way, so its size is the difference of the
    sizes when they differ.  Both statements are shown by exact algebra.
    """
    with given(x * y >= 0):
        return show(abs(x + y) == abs(x) + abs(y)) and show(abs(x - y) <= abs(x) + abs(y))


@theorem
def opposite_sign_difference_is_exact_and_sum_is_no_larger():
    """If x y < 0 then |x - y| = |x| + |y| and |x + y| <= |x| + |y|.

    The product is negative, so x and y have opposite signs and neither is
    zero.  Moving from x to x - y keeps the sign of x, and the sizes add; the
    sum x + y moves the other way, so its size is the difference of the sizes.
    Both statements are shown by exact algebra.
    """
    with given(x * y < 0):
        return show(abs(x - y) == abs(x) + abs(y)) and show(abs(x + y) <= abs(x) + abs(y))


@theorem
def g0243_the_larger_of_the_sum_and_the_difference_is_the_sum_of_the_sizes():
    """max(|x + y|, |x - y|) = |x| + |y| for every real x and y.

    Take the sign of x y.  Where x y >= 0 the sum has size |x| + |y| and the
    difference is no larger, so `max` picks the sum.  Where x y < 0 the
    difference has size |x| + |y| and the sum is no larger, so `max` picks the
    difference.  `max` asks which argument is larger, so each sign case is
    split once more; a branch that contradicts its own size comparison is
    closed by exact algebra, and the branches that remain give the claim.
    """
    claim = max(abs(x + y), abs(x - y)) == abs(x) + abs(y)
    if x * y >= 0:
        return show(claim, using=[same_sign_sum_is_exact_and_difference_is_no_larger])
    return show(claim, using=[opposite_sign_difference_is_exact_and_sum_is_no_larger])
