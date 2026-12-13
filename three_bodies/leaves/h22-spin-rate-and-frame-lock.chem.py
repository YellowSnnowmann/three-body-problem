"""Exact checks for H22: spin rate and frame lock (leaf h22).

Joins by reading (nothing here checks them): the circular quadrupole potential
and the outer force F_o = grad(Psi_bar)/rho; the normal form (1) of note 183;
the O(p^2) relative scale bounds; the in-plane l f projection with relative
error O(c^2); dc/dtheta = O(p^3). This file checks only the algebra of
h22-spin-rate-and-frame-lock.md sections 2, 4 and 5, with the outer frame
m = e3, f = e1, g = e2, N = (x, y, 0), A = (X, Y, 0), K = H = nu = a = 1.
It proves no dynamics.
"""

from fractions import Fraction

from chemlean import *

x, y, X, Y = (unknown(n) for n in ("x", "y", "X", "Y"))
W = 1 + X * x + Y * y


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def moment(a, b):
    if a % 2 or b % 2:
        return 0
    d = lambda n: 1 if n <= 0 else n * d(n - 2)
    return Fraction(d(a - 1) * d(b - 1), d(a + b))


def circle_mean(poly):
    """poly: {(a, b): coeff}, the mean of the sum coeff x^a y^b on the circle."""
    return sum(c * moment(a, b) for (a, b), c in poly.items())


def apsidal_rate(L2):
    """W * dA/dchi times W^2, for the field with l^2 = L2 (L2 may be an unknown)."""
    """
    Rate from A' = [F x h + V x (Y x F)]/K.

    F_o = (W^4/4) [(15 L2 x^2 - 3) N - 6 L2 x f], L2 = l^2, Y = N/W,
    V = m x (A + N). At L2 = 1 the in-plane rate is (W^2 T2 + 6 W x y (X+x))/4
    and (-W^2 T1 + 6 W x y (Y+y))/4, times W^2, with T1 = (15x^2-9)x,
    T2 = (15x^2-3)y.
    """
    m = (0, 0, 1)
    N = (x, y, 0)
    Fo = tuple(
        W**4 / 4 * ((15 * L2 * x**2 - 3) * N[i] - 6 * L2 * x * (1, 0, 0)[i]) for i in range(3)
    )
    # Y x F = (1/W) N x F, so W * (V x (Y x F)) = V x (N x F).
    A = (X, Y, 0)
    V = cross(m, tuple(A[i] + N[i] for i in range(3)))
    NxF = cross(N, Fo)
    first = cross(Fo, m)
    second = cross(V, NxF)
    # W * A' = W * (F x h) + V x (N x F)
    rate = tuple(W * first[i] + second[i] for i in range(3))
    return rate


def stated_rates():
    T1 = (15 * x**2 - 9) * x
    T2 = (15 * x**2 - 3) * y
    F = (W**2 * T2 + 6 * W * x * y * (X + x)) / 4
    G = (-(W**2) * T1 + 6 * W * x * y * (Y + y)) / 4
    return F, G


@theorem
def the_in_plane_apsidal_rate_is_the_stated_polynomial():
    """At l^2 = 1 the rate is W^3 times (F_I, G_I) and has no vertical part."""
    rate = apsidal_rate(1)
    F, G = stated_rates()
    return show(rate[0] == W**3 * F) and show(rate[1] == W**3 * G) and show(rate[2] == 0)


@theorem
def the_apsidal_rate_is_linear_in_l_squared_and_stays_in_plane():
    """rate(l^2) = rate(1) + (l^2 - 1) (rate(1) - rate(0)): the c-dependence is c^2."""
    L2 = unknown("L2")
    r0, r1, rl = apsidal_rate(0), apsidal_rate(1), apsidal_rate(L2)
    return all(show(rl[i] == r1[i] + (L2 - 1) * (r1[i] - r0[i])) for i in range(3)) and show(
        rl[2] == 0
    )


def poly_add(p, q):
    r = dict(p)
    for k, c in q.items():
        r[k] = r.get(k, 0) + c
    return r


def poly_mul(p, q):
    r = {}
    for (a, b), c in p.items():
        for (e, f), d in q.items():
            r[(a + e, b + f)] = r.get((a + e, b + f), 0) + c * d
    return r


def poly_scale(p, s):
    return {k: c * s for k, c in p.items()}


