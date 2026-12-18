"""Scalar checks for H323: the traverse stays in a fixed neighborhood (leaf h323).

Joins by reading (no program checks them):
- J10, the sine step (`the_sine_inequality_is_by_hand`): every phi is k pi + e or k pi - e, with
  e = dist(phi, pi Z) in [0, pi/2] and k pi the nearest multiple of pi; k is 2 j or 2 j + 1
  for a whole j. So the four forms of `the_size_of_the_sine_near_a_multiple_of_pi` are every
  phi. The bound 3 < pi < 16/5 that the sine theorems are given is the one named sorry
  (`the_exact_pi_is_between_3_and_16_5`).
- Every item J1 to J9 at the top of h323-diagonal-neighborhood.md. In particular the uniform
  conclusions of H321, H322 and H331, the drift of t per section, the bound |b| <= 50 d p^2 of
  leaf h311, the frame definitions of note 183 sec 2, and the rate law for phi.
This file checks the real-number steps of sections 3 to 6 of the markdown file: the buffer
count, the angle comparison, the gap between the two neighborhoods, the size of u, the
quantifier order U, then d, then p, and the sine inequality sin(e) >= 2 e / pi on [0, pi/2]
with its form |sin phi| >= (2/pi) dist(phi, pi Z). It proves no dynamics.
"""

from totum import *


@theorem
def buffer_has_more_sections_than_any_window():
    """g = C p^7 per section, change D = d/2, window budget K/p^5 sections.

    If 2 K C p^2 <= D then D/(C p^7) >= 2 K/p^5: the buffer holds twice the longest window.
    Multiplied out (p > 0): 2 K C p^7 <= D p^5.
    """
    p, K, C, D = (unknown(n) for n in ("p", "K", "C", "D"))
    with given(p > 0, K > 0, C > 0, D > 0, 2 * K * C * p**2 <= D):
        return show(2 * K * C * p**7 <= D * p**5) and show(2 * K / p**5 <= D / (C * p**7))


@theorem
def step_count_from_total_change():
    """m steps of size at most g cover a change of at least D only if m g >= D, so m >= D/g."""
    m, g, D = (unknown(n) for n in ("m", "g", "D"))
    with given(g > 0, D > 0, m * g >= D):
        return show(m >= D / g)


@theorem
def sine_of_alignment_angle_bounds_sine_of_phi():
    """cos(phi) = cos(alpha)/l with 0 < l <= 1 and l = sqrt(1-c^2): sin^2 phi <= sin^2 alpha.

    Write y = cos(phi), x = cos(alpha) = y l. Then x^2 = y^2 l^2 <= y^2.
    """
    y, l = unknown("y"), unknown("l")
    with given(0 < l, l <= 1):
        x = y * l
        return show(x * x <= y * y) and show(1 - y * y <= 1 - x * x)


@theorem
def norm_of_u_is_norm_of_b_over_p_squared():
    """b = p^2 (u1 i + u2 g), i and g orthonormal: |b|^2 = p^4 (u1^2 + u2^2)."""
    u1, u2, p = unknown("u1"), unknown("u2"), unknown("p")
    with given(p > 0):
        bi, bg = p**2 * u1, p**2 * u2
        return show(bi * bi + bg * bg == p**4 * (u1 * u1 + u2 * u2))


@theorem
def orthonormal_frame_pair():
    """With k = c m + l f (f unit, f.m = 0, m unit, l^2 = 1-c^2), i = (m - c k)/l, g.m = g.f = 0:
    |i|^2 = 1 and i.g = 0 when k.g = 0 and m.g = 0."""
    c, l = unknown("c"), unknown("l")
    with given(l > 0, l * l == 1 - c * c):
        # |m - c k|^2 = 1 - 2 c (m.k) + c^2 with m.k = c
        mk = c
        norm2 = 1 - 2 * c * mk + c * c
        return show(norm2 == l * l) and show(norm2 / (l * l) == 1)


