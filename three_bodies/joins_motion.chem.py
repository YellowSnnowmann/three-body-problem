"""The identities of motion that notes 15 and 16 join by reading. G = 1 throughout.

Vectors are written by components. An identity that is a sum over components is shown for one
component, or for one plane, and space is the sum of three such. w_ij stands for 1/r_ij^3.

Joins by reading that are left here: that the orbit obeys Newton's law (w_ij = 1/r_ij^3 and the
forces below), that a sum over components of a shown identity is the identity of the vectors,
and that the Kepler ellipse has period 2 pi kappa / (-2 energy)^(3/2), which needs the area of
an ellipse.
"""

from chemlean import *

# Jacobi coordinates.

_m1, _m2, _m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
_k = _m1 + _m2
_M = _k + _m3
_n, _f = _m1 * _m2 / _k, _m3 * _k / _M


def _jacobi(a, b, c):
    """Centre of mass, inner vector, outer vector. The same for positions and velocities."""
    return (
        (_m1 * a + _m2 * b + _m3 * c) / _M,
        b - a,
        c - (_m1 * a + _m2 * b) / _k,
    )


_x1, _x2, _x3 = (unknown(n) for n in ("x1", "x2", "x3"))
_y1, _y2, _y3 = (unknown(n) for n in ("y1", "y2", "y3"))
_u1, _u2, _u3 = (unknown(n) for n in ("u1", "u2", "u3"))
_v1, _v2, _v3 = (unknown(n) for n in ("v1", "v2", "v3"))
_w12, _w13, _w23 = (unknown(n) for n in ("w12", "w13", "w23"))


@theorem
def the_kinetic_energy_splits():
    centre, inner, outer = _jacobi(_u1, _u2, _u3)
    return show(
        _m1 * _u1**2 + _m2 * _u2**2 + _m3 * _u3**2 == _M * centre**2 + _n * inner**2 + _f * outer**2
    )


@theorem
def the_angular_momentum_splits():
    """One component, the one across the plane of x and y."""
    X, qx, Yx = _jacobi(_x1, _x2, _x3)
    Y, qy, Yy = _jacobi(_y1, _y2, _y3)
    U, ux, Ux = _jacobi(_u1, _u2, _u3)
    V, uy, Uy = _jacobi(_v1, _v2, _v3)
    total = (
        _m1 * (_x1 * _v1 - _y1 * _u1)
        + _m2 * (_x2 * _v2 - _y2 * _u2)
        + _m3 * (_x3 * _v3 - _y3 * _u3)
    )
    parts = _M * (X * V - Y * U) + _n * (qx * uy - qy * ux) + _f * (Yx * Uy - Yy * Ux)
    return show(total == parts)


@theorem
def newton_in_jacobi_coordinates():
    """The centre does not accelerate. q'' = -k w12 q + m3 (w23 X2 - w13 X1) and
    Y'' = -M (mu1 w13 X1 + mu2 w23 X2), with X_i from body i to body 3."""
    a1 = _m2 * _w12 * (_x2 - _x1) + _m3 * _w13 * (_x3 - _x1)
    a2 = _m1 * _w12 * (_x1 - _x2) + _m3 * _w23 * (_x3 - _x2)
    a3 = _m1 * _w13 * (_x1 - _x3) + _m2 * _w23 * (_x2 - _x3)
    centre, inner, outer = _jacobi(a1, a2, a3)
    X1, X2 = _x3 - _x1, _x3 - _x2
    return (
        show(centre == 0)
        and show(inner == -_k * _w12 * (_x2 - _x1) + _m3 * (_w23 * X2 - _w13 * X1))
        and show(outer == -_M * (_m1 / _k * _w13 * X1 + _m2 / _k * _w23 * X2))
    )


# The virial identity and the moment of inertia, one component.


@theorem
def the_force_does_virial_work():
    """The sum of m x a is minus the sum of m_i m_j w_ij (x_i - x_j)^2. With w = 1/r^3 and
    the three components that sum is the potential magnitude U."""
    a1 = _m2 * _w12 * (_x2 - _x1) + _m3 * _w13 * (_x3 - _x1)
    a2 = _m1 * _w12 * (_x1 - _x2) + _m3 * _w23 * (_x3 - _x2)
    a3 = _m1 * _w13 * (_x1 - _x3) + _m2 * _w23 * (_x2 - _x3)
    return show(
        _m1 * _x1 * a1 + _m2 * _x2 * a2 + _m3 * _x3 * a3
        == -(
            _m1 * _m2 * _w12 * (_x1 - _x2) ** 2
            + _m1 * _m3 * _w13 * (_x1 - _x3) ** 2
            + _m2 * _m3 * _w23 * (_x2 - _x3) ** 2
        )
    )


