"""A shape of three bodies that stays is equilateral, or three on a line with a central pull.

A part of `tree_shapes_that_stay.chem.py`. It stands for `only_these_two_shapes_can_stay`, which was
a `sorry` there (Euler 1767, Lagrange 1772; both only quoted, and nothing rests on them). It has no
`sorry`.

**The statement.** Let no two bodies meet for a time, and let all three distances be s(t) times
what they were at one moment of it, with s > 0. Then, if the three are not on a line, the triangle
is equilateral and it turns about the normal of its plane only. If they are on a line, they stay on
one, and the pull on each is -lambda times its place from the centre, with one lambda for all. That
the line then obeys Euler's equation is `a_central_line_obeys_eulers_equation`, in
`tree_shapes_that_stay`. No motion is assumed to lie in a plane.

**The tree.** S: shown here. W: in words.

- A. Not on a line. Take a frame that moves with the three: the body i is at s R(t) u_i from the
  centre, with R a turn, u_i = (x_i, y_i, 0) fixed, and Omega = (p, q, r) the turning of R, seen
  in the frame. W, join 1.
  - A1. Gravity pulls within the plane of the three, so the third part of the acceleration is 0.
    That gives (s^2 p)' = -r s^2 q and (s^2 q)' = r s^2 p: S,
    `out_of_the_plane_the_turning_obeys_two_laws`.
  - A2. In the plane the acceleration is M(t) u_i, and the pull is s^-2 F u_i, with F fixed. So
    F = s^2 M is fixed. F11 - F22 = s^3 (p^2 - q^2) and F12 + F21 = 2 s^3 p q: S,
    `in_the_plane_two_numbers_show_the_tilt`.
  - A3. If p or q is not 0, then s is fixed: S, `a_tilted_turning_needs_a_fixed_size`. Then r = 0:
    S, `a_fixed_tilted_turning_has_no_spin_about_the_normal`. Then F is symmetric and F n = 0 for
    n = (p, q): S, `what_is_left_of_the_pull_has_a_null_way`.
  - A4. So n is at right angles to every pull. No triangle has such an n: S,
    `the_pulls_on_a_triangle_are_not_all_across_one_way`. So p = q = 0.
  - A5. Then F11 = F22 and F12 = -F21, and as gravity has no torque, F12 = 0: S,
    `a_pull_with_no_torque_and_no_tilt_is_along_the_places`. So the pull is along the places.
  - A6. A pull along the places needs all three distances alike: S,
    `a_central_triangle_is_equilateral`.
- B. On a line: the body i is at s a_i e(t), with |e| = 1. Then g_i = lambda a_i: S,
  `a_line_that_stays_is_central`.

**Joined by reading.** No program checks these.

1. *The moving frame.* The three are not on a line, so the unit arrow from body 1 to body 2, the
   part of the arrow to body 3 across it, and their cross product are a frame. It turns without a
   jump as often as needed, as the places do while no two meet, and in it the three keep their
   places but for the size s. So the body i is at s R u_i. The rule for a turning frame (textbook:
   Goldstein, Classical Mechanics, section 4.9; not re-read here) is
   (s R u)'' = R (s'' u + 2 s' Omega x u + s (Omega' x u + Omega x (Omega x u))). The parts of the
   right side are what the theorems here write out.
2. Gravity does not care how it is turned, and at s times the distances it is s^-2 as strong. So
   the pull on the body i, seen in the frame, is s^-2 f_i, with f_i the pull at the places u_i.
3. The two arrows u_1 and u_2 from the centre are not along one line: else
   u_3 = -(m1 u_1 + m2 u_2) / m3 would be on it too. So a linear map F of the plane takes u_1 to
   f_1 and u_2 to f_2. As the masses times the u_i add up to 0, and so do the masses times the f_i,
   F takes u_3 to f_3 too.
4. In A3, "s is fixed" means on a span of time where p or q is not 0. There s^4 (p^2 + q^2)
   is not 0,
   and by A1 it never changes, so the span is all of the time that is asked about.
5. In B, a place is on the line through the other two if the longest distance is the sum of the
   others. That stays when all distances grow alike, so the three stay on a line.

    uv run chemlean --evidence three_bodies/fact_only_two_shapes.chem.py
"""

from chemlean import *

_raw = use("interacting_bodies")

_G = unknown("G", "m^3 kg^-1 s^-2", above=0)
_m1, _m2, _m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))

# --- A1 to A3. The turning of the frame. ---

