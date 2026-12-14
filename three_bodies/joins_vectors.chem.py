"""The vector facts that notes 15 and 16 join by reading.

A vector is its three components, so each claim holds in space, and in the plane with a zero
third component. A length is a number n >= 0 with n^2 equal to the sum of the squares. Masses
are any positive numbers, here as the shares m + (1 - m) of the two bodies in the pair.

Joins by reading that are left here: that the vectors named are the ones of the orbit, taking
the sharp direction n = p/|p| where a claim holds for every n, that a bound on every point of a
segment bounds its average over the segment and over the two masses, and that the second
derivative of a smooth field gives the Taylor remainder (the comparison for that is in
joins_integrals).
"""

from chemlean import *

# Vectors. These build formulas and claim nothing.


def _vector(name):
    return [unknown(f"{name}{i}") for i in (1, 2, 3)]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _add(a, b):
    return [x + y for x, y in zip(a, b, strict=True)]


def _sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]


def _scale(k, a):
    return [k * x for x in a]


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _square(a):
    return _dot(a, a)


# Scalar steps that the vector claims use.

_x, _y = unknown("x"), unknown("y")


@theorem
def a_smaller_square_is_a_smaller_number():
    with given(_y >= 0, _x**2 <= _y**2):
        return show(_x <= _y) and show(-_x <= _y)


# Lengths.

_a, _b = _vector("a"), _vector("b")


@theorem
def lagrange_identity():
    """|a x b|^2 = |a|^2 |b|^2 - (a.b)^2. So r^2 |u|^2 >= |q x u|^2: the transverse part."""
    return show(_square(_cross(_a, _b)) == _square(_a) * _square(_b) - _dot(_a, _b) ** 2)


@theorem
def cauchy_inequality():
    na, nb = unknown("|a|"), unknown("|b|")
    with given(na >= 0, nb >= 0, na**2 == _square(_a), nb**2 == _square(_b)):
        identity = lagrange_identity()
        squares = identity and show(
            _dot(_a, _b) ** 2 <= (na * nb) ** 2, using=[_square(_cross(_a, _b)) >= 0]
        )
        root = a_smaller_square_is_a_smaller_number.where([(_x, _dot(_a, _b)), (_y, na * nb)])
        return (
            squares
            and show(_dot(_a, _b) <= na * nb, using=[root])
            and show(-_dot(_a, _b) <= na * nb, using=[root])
        )


@theorem
def triangle_inequality():
    """Given Cauchy for a.b, |a+b| <= |a| + |b|."""
    na, nb, nc, d = unknown("|a|"), unknown("|b|"), unknown("|a plus b|"), unknown("a dot b")
    with given(na >= 0, nb >= 0, nc >= 0, d <= na * nb, nc**2 == na**2 + nb**2 + 2 * d):
        return show(nc <= na + nb, using=[nc**2 <= (na + nb) ** 2])


@theorem
def the_square_of_a_sum():
    return show(_square(_add(_a, _b)) == _square(_a) + _square(_b) + 2 * _dot(_a, _b))


@theorem
def a_vector_within_a_fraction_points_nearly_the_same_way():
    """v = R e + err with |err| <= R/512, so |v/|v| - e| <= 1/256. Note 16 section 2.
    Here c = e.err, k = |err|^2 and n = |v|."""
    R, n = unknown("R", above=0), unknown("|v|", above=0)
    c, k = unknown("e dot err"), unknown("|err|^2")
    small = R / 512
    with given(k >= 0, k <= small**2, c**2 <= k, n**2 == R**2 + 2 * R * c + k):
        low = show(n >= R - small, using=[c >= -small, n**2 >= (R - small) ** 2])
        high = show(n <= R + small, using=[c <= small, n**2 <= (R + small) ** 2])
        # |v/|v| - e|^2 = 2 - 2 v.e/|v| = (k - (n - R)^2) / (n R).
        return (
            low
            and high
            and show(
                2 - 2 * (R + c) / n <= (1 / 256) ** 2,
                using=[
                    low,
                    high,
                    2 * n - 2 * (R + c) == (k - (n - R) ** 2) / R,
                    (k - (n - R) ** 2) / R <= small**2 / R,
                    small**2 / R <= (1 / 256) ** 2 * n,
                ],
            )
        )


# The two bodies of the pair about their barycentre. q goes from body 1 to body 2, m is the
# share of body 2, so the offsets are -m q and (1 - m) q.

_m = unknown("share of body 2")
_q = _vector("q")
_o1, _o2 = _scale(-_m, _q), _scale(1 - _m, _q)


@theorem
def the_offsets_cancel_at_the_barycentre():
    total = _add(_scale(1 - _m, _o1), _scale(_m, _o2))
    return all(show(part == 0) for part in total)


