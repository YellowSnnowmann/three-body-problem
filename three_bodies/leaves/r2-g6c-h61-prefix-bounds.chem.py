"""Scalar steps of the lemma r2-g6c-h61-prefix-bounds (see the markdown beside it).

Joins by reading, which no program here checks: (1) the Jacobi reduction of note 95 section 1
(E = eps + rho B - Psi, L = s + rho h, J = nu |L|, T = nu|u|^2/2 + (gamma/K)|V|^2/2);
(2) the vector steps (Cauchy-Schwarz for three terms, the triangle inequality, the vector identity
|V x h| = |V| H and (V x h).N = H^2/R, the Taylor remainder with Hessian norm 2/|y|^3 of 1/|y|);
(3) that the safe prefix keeps every gap at least one; (4) continuity of the gaps;
(5) note 89 (3), in the physical form a(1-e) >= 1 - 2512 gamma a^4/R^3: a named sorry.
Each theorem checks only the real-number step that follows from such facts.
"""

from chemlean import *


@theorem
def nearest_gap_is_bounded_by_the_energy():
    """If U >= nu/4 and U <= S/g (every gap at least g) with g > 0, nu > 0, then g <= 4 S / nu."""
    U, nu, S, g = (unknown(n) for n in ("U", "nu", "S", "g"))
    with given(g > 0, nu > 0, U >= nu / 4, U * g <= S):
        return show(nu * g <= 4 * S, using=[g * (U - nu / 4)])


@theorem
def kinetic_energy_is_at_most_S():
    """T = W + U with W <= -nu/4 < 0 and U <= S (every gap at least one) gives T <= S."""
    T, W, U, S, nu = (unknown(n) for n in ("T", "W", "U", "S", "nu"))
    with given(T == W + U, W <= -nu / 4, nu > 0, U <= S):
        return show(T <= S)


@theorem
def the_diameter_is_at_least_c0_over_p():
    """From J^2 <= 2 K S D^2 and J = nu rho sqrt(K)/p: D^2 >= (nu rho)^2 / (2 S p^2).

    Here J2 = J^2 = nu^2 rho^2 K / p^2 and the claim is 2 K S D^2 p^2 >= nu^2 rho^2 K.
    """
    J2, K, S, D2, p, nu, rho = (unknown(n) for n in ("J2", "K", "S", "D2", "p", "nu", "rho"))
    with given(K > 0, S > 0, p > 0, J2 <= 2 * K * S * D2, J2 * p**2 == nu**2 * rho**2 * K):
        return show(2 * S * D2 * p**2 >= nu**2 * rho**2, using=[K])


@theorem
def the_third_body_is_far_from_the_pair():
    """The triangle inequality: D <= g + (R + g) with g <= C1 gives R >= D - 2 C1."""
    D, g, R, C1 = (unknown(n) for n in ("D", "g", "R", "C1"))
    with given(D <= g + R + g, g <= C1):
        return show(R >= D - 2 * C1)


@theorem
def the_tidal_term_is_third_order():
    """With the Hessian norm of 1/|y| at most 2/|y|^3 and |y| >= R/2 (R >= 2 C1):
    the Taylor remainder is at most nu r^2 / (R-r)^3 <= 8 nu C1^2 / R^3.

    The weights: alpha beta^2 + beta alpha^2 = nu when alpha + beta = 1.
    """
    a, b, nu = unknown("a"), unknown("b"), unknown("nu")
    with given(a + b == 1, nu == a * b):
        first = show(a * b**2 + b * a**2 == nu, using=[a * b * (a + b - 1)])
    x, C1, R = unknown("x"), unknown("C1"), unknown("R")
    with given(C1 > 0, R >= 2 * C1, x <= C1, x >= 0):
        second = show(x**2 * R**3 <= C1**2 * R**3) and show((R - C1) * 2 >= R)
    return first and second


