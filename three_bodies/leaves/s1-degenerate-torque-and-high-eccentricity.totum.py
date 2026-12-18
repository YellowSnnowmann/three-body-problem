"""Lemma s1-degenerate-torque-and-high-eccentricity: what order the grazing band lives at.

Joined by reading (no program checks these; see the .md file, section 0):
- note 87's quartic B(w) and its error band 10^8 S^-5/2, and the integrals dt/R^2 = dw/Lambda,
  1/R = P(w) + O(S^-2), N = N0 + w D + O(1/S): read in note 87 sections 1 to 4;
- that the octupole tide weight is kappa_3 = -lambda times a degree-3 gradient, from note 105 and
  leaf m1o-equal-mass-octupole-vanishing (the offset weights kappa_l are re-derived here);
- that the inner pair's own force is central, so only the tide twists the spin;
- that the mean over a Kepler orbit and the integral over the trip can be exchanged up to the
  remainders of note 87 (not redone).

What is shown: exact polynomial integrals that fix the powers of S of three contributions, the
parity of the offset weights under a swap of the two inner masses, an exact polar example, and
(2026-12-17) that J0 falls strictly in d on [0, a], from J0(0) = |s0|^2 > 0 through J0(p) = 0 to
J0(a) = -kappa a e0^2. Everything else is a named sorry at the end.
"""

from fractions import Fraction as Q

from totum import *


def integrate(coeffs, lo, hi):
    """Exact integral of sum coeffs[k] z^k over [lo, hi]."""
    return sum(Q(c) * (Q(hi) ** (k + 1) - Q(lo) ** (k + 1)) / (k + 1) for k, c in enumerate(coeffs))


def polymul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += Q(a) * Q(b)
    return r


def pz(a):
    """P(v0 z) * S as a polynomial in z, with a = v0^2 S:  1 - a z + a z^2 / 2."""
    return [Q(1), -Q(a), Q(a) / 2]


@theorem
def the_octupole_integral_is_of_order_S_to_the_minus_five_halves_and_never_changes_sign():
    """int_0^W P(w)^2 dw = x S^(-5/2) g(a), g = 2 - 4a/3 + 4a^2/15, W = 2 v0, a = v0^2 S = x^2.

    The octupole torque is a relative factor lambda r/R times the quadrupole torque, so it
    integrates against dt/R^4 = dw/(R^2 Lambda), which is P(w)^2 dw to leading order. This
    theorem checks the exact integral for the return window and that g has no real root.
    """
    ok = all(
        integrate(polymul(pz(a), pz(a)), 0, 2) == 2 - Q(4, 3) * a + Q(4, 15) * a * a
        for a in [Q(0), Q(1, 3), Q(1), Q(3, 2), Q(2), Q(3), Q(4)]
    )
    discriminant = Q(4, 3) ** 2 - 4 * 2 * Q(4, 15)
    return ok and discriminant < 0


@theorem
def the_first_quadrupole_integral_vanishes_at_a_three_over_two_of_the_window_only_for_escape():
    """int_0^2 (1 - a z + a z^2/2) dz = 2 - 2a/3, the F coefficient: order x S^(-3/2).

    It is positive on the return range a < 2 and has its root at a = 3, in the escape range.
    """
    ok = all(integrate(pz(a), 0, 2) == 2 - Q(2, 3) * a for a in [Q(0), Q(1), Q(2), Q(3)])
    return ok and 2 - Q(2, 3) * 3 == 0 and all(2 - Q(2, 3) * a > 0 for a in [Q(0), Q(1), Q(19, 10)])


@theorem
def the_second_order_quadrupole_integral_is_of_order_S_to_the_minus_five_halves():
    """int_0^2 (1 - a z + a z^2/2) z^2 dz = 8/3 - 4a/5. With w = v0 z the term
    int P(w) w^2 dw equals v0^3 S^-1 times this, which is x^3 S^(-5/2) (8/3 - 4a/5).

    So the O(w^2) bending of the outer direction N feeds the averaged torque at the same power
    of S as the octupole term and as the band of note 87.
    """
    ok = all(integrate(polymul(pz(a), [0, 0, 1]), 0, 2) == Q(8, 3) - Q(4, 5) * a for a in [Q(0), Q(1), Q(3, 2), Q(2)])
    return ok and all(Q(8, 3) - Q(4, 5) * a > 0 for a in [Q(0), Q(1), Q(2)])


