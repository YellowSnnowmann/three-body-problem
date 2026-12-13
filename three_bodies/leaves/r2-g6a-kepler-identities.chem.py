"""Kepler identities for leaf r2-g6a-kepler-identities (serves G6a-note89).

Setup, axis units mu=1: q'' = -q/r^3 + T, u = q', r = |q| > 0, w = 1/r.
The unknowns are the components of q, u, T and r, w with the two given
facts r*w == 1 and r*r == q.q (and r > 0). Every identity is polynomial,
so nothing divides by e, by |s| or by rho: e = 0, s = 0 and rho <= 0 are
covered with no case split.

Joins by reading, not checked here (also listed in the markdown):
 J1 the derivative rules are written out by hand: r' = y w, w' = -w^3 y,
    u' = -w^3 q + T, and the product rule for cross and dot products;
    the program checks the polynomial identity that results;
 J2 the time change d tau = dt/r turns d/dt into r*d/dt (chain rule);
 J3 k solves k'' + k = 1 with k(0) = r0, k'(0) = y0 (one line of calculus),
    and e0 = |b0| is the nonnegative root of the checked square;
 J5 the scalar steps named in their docstrings are composed with the vector
    theorems they cite by substitution of equal quantities;
 J6 S = |s|^2 >= 0 (sum of squares) is used as a given in the last theorem;
 J4 c = cos tau, s = sin tau satisfy c^2 + s^2 = 1.
"""

from chemlean import *


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(c, a):
    return tuple(c * x for x in a)


def same(a, b):
    return show(a[0] == b[0]) and show(a[1] == b[1]) and show(a[2] == b[2])


def vec(n):
    return tuple(unknown(f"{n}{i}") for i in (1, 2, 3))


def lagrange_triple(a, b, c):
    """a x (b x c) = b (a.c) - c (a.b), as three components."""
    return sub(mul(dot(a, c), b), mul(dot(a, b), c))


def point(q, u, r, w, qv, uv):
    """A concrete case, so that a hypothesis list is seen to be consistent."""
    return (
        [q[i] == qv[i] for i in range(3)]
        + [u[i] == uv[i] for i in range(3)]
        + [r == 1, w == 1]
    )


CIRC_Q, CIRC_U, RAD_U = (1, 0, 0), (0, 1, 0), (1, 0, 0)


@theorem
def lagrange_identity_for_s():
    """|s|^2 = r^2 |u|^2 - y^2, with y = q.u."""
    q, u, r = vec("q"), vec("u"), unknown("r")
    s = cross(q, u)
    with given(r > 0, r * r == dot(q, q)):
        return show(dot(s, s) == r * r * dot(u, u) - dot(q, u) ** 2)


@theorem
def b_in_closed_form():
    """b = u x s - w q equals (|u|^2 - w) q - y u (vector triple product)."""
    q, u, w = vec("q"), vec("u"), unknown("w")
    s = cross(q, u)
    b = sub(cross(u, s), mul(w, q))
    closed = sub(mul(dot(u, u) - w, q), mul(dot(q, u), u))
    return same(b, closed)


@theorem
def i_e_squared_is_one_minus_rho_s_squared():
    """(i): |b|^2 = 1 - rho |s|^2 with rho = 2w - |u|^2. No division by e or |s|."""
    q, u = vec("q"), vec("u")
    r, w = unknown("r"), unknown("w")
    s = cross(q, u)
    b = sub(cross(u, s), mul(w, q))
    rho = 2 * w - dot(u, u)
    with given(r > 0, r * w == 1, r * r == dot(q, q)):
        return show(dot(b, b) == 1 - rho * dot(s, s))


@theorem
def i_energy_is_minus_rho_over_two():
    """eps = |u|^2/2 - w = -rho/2 by definition of rho."""
    u, w = vec("u"), unknown("w")
    rho = 2 * w - dot(u, u)
    return show(dot(u, u) / 2 - w == -rho / 2)


@theorem
def i_semi_major_axis_form():
    """From (i): e^2 = 1 - rho S and a rho = 1 give a (1 - e^2) = S, S = |s|^2.

    Scalar step; the composition with the theorem above is by reading.
    """
    e2, S, rho, a = (unknown(n) for n in ("e2", "S", "rho", "a"))
    with given(e2 == 1 - rho * S, a * rho == 1):
        return show(a * (1 - e2) == S)


# (ii) derivatives. With u' = -w^3 q + T and w' = -w^3 y (join J1).


@theorem
def ii_rho_prime():
    """rho' = -2 u.T."""
    q, u, T = vec("q"), vec("u"), vec("T")
    w = unknown("w")
    y = dot(q, u)
    du = add(mul(-(w**3), q), T)
    dw = -(w**3) * y
    drho = 2 * dw - 2 * dot(u, du)
    return show(drho == -2 * dot(u, T))


@theorem
def ii_s_prime():
    """s' = u x u + q x u' = q x T."""
    q, u, T = vec("q"), vec("u"), vec("T")
    w = unknown("w")
    du = add(mul(-(w**3), q), T)
    ds = add(cross(u, u), cross(q, du))
    return same(ds, cross(q, T))


@theorem
def ii_b_prime():
    """b' = T x s + u x (q x T)."""
    q, u, T = vec("q"), vec("u"), vec("T")
    r, w = unknown("r"), unknown("w")
    y = dot(q, u)
    s = cross(q, u)
    du = add(mul(-(w**3), q), T)
    dw = -(w**3) * y
    ds = cross(q, T)
    # b = u x s - w q, so b' = u' x s + u x s' - w' q - w u
    db = sub(
        sub(add(cross(du, s), cross(u, ds)), mul(dw, q)),
        mul(w, u),
    )
    want = add(cross(T, s), cross(u, cross(q, T)))
    with given(r > 0, r * w == 1, r * r == dot(q, q)):
        return same(db, want)


