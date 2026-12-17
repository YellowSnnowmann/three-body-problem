"""Scalar checks for leaf h313-traverse-extraction (note 184, section 1; note 183).

Joins by reading, not checked here: B = |V|^2/2 - K/R and E = eps + rho B - Psi
(note 95, section 1); E is conserved; r and |s| stay bounded and |h| = sqrt(K)/p + O(1)
on a safe prefix (note 184, section 1); diam <= R + r; the outer identity
1/R = K(1+A.N)/|h|^2 with |A| < 1 when B < 0 (note 95, section 2); the
quadrupole bound |Psi| <= 8 gamma r^2/R^3; continuity of the flow.
Checked: only scalar inequalities and identities. The intermediate value
selection of the endpoints is proved in words in the markdown, section 4. Since
2026-12-17 it is h15's `traverse_exists_from_intermediate_values`: the same lemma
(g continuous on [0, S], g(0) > u > l >= g(S), t2 the least time with g <= l, t1
the greatest earlier time with g >= u), which calls Claim T of
h5-graph-crossing-contradiction, a named sorry there (completeness of the reals).
Read: g = f_n, S = s_n, u = 6d, l = d (section 4).
"""

from totum import *

_h15 = use("h15-traverse-selection")


@theorem
def far_point_has_small_binding():
    """M = R p^2 >= rho K/d gives f <= rho K/M <= d, where f = -rho B/p^2 and B >= -K/R."""
    rho, K, R, p2, T, d = (unknown(n) for n in ("rho", "K", "R", "p2", "T", "d"))
    with given(rho > 0, K > 0, R > 0, p2 > 0, d > 0, T >= 0, R * p2 * d >= rho * K):
        f = -rho * (T - K / R) / p2
        return show(f <= rho * K / (R * p2)) and show(rho * K / (R * p2) <= d)


@theorem
def the_diameter_forces_a_large_scaled_radius():
    """diam <= R + rmax and diam > n/p^2 give R p^2 > n - rmax p^2 >= n - 1 when rmax p^2 <= 1."""
    R, rmax, diam, n, p2 = (unknown(x) for x in ("R", "rmax", "diam", "n", "p2"))
    with given(p2 > 0, rmax >= 0, rmax * p2 <= 1, diam <= R + rmax, diam * p2 > n):
        return show(R * p2 > n - 1)


@theorem
def initial_value_is_above_the_upper_endpoint():
    """6d < b0 <= f(0) gives f(0) > 6d > d > 0."""
    b0, d, f0 = (unknown(n) for n in ("b0", "d", "f0"))
    with given(d > 0, 6 * d < b0, f0 >= b0):
        return show(f0 > 6 * d) and show(6 * d > d)


@theorem
def pericentre_floor_on_the_outer_radius():
    """1/R = K(1+x)/H2 with |x| < 1 gives R >= H2/(2K); H2 >= K/(2 p2) gives R >= 1/(4 p2)."""
    K, H2, x, R, p2 = (unknown(n) for n in ("K", "H2", "x", "R", "p2"))
    with given(K > 0, H2 > 0, p2 > 0, x > -1, x < 1, R > 0, R * K * (1 + x) == H2, 2 * H2 * p2 >= K):
        return show(2 * K * R >= H2) and show(4 * p2 * R >= 1)


@theorem
def action_identity_term_is_exact():
    """With s = 1/I and y = (1-s^2)/2: 1 - s - s y = (s-1)^2 (s+2)/2, i.e. I - 1 - y = (s-1)^2 (s+2)/(2 s)."""
    s = unknown("s")
    with given(s > 0):
        y = (1 - s * s) / 2
        return show(1 - s - s * y == (s - 1) * (s - 1) * (s + 2) / 2)


@theorem
def cubic_bound_for_the_action_remainder():
    """For s >= 7/10: s + 2 <= 2 s (1+s)^2, so (s-1)^2 (s+2)/(2s) <= (s-1)^2 (1+s)^2 = 4 y^2."""
    s = unknown("s")
    with given(s >= 7 / 10):
        return show(2 * s * (1 + s) * (1 + s) - s - 2 >= 0)


@theorem
def y_small_puts_s_in_the_working_range():
    """|y| <= 1/4 and s^2 = 1-2y give s^2 >= 1/2 hence s >= 7/10 (since 49/100 < 1/2)."""
    s, y = unknown("s"), unknown("y")
    with given(s > 0, y <= 1 / 4, s * s == 1 - 2 * y):
        return show(s * s >= 1 / 2) and show(s >= 7 / 10)


@theorem
def traverse_endpoints_of_the_action():
    """t = f + kappa, |kappa| <= kap < d: f = 6d gives t > 5d; f = d gives t < 2d."""
    d, kap, k1, k2 = (unknown(n) for n in ("d", "kap", "k1", "k2"))
    with given(d > 0, kap >= 0, kap < d, k1 >= -kap, k1 <= kap, k2 >= -kap, k2 <= kap):
        return show(6 * d + k1 > 5 * d) and show(d + k2 < 2 * d)


@theorem
def middle_of_the_action_traverse_lies_in_the_f_band():
    """2d < t < 5d and |kappa| <= kap < d give d < f = t - kappa < 6d."""
    d, kap, t, k = (unknown(n) for n in ("d", "kap", "t", "k"))
    with given(d > 0, kap >= 0, kap < d, t >= 2 * d, t <= 5 * d, k >= -kap, k <= kap):
        return show(t - k > d) and show(t - k < 6 * d)


@theorem
def twelve_d_below_rho_K_keeps_eccentricity_real():
    """12d < rho K and 0 <= f <= 6d give 1 - e^2 = 2 f/(rho K) in (0, 1): e^2 > 1 - 12d/(rho K) > 0."""
    rho, K, d, f = (unknown(n) for n in ("rho", "K", "d", "f"))
    with given(rho > 0, K > 0, d > 0, 12 * d < rho * K, f > 0, f <= 6 * d):
        return show(2 * f / (rho * K) > 0) and show(1 - 2 * f / (rho * K) > 0)


@theorem
def intermediate_value_selection_of_endpoints():
    """g continuous on [0,T], g(0) > u > l >= g(s): t2 = min{g <= l}, t1 = max{t <= t2 : g >= u}
    give g(t1) = u, g(t2) = l and l < g < u between. The same lemma as h15's, which is called."""
    return _h15.traverse_exists_from_intermediate_values()