def kappa(alpha, ell):
    """Offset weight beta^(l-1) - (-alpha)^(l-1) with beta = 1 - alpha (leaf m1o, section 2)."""
    beta = 1 - alpha
    return beta ** (ell - 1) - (-alpha) ** (ell - 1)


@theorem
def a_swap_of_the_two_inner_masses_flips_every_odd_multipole_and_keeps_every_even_one():
    """Swapping m1 and m2 at the same relative vector q sends alpha to 1 - alpha.

    Then kappa_l goes to -kappa_l for odd l and is unchanged for even l (l = 2 .. 13, several
    alpha). The quadrupole and the hexadecapole weights depend on the masses only through
    nu = alpha beta, and the octupole weight -lambda changes sign. The quartic B of note 87
    depends on the masses only through kappa = G(m1+m2) and mu, which a swap does not change.
    """
    alphas = [Q(1, 2), Q(1, 3), Q(1, 4), Q(2, 5), Q(1, 10), Q(3, 7)]
    ok = True
    for al in alphas:
        for ell in range(2, 14):
            k, ks = kappa(al, ell), kappa(1 - al, ell)
            ok = ok and (ks == -k if ell % 2 == 1 else ks == k)
    return ok and all(kappa(Q(1, 2), ell) == 0 for ell in (3, 5, 7, 9, 11, 13)) and kappa(Q(1, 3), 3) != 0


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


@theorem
def a_polar_equal_mass_launch_has_zero_first_order_quadrupole_terms_and_a_nonzero_second_order_one():
    """N0 along the inner spin s0, h0 = (1, 1, 0) horizontal, axes i = x, j = s x i = y.

    Then X = N0.i = 0 and Y1 = N0.j = 0, so F = X Y1 = 0 and F1 = (D.i) Y1 + X (D.j) = 0
    exactly, while (D.i)(D.j) with D = h0 x N0 is -1, not zero. Here (N.i)(N.j) at w is
    w^2 (D.i)(D.j) + O(w^3), so the averaged quadrupole integrand first acts at w^2, which is
    S^-1, and integrates to order S^(-5/2) by the theorem above. For equal masses
    kappa_3 = 0 and the next term is the hexadecapole at S^(-7/2), so nothing of the
    octupole is left to decide it. This example is the quadrupole-only picture. Whether the other
    averaging remainders of note 87 vanish here is not shown.
    """
    n0 = [Q(0), Q(0), Q(1)]
    s_hat = n0
    i = [Q(1), Q(0), Q(0)]
    j = cross(s_hat, i)
    h0 = [Q(1), Q(1), Q(0)]
    d = cross(h0, n0)
    x, y1 = dot(n0, i), dot(n0, j)
    f, f1 = x * y1, dot(d, i) * y1 + x * dot(d, j)
    return j == [0, 1, 0] and d == [1, -1, 0] and f == 0 and f1 == 0 and dot(d, i) * dot(d, j) == -1 and dot(h0, n0) == 0


_kap, _p, _a = unknown("kappa", above=0), unknown("p", above=0), unknown("a", above=0)
_d1, _d2 = unknown("d1"), unknown("d2")


def _launch_margin(d):
    """J0 at the floor d: kappa (p - d)(2 - (p + d)/a) = |s0|^2 - kappa d (2 - d/a)."""
    return _kap * (_p - d) * (2 - (_p + d) / _a)


@theorem
def J0_falls_strictly_as_the_floor_rises():
    """For 0 <= d1 < d2 <= a: J0(d1) - J0(d2) = kappa (d2 - d1)(2 - (d1 + d2)/a) > 0. So J0 falls
    strictly in d on [0, a]. Its values: J0(0) = kappa p (2 - p/a) = |s0|^2 > 0 for p < 2a,
    J0(p) = 0, and J0(a) = -kappa (a - p)^2/a = -kappa a e0^2 <= 0, with p = a (1 - e0)."""
    with given(_d1 >= 0, _d1 < _d2, _d2 <= _a):
        gap = _launch_margin(_d1) - _launch_margin(_d2)
        falls = show(gap == _kap * (_d2 - _d1) * (2 - (_d1 + _d2) / _a)) and show(gap > 0)
    ends = show(_launch_margin(_p) == 0) and show(_launch_margin(_a) == -_kap * (_a - _p) ** 2 / _a)
    with given(_p < 2 * _a):
        start = show(_launch_margin(0) == _kap * _p * (2 - _p / _a)) and show(_launch_margin(0) > 0)
    return falls and ends and start