@theorem
def the_second_derivative_of_the_inertia():
    """I'' = 2 sum m v^2 + 2 sum m x a."""
    a1, a2, a3 = (unknown(n) for n in ("a1", "a2", "a3"))
    rates = [(_x1, _u1), (_x2, _u2), (_x3, _u3), (_u1, a1), (_u2, a2), (_u3, a3)]
    inertia = _m1 * _x1**2 + _m2 * _x2**2 + _m3 * _x3**2
    return show(
        change(change(inertia, rates), rates)
        == 2 * (_m1 * _u1**2 + _m2 * _u2**2 + _m3 * _u3**2)
        + 2 * (_m1 * _x1 * a1 + _m2 * _x2 * a2 + _m3 * _x3 * a3)
    )


@theorem
def the_inertia_is_a_sum_over_pairs():
    centre = (_m1 * _x1 + _m2 * _x2 + _m3 * _x3) / _M
    return show(
        _m1 * _x1**2 + _m2 * _x2**2 + _m3 * _x3**2 - _M * centre**2
        == (
            _m1 * _m2 * (_x1 - _x2) ** 2
            + _m1 * _m3 * (_x1 - _x3) ** 2
            + _m2 * _m3 * (_x2 - _x3) ** 2
        )
        / _M
    )


@theorem
def cauchy_adds_over_parts():
    """If d_i^2 <= a_i b_i for two parts then it holds for their sums. Used term by term it is
    Cauchy's inequality with any weights, so I'^2 <= 4 I (sum m v^2)."""
    a1, b1, a2, b2 = (unknown(n, above=0) for n in ("a1", "b1", "a2", "b2"))
    d1, d2 = unknown("d1"), unknown("d2")
    with given(d1**2 <= a1 * b1, d2**2 <= a2 * b2):
        cross = show(
            (2 * d1 * d2) ** 2 <= (a1 * b2 + a2 * b1) ** 2,
            using=[d1**2 * d2**2 <= a1 * b1 * a2 * b2, (a1 * b2 - a2 * b1) ** 2 >= 0],
        )
        middle = show(2 * d1 * d2 <= a1 * b2 + a2 * b1, using=[cross])
        return cross and middle and show((d1 + d2) ** 2 <= (a1 + a2) * (b1 + b2), using=[middle])


# The radial equation.


@theorem
def the_radial_equation():
    """R = |x|, so R' = x.u / R and R'' = (|u|^2 - R'^2)/R + x.a / R. With the Lagrange
    identity |u|^2 - R'^2 = |x cross u|^2 / R^2."""
    x, y, z, u, v, w = (unknown(n) for n in ("x", "y", "z", "u", "v", "w"))
    ax, ay, az = (unknown(n) for n in ("ax", "ay", "az"))
    R = unknown("R", above=0)
    speed = (x * u + y * v + z * w) / R
    rates = [(x, u), (y, v), (z, w), (u, ax), (v, ay), (w, az), (R, speed)]
    stays = show(change(R**2 - x**2 - y**2 - z**2, rates) == 0)
    return stays and show(
        change(speed, rates) == (u**2 + v**2 + w**2 - speed**2) / R + (x * ax + y * ay + z * az) / R
    )


# The Kepler pair in its plane: q = (x, y), u = (a, b), h = x b - y a, kappa the pull.

_x, _y, _a, _b = (unknown(n) for n in ("x", "y", "u_x", "u_y"))
_Tx, _Ty = unknown("T_x"), unknown("T_y")
_r, _kappa = unknown("r", above=0), unknown("kappa", above=0)
_h = _x * _b - _y * _a
_ex = _b * _h / _kappa - _x / _r
_ey = -_a * _h / _kappa - _y / _r


@theorem
def the_polar_equation():
    """q . ecc = h^2/kappa - r, so r = h^2 / (kappa (1 + ecc . q/r))."""
    with given(_r**2 == _x**2 + _y**2):
        return show(_x * _ex + _y * _ey == _h**2 / _kappa - _r)


@theorem
def the_energy_and_the_eccentricity():
    """-2 energy = kappa^2 (1 - |ecc|^2) / h^2."""
    energy = (_a**2 + _b**2) / 2 - _kappa / _r
    with given(_r**2 == _x**2 + _y**2):
        return show(_ex**2 + _ey**2 == 1 + 2 * energy * _h**2 / _kappa**2)