@theorem
def two_neighborhoods_are_a_gap_apart():
    """|phi - j pi| <= r, |phi' - j' pi| <= r, |phi' - phi| < pi - 2r  give |j' - j| pi < pi.

    Here k = j' - j. The integer k then has |k| < 1, so k = 0 (by hand).
    """
    PI, r, dphi, k = (unknown(n) for n in ("PI", "r", "dphi", "k"))
    e1, e2 = unknown("e1"), unknown("e2")
    # phi = j PI + e1, phi' = j' PI + e2, |e1|, |e2| <= r, dphi = phi' - phi = k PI + e2 - e1
    with given(PI > 0, r >= 0, e1 <= r, e1 >= -r, e2 <= r, e2 >= -r):
        with given(dphi == k * PI + e2 - e1, dphi < PI - 2 * r, dphi > -(PI - 2 * r)):
            return show(k * PI < PI) and show(k * PI > -PI)


@theorem
def phi_step_is_below_the_gap():
    """Step Delta (p^2 |v| + c3 p^3) with Delta = 2 PI a0 p^3, |v| <= 1, p <= 1,
    and 2 PI a0 (1 + c3) p^3 <= 1: step <= 1 <= PI - 2 r for PI >= 3, r <= 1."""
    PI, a0, p, c3, v, r = (unknown(n) for n in ("PI", "a0", "p", "c3", "v", "r"))
    with given(PI >= 3, a0 > 0, 0 < p, p <= 1, c3 >= 0, 0 <= v, v <= 1, 0 <= r, r <= 1):
        with given(2 * PI * a0 * (1 + c3) * p**3 <= 1):
            step = 2 * PI * a0 * p**3 * (p**2 * v + c3 * p**3)
            return show(step <= 1) and show(1 <= PI - 2 * r)


@theorem
def u_is_inside_the_neighborhood_when_d_is_chosen_after_the_radius():
    """|b|/p^2 <= 50 d (leaf h311), conversion error e <= r/4, d <= r/200: |u| <= r/4 + r/4 < r."""
    d, r, e, ub = (unknown(n) for n in ("d", "r", "e", "ub"))
    with given(r > 0, d > 0, 200 * d <= r, 0 <= e, 4 * e <= r, 0 <= ub, ub <= 50 * d + e):
        return show(ub < r)


@theorem
def v_is_inside_the_neighborhood():
    """v^2 <= 8 M eps + 2 M c1 lam p (leaf h331). If 16 M eps < r^2 and 4 M c1 lam p <= r^2,
    then v^2 < r^2/2 + r^2/2 = r^2.
    """
    M, eps, c1, lam, p, r, v2 = (unknown(n) for n in ("M", "eps", "c1", "lam", "p", "r", "v2"))
    with given(M > 0, eps >= 0, c1 >= 0, lam > 0, p > 0, r > 0, v2 >= 0):
        with given(16 * M * eps < r**2, 4 * M * c1 * lam * p <= r**2, v2 <= 8 * M * eps + 2 * M * c1 * lam * p):
            return show(v2 < r**2)


@theorem
def sine_to_angle():
    """dist(phi, pi Z) <= (pi/2) |sin phi| (concavity of sin on [0, pi/2]), so |sin phi| <= s
    gives dist <= (pi/2) s. Here s small makes (pi/2) s < r when s < 2 r/pi. Scalar part only."""
    PI, s, r, a = (unknown(n) for n in ("PI", "s", "r", "a"))
    with given(PI > 0, s >= 0, r > 0, PI * s < 2 * r, a <= PI * s / 2):
        return show(a < r)


# -------------------------------------------------------------------------------------------------
# The sine inequality of section 6, with the exact pi and exact waves (ADR 34, 50, 57).
# -------------------------------------------------------------------------------------------------
_u = unknown("u")  # the runner of the intervals below
_w = unknown("w")  # the runner of the bound on the cosine
_e = unknown("e")  # the distance of phi from the nearest multiple of pi
_j = integer("j")  # the whole turns in that multiple: k pi is 2 pi j or pi + 2 pi j


@theorem
def the_exact_pi_is_between_3_and_16_5():
    """3 < pi < 16/5, for the exact pi of the waves (pi = 3.14159...).

    totum's exact pi has the values of its waves at whole and half multiples of pi, and no value
    of its own. Those values are the same for pi + 4 pi n, for every whole n, and with 5 pi in
    place of pi the sine inequality is false at e = pi. So the inequality needs a bound on pi,
    and no program here shows one (totum's own test of the sine chord is given the same bound).
    """
    return sorry(
        "3 < pi < 16/5 for the exact pi of the waves (pi = 3.14159...): totum's exact pi has "
        "the values of its waves and no value of its own"
    )


