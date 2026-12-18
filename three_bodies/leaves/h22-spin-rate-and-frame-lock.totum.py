"""Exact checks for H22: spin rate and frame lock (leaf h22).

Joins by reading (nothing here checks them): the circular quadrupole potential
and the outer force F_o = grad(Psi_bar)/rho; the normal form (1) of note 183;
the O(p^2) relative scale bounds; the in-plane l f projection with relative
error O(c^2); dc/dtheta = O(p^3). This file checks only the algebra of
h22-spin-rate-and-frame-lock.md sections 2, 4 and 5, with the outer frame
m = e3, f = e1, g = e2, N = (x, y, 0), A = (X, Y, 0), K = H = nu = a = 1.
It proves no dynamics.

J1, the normal form (1) of note 183 (H21), is not a sorry of its own since 2026-12-18:
`j1_the_normal_form_of_note_183_is_h21` calls the four theorems of the two H21 leaves, which
state it and rest on their named sorries (as leaf h16 calls them). Joined by reading: what J1
takes (md J1: the inner mean longitude is gone, I is fixed, L = s + rho h is kept exactly, and
the outer force is the gradient of the inner mean of Psi over rho up to relative p^6) is what
they state: below weight 12 the truncated normal form is -1/(2 I^2) + rho B - <Psi>, <Psi>
the inner mean of Psi (the order counts), it has no lambda, so I is its first integral (N1),
every generator keeps L (`the_total_spin_is_kept_exactly`), the remainder is O(p^n) with
derivatives (N2), and the outer equations of eps + rho B - Psi (note 95) for the pair
(Y, rho V) give the force grad <Psi>/rho up to weight 12. J3 and J5 are now theorems of their
own (`j3_...`, `j5_...`) with the same sorry texts, so that other leaves can call them.

J2, the O(p^2) relative scale bounds, is checked since 2026-12-17 for plain numbers
(`j2_the_scale_errors_are_relative_order_p_squared`), with explicit constants:
|a^2 - 1| <= 9 ci p^2, and |(pH/sqrt K)^4 - 1| <= 9 eta, |1/(p^2 Q) - 1| <= 10 eta with
eta = (2 cc m/(rho k) + m^2/(rho^2 k^2)) p^2, for p so small that ci p^2 <= 1/2 and eta <= 1/2.
Joined by reading: a = I^2 (I = sqrt a, note 183); k = sqrt K, ratio = p H/k and Q = H^2/K, so
p^2 Q = ratio^2; |L| = rho k/p (the definition of p) and |L|^2 = |s|^2 + 2 rho H c |s| + rho^2 H^2
from L = s + rho h with c = k.m (section 5); |c| <= cc p is J5 (c = O(p), a named sorry below);
|I - 1| <= ci p^2 is the band's I = 1 + O(p^2) (note 183 section 1, as in section 5; shown in
leaves h12 and h16); and |s| <= I <= 3/2 = m from |s|^2 = I^2 (1 - |b|^2).
"""

from fractions import Fraction

from totum import *

_h21_normal_form = use("h21-equivariant-normal-form")
_h21_return_map = use("h21-return-map-differentiated")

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
def the_outer_spin_ratio_is_one_up_to_order_p_squared():
    """ratio^2 + 2 e1 ratio + e2 = 1 with ratio > 0, e2 >= 0 and |e1| <= ae1 give
    |ratio - 1| <= 2 ae1 + e2, since (ratio - 1)(ratio + 1) = -2 e1 ratio - e2."""
    ratio, e1, e2, ae1 = unknown("ratio"), unknown("e1"), unknown("e2"), unknown("ae1")
    with given(
        ratio > 0,
        e2 >= 0,
        ae1 >= 0,
        e1 <= ae1,
        -e1 <= ae1,
        ratio**2 + 2 * e1 * ratio + e2 == 1,
        example=[ratio == 1, e1 == 0, e2 == 0, ae1 == 0],
    ):
        product = (ratio - 1) * (ratio + 1) == -2 * e1 * ratio - e2
        up = show(ratio - 1 <= 2 * ae1 + e2, using=[product])
        down = show(1 - ratio <= 2 * ae1 + e2, using=[product])
        return up and down


@theorem
def the_spin_identity_in_the_scaled_ratio():
    """rho^2 H^2 + 2 rho H c S + S^2 = rho^2 k^2/p^2 (|L|^2, with |L| = rho k/p) is
    ratio^2 + 2 e1 ratio + e2 = 1 for ratio = p H/k, e1 = p c S/(rho k) and
    e2 = p^2 S^2/(rho^2 k^2)."""
    rho, k, p, h, c, s = (unknown(n) for n in ("rho", "k", "p", "H", "c", "S"))
    with given(rho > 0, k > 0, p > 0):
        spin = rho**2 * h**2 + 2 * rho * h * c * s + s**2 == rho**2 * k**2 / p**2
        with given(spin, example=[rho == 1, k == 1, p == 1, h == 1, c == 0, s == 0]):
            ratio = p * h / k
            e1 = p * c * s / (rho * k)
            e2 = p**2 * s**2 / (rho**2 * k**2)
            return show(ratio**2 + 2 * e1 * ratio + e2 == 1)