@theorem
def how_the_forced_pair_changes():
    """With q'' = -kappa q / r^3 + T: h' = q x T, and ecc' = (T x h + u x (q x T)) / kappa."""
    rates = [
        (_x, _a),
        (_y, _b),
        (_a, -_kappa * _x / _r**3 + _Tx),
        (_b, -_kappa * _y / _r**3 + _Ty),
        (_r, (_x * _a + _y * _b) / _r),
    ]
    turn = _x * _Ty - _y * _Tx
    with given(_r**2 == _x**2 + _y**2):
        spin = show(change(_h, rates) == turn)
        first = show(change(_ex, rates) == (_Ty * _h + _b * turn) / _kappa)
        second = show(change(_ey, rates) == (-_Tx * _h - _a * turn) / _kappa)
        return spin and first and second


@theorem
def the_angle_with_uniform_rate():
    """phi' = h / r^2 and s = sqrt(1 - |ecc|^2). F phi' = kappa^2 s^3 / h^3, which is
    (-2 energy)^(3/2) / kappa. c is ecc . q / r."""
    h, c, s = unknown("h", above=0), unknown("c"), unknown("s", above=0)
    with given(1 + c > 0):
        r = h**2 / (_kappa * (1 + c))
        return show(s**3 / (1 + c) ** 2 * h / r**2 == _kappa**2 * s**3 / h**3)


# Changes of units in note 15.


@theorem
def the_dimensionless_bounds():
    """x = R/S and time in T = sqrt(S^3/K), so v' = R'' T^2 / S and T^2 = S^3/K."""
    R, S, K, a, n, m = (unknown(q, above=0) for q in ("R", "S", "K", "a", "n", "m3"))
    T, root = unknown("T", above=0), unknown("sqrt K S", above=0)
    with given(T**2 == S**3 / K, root**2 == K * S, T * root == S**2):
        x = R / S
        low = show(-2 / x**2 == -2 * K / R**2 * T**2 / S)
        high = show(-1 / (2 * x**2) == -K / (2 * R**2) * T**2 / S)
        Q = n * m * a**2 / (S * root)
        pull = 7 / 3 * n * m * a**2 / R**3
        torque = show(pull * T / Q == 7 / (3 * x**3), using=[T * root == S**2])
        taylor = show(3 * K * a**2 / R**4 * T**2 / S == 3 * (a / S) ** 2 / x**4)
        return low and high and torque and taylor


@theorem
def the_clock_chain_rule():
    """u = sqrt(x) and x' = v give u' = v/(2u), and (u^3)' = 3 u v / 2."""
    u, v = unknown("sqrt x", above=0), unknown("v")
    rates = [(u, v / (2 * u))]
    return show(change(u**2, rates) == v) and show(change(u**3, rates) == 3 * u * v / 2)


# The factor F = s^3 / (1 + c.j)^2 of note 16 section 7, with s = sqrt(1 - |c|^2). Its
# derivatives in c are -3 s c / (1+c.j)^2 - 2 s^3 j / (1+c.j)^3, and one more of the same.
# Here e = |c|, x = c.j, and each term is bounded by its norm.


@theorem
def the_angle_factor_stays_near_one():
    e, x, s = unknown("|c|"), unknown("c dot j"), unknown("s")
    with given(e >= 0, e <= 1 / 100, x >= -e, x <= e, s >= 0, s**2 == 1 - e**2):
        low = show(s >= 9999 / 10000, using=[s**2 >= (9999 / 10000) ** 2])
        high = show(s <= 1, using=[s**2 <= 1])
        small = show(s**3 >= (9999 / 10000) ** 3, using=[low])
        large = show(s**3 <= 1, using=[high])
        return (
            low
            and high
            and show(s**3 / (1 + x) ** 2 >= 9 / 10, using=[small, (1 + x) ** 2 <= (101 / 100) ** 2])
            and show(s**3 / (1 + x) ** 2 <= 11 / 10, using=[large, (1 + x) ** 2 >= (99 / 100) ** 2])
        )


@theorem
def the_derivatives_of_the_angle_factor():
    """The numerator has size at most 1, gradient 3/100, second derivative 301/100. The
    reciprocal square has size 0.99^-2 and derivatives 2 * 0.99^-3 and 6 * 0.99^-4. So F has
    derivatives at most 3 and 10, and over one period, with pi < 22/7, at most 21 and 70."""
    low = 99 / 100
    return (
        3 / 100 / low**2 + 2 / low**3 <= 3
        and 301 / 100 / low**2 + 2 * 3 / 100 * 2 / low**3 + 6 / low**4 <= 10
        and 2 * 22 / 7 * 3 <= 21
        and 2 * 22 / 7 * 10 <= 70
    )