@theorem
def the_conic_identity_for_the_outer_eccentricity():
    """|A|^2 = |V|^2 H^2/K^2 - 2 H^2/(K R) + 1 = 1 + 2 H^2 B / K^2, with B = |V|^2/2 - K/R.

    Here y = 1/R and V2 = |V|^2. The vector inputs |V x h| = |V| H and (V x h).N = H^2/R are
    joins by reading.
    """
    V2, H2, K, y, Bv, A2 = (unknown(n) for n in ("V2", "H2", "K", "y", "Bv", "A2"))
    with given(K > 0, Bv == V2 / 2 - K * y, A2 * K**2 == V2 * H2 - 2 * H2 * K * y + K**2):
        return show(A2 * K**2 == K**2 + 2 * H2 * Bv)


@theorem
def the_outer_eccentricity_is_bounded():
    """If B <= C2 p^2 and H^2 <= 4 K/p^2 (K > 0) then |A|^2 <= 1 + 8 C2 / K."""
    A2, H2, Bv, K, p, C2 = (unknown(n) for n in ("A2", "H2", "Bv", "K", "p", "C2"))
    with given(K > 0, p > 0, C2 >= 0, A2 * K**2 == K**2 + 2 * H2 * Bv, Bv <= C2 * p**2,
               H2 * p**2 <= 4 * K, H2 >= 0):
        # 2 H2 Bv <= 2 H2 C2 p^2 <= 8 K C2
        return show(A2 * K <= K + 8 * C2, using=[H2 * (C2 * p**2 - Bv), C2 * (4 * K - H2 * p**2)])


@theorem
def the_outer_distance_is_of_order_p_to_minus_two():
    """From 1/R = K (1 + A.N)/H^2, A.N <= |A| <= M and H^2 >= K/(4 p^2): R >= 1/(4 (1+M) p^2).

    y = 1/R, so y H^2 = K (1+AN) <= K (1+M) and H^2 >= K/(4p^2) give y <= 4 (1+M) p^2.
    """
    y, H2, K, p, AN, M = (unknown(n) for n in ("y", "H2", "K", "p", "AN", "M"))
    with given(K > 0, p > 0, y > 0, y * H2 == K * (1 + AN), AN <= M, M >= 0, 4 * p**2 * H2 >= K):
        return show(4 * p**2 * y * H2 <= 4 * p**2 * K * (1 + M)) and show(y <= 4 * (1 + M) * p**2,
                                                                          using=[y * (4 * p**2 * H2 - K)])


@theorem
def the_outer_speed_is_of_order_p():
    """V^2 = 2 (B + K/R) with B <= C2 p^2 and K/R <= C3 p^2 gives V^2 <= 2 (C2 + C3) p^2."""
    V2, Bv, C2, C3, p, Ky = (unknown(n) for n in ("V2", "Bv", "C2", "C3", "p", "Ky"))
    with given(V2 == 2 * (Bv + Ky), Bv <= C2 * p**2, Ky <= C3 * p**2):
        return show(V2 <= 2 * (C2 + C3) * p**2)


@theorem
def the_inner_energy_gives_the_semimajor_axis_range():
    """eps = -1/(2a) with -1 <= eps <= -1/2 + x, 0 <= x <= 1/4 gives 1/2 <= a <= 1 + 4 x."""
    e, x, a = unknown("e"), unknown("x"), unknown("a")
    with given(e >= exact("1/2") - x, e <= 1, x >= 0, x <= exact("1/4"), a * e * 2 == 1, e > 0):
        return show(a >= exact("1/2")) and show(a <= 1 + 4 * x, using=[a * (e - exact("1/2") + x)])


@theorem
def the_inner_energy_is_close_to_minus_one_half():
    """rho B = E - eps + Psi, with E <= -1/2 + eta p^2, eps >= -1/2 - th, Psi <= ps:
    rho B <= eta p^2 + th + ps."""
    rB, E, eps, Psi, eta, p2, th, ps = (unknown(n) for n in
                                        ("rB", "E", "eps", "Psi", "eta", "p2", "th", "ps"))
    with given(rB == E - eps + Psi, E <= -exact("1/2") + eta * p2, eps >= -exact("1/2") - th,
               Psi <= ps):
        return show(rB <= eta * p2 + th + ps)


