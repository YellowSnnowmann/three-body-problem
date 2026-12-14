"""Shared join h6-shared-join-20: g(x, y) = (x + y)/(2 x^2 y^2) on the square |x-1|, |y-1| <= 1/20.

This closes, once, the monotonicity step that the consumer
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) section 1 reads in
`the_factor_is_within_a_quarter_of_one`: g is decreasing in each variable on (0, oo), so on the
square its four corners bound it, giving 3/4 <= g <= 5/4.

Everything the shared statement needs is checked here for arbitrary reals, not sampled:
  * the exact partial derivatives d g/d x = -(x + 2y)/(2 x^3 y^2) < 0 and
    d g/d y = -(2x + y)/(2 x^2 y^3) < 0, by chemlean's `change`;
  * the exact difference identity
        g(x1, y) - g(x2, y) = (x2 - x1)(x1 x2 + y (x1 + x2))/(2 x1^2 x2^2 y^2) >= 0,
    an algebraic proof of monotonicity that does not use the mean value theorem;
  * monotonicity in each variable, and the chain that puts the square's bound at its corners;
  * the four corner values exactly, all in [3/4, 5/4], and the final square bound.

There is no sorry and no float. The theorems with `with given` rest on their hypotheses, not on an
unproved step. This is a scalar statement about real numbers; no analysis base outside chemlean's
own arithmetic is used.
"""

from chemlean import *

# Unknowns for the first-variable difference identity and monotonicity.
fx1 = unknown("fx1")
fx2 = unknown("fx2")
fy = unknown("fy")

# Unknowns for the second-variable monotonicity.
sx = unknown("sx")
sy1 = unknown("sy1")
sy2 = unknown("sy2")

# Unknowns for the partial derivatives.
dx = unknown("dx")
dy = unknown("dy")

# Unknowns for the corner chain and the square.
a = unknown("a")
b = unknown("b")
p = unknown("p")
q = unknown("q")


@theorem
def the_partial_derivative_in_the_first_variable_is_negative():
    """With y fixed, g = (x + y)/(2 x^2 y^2) has d g/d x = -(x + 2y)/(2 x^3 y^2).
    For x > 0, y > 0 the derivative is negative, so g falls as x rises."""
    with given(dx > 0, dy > 0):
        rate = change((dx + dy) / (2 * dx**2 * dy**2), [(dx, 1)])
        return show(rate == -(dx + 2 * dy) / (2 * dx**3 * dy**2)) and show(rate < 0)


@theorem
def the_partial_derivative_in_the_second_variable_is_negative():
    """With x fixed, g = (x + y)/(2 x^2 y^2) has d g/d y = -(2x + y)/(2 x^2 y^3).
    For x > 0, y > 0 the derivative is negative, so g falls as y rises."""
    with given(dx > 0, dy > 0):
        rate = change((dx + dy) / (2 * dx**2 * dy**2), [(dy, 1)])
        return show(rate == -(2 * dx + dy) / (2 * dx**2 * dy**3)) and show(rate < 0)


@theorem
def the_difference_in_the_first_variable_is_an_exact_quotient():
    """g(x1, y) - g(x2, y) = (x2 - x1)(x1 x2 + y (x1 + x2))/(2 x1^2 x2^2 y^2) exactly.
    This is the algebraic form of d g/d x < 0: it uses no mean value theorem."""
    with given(fx1 > 0, fx2 > 0, fy > 0):
        first = (fx1 + fy) / (2 * fx1**2 * fy**2)
        second = (fx2 + fy) / (2 * fx2**2 * fy**2)
        quotient = (fx2 - fx1) * (fx1 * fx2 + fy * (fx1 + fx2)) / (2 * fx1**2 * fx2**2 * fy**2)
        return show(first - second == quotient)


@theorem
def g_is_decreasing_in_the_first_variable():
    """For 0 < x1 <= x2 and y > 0, g(x1, y) >= g(x2, y). The difference identity has a
    nonnegative numerator: x2 - x1 >= 0 and x1 x2 + y (x1 + x2) > 0, over a positive denominator."""
    with given(fx1 > 0, fx1 <= fx2, fy > 0):
        return show((fx1 + fy) / (2 * fx1**2 * fy**2) >= (fx2 + fy) / (2 * fx2**2 * fy**2))


@theorem
def the_difference_in_the_second_variable_is_an_exact_quotient():
    """g(x, y1) - g(x, y2) = (y2 - y1)(y1 y2 + x (y1 + y2))/(2 x^2 y1^2 y2^2) exactly,
    the symmetric version of the first-variable identity."""
    with given(sx > 0, sy1 > 0, sy2 > 0):
        first = (sx + sy1) / (2 * sx**2 * sy1**2)
        second = (sx + sy2) / (2 * sx**2 * sy2**2)
        quotient = (sy2 - sy1) * (sy1 * sy2 + sx * (sy1 + sy2)) / (2 * sx**2 * sy1**2 * sy2**2)
        return show(first - second == quotient)