_s = unknown("s", above=0)
_ds, _dds = unknown("s'"), unknown("s''")
_p, _q, _r = unknown("p"), unknown("q"), unknown("r")
_dp, _dq, _dr = unknown("p'"), unknown("q'"), unknown("r'")
_x1, _y1, _x2, _y2 = (unknown(n) for n in ("x1", "y1", "x2", "y2"))
_cx, _cy = unknown("alpha"), unknown("beta")


@theorem
def two_places_that_are_not_along_one_line_give_two_numbers():
    """If alpha x + beta y = 0 at two places that are not along one line, then alpha = beta = 0."""
    with given(
        _x1 * _y2 - _x2 * _y1 != 0,
        _cx * _x1 + _cy * _y1 == 0,
        _cx * _x2 + _cy * _y2 == 0,
    ):
        det = _x1 * _y2 - _x2 * _y1
        first = show(
            det * _cx == 0,
            using=[_y2 * (_cx * _x1 + _cy * _y1) == 0, _y1 * (_cx * _x2 + _cy * _y2) == 0],
        )
        second = show(
            det * _cy == 0,
            using=[_x2 * (_cx * _x1 + _cy * _y1) == 0, _x1 * (_cx * _x2 + _cy * _y2) == 0],
        )
    with given(det != 0, det * _cx == 0, det * _cy == 0):
        return first and second and show(_cx == 0) and show(_cy == 0)


def _third_part(x, y):
    """The part of the acceleration of a body across the plane, from the turning frame."""
    return _s * (_dp * y - _dq * x + _r * (_p * x + _q * y)) + 2 * _ds * (_p * y - _q * x)


@theorem
def out_of_the_plane_the_turning_obeys_two_laws():
    """The third part of 2 s' Omega x u + s (Omega' x u + Omega x (Omega x u)) is x a + y b, with

        a = s (r p - q') - 2 s' q   and   b = s (p' + r q) + 2 s' p.

    It is 0 for two places that are not along one line, so a = b = 0, by the theorem above. And
    a = b = 0 says (s^2 p)' = -r s^2 q and (s^2 q)' = r s^2 p.
    """
    first = _s * (_r * _p - _dq) - 2 * _ds * _q
    second = _s * (_dp + _r * _q) + 2 * _ds * _p
    parts = show(_third_part(_x1, _y1) == _x1 * first + _y1 * second) and show(
        _third_part(_x2, _y2) == _x2 * first + _y2 * second
    )
    rates = [(_s, _ds), (_p, _dp), (_q, _dq)]
    with given(first == 0, second == 0):
        return (
            parts
            and show(change(_s**2 * _p, rates) == -_r * _s**2 * _q, using=[_s * second == 0])
            and show(change(_s**2 * _q, rates) == _r * _s**2 * _p, using=[_s * first == 0])
        )


def _matrix():
    """The acceleration in the plane is M u: M11, M12, M21, M22."""
    return (
        _dds - _s * (_q**2 + _r**2),
        -2 * _ds * _r - _s * _dr + _s * _p * _q,
        2 * _ds * _r + _s * _dr + _s * _p * _q,
        _dds - _s * (_p**2 + _r**2),
    )


@theorem
def in_the_plane_two_numbers_show_the_tilt():
    """The plane part of the acceleration of u = (x, y) is M u, with M as in `_matrix`.

    Omega x u = (-r y, r x, p y - q x), and Omega x (Omega x u) = Omega (Omega.u) - |Omega|^2 u.
    With F = s^2 M, which is fixed by joins 2 and 3: F11 - F22 = s^3 (p^2 - q^2), and
    F12 + F21 = 2 s^3 p q. So these two numbers are fixed.
    """
    x, y = _x1, _y1
    m11, m12, m21, m22 = _matrix()
    size = _p**2 + _q**2 + _r**2
    dot = _p * x + _q * y
    along_x = _dds * x + 2 * _ds * (-_r * y) + _s * (-_dr * y) + _s * (_p * dot - size * x)
    along_y = _dds * y + 2 * _ds * (_r * x) + _s * (_dr * x) + _s * (_q * dot - size * y)
    return (
        show(along_x == m11 * x + m12 * y)
        and show(along_y == m21 * x + m22 * y)
        and show(_s**2 * m11 - _s**2 * m22 == _s**3 * (_p**2 - _q**2))
        and show(_s**2 * m12 + _s**2 * m21 == 2 * _s**3 * _p * _q)
    )


