"""The integrations that notes 15 and 16 join by reading, as things that last.

What a rate obeys at every moment is put in throughout, and is assumed there: it comes from the
force estimates on the stretch of orbit in question. A running maximum has a rate that is not
negative.

Joins by reading that are left here: that the throughout bounds hold on the stretch, that a
bound on n.p for every fixed unit n is a bound on |p|, the continuation of a stretch up to the
first time a condition fails (b_cone shows that the cone bounds are strict), and that a maximum
over angles of an integral is at most the integral of the maxima.
"""

from chemlean import *

_t = unknown("t")
_x = unknown("x", above=0)


@theorem
def the_integral_of_inverse_square_is_paid_by_the_speed():
    """J' = 1/x^2 and v' <= -1/(2 x^2) give J <= 2 (v0 - v) on an ascent."""
    v, acc, J, v0 = (unknown(n) for n in ("v", "v'", "J", "v0"))
    return lasts(
        [(_x, v), (v, acc), (J, 1 / _x**2)],
        always=[_x > 0],
        never_falls=[2 * (v0 - v) - J >= 0],
        throughout=[acc <= -1 / (2 * _x**2), v >= 0],
    )


@theorem
def a_uniform_braking_lowers_the_speed():
    """v' <= -c for a time t gives v <= v0 - c t."""
    v, acc, v0, c = (unknown(n) for n in ("v", "v'", "v0", "c"))
    return lasts(
        [(_t, 1), (v, acc)],
        always=[],
        never_falls=[v0 - c * _t - v >= 0],
        throughout=[acc <= -c],
    )


@theorem
def a_bounded_rate_uses_a_bounded_budget():
    """|s'| <= tau for a time t gives |s - s0| <= tau t."""
    s, rate, s0, tau = (unknown(n) for n in ("s", "s'", "s0", "tau"))
    return lasts(
        [(_t, 1), (s, rate)],
        always=[],
        never_falls=[s0 + tau * _t - s >= 0, s - s0 + tau * _t >= 0],
        throughout=[rate <= tau, rate >= -tau],
    )


@theorem
def the_radius_grows_no_faster_than_the_clock():
    """u = sqrt(x), u' = v/(2u) and 0 <= v u <= c give u^3 <= u0^3 + 3 c t / 2.
    With c = 2 sqrt(K) this is x^(3/2) <= S^(3/2) + 3 sqrt(K) t."""
    u, v, acc = unknown("sqrt x", above=0), unknown("v"), unknown("v'")
    c, start = unknown("c"), unknown("u0^3")
    return lasts(
        [(_t, 1), (u, v / (2 * u)), (v, acc)],
        always=[u > 0],
        never_falls=[start + 3 * c * _t / 2 - u**3 >= 0],
        throughout=[v >= 0, v * u <= c],
    )


@theorem
def a_direction_turns_by_at_most_the_integral():
    """angle' <= H / x^2 with J' = 1/x^2 gives angle <= angle0 + H J on an ascent."""
    v, angle, turning, J = (unknown(n) for n in ("v", "angle", "angle'", "J"))
    H, first = unknown("H"), unknown("angle0")
    return lasts(
        [(_x, v), (angle, turning), (J, 1 / _x**2)],
        always=[_x > 0],
        never_falls=[first + H * J - angle >= 0],
        throughout=[turning <= H / _x**2, v >= 0],
    )


@theorem
def a_bounded_second_derivative_bounds_the_taylor_remainder():
    """f'' <= M along a segment gives f <= f0 + f1 s + M s^2 / 2. Apply it to n.F for each
    unit n to get the vector remainder."""
    s, f, d, curve = unknown("s"), unknown("f"), unknown("f'"), unknown("f''")
    f0, f1, M = unknown("f0"), unknown("f1"), unknown("M")
    return lasts(
        [(s, 1), (f, d), (d, curve)],
        always=[],
        never_falls=[s >= 0, f1 + M * s - d >= 0, f0 + f1 * s + M * s**2 / 2 - f >= 0],
        throughout=[curve <= M],
    )


# The cone of note 16 section 4. pn and vn are n.p and n.p' for a fixed unit n across e.

_z, _w, _w0 = unknown("z"), unknown("w"), unknown("w0", above=0)
_pn, _vn, _an = unknown("n dot p"), unknown("n dot p'"), unknown("n dot p''")
_acc, _beta = unknown("z''"), unknown("beta")


@theorem
def the_cone_is_carried():
    """z'' >= 31 beta z / 16 and n.p'' <= 5 beta z / 16 give w >= w0, z >= w0 t,
    n.p' <= (w - w0)/5 and n.p <= z/5."""
    return lasts(
        [(_t, 1), (_z, _w), (_w, _acc), (_pn, _vn), (_vn, _an)],
        always=[_w > 0],
        never_falls=[
            _t >= 0,
            _z >= 0,
            _w >= _w0,
            _z - _w0 * _t >= 0,
            (_w - _w0) / 5 - _vn >= 0,
            _z / 5 - _pn >= 0,
        ],
        throughout=[_beta >= 0, _acc >= 31 * _beta * _z / 16, _an <= 5 * _beta * _z / 16],
    )


@theorem
def a_growing_factor_comes_out_of_the_integral():
    """For z and D that never fall, the integral of (z + D)/m^2 is at most (z + D) times the
    integral of 1/m^2. P and J are those two integrals."""
    z, D, P, J = (unknown(n) for n in ("z", "D", "P", "J"))
    w, grows, m = unknown("z'"), unknown("D'"), unknown("m", above=0)
    return lasts(
        [(z, w), (D, grows), (J, 1 / m**2), (P, (z + D) / m**2)],
        always=[m > 0],
        never_falls=[J >= 0, (z + D) * J - P >= 0],
        throughout=[w >= 0, grows >= 0],
    )


@theorem
def the_transport_integrates():
    """rate <= C ((w0 + w)/root + (z + d)/m^2) with d <= D gives
    Q <= C ((w0 t + z)/root + P), where P integrates (z + D)/m^2 and z starts at 0."""
    z, w, D, d, Q, P, rate = (unknown(n) for n in ("z", "w", "D", "d", "Q", "P", "rate"))
    m = unknown("m", above=0)
    C, root, w0, grows = unknown("C"), unknown("root", above=0), unknown("w0"), unknown("D'")
    return lasts(
        [(_t, 1), (z, w), (D, grows), (Q, rate), (P, (z + D) / m**2)],
        always=[m > 0],
        never_falls=[C * ((w0 * _t + z) / root + P) - Q >= 0],
        throughout=[C >= 0, d <= D, rate <= C * ((w0 + w) / root + (z + d) / m**2)],
    )
