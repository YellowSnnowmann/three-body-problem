"""Micro-obligation g3003 for consumer MS-15 (see m2-g3003.md).

The task: for real `Sprev`, `Sj`, `b`, `C > 0` and `eps` in `{-1, +1}`, from

    Sj = Sprev + eps b,   eps in {-1, +1},   b >= 2 abs(Sprev) + C,   C > 0

show both

    eps Sj > 0     and     abs(Sj) >= abs(Sprev) + C.

Here `Sprev` is `S_(j-1)` and `Sj` is `S_j`; the single step is MS-12 and MS-13 with
`x = S_(j-1)`, `b = b_j`, `eps = eps_j`. MS-12 is the sign step `eps (x + eps b) > 0`
and MS-13 is the magnitude step `abs(x + eps b) >= abs(x) + C`. Each is proved here as
its own theorem from chemlean's order arithmetic and absolute value; the final theorem
substitutes `Sj = Sprev + eps b` and applies the same two chains.

The final theorem splits on eps exactly as MS-12 does:

    if eps = 1:   Sprev + b >= b - abs(Sprev) >= abs(Sprev) + C > 0;
    if eps = -1:  b - Sprev >= b - abs(Sprev) >= abs(Sprev) + C > 0,
                  and eps Sj = -(Sprev - b) = b - Sprev.

The magnitude step does not need the split; it is the same in both cases:

    abs(Sprev + eps b) >= abs(eps b) - abs(Sprev) = b - abs(Sprev) >= abs(Sprev) + C,

where `abs(eps b) = b` because `b >= 2 abs(Sprev) + C > 0` and `eps` is `+1` or `-1`.

No `sorry` and no hand join. Everything is order arithmetic over the reals and the
definition of absolute value, proved by chemlean from its own rules. There is no flow,
no cited source, no A06 integral, no A15 trigonometry, no wave composition and no float
run. The conclusions `eps Sj > 0` and `abs(Sj) >= abs(Sprev) + C` are not among the
givens.
"""

from chemlean import *

x = unknown("x")
b = unknown("b")
C = unknown("C")
eps = unknown("eps")
Sprev = unknown("Sprev")
Sj = unknown("Sj")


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
def ms12_eps_x_plus_eps_b_is_positive():
    """MS-12: given b >= 2 abs(x) + C, C > 0 and eps in {-1, +1}: eps (x + eps b) > 0.

    The `if` takes the two cases eps = 1 and eps = -1; membership makes the second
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


@theorem
def ms13_abs_x_plus_eps_b_grows():
    """MS-13: given b >= 2 abs(x) + C, C > 0 and eps in {-1, +1}:
    abs(x + eps b) >= abs(x) + C.

    The reverse triangle inequality gives abs(x + eps b) >= abs(eps b) - abs(x);
    abs(eps b) = b because b >= 2 abs(x) + C > 0; and b - abs(x) >= abs(x) + C.
    """
    with given(b >= 2 * abs(x) + C, C > 0, eps == 1 or eps == -1):
        return show(
            abs(x + eps * b) >= abs(x) + C,
            using=[
                abs(eps * b) == b,
                abs(x + eps * b) >= abs(eps * b) - abs(x),
                b - abs(x) >= abs(x) + C,
            ],
        )


@theorem
def g3003_signed_term_and_magnitude():
    """The micro-obligation under exactly its hypotheses: eps Sj > 0 and
    abs(Sj) >= abs(Sprev) + C.

    The antecedents are the given `Sj = Sprev + eps b`, `eps` in `{-1, +1}`,
    `b >= 2 abs(Sprev) + C` and `C > 0`. The `if` takes the two cases eps = 1 and
    eps = -1; membership makes the second side of the split, eps != 1, the case
    eps = -1. In each case the sign conclusion repeats MS-12's chain after
    substituting Sj, and the magnitude conclusion repeats MS-13's chain.
    """
    with given(Sj == Sprev + eps * b, eps == 1 or eps == -1, b >= 2 * abs(Sprev) + C, C > 0):
        if eps == 1:
            return show(
                eps * Sj > 0,
                using=[
                    eps * Sj == eps * (Sprev + eps * b),
                    eps * (Sprev + eps * b) == Sprev + b,
                    Sprev + b >= b - abs(Sprev),
                    b - abs(Sprev) >= abs(Sprev) + C,
                    abs(Sprev) + C > 0,
                ],
            ) and show(
                abs(Sj) >= abs(Sprev) + C,
                using=[
                    abs(Sj) == abs(Sprev + eps * b),
                    abs(eps * b) == b,
                    abs(Sprev + eps * b) >= abs(eps * b) - abs(Sprev),
                    b - abs(Sprev) >= abs(Sprev) + C,
                ],
            )
        return show(
            eps * Sj > 0,
            using=[
                eps * Sj == eps * (Sprev + eps * b),
                eps * (Sprev + eps * b) == b - Sprev,
                b - Sprev >= b - abs(Sprev),
                b - abs(Sprev) >= abs(Sprev) + C,
                abs(Sprev) + C > 0,
            ],
        ) and show(
            abs(Sj) >= abs(Sprev) + C,
            using=[
                abs(Sj) == abs(Sprev + eps * b),
                abs(eps * b) == b,
                abs(Sprev + eps * b) >= abs(eps * b) - abs(Sprev),
                b - abs(Sprev) >= abs(Sprev) + C,
            ],
        )
