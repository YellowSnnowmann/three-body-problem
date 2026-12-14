"""Micro-obligation g2104 for consumer H773-19 (see m2-g2104.md).

The task: for arbitrary reals x, y, a1, a2, c1, c2 with

    x^2 > 0,  y^2 > 0,  a1^2 + a2^2 + c1^2 + c2^2 > 0,

show that the sum of the four squares

    (x a1 - y a2 + x c1 + y c2)^2
    + (x a2 + y a1 + x c2 - y c1)^2
    + (x a1 + y a2 + x c1 - y c2)^2
    + (x a2 - y a1 + x c2 + y c1)^2

is above zero.

The single step is the contrapositive of Claim D of the consumer leaf
`h773-fifth-pole-determinant-independence`.  Write the four forms as the real and
imaginary parts of Q(i) and Q(-i).  Pairing them by the sum and the difference gives

    S = 2 x^2 P + 2 y^2 Q,
    P = (a1 + c1)^2 + (a2 + c2)^2,   Q = (a1 - c1)^2 + (a2 - c2)^2,

and P + Q = 2 (a1^2 + a2^2 + c1^2 + c2^2).  Both P and Q are sums of squares, so
neither is below zero, and their total is above zero by the third hypothesis.  With
x^2 > 0 and y^2 > 0 the positive combination 2 x^2 P + 2 y^2 Q is then above zero.
Equivalently, this is the contrapositive of Claim D: if S were zero then, P and Q
being sums of squares with positive coefficients, P = Q = 0, hence a1 = a2 = c1 =
c2 = 0 by the four linear relations, contradicting the positive square sum.  That
zero-sum reading is stated here but not encoded as a `given` block: the section
that turns S = 0 into P = 0 uses a nonnegativity cancellation that chemlean's
second certificate checker cannot attribute to a proof rule (see the .md), so it
is not written in the program.  The program proves the equivalent positive form,
which the second checker verifies.

Joins made by reading: none.  The whole claim is real polynomial arithmetic and
order: squares are not below zero, a sum with at least one strictly positive part
is above zero, and a product of two positive factors is positive.  There is no
flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition.  No float run is used; every step is exact, and there are no
numeric constants.
"""

from chemlean import *

x, y, a1, a2, c1, c2 = (unknown(k) for k in ("x", "y", "a1", "a2", "c1", "c2"))

# The four real forms whose squares are summed in the obligation.
form_one = x * a1 - y * a2 + x * c1 + y * c2
form_two = x * a2 + y * a1 + x * c2 - y * c1
form_three = x * a1 + y * a2 + x * c1 - y * c2
form_four = x * a2 - y * a1 + x * c2 + y * c1

s = form_one**2 + form_two**2 + form_three**2 + form_four**2

# The sum and the difference of the two conjugate pairs.
pair_sum = (a1 + c1) ** 2 + (a2 + c2) ** 2
pair_difference = (a1 - c1) ** 2 + (a2 - c2) ** 2


@theorem
def the_four_forms_pair_into_the_sum_and_the_difference():
    """S = 2 x^2 P + 2 y^2 Q, with P and Q the pair sum and pair difference.

    Adding and subtracting the first and third forms gives 2 x (a1 + c1) and
    2 y (c2 - a2); adding and subtracting the second and fourth gives 2 x (a2 + c2)
    and 2 y (a1 - c1).  Squaring and adding the four combinations gives the identity.
    """
    return show(s == 2 * x**2 * pair_sum + 2 * y**2 * pair_difference)


@theorem
def the_pair_sum_and_pair_difference_add_to_twice_the_given_square_sum():
    """P + Q = 2 (a1^2 + a2^2 + c1^2 + c2^2): the cross terms cancel in pairs."""
    return show(pair_sum + pair_difference == 2 * (a1**2 + a2**2 + c1**2 + c2**2))


@theorem
def the_pair_sum_is_not_below_zero():
    """P is a sum of two squares, so P >= 0."""
    return show(pair_sum >= 0)


@theorem
def the_pair_difference_is_not_below_zero():
    """Q is a sum of two squares, so Q >= 0."""
    return show(pair_difference >= 0)


_u, _v, _r, _s = (unknown(k) for k in ("u", "v", "r", "s"))


@theorem
def a_positive_combination_of_two_nonnegative_terms_is_positive():
    """u > 0, v > 0, r >= 0, s >= 0 and r + s > 0 give u r + v s > 0.

    If r + s > 0 then one of r, s is above zero, and its coefficient is above zero;
    the other term is not below zero.  No case is dropped: the two branches r = 0 and
    s = 0 are the boundary, and where both are above zero both terms are.
    """
    with given(
        _u > 0,
        _v > 0,
        _r >= 0,
        _s >= 0,
        _r + _s > 0,
        example=[_u == 1, _v == 1, _r == 1, _s == 0],
    ):
        return show(_u * _r + _v * _s > 0)


@theorem
def the_pair_sum_and_pair_difference_have_a_positive_total():
    """P + Q > 0, from the pair-sum identity and the third hypothesis."""
    with given(a1**2 + a2**2 + c1**2 + c2**2 > 0):
        return show(
            pair_sum + pair_difference > 0,
            using=[the_pair_sum_and_pair_difference_add_to_twice_the_given_square_sum()],
        )


@theorem
def g2104_the_four_form_square_sum_is_positive():
    """The micro-obligation under its exact antecedents: x^2 > 0, y^2 > 0 and
    a1^2 + a2^2 + c1^2 + c2^2 > 0 give S > 0.

    S = 2 x^2 P + 2 y^2 Q by the pairing identity.  P and Q are sums of squares, so
    neither is below zero, and P + Q = 2 (a1^2 + a2^2 + c1^2 + c2^2) > 0, so the
    positive combination is above zero.
    """
    with given(x**2 > 0, y**2 > 0, a1**2 + a2**2 + c1**2 + c2**2 > 0):
        return show(
            s > 0,
            using=[
                the_four_forms_pair_into_the_sum_and_the_difference(),
                the_pair_sum_is_not_below_zero(),
                the_pair_difference_is_not_below_zero(),
                the_pair_sum_and_pair_difference_have_a_positive_total(),
                a_positive_combination_of_two_nonnegative_terms_is_positive.where(
                    [(_u, x**2), (_v, y**2), (_r, 2 * pair_sum), (_s, 2 * pair_difference)]
                ),
            ],
        )
