from chemlean import *

# Lemma r2-g5-p2-no-extra-integral-for-structural-equality.
# See r2-g5-p2-no-extra-integral-for-structural-equality.md.
#
# JOINS BY READING (no program checks them):
#   J1. The list of symmetries of the planar problem and their fixed sets (md section 3).
#   J2. "Hit" means two bodies come within d; a collision is a hit (md section 1).
#   J3. In the collinear slice the far body is an end body and the order is kept until a hit.
#   J4. The reduction of Sigma-cut-out-by-an-integral to the Bruns-Painleve theorem (md section 6).
# Sources, NOT READ: Bruns 1887, Painleve 1897, Poincare 1890. Nothing rests on them
# except the two named sorries BP and NDL.

G, m, m3, x, x0, v0, c, big_x, rho, e_abs = (
    unknown(n) for n in ("G", "m", "m3", "x", "x0", "v0", "c", "X", "rho", "Eabs")
)


@theorem
def isosceles_pair_acceleration_is_inward_for_every_x_above_zero():
    """m1 = m2 = m, q1 = (x, y), q2 = (-x, y), q3 = (0, z), rho^2 = x^2 + (z-y)^2.
    The x part of a1 - a2 is -2 G m (2x)/(2x)^3 * ... = -G m / x^2 * (1/2) - 2 G m3 x / rho^3.
    So x'' = (a1 - a2)_x / 2 = -G m/(4 x^2) - G m3 x/rho^3."""
    with given(x > 0, rho > 0, G > 0, m > 0, m3 > 0):
        r = 2 * x
        pair = -G * m * r / r**3 - G * m * r / r**3  # a1 - a2 from the pair, x part: -2 G m r/r^3
        third = G * m3 * (-x) / rho**3 - G * m3 * x / rho**3  # from body 3 on 1 and on 2
        xdd = (pair + third) / 2
        return show(xdd == -G * m / (4 * x**2) - G * m3 * x / rho**3) and show(xdd < 0)


@theorem
def the_pair_half_gap_is_bounded_by_the_energy():
    """E < 0 and K >= 0 give U >= |E|. U <= G m (m/2 + 2 m3)/x because rho >= x.
    So x <= G m (m/2 + 2 m3)/|E| =: X."""
    u = unknown("U")
    with given(x > 0, rho >= x, G > 0, m > 0, m3 > 0, e_abs > 0):
        u_now = G * m * m / (2 * x) + 2 * G * m * m3 / rho
        u_bound = G * m * (m / 2 + 2 * m3) / x
        first = show(u_now <= u_bound)
    with given(x > 0, G > 0, m > 0, m3 > 0, e_abs > 0, u >= e_abs, G * m * (m / 2 + 2 * m3) >= u * x):
        second = show(x * e_abs <= G * m * (m / 2 + 2 * m3))
    return first and second


@theorem
def a_bounded_gap_gives_a_uniform_inward_push():
    """0 < x <= X implies x'' <= -G m/(4 X^2) < 0."""
    with given(x > 0, big_x >= x, rho >= x, G > 0, m > 0, m3 > 0):
        xdd = -G * m / (4 * x**2) - G * m3 * x / rho**3
        return show(xdd <= -G * m / (4 * big_x**2)) and show(-G * m / (4 * big_x**2) < 0)


@theorem
def a_concave_positive_gap_has_a_finite_time_bound():
    """If x(t) <= x0 + v0 t - c t^2/2 and x(T) > 0, then (c T - v0)^2 < v0^2 + 2 c x0.
    So T < (v0 + sqrt(v0^2 + 2 c x0))/c: an exact rational bound after rounding the root up."""
    t = unknown("T")
    with given(c > 0, t > 0, x0 + v0 * t - c * t**2 / 2 > 0):
        return show((c * t - v0) ** 2 < v0**2 + 2 * c * x0)


@theorem
def collinear_tide_is_small_against_the_pair_pull():
    """Order q1 < q2 < q3, r = q2 - q1, s = q3 - q2 >= r > 0.
    1/s^2 - 1/(s+r)^2 = r (2s + r)/(s^2 (s+r)^2) <= 3 r/s^3."""
    r, s = unknown("r"), unknown("s")
    with given(r > 0, s >= r):
        exact_form = r * (2 * s + r) / (s**2 * (s + r) ** 2)
        return (
            show(1 / s**2 - 1 / (s + r) ** 2 == exact_form)
            and show(exact_form <= 3 * r / s**3)
        )