@theorem
def the_inner_eccentricity_is_second_order():
    """a (1-e) >= 1 - th, a <= 1 + x, 0 <= e <= 1, th >= 0, x >= 0 give e <= x + th."""
    a, e, x, th = (unknown(n) for n in ("a", "e", "x", "th"))
    with given(e >= 0, e <= 1, x >= 0, a <= 1 + x):
        # (1+x)(1-e) >= a(1-e) as 1-e >= 0, and x e >= 0
        first = show((1 - e) * (1 + x - a) >= 0) and show(x * e >= 0)
    with given(a * (1 - e) >= 1 - th, (1 - e) * (1 + x - a) >= 0, x * e >= 0):
        # (1+x)(1-e) = 1 + x - e - x e >= a(1-e) >= 1 - th, so 1 + x - e >= 1 - th
        second = show(1 + x - e >= 1 - th)
    return first and second


@theorem
def the_window_of_note_89_fits_in_the_prefix():
    """7 a^(3/2) <= 20 when a <= 2, as (7 w)^2 = 49 a^3 <= 392 <= 400 with w^2 = a^3.

    A prefix of length 40 has, at every time t, one side of length at least 20.
    """
    a3, T, t = unknown("a3"), unknown("T"), unknown("t")
    with given(a3 <= 8, a3 >= 0, example=[a3 == 8]):
        first = show(49 * a3 <= 400)
    with given(T >= 40, t >= 0, t <= T, example=[T == 40, t == 10]):
        # the two sides t and T - t add up to at least 40: one of them is at least 20 (a join)
        second = show(t + (T - t) >= 40)
    return first and second


@theorem
def hypothesis_one_of_note_89_holds_for_small_p():
    """With Rs = R/a the scaled outer distance, D = Rs/2 and a <= 2: D >= R/4.

    Hypothesis (1) of note 89 reads Rs - 7 |w| - 2.04 c > D + 49 (1+gamma)/(2 D^2). With |w| <= 2 V0,
    c <= 1, D >= 1 it follows from Rs - D = D > 14 V0 + 3 + 25 (1 + gamma) =: M, so from R/4 > M.
    The speed bound |w| <= sqrt(a) V0 <= 2 V0 is a join.
    """
    R, a, Rs, D, V0, gam, M = (unknown(n) for n in ("R", "a", "Rs", "D", "V0", "gam", "M"))
    with given(a > 0, a <= 2, Rs * a == R, D * 2 == Rs, R >= 4 * M + 4, M >= 14 * V0 + 3 + 25 * (1 + gam),
               V0 >= 0, gam >= 0,
               example=[a == 1, R == 300, Rs == 300, D == 150, V0 == 1, gam == 1, M == 67]):
        return (show(4 * D >= R, using=[D * (2 - a)]) and show(D >= M + 1)
                and show(Rs - D - 14 * V0 - 3 - 25 * (1 + gam) > 0))


@theorem
def note_89_three_gives_the_periapsis_floor():
    """a (1-e) >= 1 - 2512 gamma a^4 / R^3 on a safe window of 7 a^(3/2) before or after t.

    Not shown. Note 89 (3), in the physical units of its section 5, read in this session but its
    constants (157, 15, 29, 7) were not re-derived. The sibling leaf r2-g6a-inner-floor-from-periapsis
    treats the same input as its J1.
    """
    return sorry(
        "a(1-e) >= 1 - 2512 gamma a^4/R^3 at a point with a safe window of 7 a^(3/2) on one side"
        " and R >= D + stuff (note 89 (3) and section 5)"
    )


@theorem
def the_prefix_bounds_of_h61():
    """The shown steps and the one sorry together give the lemma of the markdown."""
    return (
        nearest_gap_is_bounded_by_the_energy()
        and kinetic_energy_is_at_most_S()
        and the_diameter_is_at_least_c0_over_p()
        and the_third_body_is_far_from_the_pair()
        and the_tidal_term_is_third_order()
        and the_conic_identity_for_the_outer_eccentricity()
        and the_outer_eccentricity_is_bounded()
        and the_outer_distance_is_of_order_p_to_minus_two()
        and the_outer_speed_is_of_order_p()
        and the_inner_energy_gives_the_semimajor_axis_range()
        and the_inner_energy_is_close_to_minus_one_half()
        and the_inner_eccentricity_is_second_order()
        and the_window_of_note_89_fits_in_the_prefix()
        and hypothesis_one_of_note_89_holds_for_small_p()
        and note_89_three_gives_the_periapsis_floor()
    )
