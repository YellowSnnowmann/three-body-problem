"""Micro-obligation g1409 for h16-action-coordinate-identity (see m2-g1409.md).

Exact hypotheses: -1/2 <= x <= 0, I = 1+x.
Exact conclusion: with e1 = -1/(2*I^2) - x + 1/2, -6*x^2 <= e1 <= 0.
Single step: divide H16-03 and H16-04 by I^2 > 0, multiply by -1/2, subtract x - 1/2.

Joins made by reading: none.  Every step is exact algebra on the two unknowns x and I
with I = 1+x and -1/2 <= x <= 0, which give I^2 > 0.  No source is used, no float is
used, and there is no integral (A06), trigonometry (A15) or composition with another leaf.
"""

from chemlean import *

x = unknown("x")
_I = unknown("I")  # the ledger names this unknown I


@theorem
def lower_side_expansion():
    """H16-03 specialised to x >= -1/2: (1+x)^2 (1-2x) <= 1.

    The ledger states H16-03 for x >= -3/2; here x >= -1/2 is the micro-obligation's
    own hypothesis and implies it.  Expanded, 1 - (1+x)^2 (1-2x) = x^2 (3+2x).
    """
    with given(x >= -1 / 2):
        return show((1 + x) ** 2 * (1 - 2 * x) <= 1)


@theorem
def upper_side_expansion():
    """H16-04: -1/2 <= x <= 0 gives (1+x)^2 (1-2x+12x^2) >= 1.

    Expanded, (1+x)^2 (1-2x+12x^2) - 1 = x^2 (9 + 22x + 12x^2).
    """
    with given(x >= -1 / 2, x <= 0):
        return show((1 + x) ** 2 * (1 - 2 * x + 12 * x**2) >= 1)


@theorem
def I_squared_is_positive():
    """With I = 1+x and -1/2 <= x <= 0: I^2 > 0, so division by I^2 is allowed."""
    with given(x >= -1 / 2, x <= 0, 1 + x == _I):
        return show(_I**2 > 0)


@theorem
def divided_lower():
    """Divide (1+x)^2 (1-2x) <= 1 by I^2 = (1+x)^2 > 0: 1-2x <= 1/I^2."""
    with given(x >= -1 / 2, x <= 0, _I > 0, 1 + x == _I, (1 + x) ** 2 * (1 - 2 * x) <= 1):
        return show(1 - 2 * x <= 1 / _I**2, using=[_I**2 > 0])


@theorem
def divided_upper():
    """Divide (1+x)^2 (1-2x+12x^2) >= 1 by I^2 = (1+x)^2 > 0: 1-2x+12x^2 >= 1/I^2."""
    with given(
        x >= -1 / 2,
        x <= 0,
        _I > 0,
        1 + x == _I,
        (1 + x) ** 2 * (1 - 2 * x + 12 * x**2) >= 1,
    ):
        return show(1 - 2 * x + 12 * x**2 >= 1 / _I**2, using=[_I**2 > 0])


@theorem
def upper_bound_zero():
    """Multiply 1-2x <= 1/I^2 by -1/2 and subtract x-1/2: e1 <= 0."""
    with given(x >= -1 / 2, x <= 0, _I > 0, 1 + x == _I, (1 + x) ** 2 * (1 - 2 * x) <= 1):
        e1 = -1 / (2 * _I**2) - x + 1 / 2
        q = show(1 - 2 * x <= 1 / _I**2, using=[_I**2 > 0])
        return show(e1 <= 0, using=[q])


@theorem
def lower_bound_minus_six():
    """Multiply 1-2x+12x^2 >= 1/I^2 by -1/2 and subtract x-1/2: -6x^2 <= e1."""
    with given(
        x >= -1 / 2,
        x <= 0,
        _I > 0,
        1 + x == _I,
        (1 + x) ** 2 * (1 - 2 * x + 12 * x**2) >= 1,
    ):
        e1 = -1 / (2 * _I**2) - x + 1 / 2
        q = show(1 - 2 * x + 12 * x**2 >= 1 / _I**2, using=[_I**2 > 0])
        return show(-6 * x**2 <= e1, using=[q])


@theorem
def g1409():
    """The micro-implication: -1/2 <= x <= 0 and I = 1+x give -6x^2 <= e1 <= 0."""
    with given(x >= -1 / 2, x <= 0, 1 + x == _I):
        e1 = -1 / (2 * _I**2) - x + 1 / 2
        return show(-6 * x**2 <= e1) and show(e1 <= 0)
