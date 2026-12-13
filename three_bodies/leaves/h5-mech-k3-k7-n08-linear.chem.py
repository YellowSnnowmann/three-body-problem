"""K7-N08 linear: the exact linear consequence of the squared amplitude bound.

This closes the gap recorded in
three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.md, section 10 and
K7-MICRO-LEDGER row K7-N08.  There the theorem `amplitude_lower_bound_is_minus_e0`
checked only the square

    (a c + b s)^2 <= e0^2

and its docstring *claimed* the linear consequence `a c + b s >= -e0` and `k >= 1 - e0`
without proving them.  This program proves exactly those two claims, for reals a, b, e0, c, s
with

    e0 > 0,    a^2 + b^2 = e0^2,    c^2 + s^2 = 1,    (a c + b s)^2 <= e0^2,

and with k = 1 + a c + b s.  Nothing is weakened, no hypothesis is added, and no float is used.

What this program checks, exactly and for every case:

  * `cauchy_square_bound`: the square bound itself follows from the two sum-of-squares
    identities, because the gap is a square:
        e0^2 - (a c + b s)^2 = (a^2 + b^2)(c^2 + s^2) - (a c + b s)^2 = (a s - b c)^2 >= 0.
  * `amplitude_linear_lower_bound`: a c + b s >= -e0, by an explicit sign case on x = a c + b s.
    Where x >= 0 it is immediate (e0 > 0); where x < 0 it follows from x^2 <= e0^2 and e0 > 0.
    Both paths are shown; neither is left empty.
  * `k_at_least_one_when_nonnegative`: on the x >= 0 case, k = 1 + x >= 1.
  * `k_lower_bound`: k = 1 + a c + b s >= 1 - e0, by the same sign case.

The square-to-linear step needs no new rule.  It is a polynomial certificate: with
D = -(e0 + x) > 0, e0 > 0, -x > 0 and e0^2 - x^2 >= 0, the identity
    (e0^2 - x^2) + e0 D + (-x) D = 0
is a sum whose every part but e0^2 - x^2 is a product of strict positives, so the four facts
contradict D > 0.  The search finds this; no monotonicity of sqrt, no |x| = sqrt(x^2) and no
order rule for roots is assumed.  In particular the proposed fallback -- isolating a missing
sqrt/absolute-value comparison -- is NOT needed, and is not used.

Joins by reading: none.  Every number stands for itself; the symbols a, b, e0, c, s are the
real numbers of the obligation.  The sign case is chemlean's own `if`, whose trust is the
certificate rule of docs/specs/cases.md, not a hand join.
"""

from chemlean import *

NAMES = ("a", "b", "e0", "c", "s")


@theorem
def cauchy_square_bound():
    """a^2 + b^2 = e0^2 and c^2 + s^2 = 1 give (a c + b s)^2 <= e0^2.

    The difference is a square: (a^2 + b^2)(c^2 + s^2) - (a c + b s)^2 = (a s - b c)^2.
    """
    a, b, e0, c, s = (unknown(n) for n in NAMES)
    with given(a**2 + b**2 == e0**2, c**2 + s**2 == 1):
        return show((a * c + b * s) ** 2 <= e0**2, using=[a * s - b * c])


@theorem
def amplitude_linear_lower_bound():
    """e0 > 0, a^2 + b^2 = e0^2, c^2 + s^2 = 1 and (a c + b s)^2 <= e0^2 give a c + b s >= -e0.

    Case x = a c + b s >= 0: -e0 < 0 <= x.  Case x < 0: x^2 <= e0^2 and e0 > 0 force e0 + x >= 0.
    """
    a, b, e0, c, s = (unknown(n) for n in NAMES)
    with given(
        e0 > 0,
        a**2 + b**2 == e0**2,
        c**2 + s**2 == 1,
        (a * c + b * s) ** 2 <= e0**2,
    ):
        claim = a * c + b * s >= -e0
        if a * c + b * s >= 0:
            return show(claim)
        return show(claim)


@theorem
def k_at_least_one_when_nonnegative():
    """Where x = a c + b s >= 0, k = 1 + x >= 1."""
    x = unknown("x")
    with given(x >= 0):
        return show(1 + x >= 1)


@theorem
def k_lower_bound():
    """Under the same four hypotheses, k = 1 + a c + b s >= 1 - e0.

    The claim is the linear bound a c + b s >= -e0, shifted by 1; the same sign case shows it,
    and on the x >= 0 path it is strengthened to 1 + x >= 1.
    """
    a, b, e0, c, s = (unknown(n) for n in NAMES)
    with given(
        e0 > 0,
        a**2 + b**2 == e0**2,
        c**2 + s**2 == 1,
        (a * c + b * s) ** 2 <= e0**2,
    ):
        x = a * c + b * s
        claim = 1 + x >= 1 - e0
        if x >= 0:
            return show(claim)
        return show(claim)