@theorem
def the_small_terms_are_order_p_squared():
    """|c| <= cc p and 0 <= S <= m give |e1| <= cc m p^2/(rho k) and e2 <= m^2 p^2/(rho^2 k^2)."""
    rho, k, p, c, s, cc, m = (unknown(n) for n in ("rho", "k", "p", "c", "S", "cc", "m"))
    with given(rho > 0, k > 0, p > 0, cc >= 0, c <= cc * p, -c <= cc * p, s >= 0, s <= m):
        e1 = p * c * s / (rho * k)
        e2 = p**2 * s**2 / (rho**2 * k**2)
        top = cc * m * p**2 / (rho * k)
        return (
            show(e1 <= top, using=[c * s <= cc * p * m])
            and show(-e1 <= top, using=[-c * s <= cc * p * m])
            and show(e2 <= m**2 * p**2 / (rho**2 * k**2), using=[s**2 <= m**2])
        )


@theorem
def a_number_near_one_has_its_powers_near_one():
    """|z - 1| <= eta <= 1/2 gives |z^4 - 1| <= 9 eta and |1/z^2 - 1| <= 10 eta (z = I or ratio)."""
    z, eta = unknown("z"), unknown("eta")
    with given(z > 0, eta >= 0, eta <= exact("1/2"), z - 1 <= eta, 1 - z <= eta):
        four = z**4 - 1
        inv = 1 / z**2 - 1
        return (
            show(four <= 9 * eta)
            and show(-four <= 9 * eta)
            and show(inv <= 10 * eta)
            and show(-inv <= 10 * eta)
        )


@theorem
def j2_the_scale_errors_are_relative_order_p_squared():
    """J2: a^2 = I^4, (pH/sqrt K)^4 and 1/(p^2 Q) are 1 + O(p^2), using c = O(p).

    The four theorems above, at z = I with eta = ci p^2 and at z = ratio = p H/sqrt K with
    eta = (2 cc m/(rho k) + m^2/(rho^2 k^2)) p^2. The instantiation is read (top of the program)."""
    return (
        the_spin_identity_in_the_scaled_ratio()
        and the_outer_spin_ratio_is_one_up_to_order_p_squared()
        and the_small_terms_are_order_p_squared()
        and a_number_near_one_has_its_powers_near_one()
    )


@theorem
def j1_the_normal_form_of_note_183_is_h21():
    """J1: the normal form (1) of note 183 section 1 (H21). The four theorems of the two H21
    leaves, which rest on their named sorries; the reading is at the top of the program."""
    return (
        _h21_normal_form.h21_order_counts()
        and _h21_normal_form.the_total_spin_is_kept_exactly()
        and _h21_return_map.truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients()
        and _h21_return_map.remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables()
    )


@theorem
def j3_the_inner_mean_and_the_relative_p4_terms():
    """J3, a named sorry (a theorem of its own since 2026-12-18, same text)."""
    return sorry(
        "J3: quadrupole mean over the inner orbit; octupole and eccentricity b cost relative p^4"
    )


@theorem
def j5_c_is_sigma_p_up_to_order_p_squared():
    """J5, a named sorry (a theorem of its own since 2026-12-18, same text)."""
    return sorry(
        "J5: v bounded, that is c = sigma p + O(p^2), is a hypothesis of the band, not shown here"
    )


@theorem
def the_lock_lemma_given_its_order_estimates():
    """D0 phi = p^2 v + O(p^3): the algebra above plus the order estimates by hand."""
    return (
        the_in_plane_apsidal_rate_is_the_stated_polynomial()
        and the_apsidal_rate_is_linear_in_l_squared_and_stays_in_plane()
        and the_frozen_apsidal_rate_in_the_locked_frame_has_zero_mean()
        and the_constants_of_the_rotation_agree()
        and j1_the_normal_form_of_note_183_is_h21()
        and j2_the_scale_errors_are_relative_order_p_squared()
        and j3_the_inner_mean_and_the_relative_p4_terms()
        and sorry(
            "J4: freezing X, Y, c, Q over one circuit costs O(p^6) in the circuit increment of phi"
        )
        and j5_c_is_sigma_p_up_to_order_p_squared()
    )