px, py, one = {(1, 0): 1}, {(0, 1): 1}, {(0, 0): 1}
pW = poly_add(one, poly_add(poly_scale(px, X), poly_scale(py, Y)))
pO0 = poly_scale(poly_mul(pW, poly_mul(px, px)), Fraction(-3, 4))
pT1 = poly_mul(poly_add(poly_scale(poly_mul(px, px), 15), poly_scale(one, -9)), px)
pT2 = poly_mul(poly_add(poly_scale(poly_mul(px, px), 15), poly_scale(one, -3)), py)
pxy = poly_mul(px, py)
pF = poly_add(
    poly_scale(
        poly_add(
            poly_mul(poly_mul(pW, pW), pT2),
            poly_scale(poly_mul(poly_mul(pW, pxy), poly_add(poly_scale(one, X), px)), 6),
        ),
        Fraction(1, 4),
    ),
    poly_scale(pO0, 0),
)
pG = poly_add(
    poly_scale(
        poly_add(
            poly_scale(poly_mul(poly_mul(pW, pW), pT1), -1),
            poly_scale(poly_mul(poly_mul(pW, pxy), poly_add(poly_scale(one, Y), py)), 6),
        ),
        Fraction(1, 4),
    ),
    poly_scale(pO0, 0),
)


@theorem
def the_frame_rate_has_circle_mean_one_half_of_minus_three_nu_over_four():
    """mean(W x^2) = 1/2, so mean(O0) = -3/8, for every X, Y."""
    return show(circle_mean(poly_mul(pW, poly_mul(px, px))) == Fraction(1, 2))


@theorem
def the_frozen_apsidal_rate_in_the_locked_frame_has_zero_mean():
    """mean(F_I + O0 Y) = 0 and mean(G_I - O0 X) = 0 for every X, Y.

    This is the statement that the outer pericentre turns at the same rate as
    the frame, to leading order, for every outer eccentricity vector.
    """
    f = poly_add(pF, poly_scale(pO0, Y))
    g = poly_add(pG, poly_scale(pO0, -X))
    return show(circle_mean(f) == 0) and show(circle_mean(g) == 0)


@theorem
def the_frame_rate_alone_does_not_vanish():
    """Without the frame term the means are not zero: F_I has mean -O0-mean * Y.

    mean(F_I) = (3/8) Y and mean(G_I) = -(3/8) X, so the in-plane rate in an
    inertial frame is a rotation at 3/8 (times nu p^4 per radian).
    """
    return show(circle_mean(pF) == Fraction(3, 8) * Y) and show(circle_mean(pG) == -Fraction(3, 8) * X)


@theorem
def the_constants_of_the_rotation_agree():
    """2 a0 sigma = 3 nu / 4 with a0 = 3 gamma/(4 s), sigma = nu s/(2 gamma), s = sqrt K."""
    g, n, s = unknown("g"), unknown("n"), unknown("s")
    with given(g > 0, n > 0, s > 0):
        a0 = 3 * g / (4 * s)
        sigma = n * s / (2 * g)
        return show(2 * a0 * sigma == 3 * n / 4)


@theorem
def the_spin_rate_prefactor_is_two_a0():
    """3 gamma K W / (2 H^3) with H = s/p gives 2 a0 p^3 W: 3g/(2 s) = 2 a0."""
    g, s = unknown("g"), unknown("s")
    with given(g > 0, s > 0):
        return show(3 * g / (2 * s) == 2 * (3 * g / (4 * s)))


@theorem
def the_frame_components_of_k_cross_N():
    """k = c m + l f, N = x f + y g, c^2 + l^2 = 1: k.N = l x, m.(kxN) = l y,
    g.(kxN) = c x, f.(kxN) = -c y."""
    c, l = unknown("c"), unknown("l")
    k = (l, 0, c)  # components along f, g, m
    N = (x, y, 0)
    kN = cross(k, N)
    return (
        show(k[0] * N[0] + k[1] * N[1] == l * x)
        and show(kN[2] == l * y)
        and show(kN[1] == c * x)
        and show(kN[0] == -c * y)
    )


@theorem
def the_lock_lemma_given_its_order_estimates():
    """D0 phi = p^2 v + O(p^3): the algebra above plus the order estimates by hand."""
    return (
        the_in_plane_apsidal_rate_is_the_stated_polynomial()
        and the_apsidal_rate_is_linear_in_l_squared_and_stays_in_plane()
        and the_frozen_apsidal_rate_in_the_locked_frame_has_zero_mean()
        and the_constants_of_the_rotation_agree()
        and sorry("J1: the normal form (1) of note 183 section 1 (H21), taken as given")
        and sorry("J2: relative O(p^2) scale errors: a^2, (pH/sqrt K)^4, 1/(p^2 Q), using c = O(p)")
        and sorry("J3: quadrupole mean over the inner orbit; octupole and eccentricity b cost relative p^4")
        and sorry("J4: freezing X, Y, c, Q over one circuit costs O(p^6) in the circuit increment of phi")
        and sorry("J5: v bounded, that is c = sigma p + O(p^2), is a hypothesis of the band, not shown here")
    )