@theorem
def g_is_decreasing_in_the_second_variable():
    """For 0 < y1 <= y2 and x > 0, g(x, y1) >= g(x, y2). g is symmetric in its two arguments,
    so this is the first-variable statement with the names exchanged."""
    with given(sy1 > 0, sy1 <= sy2, sx > 0):
        return show((sx + sy1) / (2 * sx**2 * sy1**2) >= (sx + sy2) / (2 * sx**2 * sy2**2))


@theorem
def the_square_maximum_is_at_the_lower_corner():
    """For 0 < a <= b, a <= p <= b, a <= q <= b: g(p, q) <= g(a, a).
    Chain: g(p, q) <= g(a, q) <= g(a, a), by monotonicity in the first and then the second
    variable. No continuity or compactness is used, only the order in each coordinate."""
    with given(a > 0, a <= b, a <= p, p <= b, a <= q, q <= b):
        lower_corner = (a + a) / (2 * a**2 * a**2)
        return show(
            (p + q) / (2 * p**2 * q**2) <= lower_corner,
            using=[
                g_is_decreasing_in_the_first_variable.where([(fx1, a), (fx2, p), (fy, q)]),
                g_is_decreasing_in_the_second_variable.where([(sx, a), (sy1, a), (sy2, q)]),
            ],
        )


@theorem
def the_square_minimum_is_at_the_upper_corner():
    """For 0 < a <= b, a <= p <= b, a <= q <= b: g(p, q) >= g(b, b).
    Chain: g(p, q) >= g(b, q) >= g(b, b), by monotonicity in the first and then the second
    variable."""
    with given(a > 0, a <= b, a <= p, p <= b, a <= q, q <= b):
        upper_corner = (b + b) / (2 * b**2 * b**2)
        return show(
            (p + q) / (2 * p**2 * q**2) >= upper_corner,
            using=[
                g_is_decreasing_in_the_first_variable.where([(fx1, p), (fx2, b), (fy, q)]),
                g_is_decreasing_in_the_second_variable.where([(sx, b), (sy1, q), (sy2, b)]),
            ],
        )


@theorem
def the_quarter_bound_holds_on_the_square():
    """For 19/20 <= x <= 21/20 and 19/20 <= y <= 21/20: 3/4 <= g(x, y) <= 5/4.
    The lower end of the square is a = 19/20 and the upper end b = 21/20; by the two corner
    theorems it is enough that g(b, b) >= 3/4 and g(a, a) <= 5/4, both exact."""
    lo = exact("19/20")
    hi = exact("21/20")
    with given(p >= lo, p <= hi, q >= lo, q <= hi):
        return show((p + q) / (2 * p**2 * q**2) >= exact("3/4")) and show(
            (p + q) / (2 * p**2 * q**2) <= exact("5/4")
        )


@theorem
def the_four_corner_values_are_in_the_quarter():
    """The four corners of the square |x - 1|, |y - 1| <= 1/20, and its centre, evaluated exactly:
      g(19/20, 19/20) = (20/19)^3 = 8000/6859,   the maximum,
      g(19/20, 21/20) = (400/399)^2 = 160000/159201,
      g(21/20, 19/20) = 160000/159201,
      g(21/20, 21/20) = (20/21)^3 = 8000/9261,   the minimum,
      g(1, 1) = 1.
    All lie in [3/4, 5/4]; the extreme pair gives 3/4 <= 8000/9261 and 8000/6859 <= 5/4."""
    e = exact("1/20")
    lo = 1 - e
    hi = 1 + e
    values = {
        "low_low": (lo + lo) / (2 * lo**2 * lo**2),
        "low_high": (lo + hi) / (2 * lo**2 * hi**2),
        "high_low": (hi + lo) / (2 * hi**2 * lo**2),
        "high_high": (hi + hi) / (2 * hi**2 * hi**2),
        "centre": (1 + 1) / (2 * 1**2 * 1**2),
    }
    inside = all(exact("3/4") <= value <= exact("5/4") for value in values.values())
    return (
        show(inside)
        and show(values["low_low"] == exact("8000/6859"))
        and show(values["low_high"] == exact("160000/159201"))
        and show(values["high_low"] == exact("160000/159201"))
        and show(values["high_high"] == exact("8000/9261"))
        and show(values["centre"] == 1)
        and show(exact("3/4") <= values["high_high"])
        and show(values["low_low"] <= exact("5/4"))
    )