@theorem
def the_sine_lies_above_its_chord():
    """Given 3 < pi < 16/5: pi sin(e) >= 2 e, that is sin(e) >= 2 e / pi, for every e in [0, pi/2].

    Up to e = 7/5 the Taylor bound of the sine at 0 gives sin(e) >= e - e^3/6 >= 2 e/3 >= 2 e/pi.
    Above 7/5, the chord less the sine, 2 u/pi - sin(u), does not fall from e to pi/2, where it
    is 0, as its rate 2/pi - cos(u) is not below zero there: the Taylor bound of the cosine at 0
    gives cos(u) <= 1 - u^2/2 + u^3/6 <= 3/5 <= 2/pi for u in [7/5, pi/2] (`increases`).
    """
    pi = pi_angle
    with given(pi > 3, pi < exact("16/5"), _e >= 0, 2 * _e <= pi):
        chord = pi * sin(_e) >= 2 * _e
        if _e <= exact("7/5"):
            low = taylor_bound(sin(_u), by=_u, at=0, end=_e, order=2, bound=1)
            cubic = _e - _e**3 / 6 >= 2 * _e / 3
            return show(chord, using=[*low, cubic])
        cosine = taylor_bound(cos(_w), by=_w, at=0, end=_u, order=2, bound=1)
        top = 1 - _u**2 / 2 + _u**3 / 6 <= exact("3/5")
        rate = [*cosine, top]
        grows = increases(2 * _u / pi - sin(_u), by=_u, start=_e, end=pi / 2, using=rate)
        return show(chord, using=[grows])


@theorem
def the_size_of_the_sine_is_above_its_chord():
    """Given 3 < pi < 16/5: pi |sin(e)| >= 2 |e| for every e in [0, pi/2], from the chord."""
    pi = pi_angle
    with given(pi > 3, pi < exact("16/5"), _e >= 0, 2 * _e <= pi):
        sizes = [abs(_e) == _e, abs(sin(_e)) >= sin(_e)]
        chord = the_sine_lies_above_its_chord
        return show(pi * abs(sin(_e)) >= 2 * abs(_e), using=[chord, *sizes])


@theorem
def the_size_of_the_sine_near_a_multiple_of_pi():
    """Given 3 < pi < 16/5: pi |sin(phi)| >= 2 |phi - k pi| for phi = k pi + e and k pi - e.

    For every e in [0, pi/2], every whole j, and k pi = 2 pi j (k = 2 j) or pi + 2 pi j
    (k = 2 j + 1). Here |phi - k pi| = e is dist(phi, pi Z), so this is
    |sin phi| >= (2/pi) dist(phi, pi Z). The waves of phi are those of e by the laws of a sum
    and of the opposite angle, so each claim is the one above.
    """
    pi = pi_angle
    turn = whole_turn(_j)
    with given(pi > 3, pi < exact("16/5"), _e >= 0, 2 * _e <= pi):
        size = the_size_of_the_sine_is_above_its_chord
        claims = [
            show(pi * abs(sin(phi)) >= 2 * abs(phi - near), using=[size])
            for near in (turn, pi + turn)
            for phi in (near + _e, near - _e)
        ]
        return all(claims)


@theorem
def the_sine_inequality_is_by_hand():
    """sin(x) >= 2 x / pi on [0, pi/2] (concavity), so |sin phi| >= (2/pi) dist(phi, pi Z).

    Both are shown above for every case, given 3 < pi < 16/5. That bound on the exact pi is the
    one step left open, as `the_exact_pi_is_between_3_and_16_5`. That the four forms of phi are
    every phi is joined by reading (the module docstring).
    """
    return (
        the_exact_pi_is_between_3_and_16_5()
        and the_sine_lies_above_its_chord()
        and the_size_of_the_sine_near_a_multiple_of_pi()
    )


@theorem
def order_of_choices_is_consistent():
    """The thresholds depend on earlier choices only: U gives r; r gives d_U = r/200;
    d gives all constants C(d), M(d), c1(d), K(d); these and r give p*(d, r) as a minimum
    of finitely many positive numbers. A minimum of finitely many positive numbers is positive."""
    a1, a2, a3, a4, a5 = (unknown(n) for n in ("a1", "a2", "a3", "a4", "a5"))
    with given(a1 > 0, a2 > 0, a3 > 0, a4 > 0, a5 > 0):
        m = min(a1, a2, a3, a4, a5)
        return show(m > 0) and show(m <= a1) and show(m <= a5)