@theorem
def the_band_cannot_be_closed_by_any_finite_order_of_the_same_expansion():
    """If B_k is an order-k polynomial with remainder C_k S^(-(k+1)/2) uniformly, the test
    |min B_k| > C_k S^(-(k+1)/2) leaves the set |min B_k| <= C_k S^(-(k+1)/2), which is not
    empty for any k: min B_k is continuous in d (it is J0 plus a d-independent integral, and J0
    is continuous and strictly monotone in d through p > d), so every k has a d with min B_k = 0.

    The arithmetic shown: J = kappa (p - d)(2 - (p + d)/a) has dJ/dd = -2 kappa (1 - d/a) < 0
    for d < a (checked as an exact identity at samples), so J0 crosses zero once in d.

    Since 2026-12-17 the strict fall of J0 in d is shown for all data
    (J0_falls_strictly_as_the_floor_rises), from |s0|^2 > 0 at d = 0 to -kappa a e0^2 at d = a.
    Open: the continuity of min B_k in d, and a step that the argument above also needs and did
    not name: min B_k has to change sign on the admitted range of d before the intermediate value
    step gives a zero. With min B_k = J0 + c_k, c_k free of d, that holds when
    -|s0|^2 < c_k < kappa a e0^2 (the values above), so for S large if c_k = O(S^(-3/2)) and e0
    is bounded below; it can fail as e0 -> 0, where J0 >= 0 on [0, a]. (c_k is free of d only
    below order S^-3: the term kappa d^2 (1/a - 1/a0) of J depends on d.)
    """
    def j(kap, p, a, d):
        return kap * (p - d) * (2 - (p + d) / a)

    def dj(kap, p, a, d):
        return -2 * kap * (1 - d / a)

    ok = True
    for kap, p, a in [(Q(1, 2), Q(1, 2), Q(1)), (Q(3, 4), Q(9, 10), Q(1)), (Q(1, 3), Q(2, 5), Q(3, 2))]:
        for d in [Q(1, 10), Q(1, 3), Q(2, 5), Q(7, 10)]:
            h = Q(1, 10**9)
            # j is quadratic in d, so the central difference is exact
            ok = ok and (j(kap, p, a, d + h) - j(kap, p, a, d - h)) / (2 * h) == dj(kap, p, a, d)
    return (
        ok
        and J0_falls_strictly_as_the_floor_rises()
        and sorry(
            "continuity of min B_k in d, and that min B_k changes sign on the admitted range of d,"
            " as the intermediate value step needs (min B_k = J0 + c_k, c_k free of d below order"
            " S^-3); the strict fall of J0 in d is shown"
        )
    )


@theorem
def the_next_order_coefficient_of_J_at_S_to_the_minus_five_halves_with_a_remainder_of_order_S_to_the_minus_three():
    """J(w) = B(w) + S^(-5/2) B5(w) + O(S^-3), with B5 explicit in (kappa, lambda, q, u, N0, h0, x).

    B5 collects: the octupole term (odd in lambda), the w^2 bending of N, the O(S^-2) change of
    1/R, the quadrupole-sourced change of the outer path, and the averaging remainders. Not
    derived. This is the precise missing statement; it is note 87 redone one order further.
    """
    return sorry("redo note 87 sections 2 to 4 with all S^(-5/2) terms kept and remainder O(S^-3)")


@theorem
def the_equality_J_equals_zero_for_exact_rational_data_is_decided():
    """The tangential case min_t J = 0 for exact rational data.

    Not shown, and not shown false. B has algebraic coefficients, so min B = 0 is decidable, but
    min J = 0 is a statement about the true flow, and J differs from B by the terms above.
    """
    return sorry("a certificate for tangency of the true flow, or a proof it cannot be recognised by finite checks")