@theorem
def a_tilted_turning_needs_a_fixed_size():
    """Let C1 = s^3 (p^2 - q^2), C2 = 2 s^3 p q, and rho = s^4 (p^2 + q^2), which is |w|^2 for
    w = s^2 (p + i q). C1 and C2 are fixed by A2, and rho is fixed by A1. As
    s^2 (C1^2 + C2^2) = rho^2, the size s is fixed if rho is not 0.
    """
    one, two = _s**3 * (_p**2 - _q**2), 2 * _s**3 * _p * _q
    rho = _s**4 * (_p**2 + _q**2)
    same = show(_s**2 * (one**2 + two**2) == rho**2)
    rates = [(_s, _ds), (_p, _dp), (_q, _dq)]
    with given(
        _s * _dp + 2 * _ds * _p == -_s * _r * _q,
        _s * _dq + 2 * _ds * _q == _s * _r * _p,
    ):
        kept = show(
            change(_s**4 * (_p**2 + _q**2), rates) == 0,
            using=[
                _s**3 * _p * (_s * _dp + 2 * _ds * _p) == -(_s**4) * _r * _p * _q,
                _s**3 * _q * (_s * _dq + 2 * _ds * _q) == _s**4 * _r * _p * _q,
            ],
        )
    return same and kept


@theorem
def a_fixed_tilted_turning_has_no_spin_about_the_normal():
    """With s fixed, C1 and C2 fixed and s' = 0, the laws of A1 are p' = -r q and q' = r p. Then
    (p^2 - q^2)' = -4 r p q and (2 p q)' = 2 r (p^2 - q^2). Both are 0, so r (p^2 + q^2) = 0,
    and r = 0 where p or q is not 0.
    """
    rates = [(_p, -_r * _q), (_q, _r * _p)]
    first = show(change(_p**2 - _q**2, rates) == -4 * _r * _p * _q)
    second = show(change(2 * _p * _q, rates) == 2 * _r * (_p**2 - _q**2))
    with given(-4 * _r * _p * _q == 0, 2 * _r * (_p**2 - _q**2) == 0, _p**2 + _q**2 > 0):
        squared = show(
            (_r * (_p**2 + _q**2)) ** 2 == 0,
            using=[
                (_r * (_p**2 - _q**2)) ** 2 == 0,
                (_r * _p * _q) ** 2 == 0,
                (_r * (_p**2 + _q**2)) ** 2
                == (_r * (_p**2 - _q**2)) ** 2 + 4 * (_r * _p * _q) ** 2,
            ],
        )
    with given(_r * (_p**2 + _q**2) == 0, _p**2 + _q**2 > 0):
        return first and second and squared and show(_r == 0)


@theorem
def what_is_left_of_the_pull_has_a_null_way():
    """With s' = s'' = r = r' = 0, F = s^2 M is symmetric, and F (p, q) = 0."""
    fixed = [(_ds, 0), (_dds, 0), (_r, 0), (_dr, 0)]
    m11, m12, m21, m22 = _matrix()
    at = {
        "m11": -_s * _q**2,
        "m12": _s * _p * _q,
        "m21": _s * _p * _q,
        "m22": -_s * _p**2,
    }
    with given(*[number == value for number, value in fixed]):
        same = (
            show(m11 == at["m11"])
            and show(m12 == at["m12"])
            and show(m21 == at["m21"])
            and show(m22 == at["m22"])
        )
    return (
        same
        and show(at["m11"] * _p + at["m12"] * _q == 0)
        and show(at["m21"] * _p + at["m22"] * _q == 0)
    )


# --- A4. No triangle has pulls that are all across one way. ---

_h1, _h2, _h3 = (unknown(f"h{i}", "m") for i in (1, 2, 3))
_d12, _d13 = unknown("r12", "m", above=0), unknown("r13", "m", above=0)


@theorem
def the_pulls_on_a_triangle_are_not_all_across_one_way():
    """Take a way n in the plane, not 0, and the height h_i = n.u_i. The three heights are not all
    alike, as n.(u_2 - u_1) = n.(u_3 - u_1) = 0 would make n = 0 (the first theorem here). Take
    the body with the greatest height, and call it 1. The pull on it along n is
    G m2 (h2 - h1) / r12^3 + G m3 (h3 - h1) / r13^3, and that is below 0. So it is not across n.
    """
    along = _G * _m2 * (_h2 - _h1) / _d12**3 + _G * _m3 * (_h3 - _h1) / _d13**3
    parts = []
    with given(_h2 < _h1, _h3 <= _h1):
        parts.append(
            show(
                along < 0 * along,
                using=[
                    _G * _m2 * (_h2 - _h1) / _d12**3 < 0 * along,
                    _G * _m3 * (_h3 - _h1) / _d13**3 <= 0 * along,
                ],
            )
        )
    with given(_h2 <= _h1, _h3 < _h1):
        parts.append(
            show(
                along < 0 * along,
                using=[
                    _G * _m2 * (_h2 - _h1) / _d12**3 <= 0 * along,
                    _G * _m3 * (_h3 - _h1) / _d13**3 < 0 * along,
                ],
            )
        )
    return all(parts)


