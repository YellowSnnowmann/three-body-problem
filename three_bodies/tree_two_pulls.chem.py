"""Two pulls, f(x) = x / |x|^3 and f(y), differ by at most 2 |x - y| / e^3 where |x|, |y| >= e.

Used by `tree_tide.chem.py` and `tree_pair_alone.chem.py`. It needs no mean value theorem: the
square of |f(x) - f(y)| is an identity in |x|, |y|, and x.y. That the names of one theorem are those
of the next is by reading: a = |x|, b = |y|, k = x.y <= a b, o = |x - y|, gap2 = |f(x) - f(y)|^2.
"""

from chemlean import *


def _arrow(name):
    return [unknown(name + way) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


@theorem
def two_pulls_differ_by_this():
    """|x / a^3 - y / b^3|^2 = 1 / a^4 + 1 / b^4 - 2 (x.y) / (a^3 b^3), with a = |x|, b = |y|."""
    x, y = _arrow("x"), _arrow("y")
    a, b = sqrt(_dot(x, x)), sqrt(_dot(y, y))
    with given(a > 0, b > 0):
        gap = [p / a**3 - q / b**3 for p, q in zip(x, y, strict=True)]
        apart = [p - q for p, q in zip(x, y, strict=True)]
        squared = show(_dot(gap, gap) == 1 / a**4 + 1 / b**4 - 2 * _dot(x, y) / (a**3 * b**3))
        return squared and show(_dot(apart, apart) == a**2 + b**2 - 2 * _dot(x, y))


@theorem
def the_two_pulls_are_close():
    """With k = x.y <= a b: the last is at most (a + b)^2 |x - y|^2 / (a^4 b^4).

    And (a + b) / (a^2 b^2) <= 2 / e^3 if a and b are at least e. So |f(x) - f(y)| <= 2 |x - y| /
    e^3, as `o` is |x - y|.
    """
    a, b, e = (unknown(n, above=0) for n in ("a", "b", "e"))
    k, o, gap = unknown("k"), unknown("o"), unknown("gap2")
    with given(
        k <= a * b,
        o >= 0,
        o**2 == a**2 + b**2 - 2 * k,
        gap == 1 / a**4 + 1 / b**4 - 2 * k / (a**3 * b**3),
        a >= e,
        b >= e,
    ):
        lipschitz = show(
            gap <= (a + b) ** 2 * o**2 / (a**4 * b**4),
            using=[(a * b - k) * (a**2 + a * b + b**2) >= 0],
        )
        one = show(a * b**2 >= e**3, using=[(a - e) * b**2 >= 0, e * (b - e) * (b + e) >= 0])
        other = show(a**2 * b >= e**3, using=[(b - e) * a**2 >= 0, e * (a - e) * (a + e) >= 0])
        slope = show(
            (a + b) / (a**2 * b**2) <= 2 / e**3,
            using=[e**3 * (a + b) <= 2 * a**2 * b**2, one, other],
        )
        return (
            lipschitz
            and one
            and other
            and slope
            and show(
                gap <= (2 * o / e**3) ** 2,
                using=[
                    gap <= (a + b) ** 2 * o**2 / (a**4 * b**4),
                    (a + b) / (a**2 * b**2) <= 2 / e**3,
                    o**2
                    * (2 / e**3 - (a + b) / (a**2 * b**2))
                    * (2 / e**3 + (a + b) / (a**2 * b**2))
                    >= 0,
                ],
            )
        )


@theorem
def an_arm_is_this_long():
    """|D + q_i| >= R - |q_i|: with p = |D + q_i|, o = |q_i|, and D.q_i >= -R o."""
    far, o, p = unknown("R", above=0), unknown("o", above=0), unknown("p", above=0)
    along = unknown("Dq")
    with given(along >= -far * o, p**2 == far**2 + 2 * along + o**2, far > o):
        return show(p**2 >= (far - o) ** 2, using=[along + far * o >= 0]) and show(
            p >= far - o, using=[p**2 >= (far - o) ** 2, far - o > 0]
        )
