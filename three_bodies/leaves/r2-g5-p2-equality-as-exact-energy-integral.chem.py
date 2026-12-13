"""Exact algebra behind r2-g5-p2-equality-as-exact-energy-integral.md.

Checked here, as polynomial or rational identities in planar components:
F' = 2 V.W (the outer energy changes only by tidal power), E_in' = n u.U (the inner Kepler
part of the inner energy cancels), the value F(0) on the section, and the constant chain in
the bound of F' and of its tail.
Joins by reading (no program checks them): H16 and Theorem A of p2-equality-is-stable-manifold.md
(hand proof of note 16, needs review); the tidal bounds (2.1), (2.3), (3.1), (3.2), (4.1),
(5.2) of r1-parabolic-asymptotics.md (read, hand proofs); every limit and every integral in the
markdown file. Named sorries below stand for those.
Nothing here is a float run. No outside source was read.
"""

from chemlean import *


@theorem
def the_outer_energy_changes_only_by_tidal_power():
    """Plane. R^2 = Y.Y, R > 0, Y'' = -K Y/R^3 + W. F = |V|^2 - 2K/R has
    F' = 2 V.Y'' + 2K (Y.V)/R^3 (since R' = Y.V/R). Then F' = 2 V.W."""
    k, rr, y1, y2, v1, v2, w1, w2 = (
        unknown(name) for name in ("K", "R", "Y1", "Y2", "V1", "V2", "W1", "W2")
    )
    with given(rr > 0, rr * rr == y1 * y1 + y2 * y2):
        a1 = -k * y1 / rr**3 + w1
        a2 = -k * y2 / rr**3 + w2
        fprime = 2 * (v1 * a1 + v2 * a2) + 2 * k * (y1 * v1 + y2 * v2) / rr**3
        return show(fprime == 2 * (v1 * w1 + v2 * w2))


@theorem
def the_inner_energy_changes_only_by_the_inner_tide():
    """Plane. r^2 = q.q, r > 0, q'' = -kappa q/r^3 + U, n kappa = m1 m2.
    E_in = n|u|^2/2 - m1 m2/r has E_in' = n u.q'' + m1 m2 (q.u)/r^3 = n u.U."""
    m1, m2, rr, q1, q2, u1, u2, c1, c2 = (
        unknown(name) for name in ("m1", "m2", "r", "q1", "q2", "u1", "u2", "U1", "U2")
    )
    with given(m1 > 0, m2 > 0, rr > 0, rr * rr == q1 * q1 + q2 * q2):
        m = m1 + m2
        n = m1 * m2 / m
        a1 = -m * q1 / rr**3 + c1
        a2 = -m * q2 / rr**3 + c2
        eprime = n * (u1 * a1 + u2 * a2) + m1 * m2 * (q1 * u1 + q2 * u2) / rr**3
        return show(eprime == n * (u1 * c1 + u2 * c2))


@theorem
def the_energy_split_gives_the_bookkeeping_identity():
    """E = E_in + f eps - Phi with E constant gives E_in' = -f eps' + Phi'. With eps = F/2:
    E_in(inf) - E_in(0) = (f/2)(F(0) - F(inf)) + Phi(inf) - Phi(0). As algebra: if
    A0 = E_in(0), A1 = E_in(inf), and E = A0 + (f/2) F0 - P0 = A1 + (f/2) F1 - P1, then
    A1 - A0 = (f/2)(F0 - F1) + (P1 - P0)."""
    e, a0, a1, f, f0, f1, p0, p1 = (
        unknown(name) for name in ("E", "A0", "A1", "f", "F0", "F1", "P0", "P1")
    )
    with given(e == a0 + f * f0 / 2 - p0, e == a1 + f * f1 / 2 - p1):
        return show(a1 - a0 == f * (f0 - f1) / 2 + (p1 - p0))


@theorem
def the_limit_inner_energy_defect_is_f_over_two_times_the_limit_of_F():
    """If Phi(inf) = 0, then E - E_in(inf) = (f/2) F(inf). So E_in(inf) = E gives F(inf) = 0, and
    F(inf) = 0 gives E_in(inf) = E (f > 0)."""
    e, a1, f, f1 = (unknown(name) for name in ("E", "A1", "f", "F1"))
    with given(f > 0, e == a1 + f * f1 / 2):
        defect = show(e - a1 == f * f1 / 2)
        with given(a1 == e):
            forward = show(f1 == 0)
        with given(f1 == 0):
            backward = show(a1 == e)
        return defect and forward and backward


@theorem
def f_at_the_section_is_v_squared_plus_b_squared_over_s_squared_minus_2k_over_s():
    """Plane. Y = S e, e = (c, s), c^2 + s^2 = 1, V = v e + (beta/S) e_perp, e_perp = (-s, c).
    Then Y x V = beta, |V|^2 = v^2 + beta^2/S^2, F(0) = v^2 + beta^2/S^2 - 2K/S."""
    c, s, v, beta, big_s, k = (unknown(name) for name in ("c", "s", "v", "beta", "S", "K"))
    with given(big_s > 0, c * c + s * s == 1):
        y1, y2 = big_s * c, big_s * s
        v1 = v * c - beta / big_s * s
        v2 = v * s + beta / big_s * c
        cross = y1 * v2 - y2 * v1
        v_sq = v1 * v1 + v2 * v2
        return (
            show(cross == beta)
            and show(v_sq == v * v + beta * beta / big_s**2)
            and show(v_sq - 2 * k / big_s == v * v + beta * beta / big_s**2 - 2 * k / big_s)
        )