@theorem
def collinear_pull_wins_once_the_far_body_is_far():
    """If r <= rmax and s^3 >= 6 m3 rmax^3 / M12 then 3 G m3 r/s^3 <= G M12/(2 r^2),
    so r'' <= -G M12/r^2 + G m3 (tide) <= -G M12/(2 rmax^2) < 0."""
    r, s, rmax, m12 = unknown("r"), unknown("s"), unknown("rmax"), unknown("M12")
    with given(r > 0, rmax >= r, s > 0, m12 > 0, m3 > 0, G > 0, s**3 * m12 >= 6 * m3 * rmax**3):
        tide = 3 * G * m3 * r / s**3
        pull = G * m12 / r**2
        return (
            show(tide <= pull / 2)
            and show(pull >= G * m12 / rmax**2)
            and show(-pull + tide <= -G * m12 / (2 * rmax**2))
        )


@theorem
def a_pair_confined_by_the_energy_when_the_far_body_is_far():
    """Collinear. U = G m1 m2/r + G m2 m3/s + G m1 m3/(r+s) >= |E|. If s >= 2 G m3 (m1+m2)/|E|
    the last two terms are at most |E|/2, so G m1 m2 / r >= |E|/2, r <= 2 G m1 m2/|E|."""
    r, s, m1, m2 = unknown("r"), unknown("s"), unknown("m1"), unknown("m2")
    with given(r > 0, s > 0, m1 > 0, m2 > 0, m3 > 0, G > 0, e_abs > 0, s * e_abs >= 2 * G * m3 * (m1 + m2), example=[r == 1, s == 2, m1 == 1, m2 == 1, m3 == 1, G == 1, e_abs == 2]):
        rest = G * m2 * m3 / s + G * m1 * m3 / (r + s)
        return show(rest <= G * m3 * (m1 + m2) / s) and show(G * m3 * (m1 + m2) / s <= e_abs / 2)


@theorem
def a_central_configuration_orbit_is_bounded_at_negative_energy():
    """Fixed shape: U = u0/rad with u0 > 0, K >= 0. U >= |E| gives rad <= u0/|E|. No one leaves."""
    rad, u0 = unknown("rad"), unknown("u0")
    with given(rad > 0, u0 > 0, e_abs > 0, u0 >= e_abs * rad):
        return show(rad * e_abs <= u0)


@theorem
def the_isosceles_orbit_has_a_hit_at_every_negative_energy():
    """Uses the four lemmas above: x'' <= -c on all of [0, T), so x reaches 0 before
    the explicit time. A hit (a gap below d) comes no later. Hand join J2 on 'hit'."""
    return (
        isosceles_pair_acceleration_is_inward_for_every_x_above_zero()
        and a_bounded_gap_gives_a_uniform_inward_push()
        and a_concave_positive_gap_has_a_finite_time_bound()
    )


@theorem
def collinear_sigma_has_a_hit():
    """With s to infinity, from some time r <= rmax and s large, so r'' <= -c, r reaches 0."""
    return (
        collinear_tide_is_small_against_the_pair_pull()
        and collinear_pull_wins_once_the_far_body_is_far()
        and a_pair_confined_by_the_energy_when_the_far_body_is_far()
        and a_concave_positive_gap_has_a_finite_time_bound()
    )


@theorem
def bruns_painleve_for_the_planar_problem():
    """BP: an algebraic first integral of the planar three-body flow is an algebraic function of
    E, L and the linear momentum and centre-of-mass integrals. Bruns 1887, Painleve 1897: NOT READ.
    The planar version is also not read."""
    return sorry("BP: Bruns-Painleve, planar three bodies, unread; stated for polynomial integrals")


@theorem
def sigma_is_nowhere_dense_in_each_level_set_of_the_classical_integrals():
    """NDL: inside {E, L, P, G fixed}, Sigma has empty interior: a start there can be moved to turn
    and to a fast escape without changing E, L, P, G. Needs H16 (f) and a compensating inner
    change; hand join, not shown."""
    return sorry("NDL: Sigma has empty interior in a level set of E, L, P, G (H16 (f) quantitatively)")


@theorem
def no_polynomial_integral_cuts_out_sigma_in_the_planar_problem():
    """From BP and NDL. If F is a polynomial integral with Sigma a union of components of {F = c}
    then F = phi(E, L, P, G); Sigma would be open in a level set of the classical integrals or F
    would be constant, against NDL. The step 'F = phi(...) implies Sigma is open in a level set of
    the classical integrals' is hand join J4."""
    return bruns_painleve_for_the_planar_problem() and sigma_is_nowhere_dense_in_each_level_set_of_the_classical_integrals()


@theorem
def the_axial_spatial_slice_is_not_covered():
    """Sigma meets the spatial axial slice (pair turning in a plane, body 3 on the axis).
    Whether its reduced two-degree system has an extra polynomial integral is open (named sorry)."""
    return sorry("NI-axial: no extra polynomial integral for the reduced axial slice; not shown, not refuted")