# --- A5. With no torque, the pull is along the places. ---

_a, _b = unknown("F11"), unknown("F21")


@theorem
def a_pull_with_no_torque_and_no_tilt_is_along_the_places():
    """With p = q = 0, M = [[a, -b], [b, a]]. The torque of the pulls F u_i, the sum of
    m_i (x_i (F u_i)_y - y_i (F u_i)_x), is b times the sum of m_i |u_i|^2, which is above 0. The
    torque of gravity is 0 (the two pulls of a pair are opposite, along the line between them). So
    b = 0, and F u = a u.
    """
    x3, y3 = unknown("x3"), unknown("y3")
    fixed = [(_p, 0), (_q, 0)]
    m11, m12, m21, m22 = _matrix()
    with given(*[number == value for number, value in fixed]):
        shape = show(m11 == m22) and show(m12 == -m21)
    places = [(_m1, _x1, _y1), (_m2, _x2, _y2), (_m3, x3, y3)]
    torque = sum(m * (x * (_b * x + _a * y) - y * (_a * x - _b * y)) for m, x, y in places)
    size = sum(m * (x**2 + y**2) for m, x, y in places)
    same = show(torque == _b * size)
    with given(_b * size == 0 * size, size > 0 * size):
        return shape and same and show(_b == 0)


