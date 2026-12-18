"""Scalar steps of leaf h5-graph-crossing-contradiction (notes 184 s5, 185 s5 and s6).

Joins by reading, not checked here (listed in the .md file): the shadow bound
on the base, the tube entry, the invariant circle and its extension to a
homeomorphism of the whole cylinder, the step size of t, the quadrupole bound
on the outer acceleration, the relation (2) between D(t) and the outer binding.
Checked here: only the arithmetic that joins them. Topology and the
intermediate value theorem are `sorry`, proved in words in the .md file.
"""

from totum import *


@theorem
def binding_at_a_radial_maximum_is_the_exact_central_formula():
    """R'=0 gives V = H/M, so B = V^2/2 - K/M = -(K/M)(1 - H^2/(2 K M))."""
    h, k, m = (unknown(n, above=0) for n in ("H", "K", "M"))
    return show(h**2 / (2 * m**2) - k / m == -(k / m) * (1 - h**2 / (2 * k * m)))


@theorem
def second_derivative_sign_bounds_the_spin_ratio():
    """R'' = H^2/M^3 - K/M^2 + a <= 0 gives H^2/(K M) <= 1 - a M^2/K."""
    k, m = unknown("K", above=0), unknown("M", above=0)
    h, a = unknown("H"), unknown("a")
    with given(h**2 / m**3 - k / m**2 + a <= 0):
        return show(h**2 / (k * m) <= 1 - a * m**2 / k)


@theorem
def quadrupole_size_makes_the_spin_ratio_at_most_four_thirds():
    """|a| <= c/M^4 and M^2 >= 3c/K give -a M^2/K <= 1/3."""
    k, m = unknown("K", above=0), unknown("M", above=0)
    c, a = unknown("c"), unknown("a")
    with given(c >= 0, a >= -c / m**4, m**2 * k >= 3 * c):
        return show(-a * m**2 / k <= 1 / 3)


@theorem
def a_spin_ratio_at_most_four_thirds_leaves_a_third_of_K_over_M():
    """-B = (K/M)(1 - ratio/2) >= K/(3M) when ratio <= 4/3."""
    ratio, k, m = unknown("ratio"), unknown("K", above=0), unknown("M", above=0)
    with given(ratio <= 4 / 3):
        return show((k / m) * (1 - ratio / 2) >= k / (3 * m))


@theorem
def action_binding_has_the_sign_and_size_of_t():
    """D = t (I+Iinf)/(2 I^2 Iinf^2) with I, Iinf > 0 has D > 0 for t > 0, and D = t g with g > 0."""
    t, i, j = unknown("t", above=0), unknown("I", above=0), unknown("Iinf", above=0)
    g = (i + j) / (2 * i**2 * j**2)
    return show(g > 0) and show(t * g > 0)


@theorem
def binding_term_dominates_the_tidal_error_at_the_turn():
    """D >= rho K xi/3 - E and E <= rho K xi/12 give D >= rho K xi/4."""
    rho, k, xi, d, e = (unknown(n) for n in ("rho", "K", "xi", "D", "E"))
    with given(rho > 0, k > 0, xi > 0, d >= rho * k * xi / 3 - e, e <= rho * k * xi / 12):
        return show(d >= rho * k * xi / 4)


@theorem
def tidal_error_is_small_relative_to_xi_when_xi_is_bounded():
    """E = c p^4 xi^3 with p^4 xi^2 c <= rho K/12 gives E <= rho K xi/12."""
    c, p4, xi, rho, k = (unknown(n) for n in ("c", "p4", "xi", "rho", "K"))
    with given(c >= 0, p4 >= 0, xi > 0, rho > 0, k > 0, c * p4 * xi**2 <= rho * k / 12):
        return show(c * p4 * xi**3 <= rho * k * xi / 12)


@theorem
def turn_action_is_at_least_a_fixed_multiple_of_xi():
    """D = t g, g <= gmax, D >= rho K xi/4 give t >= (rho K/(4 gmax)) xi."""
    t, g, gmax, d, rho, k, xi = (unknown(n) for n in ("t", "g", "gmax", "D", "rho", "K", "xi"))
    with given(g > 0, gmax >= g, t > 0, d == t * g, d >= rho * k * xi / 4, rho > 0, k > 0, xi > 0,
        example=[t == 1, g == 1, gmax == 1, d == 1, rho == 1, k == 1, xi == 1],
    ):
        return show(t >= rho * k * xi / (4 * gmax))


@theorem
def the_chosen_d_is_below_the_turn_and_above_a_multiple_of_xi_in_both_cases():
    """d <= d0, d <= t/5 (so 5d <= t); d0 >= (d0/xmax) xi and t/5 >= c1 xi/5 so min is >= c2 xi."""
    d0, xmax, xi, t, c1 = (unknown(n) for n in ("d0", "xmax", "xi", "t", "c1"))
    with given(d0 > 0, xmax > 0, xi > 0, xi <= xmax, c1 > 0, t >= c1 * xi):
        return show(d0 >= (d0 / xmax) * xi) and show(t / 5 >= (c1 / 5) * xi)


