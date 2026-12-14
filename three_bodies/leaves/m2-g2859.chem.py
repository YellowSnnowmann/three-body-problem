"""Micro-obligation g2859 for consumer MS-12 (see m2-g2859.md).

The task: for a real `x`, a real `b`, a real `C > 0` and `eps` in `{-1, +1}`, show

    b >= 2 abs(x) + C,  C > 0,  eps in {-1, +1}   ==>   eps (x + eps b) > 0.

The single step splits on eps:

    if eps = 1:   x + b >= b - abs(x) >= abs(x) + C > 0;
    if eps = -1:  -(x - b) = b - x >= b - abs(x) > 0.

Each link is named as its own theorem. The lower bound `b - abs(x) >= abs(x) + C` comes from
`b >= 2 abs(x) + C` by subtracting `abs(x)`; `abs(x) + C > 0` from `C > 0` and `abs(x) >= 0`;
`x + b >= b - abs(x)` and `b - x >= b - abs(x)` are the two halves of `-abs(x) <= x <= abs(x)`.
The final theorem takes the two cases on eps, uses the membership in `{-1, +1}` to know the
second case is `eps = -1`, and ends each case in a strict inequality.

No `sorry` and no hand join. Everything is order arithmetic over the reals and the definition
of absolute value, proved by chemlean from its own rules. There is no flow, no cited source, no
A06 integral, no A15 trigonometry, no wave composition and no float run. The conclusion
`eps (x + eps b) > 0` is not among the givens.
"""

from chemlean import *

x = unknown("x")
b = unknown("b")
C = unknown("C")
eps = unknown("eps")


@theorem
def eps_one_is_the_plus_sign():
    """Given eps = 1: eps (x + eps b) == x + b.

    Substituting eps = 1 into both factors gives 1 * (x + 1 * b) = x + b.
    """
    with given(eps == 1):
        return show(eps * (x + eps * b) == x + b)


@theorem
def eps_minus_one_is_the_minus_sign():
    """Given eps = -1: eps (x + eps b) == b - x.

    Substituting eps = -1 gives (-1) * (x + (-1) * b) = -(x - b) = b - x.
    """
    with given(eps == -1):
        return show(eps * (x + eps * b) == b - x)


@theorem
def b_minus_abs_x_clears_the_margin():
    """Given b >= 2 abs(x) + C: b - abs(x) >= abs(x) + C.

    Subtracting the same quantity abs(x) from both sides.
    """
    with given(b >= 2 * abs(x) + C):
        return show(b - abs(x) >= abs(x) + C)


@theorem
def abs_x_plus_C_is_positive():
    """Given C > 0: abs(x) + C > 0.

    The absolute value is non-negative, so abs(x) + C >= C > 0.
    """
    with given(C > 0):
        return show(abs(x) + C > 0)


@theorem
def x_plus_b_is_above_b_minus_abs_x():
    """For every real x and b: x + b >= b - abs(x)."""
    return show(x + b >= b - abs(x))


@theorem
def b_minus_x_is_above_b_minus_abs_x():
    """For every real x and b: b - x >= b - abs(x)."""
    return show(b - x >= b - abs(x))


@theorem
def g2859_eps_x_plus_eps_b_is_positive():
    """The micro-obligation under exactly its hypotheses: eps (x + eps b) > 0.

    The antecedents are the given `b >= 2 abs(x) + C`, `C > 0` and `eps` in `{-1, +1}`.
    The `if` takes the two cases eps = 1 and eps = -1; the membership makes the second
    side of the split, eps != 1, the case eps = -1. Each case chains its links.
    """
    with given(b >= 2 * abs(x) + C, C > 0, eps == 1 or eps == -1):
        if eps == 1:
            return show(
                eps * (x + eps * b) > 0,
                using=[
                    eps * (x + eps * b) == x + b,
                    x + b >= b - abs(x),
                    b - abs(x) >= abs(x) + C,
                    abs(x) + C > 0,
                ],
            )
        return show(
            eps * (x + eps * b) > 0,
            using=[
                eps * (x + eps * b) == b - x,
                b - x >= b - abs(x),
                b - abs(x) >= abs(x) + C,
                abs(x) + C > 0,
            ],
        )
