"""Leaf m2-g3304: from `x = S^(-1/2)` at `n = 8`, recover `S^(-n) = x^(2n) = x^16`.

Micro-obligation g3304, consumer H72-11 under child `H72` (extracted in
three_bodies/leaves/m1-extract-h72.md, row H72-11), child of H7.

Exact hypotheses: `S > 0`, `x = S^(-1/2)`, `n = 8`.
Exact conclusion: `S^(-n) = x^(2n) = x^16`.
Single step: `S^(-8) = (S^(-1/2))^16`.

The obligation is one power of a power: the stop error written in the radius `S` is the same
error written in the launch variable `x`, because `x` is the inverse square root of `S` and the
sixteenth power of that is the eighth inverse power of `S`.

The language has no rational power of an unknown (`Unknown.__pow__` accepts only a whole
number), so the hypothesis `x = S^(-1/2)` is written in the one exact way the language offers
for it: `sqrt(S)` is chemlean's square root of `S`, and `x = 1 / sqrt(S)`.  That is the same
number as `S^(-1/2)`: for `S > 0` the square root is the nonnegative one, and its reciprocal is
the reciprocal of the positive root.  The positivity of the root is not assumed here; it is a
consequence of `S > 0` through chemlean's root rule, and the sign is not part of the conclusion
of this leaf.

The value `n = 8` is a literal, exactly as the obligation states it.  It is the Python integer
`n` below, so `S ** (-n)` is `S^(-8)` and `x ** (2 * n)` is `x^16`; the hypothesis `n = 8` is
its definition, not a hidden premise about `S` or `x`.

Every theorem restates both scalar antecedents and proves its claim from them directly.  No
theorem calls another, so there is no composition dependency.  The arithmetic is exact and
symbolic; no float, no `sorry`, no source, and no hand join is used.

Joins made by reading (no program checks them): none.  The only objects are the real unknown
`S` and the named root `sqrt(S)`, whose defining property is chemlean's own root rule; `x` is
one number bound to `1 / sqrt(S)`.
"""

from chemlean import *

# The real launch radius `S` of the micro-obligation, and the literal exponent `n = 8`.
# The variable `x` is created inside each theorem so that every theorem states its own `x`.
S = unknown("S")
n = 8


@theorem
def the_square_of_x_is_the_reciprocal_of_S():
    """If S > 0 and x = 1 / sqrt(S) then x^2 = 1 / S.

    Squaring `x = 1 / sqrt(S)` gives `x^2 = 1 / sqrt(S)^2 = 1 / S`, since the root's square
    is `S`.  This is the base case of the power of a power.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x**2 == 1 / S)


@theorem
def the_eighth_power_of_the_reciprocal_of_S_is_S_to_the_minus_eighth():
    """If S > 0 then (1 / S)^8 = S^(-8).

    A negative power is the reciprocal of the positive one: `S^(-8) = 1 / S^8`, and
    `(1 / S)^8 = 1 / S^8` by the power of a quotient.  Both sides are the same reciprocal.
    """
    with given(S > 0):
        return show((1 / S) ** 8 == S ** (-8))


@theorem
def the_sixteenth_power_of_x_is_S_to_the_minus_eighth():
    """If S > 0 and x = 1 / sqrt(S) then x^16 = S^(-8).

    `x^16 = (x^2)^8` is the power of a power, `x^2 = 1 / S` by the square of the inverse
    root, and `(1 / S)^8 = S^(-8)` is the reciprocal raised to the eighth power.  This is the
    single step `S^(-8) = (S^(-1/2))^16`, read from the `x` side.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(x**16 == S ** (-8))


@theorem
def the_eighth_power_identity_in_S_then_x():
    """If S > 0 and x = 1 / sqrt(S) then x^16 = S^(-8), the single step reversed.

    The single step in the direction the obligation writes it is `S^(-8) = (S^(-1/2))^16`.
    Stated as the vanishing of their difference, `S^(-8) - x^16 = 0`, this is the same
    identity with the inverse eighth power of `S` on the left as the ledger writes it.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(S ** (-8) - x**16 == 0)


@theorem
def g3304():
    """S > 0 and x = S^(-1/2) at n = 8 give S^(-n) = x^(2n) = x^16.

    The obligation.  The antecedents are `S > 0`, `x = 1 / sqrt(S)` for the language's exact
    square root, which is `S^(-1/2)`, and the literal `n = 8`.  The first equality is the power
    of a power `S^(-8) = (S^(-1/2))^16`; the second only records that `2 * 8 = 16`.  Both are
    shown here from the antecedents, with no use of the helper theorems above.
    """
    x = unknown("x")
    with given(S > 0):
        root = sqrt(S)
        with given(x == 1 / root):
            return show(S ** (-n) == x ** (2 * n)) and show(x ** (2 * n) == x**16)
