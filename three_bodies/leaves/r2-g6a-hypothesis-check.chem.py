"""Scalar steps of r2-g6a-hypothesis-check (see the markdown beside it).

Joins by reading, which no program here checks: (1) the Jacobi reduction of note 95 section 1, so
that the kinetic energy is |u|^2/2 + rho |V|^2/2 and E = eps + rho B - Psi; (2) h12 (i) and (ii):
r = d12 >= 1, R >= c1/p - 2C1, eps <= -1/2 + C p^2, E <= -1/4, gaps >= 1 on the prefix; (3) the
rescaling of note 89 section 1 to length unit a (R' = R/a, w' = w sqrt(a)), and the form of
hypothesis (1) of note 89 with D = R'/2. Each theorem checks only a real-number step.
"""

from chemlean import *


@theorem
def inner_axis_is_at_most_two():
    """If eps <= -1/2 + x with 0 <= x <= 1/4 then e = -eps >= 1/4, so a = 1/(2e) <= 2."""
    e, x = unknown("e"), unknown("x")
    with given(e >= exact("1/2") - x, x >= 0, x <= exact("1/4")):
        return show(e >= exact("1/4")) and show(1 / (2 * e) <= 2)


@theorem
def inner_axis_is_at_least_one_half():
    """Vis-viva. eps = |u|^2/2 - 1/r >= -1/r. With e = -eps > 0 this is e <= 1/r, and r >= 1 gives e <= 1.

    So a = 1/(2e) >= 1/2. Only the floor r >= 1 is used, not any bound on a.
    """
    e, r, y = unknown("e"), unknown("r"), unknown("y")
    with given(e > 0, r >= 1, y > 0, y * r == 1, e <= y):
        return show(y <= 1) and show(e <= 1) and show(1 / (2 * e) >= exact("1/2"))


@theorem
def velocity_of_the_third_body_is_bounded():
    """Kinetic energy |u|^2/2 + rho |V|^2/2 <= kappa, with rho > 0, gives |V|^2 <= 2 kappa / rho."""
    u2, V2, rho, kap = (unknown(n) for n in ("u2", "V2", "rho", "kap"))
    with given(u2 >= 0, rho > 0, u2 / 2 + rho * V2 / 2 <= kap):
        return show(rho * V2 <= 2 * kap)


@theorem
def radial_velocity_in_a_units_is_bounded():
    """w' = w s with s^2 = a <= 2 and |w| <= V0: then s <= 3/2 and |w'| <= 3/2 V0 (>= sqrt 2 V0)."""
    s, w, V0 = unknown("s"), unknown("w"), unknown("V0")
    with given(s > 0, s**2 <= 2, V0 >= 0, w <= V0, w >= -V0):
        return (
            show(s <= exact("3/2"), using=[s - exact("3/2")])
            and show(s * w <= exact("3/2") * V0, using=[V0 - w, exact("3/2") - s])
            and show(s * w >= -exact("3/2") * V0, using=[V0 + w, exact("3/2") - s])
        )


@theorem
def distance_in_a_units_is_at_least_half_the_distance():
    """R = R' a with 0 < a <= 2 gives R' >= R/2."""
    R, Rp, a = unknown("R"), unknown("Rp"), unknown("a")
    with given(R >= 0, Rp >= 0, a > 0, a <= 2, R == Rp * a):
        return show(Rp >= R / 2, using=[Rp * (2 - a)])


@theorem
def distance_in_a_units_is_at_least_c1_over_4p():
    """R' >= R/2 >= c1 P / 2 - C1 >= c1 P / 4 when P = 1/p >= 4 C1 / c1."""
    Rp, R, P, c1, C1 = (unknown(n) for n in ("Rp", "R", "P", "c1", "C1"))
    with given(c1 > 0, C1 > 0, R >= c1 * P - 2 * C1, Rp >= R / 2, c1 * P >= 4 * C1):
        return show(Rp >= c1 * P / 4)


@theorem
def hypothesis_one_with_D_equal_R_over_two():
    """With D = R'/2: R' + 7 w - 2.04 c - D - 49(1+g)/(2 D^2) > 0.

    Given R' >= 21 V0 + 5 + 196 (1+g), R' >= 1, w >= -3/2 V0 (so 7 min(0,w) >= -21/2 V0), c <= 1.
    The last term is 98 (1+g) y^2 with y = 1/R' <= 1, hence at most 98 (1+g).
    """
    Rp, w, V0, g, c, y = (unknown(n) for n in ("Rp", "w", "V0", "g", "c", "y"))
    with given(
        V0 >= 0,
        g > 0,
        c > 0,
        c <= 1,
        Rp >= 21 * V0 + 5 + 196 * (1 + g),
        Rp >= 1,
        w >= -exact("3/2") * V0,
        y > 0,
        y * Rp == 1,
        example=[V0 == 0, g == 1, c == 1, Rp == 500, w == 0, y == exact("1/500")],
    ):
        return show(y <= 1, using=[y * (Rp - 1)]) and show(y**2 <= 1, using=[y * (1 - y)]) and show(
            Rp + 7 * w - exact("2.04") * c - Rp / 2 - 98 * (1 + g) * y**2 > 0,
            using=[(1 + g) * (1 - y**2)],
        )


@theorem
def tidal_smallness_parameter_is_cubic_in_p():
    """lambda = 16 g y^3 with y = 1/R' <= 4 z, z = p/c1: lambda <= 1024 g z^3 <= .001 if g z^3 <= 1/1024000."""
    g, y, z = unknown("g"), unknown("y"), unknown("z")
    with given(g > 0, y > 0, z > 0, y <= 4 * z, g * z**3 <= exact("1/1024000")):
        return show(y**3 <= 64 * z**3, using=[(4 * z - y) * (16 * z**2 + 4 * z * y + y**2)]) and show(
            16 * g * y**3 <= exact("1/1000"), using=[g * (64 * z**3 - y**3)]
        )


@theorem
def hypothesis_check_assembled():
    """The shown steps give: a in [1/2, 2], R' >= c1/(4p), |w'| <= 3/2 V0, hypothesis (1), lambda <= .001."""
    return (
        inner_axis_is_at_most_two()
        and inner_axis_is_at_least_one_half()
        and velocity_of_the_third_body_is_bounded()
        and radial_velocity_in_a_units_is_bounded()
        and distance_in_a_units_is_at_least_half_the_distance()
        and distance_in_a_units_is_at_least_c1_over_4p()
        and hypothesis_one_with_D_equal_R_over_two()
        and tidal_smallness_parameter_is_cubic_in_p()
    )