@theorem
def the_offsets_are_short():
    """The weighted square is m(1-m) r^2 <= r^2/4 and each offset is at most r."""
    weighted = (1 - _m) * _square(_o1) + _m * _square(_o2)
    with given(_m >= 0, _m <= 1):
        return (
            show(weighted == _m * (1 - _m) * _square(_q))
            and show(
                weighted <= _square(_q) / 4,
                using=[(_m - 1 / 2) ** 2 * _square(_q) >= 0],
            )
            and show(_square(_o1) <= _square(_q))
            and show(_square(_o2) <= _square(_q))
        )


# The third body. e is its unit direction, o an offset divided by R, so the vector from that
# body of the pair to the third is R (e - o), t = |e - o|, p = |o|^2.

_e, _o = _vector("e"), _vector("o")


@theorem
def the_distance_to_one_end():
    """t^2 = 1 + p + 2u with u = -e.o. u has weighted sum zero as the offsets do."""
    with given(_square(_e) == 1):
        return show(_square(_sub(_e, _o)) == 1 + _square(_o) - 2 * _dot(_e, _o))


@theorem
def the_projection_cosine():
    """e.(e - o) = (1 + t^2 - p)/2, so the cosine is (1 + t^2 - p)/(2t)."""
    with given(_square(_e) == 1):
        return show(_dot(_e, _sub(_e, _o)) == (1 + _square(_sub(_e, _o)) - _square(_o)) / 2)


@theorem
def the_near_distances():
    """If p <= 1/16 then 3/4 <= t <= 5/4."""
    t, c = unknown("t"), unknown("e dot o")
    p = unknown("p")
    with given(t >= 0, p >= 0, p <= 1 / 16, c**2 <= p, t**2 == 1 + p - 2 * c):
        return show(t >= 3 / 4, using=[c <= 1 / 4, t**2 >= (1 - 1 / 4) ** 2]) and show(
            t <= 5 / 4, using=[-c <= 1 / 4, t**2 <= (1 + 1 / 4) ** 2]
        )


@theorem
def one_over_t_squared_is_above_a_line():
    """1/t^2 >= 2 - t^2, which turns a mean of t^2 into a lower bound on the pull."""
    t = unknown("t", above=0)
    return show(1 / t**2 >= 2 - t**2, using=[(t**2 - 1) ** 2 >= 0])


# The derivative of the inverse square field. e is the unit direction of X and l a step.
# |X|^3 DF[l] = l - 3 (e.l) e.

_l = _vector("l")
_derivative = _sub(_l, _scale(3 * _dot(_e, _l), _e))


@theorem
def three_more_parts_along_is_at_most_four():
    image, step, along = unknown("|DF l|^2"), unknown("|l|^2"), unknown("e dot l")
    with given(image == step + 3 * along**2, along**2 <= step):
        return show(image <= 4 * step)


@theorem
def the_derivative_of_the_field_has_norm_two():
    """|l - 3 (e.l) e|^2 = |l|^2 + 3 (e.l)^2 and (e.l)^2 <= |l|^2 by the Lagrange identity."""
    with given(_square(_e) == 1):
        square = show(_square(_derivative) == _square(_l) + 3 * _dot(_e, _l) ** 2)
        across = _cross(_e, _l)
        cauchy = show(
            _square(across) == _square(_l) - _dot(_e, _l) ** 2, using=[_square(_e) == 1]
        ) and show(_dot(_e, _l) ** 2 <= _square(_l), using=[_square(across) >= 0])
    image, step, along = unknown("|DF l|^2"), unknown("|l|^2"), unknown("e dot l")
    with given(image == step + 3 * along**2, along**2 <= step):
        return square and cauchy and show(image <= 4 * step)


@theorem
def only_the_part_across_the_pair_turns_the_spin():
    """For the step q along the pair, q x (q - 3 (e.q) e) = -3 (e.q) (q x e), and
    |q x e|^2 = r^2 - (e.q)^2, so |q x DF[q]| <= 3 r^2 c sine <= 3 r^2 / 2."""
    step = _sub(_q, _scale(3 * _dot(_e, _q), _e))
    turned = _cross(_q, step)
    expected = _scale(-3 * _dot(_e, _q), _cross(_q, _e))
    with given(_square(_e) == 1):
        same = all(show(x == y) for x, y in zip(turned, expected, strict=True))
        length = show(_square(_cross(_q, _e)) == _square(_q) - _dot(_e, _q) ** 2)
        return same and length


@theorem
def the_turning_bound():
    """With c = e.q and r = |q|, the square of 3 c |q x e| is at most (3 r^2/2)^2."""
    c, r = unknown("e dot q"), unknown("r")
    return show(
        9 * c**2 * (r**2 - c**2) <= (3 * r**2 / 2) ** 2, using=[(2 * c**2 - r**2) ** 2 >= 0]
    )


# The cone of note 16 section 4. y = z e + p with p across e.

_p = _vector("p")
_z = unknown("z")


