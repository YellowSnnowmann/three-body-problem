"""H65: one radial maximum bounds the diameter of the safe prefix (leaf r2-g6c-h65-turn-radius-diameter-bound).

Joins by reading, which no program here checks (listed again in the markdown):
  J1 equation (2) of note 185 (H61), and t <= C1 xi_ph from it, are used as hypotheses (sorry below);
  J2 the exclusion of H64 (no safe segment from t = 5d to t = 2d, either way) is used as a hypothesis (sorry);
  J3 the radial equation R'' = H^2/R^3 - K/R^2 + O(R^-4) is textbook calculus plus the vanishing dipole;
  J4 continuity of t along the prefix and the intermediate value step are by reading;
  J5 the uniform bound R >= c p^-2 (note 95 section 2) is used as a hypothesis;
  J6 every point of the prefix has 40 units of safe time in one direction (length 80 suffices; length 40 does not).
Each scalar theorem is exact rational or polynomial arithmetic. No float.
"""

from chemlean import *


@theorem
def binding_energy_at_a_radial_maximum():
    """R'' <= 0 gives H2 <= K M (1+e) with e <= 1/3. With Q = H2/(2M) we get Q <= 2K/3,
    and (-B) M = K - Q >= K/3 (B = H2/(2 M^2) - K/M, so B M = Q - K)."""
    K, Q, e, S = (unknown(n) for n in ("K", "Q", "e", "S"))
    with given(K > 0, e <= exact("1/3"), S >= 0, Q >= 0, 2 * Q == K * (1 + e)):
        return show(K - Q >= K / 3, using=[K * (exact("1/3") - e)])


@theorem
def turn_value_of_t_is_at_least_a_fixed_multiple():
    """(2): t = a - err with a >= rho K xi / 3 and err <= rho K xi / 6. Then t >= rho K xi / 6."""
    a, err, m = unknown("a"), unknown("err"), unknown("m")
    with given(m > 0, a >= m / 3, err <= m / 6):
        return show(a - err >= m / 6)


@theorem
def error_term_is_small_relative_to_xi():
    """err <= c0 p^4 xi^3 and c0 p^4 xi^2 <= m0/6 (small p, xi bounded) give err <= m0 xi / 6.
    Written with s = xi^2: err <= c0 p^4 xi s <= (m0/6) xi."""
    err, c0, p4, xi, m0 = (unknown(n) for n in ("err", "c0", "p4", "xi", "m0"))
    with given(xi > 0, c0 >= 0, p4 >= 0, err <= c0 * p4 * xi**3, c0 * p4 * xi**2 <= m0 / 6):
        return show(err <= m0 * xi / 6, using=[xi * (m0 / 6 - c0 * p4 * xi**2)])


@theorem
def d_is_at_least_the_cutoff():
    """t >= c1 y, y >= C hs (the hypothesis 1/(p^2 M) >= C h_*), C c1 >= 5, hs > 0: t/5 >= hs."""
    t, c1, y, C, hs = (unknown(n) for n in ("t", "c1", "y", "C", "hs"))
    with given(hs > 0, c1 > 0, t >= c1 * y, y >= C * hs, C * c1 >= 5, C > 0,
               example=[t == 10, c1 == 1, y == 10, C == 5, hs == 1]):
        return show(t / 5 >= hs, using=[c1 * (y - C * hs), (C * c1 - 5) * hs])


@theorem
def d_is_at_least_a_multiple_of_y():
    """d = min(d0, t/5), t >= c1 y, c y <= 1 (xi_ph bounded, y = xi at the turn).
    Case d = d0: d0 >= d0 c y. Case d = t/5: d >= c1 y / 5. Both >= k y with k = min(d0 c, c1/5)."""
    d0, c, y, k = (unknown(n) for n in ("d0", "c", "y", "k"))
    with given(d0 > 0, c > 0, y > 0, c * y <= 1, k <= d0 * c):
        return show(d0 >= k * y, using=[d0 * (1 - c * y), y * (d0 * c - k)])


@theorem
def second_case_of_d():
    """d = t/5 >= c1 y / 5 >= k y when k <= c1/5."""
    c1, y, k = (unknown(n) for n in ("c1", "y", "k"))
    with given(y > 0, c1 > 0, k <= c1 / 5):
        return show(c1 * y / 5 >= k * y, using=[y * (c1 / 5 - k)])


@theorem
def positive_scale_step_bounds_the_radius():
    """x = 1/(p^2 R) = 1/u, y = 1/(p^2 M) = 1/w. If x >= k y with k > 0 then k u <= w, i.e. R <= M/k."""
    x, y, u, w, k = (unknown(n) for n in ("x", "y", "u", "w", "k"))
    with given(u > 0, w > 0, k > 0, x * u == 1, y * w == 1, x >= k * y):
        return show(k * u <= w, using=[(x - k * y) * u * w])


@theorem
def tail_of_the_lower_bound_gives_the_constant():
    """2d <= t <= C1 xi_ph at every point and d >= k y: xi_ph >= 2 k y / C1, so the constant is C1/(2k)."""
    d, t, C1, xi, k, y = (unknown(n) for n in ("d", "t", "C1", "xi", "k", "y"))
    with given(C1 > 0, t >= 2 * d, t <= C1 * xi, d >= k * y, k > 0, y > 0,
               example=[d == 1, t == 2, C1 == 1, xi == 2, k == 1, y == 1]):
        return show(C1 * xi >= 2 * k * y, using=[C1 * xi - t, t - 2 * d, 2 * (d - k * y)])


@theorem
def equation_2_and_the_h64_exclusion_are_hypotheses():
    """Two inputs from outside this leaf, named, not shown here."""
    sorry("H61 (2): D(t) = -rho B_phys / p^2 + O(p^4 xi^3) at every point having 40 units of safe time in one direction")
    sorry("H64: for p < p0, |E+1/2| <= eta p^2, exp(-a/p^3) <= d <= d0, no safe segment goes 5d -> 2d or 2d -> 5d")
    return True
