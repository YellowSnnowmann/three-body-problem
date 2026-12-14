"""Micro-obligation g2860 for consumer MS-13 (see m2-g2860.md).

The task: for a real `x`, a real `b`, a real `C > 0` and `eps` in `{-1, +1}`, show

    b >= 2 abs(x) + C,  C > 0,  eps in {-1, +1}   ==>   abs(x + eps b) >= abs(x) + C.

The single step is

    abs(x + eps b) >= abs(eps b) - abs(x) = b - abs(x) >= abs(x) + C.

The membership `eps` in `{-1, +1}` leaves two cases, eps = +1 and eps = -1. The final theorem
states the one symbolic claim `abs(x + eps b) >= abs(x) + C` on both cases. On each case the
matching equality theorem is passed in `using`, and with eps fixed the symbolic argument reduces
to a concrete one, which is what lets the reverse triangle inequality apply:

  * eps = +1: abs(x + eps b) = abs(x + b) >= b - abs(x) >= abs(x) + C;
  * eps = -1: abs(x + eps b) = abs(x - b) >= b - abs(x) >= abs(x) + C.

Each link is named as its own theorem, and the final theorem passes those theorems in `using`,
so chemlean checks that each fits here and makes its claim available in the branch. `abs(x + b)
>= b - abs(x)` and `abs(x - b) >= b - abs(x)` are the reverse triangle inequality
`abs(u + v) >= abs(v) - abs(u)` with `abs(b) = b`, because b > 0 follows from `b >= 2 abs(x) + C`
and `C > 0`. `b - abs(x) >= abs(x) + C` is `b >= 2 abs(x) + C` with `abs(x)` subtracted. The
equality theorems `abs(x + eps b) == abs(x + b)` under eps = 1, and `abs(x + eps b) == abs(x - b)`
under eps = -1, record that the two case values are the two values of `abs(x + eps b)`. The final
theorem takes exactly the antecedents of the micro-implication and, on the two cases of eps,
carries the one symbolic claim through the floor and the margin.

No `sorry` and no hand join. Everything is order arithmetic over the reals and the definition
of absolute value, proved by chemlean from its own rules. There is no flow, no cited source, no
A06 integral, no A15 trigonometry, no wave composition and no float run. The conclusion
`abs(x + eps b) >= abs(x) + C` is not among the givens.
"""

from chemlean import *

x = unknown("x")
b = unknown("b")
C = unknown("C")
eps = unknown("eps")


@theorem
def b_is_positive():
    """Given b >= 2 abs(x) + C and C > 0: b > 0.

    The right side is at least C, because abs(x) >= 0, and C > 0; so b > 0.
    """
    with given(b >= 2 * abs(x) + C, C > 0):
        return show(b > 0)


@theorem
def x_plus_b_is_at_least_b_minus_abs_x():
    """Given b > 0: abs(x + b) >= b - abs(x).

    The reverse triangle inequality `abs(u + v) >= abs(v) - abs(u)` with u = x and v = b,
    and abs(b) = b since b > 0.
    """
    with given(b > 0):
        return show(abs(x + b) >= b - abs(x))


@theorem
def x_minus_b_is_at_least_b_minus_abs_x():
    """Given b > 0: abs(x - b) >= b - abs(x).

    The reverse triangle inequality `abs(u + v) >= abs(v) - abs(u)` with u = x and v = -b,
    and abs(-b) = abs(b) = b since b > 0.
    """
    with given(b > 0):
        return show(abs(x - b) >= b - abs(x))


@theorem
def b_minus_abs_x_clears_the_margin():
    """Given b >= 2 abs(x) + C: b - abs(x) >= abs(x) + C.

    Subtracting the same quantity abs(x) from both sides.
    """
    with given(b >= 2 * abs(x) + C):
        return show(b - abs(x) >= abs(x) + C)


@theorem
def abs_x_plus_eps_b_is_abs_of_x_plus_b_when_eps_is_one():
    """Given eps = 1: abs(x + eps b) == abs(x + b).

    With eps = 1, eps b = b, so the two arguments agree.
    """
    with given(eps == 1):
        return show(abs(x + eps * b) == abs(x + b))


@theorem
def abs_x_plus_eps_b_is_abs_of_x_minus_b_when_eps_is_minus_one():
    """Given eps = -1: abs(x + eps b) == abs(x - b).

    With eps = -1, eps b = -b, so the two arguments agree.
    """
    with given(eps == -1):
        return show(abs(x + eps * b) == abs(x - b))


@theorem
def g2860_abs_x_plus_eps_b_is_at_least_abs_x_plus_C():
    """The micro-obligation under exactly its hypotheses: abs(x + eps b) >= abs(x) + C.

    The antecedents are the given `b >= 2 abs(x) + C`, `C > 0` and `eps` in `{-1, +1}`.
    The `if` takes the two cases eps = 1 and eps = -1; the membership makes the second side
    of the split, eps != 1, the case eps = -1. Both branches state the same symbolic claim
    `abs(x + eps b) >= abs(x) + C`. Each branch passes the matching eps-equality theorem to
    `using` (its eps side is given here, so it fits), and with eps fixed the symbolic argument
    reduces to `abs(x + b)` or `abs(x - b)`, then chains the reverse triangle inequality with
    the margin.
    """
    with given(b >= 2 * abs(x) + C, C > 0, eps == 1 or eps == -1):
        if eps == 1:
            return show(
                abs(x + eps * b) >= abs(x) + C,
                using=[
                    abs_x_plus_eps_b_is_abs_of_x_plus_b_when_eps_is_one,
                    b_is_positive,
                    x_plus_b_is_at_least_b_minus_abs_x,
                    b_minus_abs_x_clears_the_margin,
                ],
            )
        return show(
            abs(x + eps * b) >= abs(x) + C,
            using=[
                abs_x_plus_eps_b_is_abs_of_x_minus_b_when_eps_is_minus_one,
                b_is_positive,
                x_minus_b_is_at_least_b_minus_abs_x,
                b_minus_abs_x_clears_the_margin,
            ],
        )


# Prints:
#
#     g2860 checked
#
@main
def show_it():
    print("g2860 checked")