@theorem
def gravity_has_no_torque():
    """For the pulls of the library: the sum of x_i x (the pull on i) is 0, for any places."""
    places = [[unknown(f"n297_25{n}", "m") for n in "xyz"] for i in (1, 2, 3)]
    still = [quantity("0 m/s")] * 3
    three = [_raw.body(m, x, still) for m, x in zip((_m1, _m2, _m3), places, strict=True)]
    pull = _raw.gravity(_G)
    apart = [
        sqrt(sum((b - a) ** 2 for a, b in zip(places[i], places[j], strict=True)))
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    shown = []
    with given(*(d > 0 * d for d in apart)):
        total = None
        for one in three:
            pulls = [pull(one, other) for other in three if other is not one]
            fx, fy, fz = (sum(parts) for parts in zip(*pulls, strict=True))
            x, y, z = one.place
            torque = (y * fz - z * fy, z * fx - x * fz, x * fy - y * fx)
            total = torque if total is None else [a + b for a, b in zip(total, torque, strict=True)]
        shown = [show(part == 0 * part) for part in total]
    return all(shown)


# --- A6. A pull along the places needs equal sides. ---

_lam = unknown("lambda", "s^-2")


def _arrow(name, unit="m"):
    return [unknown(name + way, unit) for way in "xyz"]


def _across(one, other):
    (a, b, c), (x, y, z) = one, other
    return [b * z - c * y, c * x - a * z, a * y - b * x]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


@theorem
def arrows_that_are_not_along_one_line_have_no_sum_of_0():
    """If alpha a + beta b = 0 and a x b is not 0, then alpha = beta = 0.

    (alpha a + beta b) x b = alpha (a x b), and a x (alpha a + beta b) = beta (a x b).
    """
    one, two = [unknown("a" + w) for w in "xyz"], [unknown("b" + w) for w in "xyz"]
    alpha, beta = unknown("alpha"), unknown("beta")
    both = [alpha * u + beta * v for u, v in zip(one, two, strict=True)]
    normal = _across(one, two)
    size = _dot(normal, normal)
    left = [show(part == alpha * n) for part, n in zip(_across(both, two), normal, strict=True)]
    right = [show(part == beta * n) for part, n in zip(_across(one, both), normal, strict=True)]
    ends = []
    for number in (alpha, beta):
        parts = [unknown(n) for n in ("nx", "ny", "nz")]
        square = _dot(parts, parts)
        with given(square > 0, *[number * n == 0 for n in parts]):
            ends.append(
                show(number * square == 0, using=[n * (number * n) == 0 for n in parts])
                and show(number == 0)
            )
    return all(left) and all(right) and all(ends) and show(size >= 0)


@theorem
def a_central_pull_is_two_arrows_that_add_up_to_0():
    """For the pulls of the library: M (the pull on 1 over m1, plus lambda (x1 - centre)) is
    alpha (x1 - x2) + beta (x1 - x3), with alpha = m2 (lambda - G M / r12^3) and
    beta = m3 (lambda - G M / r13^3). The other bodies differ in names only.
    """
    places = [_arrow(f"x{i}") for i in (1, 2, 3)]
    masses = (_m1, _m2, _m3)
    every = _m1 + _m2 + _m3
    three = [_raw.body(m, x, [quantity("0 m/s")] * 3) for m, x in zip(masses, places, strict=True)]
    pull = _raw.gravity(_G)
    x1, x2, x3 = places
    r12 = sqrt(sum((a - b) ** 2 for a, b in zip(x1, x2, strict=True)))
    r13 = sqrt(sum((a - b) ** 2 for a, b in zip(x1, x3, strict=True)))
    shown = []
    with given(r12 > 0 * r12, r13 > 0 * r13):
        first, second = pull(three[0], three[1]), pull(three[0], three[2])
        alpha = _m2 * (_lam - _G * every / r12**3)
        beta = _m3 * (_lam - _G * every / r13**3)
        for k in range(3):
            centre = sum(m * x[k] for m, x in zip(masses, places, strict=True)) / every
            left = every * ((first[k] + second[k]) / _m1 + _lam * (x1[k] - centre))
            right = alpha * (x1[k] - x2[k]) + beta * (x1[k] - x3[k])
            shown.append(show(left == right))
    return all(shown)


@theorem
def a_central_triangle_is_equilateral():
    """By the theorem above, a pull -lambda (x - centre) on body 1 is alpha (x1 - x2) +
    beta (x1 - x3) = 0. The two arrows are not along one line, so alpha = beta = 0: lambda =
    G M / r12^3 = G M / r13^3. So r12 = r13. Body 2 gives r12 = r23 in the same way.
    """
    every = unknown("M", "kg", above=0)
    with given(
        _m2 * (_lam - _G * every / _d12**3) == 0 * _m2 * _lam,
        _m3 * (_lam - _G * every / _d13**3) == 0 * _m3 * _lam,
        example=[
            quantity("1 m^3 kg^-1 s^-2") == _G,
            every == quantity("1 kg"),
            _d12 == quantity("1 m"),
            _d13 == quantity("1 m"),
            _lam == quantity("1 s^-2"),
            _m2 == quantity("1 kg"),
            _m3 == quantity("1 kg"),
        ],
    ):
        first = show(_lam == _G * every / _d12**3)
        second = show(_lam == _G * every / _d13**3)
    with given(_G * every / _d12**3 == _G * every / _d13**3):
        cubes = show(_d12**3 == _d13**3, using=[_d13**3 == _d12**3])
    with given(_d12**3 == _d13**3):
        same = show(
            _d12 == _d13,
            using=[
                (_d12 - _d13) * (_d12**2 + _d12 * _d13 + _d13**2) == 0 * _d12**3,
                _d12**2 + _d12 * _d13 + _d13**2 > 0 * _d12**2,
            ],
        )
    return first and second and cubes and same


# --- B. A line that stays. ---


@theorem
def a_line_that_stays_is_central():
    """The bodies are at s a_i e, with |e| = 1. The acceleration is a_i (s e)'', and the pull is
    s^-2 g_i e, with g_i the pull at the places a_i on a line. So for two bodies i and j,
    a_j g_i e = a_j a_i (s^2 (s e)'') = a_i g_j e, and as |e| = 1, a_j g_i = a_i g_j. So with
    lambda = -g_1 / a_1 for a body with a_1 not 0, g_j = -lambda a_j for each j, also where a_j
    is 0. Two of the three have a_i not 0.
    """
    ai, aj, gi, gj = (unknown(n) for n in ("a_i", "a_j", "g_i", "g_j"))
    way, bend = [unknown("e" + w) for w in "xyz"], [unknown("b" + w) for w in "xyz"]
    with given(
        _dot(way, way) == 1,
        *[ai * b == gi * e for b, e in zip(bend, way, strict=True)],
        *[aj * b == gj * e for b, e in zip(bend, way, strict=True)],
    ):
        each = [(aj * gi - ai * gj) * e == 0 for e in way]
        for claim, b, e in zip(each, bend, way, strict=True):
            show(claim, using=[aj * (ai * b) == aj * (gi * e), ai * (aj * b) == ai * (gj * e)])
        same = show(
            aj * gi == ai * gj,
            using=[
                *[e * ((aj * gi - ai * gj) * e) == 0 for e in way],
                (aj * gi - ai * gj) * _dot(way, way) == aj * gi - ai * gj,
            ],
        )
    lam = unknown("lambda")
    with given(ai != 0, gi == -lam * ai, aj * gi == ai * gj):
        return same and show(gj == -lam * aj, using=[ai * (gj + lam * aj) == 0])