@theorem
def the_chosen_d_is_at_least_the_exponential_floor():
    """xi >= C h and c2 C >= 1 give c2 xi >= h."""
    xi, h, cc, c2 = (unknown(n) for n in ("xi", "h", "C", "c2"))
    with given(h > 0, cc > 0, c2 > 0, xi >= cc * h, c2 * cc >= 1):
        return show(c2 * xi >= h)


@theorem
def a_time_above_2d_everywhere_bounds_the_radius_by_the_turn_radius():
    """t <= C1 xi_ph, t > 2d, d >= c2/(p^2 M) give R < (C1/(2 c2)) M, xi_ph = 1/(p^2 R)."""
    p2, r, m, c1, c2, d, t = (unknown(n, above=0) for n in ("p2", "R", "M", "C1", "c2", "d", "t"))
    with given(t <= c1 / (p2 * r), t > 2 * d, d >= c2 / (p2 * m)):
        return show(r < c1 * m / (2 * c2))


@theorem
def the_weighted_shear_is_below_the_base_error_scale():
    """With d = u^2 <= 1, eps = p u^2: eps^12 * p^-3 * u^-3 <= eps^9 (shear in weighted metric)."""
    p, u = unknown("p", above=0), unknown("u", above=0)
    with given(u <= 1):
        left = p**9 * u**21
        right = p**9 * u**18
        return show(left <= right) and show(left == (p * u**2) ** 12 / (p**3 * u**3))


@theorem
def the_normalized_error_recursion_is_closed_by_the_scalar_invariant():
    """r = (1+b)/(1+a) < 1, e' <= r e + b and (1-r) e <= b give (1-r) e' <= b."""
    r, e, e1, b = (unknown(n) for n in ("r", "e", "e1", "b"))
    with given(r >= 0, r < 1, b >= 0, e >= 0, e1 <= r * e + b, (1 - r) * e <= b):
        return show((1 - r) * e1 <= b)


@theorem
def the_error_at_a_node_is_at_most_the_geometric_sum_bound():
    """Closed form: with r < 1 and (1-r) e <= b, e <= b/(1-r). With b = bD, 1-r >= (a-b)/(1+a)."""
    a, b, e = unknown("a", above=0), unknown("b"), unknown("e")
    with given(a > b, b >= 0, e >= 0, (1 - (1 + b) / (1 + a)) * e <= b):
        return show(e * (a - b) <= b * (1 + a))


@theorem
def trimmed_ends_still_start_above_four_and_end_below_three():
    """Step s, L+1 nodes cost at most 1/2: 9/2 - s - L s >= 4 and 5/2 + s + L s <= 3."""
    s, ell = unknown("s", above=0), unknown("L", above=0)
    with given((ell + 1) * s <= 1 / 2):
        return show(9 / 2 - s - ell * s >= 4) and show(5 / 2 + s + ell * s <= 3)


@theorem
def a_short_segment_cannot_drop_by_two():
    """Nodes m <= 2L with step s and (L+1) s <= 1/2 drop at most m s < 2 - 2s."""
    s, ell, m = (unknown(n, above=0) for n in ("s", "L", "m"))
    with given((ell + 1) * s <= 1 / 2, m <= 2 * ell):
        return show(m * s < 2 - 2 * s)


@theorem
def graph_orbit_starts_above_and_ends_below_the_circle():
    """Base error delta, circle inside (33/10, 37/10): 4 - delta > 37/10 and 3 + delta < 33/10."""
    delta = unknown("delta")
    with given(delta >= 0, delta < 1 / 10):
        return show(4 - delta > 37 / 10) and show(3 + delta < 33 / 10)


@theorem
def the_circle_strip_is_narrow_when_the_twist_is_large():
    """|r| <= 1 with |r| >= |w| |dj| and |w| >= 10 gives |dj| <= 1/10."""
    w, dj, r = (unknown(n) for n in ("w", "dj", "r"))
    with given(w >= 10, dj >= 0, r >= w * dj, r <= 1):
        return show(dj <= 1 / 10)


@theorem
def the_circle_separates_the_two_ends_of_the_extended_cylinder():
    """G an end-preserving homeomorphism of the cylinder with G(C)=C maps each side to itself."""
    return sorry("plane topology: Jordan separation of the cylinder by an essential circle; invariance of domain; proved in words in the .md, section 3")


@theorem
def a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d():
    """t continuous, t(turn) >= 5d, t(s) <= 2d: last 5d before first 2d gives t in [2d, 5d] between.

    Claim T, for any continuous t on an interval; leaves h15 and h313 call it, shifted."""
    return sorry("intermediate value theorem on a continuous curve; proved in words in the .md, section 2")