@theorem
def the_force_derivative_on_the_initial_axis():
    """(3 e e^T - 1)(z e + p) = 2 z e - p."""
    y = _add(_scale(_z, _e), _p)
    image = _sub(_scale(3 * _dot(_e, y), _e), y)
    expected = _sub(_scale(2 * _z, _e), _p)
    with given(_square(_e) == 1, _dot(_e, _p) == 0):
        return all(
            show(x - w == 0, using=[_square(_e) == 1, _dot(_e, _p) == 0])
            for x, w in zip(image, expected, strict=True)
        )


@theorem
def two_projectors_differ_by_little():
    """(l l^T - e e^T) y = (l.y)(l - e) + ((l - e).y) e."""
    y = _vector("y")
    left = _sub(_scale(_dot(_l, y), _l), _scale(_dot(_e, y), _e))
    gap = _sub(_l, _e)
    right = _add(_scale(_dot(_l, y), gap), _scale(_dot(gap, y), _e))
    return all(show(x == w) for x, w in zip(left, right, strict=True))


@theorem
def the_projector_error_is_at_most_six_over_256():
    """Both terms above are at most |l - e| |y| for unit l and e, by Cauchy. So with
    |l - e| <= 1/256 the matrix 3 (l l^T - e e^T) costs at most 6 |y|/256."""
    gap, y, first, second, both = (
        unknown(n) for n in ("|l minus e|", "|y|", "first term", "second term", "sum")
    )
    with given(
        gap >= 0,
        gap <= 1 / 256,
        y >= 0,
        first <= gap * y,
        second <= gap * y,
        both <= first + second,
    ):
        return show(3 * both <= 6 * y / 256, using=[gap * y <= y / 256])


@theorem
def the_cone_in_components():
    """The scaled acceleration is 2 z e - p + err with |err| <= z/16. n is any unit vector
    across e. Then the radial part is at least 31z/16 and the part along n at most |p| + z/16."""
    err = _vector("err")
    n = _vector("n")
    total = _add(_sub(_scale(2 * _z, _e), _p), err)
    radial, across = unknown("e dot err"), unknown("n dot err")
    pn, size = unknown("minus n dot p"), unknown("|p|")
    with given(_square(_e) == 1, _dot(_e, _p) == 0, _dot(_e, n) == 0):
        first = show(_dot(_e, total) - (2 * _z + _dot(_e, err)) == 0)
        second = show(_dot(n, total) - (_dot(n, err) - _dot(n, _p)) == 0)
    with given(_z >= 0, radial >= -_z / 16, across <= _z / 16, pn <= size):
        low = show(2 * _z + radial >= 31 * _z / 16)
        high = show(pn + across <= size + _z / 16)
    return first and second and low and high


# The error of the Taylor step: |X|^4 D^2 F[u, u] = (15 c^2 - 3) j - 6 c u, with c = u.j.


@theorem
def the_square_of_a_combination():
    j, u = _vector("j"), _vector("u")
    alpha, beta = unknown("alpha"), unknown("beta")
    image = _sub(_scale(alpha, j), _scale(beta, u))
    return show(
        _square(image)
        == alpha**2 * _square(j) + beta**2 * _square(u) - 2 * alpha * beta * _dot(u, j)
    )


@theorem
def the_second_derivative_has_norm_six():
    """|(15 c^2 - 3) j - 6 c u|^2 for unit j and u with c = u.j is at most 36."""
    alpha, beta, c = unknown("alpha"), unknown("beta"), unknown("u dot j")
    image, jj, uu = unknown("|image|^2"), unknown("|j|^2"), unknown("|u|^2")
    with given(
        jj == 1,
        uu == 1,
        c**2 <= 1,
        alpha == 15 * c**2 - 3,
        beta == 6 * c,
        image == alpha**2 * jj + beta**2 * uu - 2 * alpha * beta * c,
    ):
        value = show(image == 45 * c**4 - 18 * c**2 + 9)
        return value and show(image <= 36, using=[(1 - c**2) * (45 * c**2 + 27) >= 0])


@theorem
def the_taylor_constant():
    """Half of 6 (4/(3R))^4 times m(1-m) a^2 is at most 3 a^2 / R^4."""
    m, a, R = unknown("m"), unknown("a", above=0), unknown("R", above=0)
    with given(m >= 0, m <= 1):
        return show(
            1 / 2 * 6 * (4 / (3 * R)) ** 4 * (m * (1 - m) * a**2) <= 3 * a**2 / R**4,
            using=[m * (1 - m) <= 1 / 4],
        )


@theorem
def two_distances_are_at_least_half_the_largest():
    """D <= first + second by the triangle inequality, with the third no larger than D."""
    D, first, second = unknown("D"), unknown("first"), unknown("second")
    with given(first <= D, second <= D, first + second >= D, first <= second):
        return show(second >= D / 2)