@theorem
def iii_r_prime_and_y_prime():
    """r' = y w, and y' = (1 - rho r) w + B with B = q.T."""
    q, u, T = vec("q"), vec("u"), vec("T")
    r, w = unknown("r"), unknown("w")
    rho = 2 * w - dot(u, u)
    du = add(mul(-(w**3), q), T)
    # r' from r^2 = q.q: 2 r r' = 2 q.u, so r r' = y; with r w = 1, r' = y w.
    # Here we check y' directly: y' = |u|^2 + q.u'.
    dy = dot(u, u) + dot(q, du)
    with given(r > 0, r * w == 1, r * r == dot(q, q)):
        return show(dy == (1 - rho * r) * w + dot(q, T))


@theorem
def iii_r_prime_from_r_squared():
    """2 r r' = 2 y, and r w = 1, so r' = y w (r' written as unknown rp)."""
    q, u = vec("q"), vec("u")
    r, w, rp = unknown("r"), unknown("w"), unknown("rp")
    ex = [q[0] == 1, q[1] == 0, q[2] == 0, u[0] == 1, u[1] == 0, u[2] == 0]
    with given(
        r > 0,
        r * w == 1,
        r * r == dot(q, q),
        r * rp == dot(q, u),
        example=ex + [r == 1, w == 1, rp == 1],
    ):
        return show(rp == dot(q, u) * w)


@theorem
def iii_time_change_second_order():
    """dr/dtau = r r' = y; d2r/dtau2 + r = 1 + f, f = (1-rho) r + r B."""
    q, u, T = vec("q"), vec("u"), vec("T")
    r, w = unknown("r"), unknown("w")
    rho = 2 * w - dot(u, u)
    B = dot(q, T)
    y = dot(q, u)
    du = add(mul(-(w**3), q), T)
    dy = dot(u, u) + dot(q, du)  # y' as above
    f = (1 - rho) * r + r * B
    with given(r > 0, r * w == 1, r * r == dot(q, q)):
        first = show(r * (y * w) == y)  # r r' = y
        second = show(r * dy + r == 1 + f)  # (d/dtau) y = r y'
        return first and second


# The clock identity when rho = 1 at tau = 0.


@theorem
def amplitude_equals_e0_squared():
    """rho = 1: (r-1)^2 + y^2 = 1 - S and e^2 = 1 - rho S give (r-1)^2 + y^2 = e^2.

    Scalar step. The two inputs are the theorems i_e_squared_is_one_minus_rho_s_squared
    and amplitude_equals_e0_squared_direct; composing them is by reading (J5).
    """
    e2, S, rho, r, y = (unknown(n) for n in ("e2", "S", "rho", "r", "y"))
    with given(e2 == 1 - rho * S, rho == 1, (r - 1) ** 2 + y**2 == 1 - S):
        return show((r - 1) ** 2 + y**2 == e2)


@theorem
def amplitude_equals_e0_squared_direct():
    """Same, without |b|: (r-1)^2 + y^2 = 1 - |s|^2 when |u|^2 = 2/r - 1."""
    q, u = vec("q"), vec("u")
    r, w = unknown("r"), unknown("w")
    y = dot(q, u)
    s = cross(q, u)
    with given(r > 0, r * w == 1, r * r == dot(q, q), 2 * w - dot(u, u) == 1, example=point(q, u, r, w, CIRC_Q, CIRC_U)):
        return show((r - 1) ** 2 + y**2 == 1 - dot(s, s))


@theorem
def circle_case_e_zero():
    """e0 = 0, rho = 1: (r-1)^2 + y^2 = e^2 = 0 forces r = 1 and y = 0, so k = 1.

    Scalar step; the input is amplitude_equals_e0_squared (J5).
    """
    e2, r, y = (unknown(n) for n in ("e2", "r", "y"))
    with given(e2 == 0, (r - 1) ** 2 + y**2 == e2):
        return show(r == 1) and show(y == 0)


@theorem
def radial_case_s_zero():
    """s = 0, rho = 1: (r-1)^2 + y^2 = 1 = e0^2 (e0 = 1, radial motion)."""
    q, u = vec("q"), vec("u")
    r, w = unknown("r"), unknown("w")
    y = dot(q, u)
    s = cross(q, u)
    with given(
        r > 0,
        r * w == 1,
        r * r == dot(q, q),
        2 * w - dot(u, u) == 1,
        dot(s, s) == 0,
        example=point(q, u, r, w, CIRC_Q, RAD_U),
    ):
        return show((r - 1) ** 2 + y**2 == 1)


@theorem
def k_is_nonnegative_when_e0_at_most_one():
    """A^2 + B^2 <= 1 and c^2 + s^2 = 1 give 1 + A c + B s >= 0.

    2 (1 + A c + B s) = (A+c)^2 + (B+s)^2 + 1 - (A^2 + B^2).
    """
    A, B, c, s = (unknown(n) for n in ("A", "B", "c", "s"))
    with given(A**2 + B**2 <= 1, c**2 + s**2 == 1):
        return show(2 * (1 + A * c + B * s) == (A + c) ** 2 + (B + s) ** 2 + 1 - (A**2 + B**2)) and show(
            1 + A * c + B * s >= 0
        )


@theorem
def e0_at_most_one_when_rho_is_one():
    """rho = 1 gives e^2 = 1 - |s|^2 <= 1, so the hypothesis e0 <= 1 is automatic."""
    e2, S, rho = (unknown(n) for n in ("e2", "S", "rho"))
    with given(e2 == 1 - rho * S, rho == 1, S >= 0):
        return show(e2 <= 1)
