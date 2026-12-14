"""Leaf m2-g0456: from `x = S^(-1/2)` recover `x > 0`, `S = x^(-2)` and `1/S = x^2`.

Micro-obligation g0456, consumer H72-01 under child `H72` (extracted in
three_bodies/leaves/m1-extract-h72.md, row H72-01).

Exact hypotheses: `S > 0`, `x = S^(-1/2)`.
Exact conclusion: `x > 0` and `S = x^(-2)` and `1/S = x^2`.
Single step: substitute `x^2 = 1/S`; a positive square root is positive.

The language has no rational power of an unknown (`Unknown.__pow__` accepts only a whole
number), so the hypothesis `x = S^(-1/2)` is written in the one exact way the language offers
for it: `sqrt(S)` is chemlean's square root of `S`, and `x = 1 / sqrt(S)`.  That is the same
number as `S^(-1/2)`: for `S > 0` the square root is the nonnegative one, and its reciprocal is
the reciprocal of the positive root.  The positivity of the root is not assumed; it is shown
below from `sqrt(S) ** 2 = S > 0`, so the second given does not hide the `x > 0` conclusion.

Every theorem restates both antecedents and proves its claim from them directly.  No theorem
calls another, so there is no composition dependency.  The arithmetic is exact and symbolic; no
float, no `sorry`, no source, and no hand join is used.

Joins made by reading (no program checks them): none.  The only objects are the real unknown
`S` and the named root `sqrt(S)`, whose defining property `sqrt(S) ** 2 = S` is chemlean's own
root rule.
"""

from chemlean import *

# The real launch radius `S` of the micro-obligation.  It is the only module-level unknown;
# the variable `x` is created inside each theorem so that every theorem states its own `x`.
S = unknown("S")


@theorem
def the_positive_root_is_positive():
    """If S > 0 then sqrt(S) > 0.

    `sqrt(S)` is chemlean's root of `S`: its square is `S`, and it is never negative.  With
    `S > 0` its square is nonzero, so the root is nonzero, and a nonnegative number that is
    nonzero is positive.  This is the "a positive square root is positive" step, applied to
    the root itself.
    """
    with given(S > 0):
        return show(sqrt(S) > 0)


@theorem
def the_inverse_root_is_positive():
    """If S > 0 and x = 1 / sqrt(S) then x > 0.

    The root `sqrt(S)` is positive, so its reciprocal `x` is positive: the reciprocal of a
    positive number is positive.  This is the first conjunct of the conclusion, `x > 0`.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x > 0)


@theorem
def the_negative_second_power_of_x_is_S():
    """If S > 0 and x = 1 / sqrt(S) then S = x^(-2).

    Square the relation `x = 1 / sqrt(S)` to get `x^2 = 1 / S`, because `sqrt(S)^2 = S`.  Then
    `x^(-2) = 1 / x^2 = 1 / (1 / S) = S`.  This is the substitution `x^2 = 1/S` and the
    negative power, and it is the second conjunct of the conclusion.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x ** (-2) == S)


@theorem
def the_reciprocal_of_S_is_the_square_of_x():
    """If S > 0 and x = 1 / sqrt(S) then 1 / S = x^2.

    Squaring `x = 1 / sqrt(S)` gives `x^2 = 1 / S` directly, since `sqrt(S)^2 = S`.  This is
    the substitution `x^2 = 1/S`, read from the other side, and it is the third conjunct of the
    conclusion.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x**2 == 1 / S)


@theorem
def g0456():
    """S > 0 and x = S^(-1/2) give x > 0 and S = x^(-2) and 1/S = x^2.

    The obligation.  Both antecedents are given: `S > 0`, and `x = 1 / sqrt(S)` for the
    language's exact square root, which is `S^(-1/2)`.  All three conjuncts are shown in one
    claim from those two antecedents, with no use of the helper theorems above.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x > 0) and show(x ** (-2) == S) and show(x**2 == 1 / S)