@theorem
def the_velocity_squared_is_at_most_three_k_over_r_on_the_critical_shot():
    """R >= 2 (H2 + C)/K gives H2/R^2 <= K/(2R). With v^2 <= 5K/(2R): v^2 + H2/R^2 <= 3K/R."""
    k, h2, c, rr = (unknown(name) for name in ("K", "H2", "C", "R"))
    with given(k > 0, h2 >= 0, c >= 0, rr >= 1, rr * k >= 2 * (h2 + c)):
        return show(h2 / rr**2 <= k / (2 * rr)) and show(5 * k / (2 * rr) + k / (2 * rr) == 3 * k / rr)


@theorem
def the_constants_in_the_integrand_bound_combine_to_two_root_two_c():
    """|F'|^2 <= 4 (3K/R) (C/R^4)^2 and 1/v^2 <= 2R/(3K): the product is 8 C^2 / R^8,
    so |F'|/v <= 2 sqrt(2) C R^-4."""
    k, c, rr = (unknown(name) for name in ("K", "C", "R"))
    with given(k > 0, c > 0, rr > 0):
        return show(4 * (3 * k / rr) * (c / rr**4) ** 2 * (2 * rr / (3 * k)) == 8 * c**2 / rr**8)


@theorem
def two_root_two_over_three_times_48_is_32_root_two():
    """C_W = 48 K a^2. Squared, to stay rational: ((2 sqrt2/3) 48)^2 = 8 (48/3)^2 = 2048 = 2 * 32^2
    = (32 sqrt 2)^2. So the tail constant is 32 sqrt(2) K a^2 (both sides positive)."""
    return show(8 * (exact("48") / 3) ** 2 == 2048) and show(2 * 32**2 == 2048)


@theorem
def the_integral_of_rho_to_the_minus_four_has_antiderivative_minus_a_third_rho_cubed_inverse():
    """d/drho ( -1/(3 rho^3) ) = 1/rho^4: the derivative of -rho^-3/3 is rho^-4 (checked as a
    difference quotient identity: 1/(3 a^3) - 1/(3 b^3) = (b^3 - a^3)/(3 a^3 b^3))."""
    a, b = unknown("a"), unknown("b")
    with given(a > 0, b > 0):
        return show(1 / (3 * a**3) - 1 / (3 * b**3) == (b**3 - a**3) / (3 * a**3 * b**3))


@theorem
def a_rational_start_gives_a_rational_f_when_r_is_rational():
    """|V|^2 is a polynomial in rational components; 2K/R is rational iff R is. As algebra: if
    R*R = Y.Y and R is rational then F(0) = V.V - 2K/R is rational. Here: R = p/q exact."""
    p, q, k, vv = (unknown(name) for name in ("p", "q", "K", "VV"))
    with given(q > 0, p > 0):
        return show(vv - 2 * k / (p / q) == vv - 2 * k * q / p)


# --- Hand parts, as named sorries ---


@theorem
def the_sign_dichotomy_for_the_exterior_flow():
    """Theorem A: Delta < 0 returns to R = S in finite time, Delta > 0 has R' decreasing to a
    positive limit, Delta = 0 stays in R >= S with R -> infinity and R' -> 0."""
    return sorry(
        "Theorem A of p2-equality-is-stable-manifold.md, conditional on H16 (note 16, hand proof, "
        "needs review). Not rerun here"
    )


@theorem
def the_tidal_remainder_bounds_on_the_exterior():
    """|W| <= C_W R^-4, |R''+K/R^2| <= H^2/R^3 + C_W/R^4, 3K/(2R) <= R'^2 <= 5K/(2R) on the
    critical shot, |Phi| <= 8 m m3 a^2 R^-3."""
    return sorry(
        "r1-parabolic-asymptotics.md (2.1), (2.3), (3.1), (3.2): hand proofs, read, Taylor bound "
        "on the tidal terms is its join J1. Taken with H16 (a) in place of r1's hypotheses (join J2)"
    )


@theorem
def the_limits_and_the_tail_integral_of_the_power_bound():
    """F(t) = -int_t^inf F' (critical shot), int_t^inf |F'| <= (2 sqrt 2/3) C_W R(t)^-3 by the
    change of variable dt = dR / R' and R' >= sqrt(3K/(2R)); and for Delta > 0, F(inf) = vinf^2."""
    return sorry(
        "calculus by hand in section 3 of the .md file: change of variable in the improper "
        "integral, dominated convergence for the limit. Constants are checked above; the "
        "integration itself is not"
    )
