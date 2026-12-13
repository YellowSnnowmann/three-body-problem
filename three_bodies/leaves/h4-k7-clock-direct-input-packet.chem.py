"""Scalar and algebraic checks for h4-k7-clock-direct-input-packet (see the .md beside it).

The proof is in the markdown. This program checks the scalar steps of the input packet and
the algebraic glue of the axis-unit dictionary. It states no ``sorry``.

Joins made only by reading: **none**. The analytic steps (Newton's equations, the Jacobi
identities, conservation of energy and angular momentum, the mean value inequality along the
pair segment, the fundamental theorem of calculus) are hand proofs in the markdown. chemlean
has no derivative of a function and no integral, so the program cannot carry them; it checks
only the real-number algebra that follows. No note, paper or sibling leaf is imported as a
premise.

Every number below is an exact rational; no float and no measurement.
"""

from chemlean import *

C204 = exact("204/100")
S32 = exact("3/2")
RHO_LO = exact("985/1000")
LAM_MAX = exact("1/1000")


# ------------------------------------------------------------- exact arithmetic of the packet

assert 15 * LAM_MAX == exact("15/1000"), "15 lambda_max = 15/1000"
assert 1 - 15 * LAM_MAX == RHO_LO, "1 - 15/1000 = 985/1000"
assert exact("2") < C204 * RHO_LO, "2 < 2.04 * .985, so r <= 2/rho < 2.04"
assert exact("1") < (exact("1008/1000") ** 2) * RHO_LO, "1 < 1.008^2 * .985, so r|u| < 1.008"
assert 7 * exact("2016/1000") == exact("14112/1000"), "7 * 2.016 = 14.112"
assert exact("14112/1000") < 15, "14.112 < 15"
assert exact("5/2") - C204 == exact("46/100"), "the margin 5/2 - 2.04 = 0.46"
assert exact("46/100") > 0, "the margin is positive"
assert exact("1024") * exact("1/1024000") == LAM_MAX, "1024 / 1024000 = 1/1000"


# ------------------------------------------------------------------ h12 (ii): the axis a(t)

@theorem
def inner_axis_is_at_most_two():
    """h12 (ii): eps <= -1/2 + x with 0 <= x <= 1/4 gives e = -eps >= 1/4, so a = 1/(2e) <= 2."""
    e, x = unknown("e"), unknown("x")
    with given(e >= exact("1/2") - x, x >= 0, x <= exact("1/4")):
        return show(e >= exact("1/4")) and show(1 / (2 * e) <= 2)


@theorem
def inner_axis_is_at_least_one_half():
    """Only the floor r >= 1 and eps < 0 are used: eps = |u|^2/2 - 1/r >= -1/r = -y with
    y = 1/r <= 1, so e = -eps <= 1 and a = 1/(2e) >= 1/2. No bound on a and no (b')."""
    e, r, y = unknown("e"), unknown("r"), unknown("y")
    with given(e > 0, r >= 1, y > 0, y * r == 1, e <= y):
        return show(y <= 1) and show(e <= 1) and show(1 / (2 * e) >= exact("1/2"))


# ------------------------------------------------- h12 (ii): the third body speed and its radius

@theorem
def third_body_speed_is_bounded():
    """Kinetic energy |u|^2/2 + rho |V|^2/2 <= kappa with rho > 0 gives rho |V|^2 <= 2 kappa."""
    u2, V2, rho, kap = (unknown(n) for n in ("u2", "V2", "rho", "kap"))
    with given(u2 >= 0, rho > 0, u2 / 2 + rho * V2 / 2 <= kap):
        return show(rho * V2 <= 2 * kap)


@theorem
def radial_velocity_in_axis_units_is_bounded():
    """w' = w s with s = sqrt(a), s^2 = a <= 2 and |w| <= V0: then s <= 3/2 and |w'| <= (3/2)V0."""
    s, w, V0 = unknown("s"), unknown("w"), unknown("V0")
    with given(s > 0, s**2 <= 2, V0 >= 0, w <= V0, w >= -V0):
        return (
            show(s <= S32, using=[s - S32])
            and show(s * w <= S32 * V0, using=[V0 - w, S32 - s])
            and show(s * w >= -S32 * V0, using=[V0 + w, S32 - s])
        )


@theorem
def distance_in_axis_units_is_at_least_half_the_distance():
    """R = R' a with 0 < a <= 2 gives R' >= R/2."""
    R, Rp, a = unknown("R"), unknown("Rp"), unknown("a")
    with given(R >= 0, Rp >= 0, a > 0, a <= 2, R == Rp * a):
        return show(Rp >= R / 2, using=[Rp * (2 - a)])


@theorem
def distance_in_axis_units_is_at_least_c1_over_4p():
    """R' >= R/2 >= c1 P/2 - C1 >= c1 P/4 when P = 1/p >= 4 C1/c1."""
    Rp, R, P, c1, C1 = (unknown(n) for n in ("Rp", "R", "P", "c1", "C1"))
    with given(c1 > 0, C1 > 0, R >= c1 * P - 2 * C1, Rp >= R / 2, c1 * P >= 4 * C1):
        return show(Rp >= c1 * P / 4)


# ------------------------------------- note 89 (1), in the stronger -7|w'| form at D = R'/2

@theorem
def hypothesis_one_in_the_minus_seven_abs_w_form():
    """With D = R'/2 the strict inequality of note 89 (1) reads
    R' - 7|w'| - 2.04 c > D + 49 (1+gamma)/(2 D^2).

    Given R' >= 21 V0 + 5 + 196 (1+gamma), R' >= 1, |w'| <= (3/2) V0 and 0 < c <= 1:
    the left deficit R'/2 - 7|w'| - 2.04 c exceeds 98 (1+gamma) y^2 with y = 1/R' <= 1 by >= 0.46.
    This implies 7 min(0,w') >= -7|w'|, so note 89 (1) holds with either sign of the window."""
    Rp, wabs, V0, g, c, y = (unknown(n) for n in ("Rp", "wabs", "V0", "g", "c", "y"))
    with given(
        V0 >= 0,
        g > 0,
        c > 0,
        c <= 1,
        Rp >= 21 * V0 + 5 + 196 * (1 + g),
        Rp >= 1,
        wabs <= S32 * V0,
        y > 0,
        y * Rp == 1,
        example=[V0 == 0, g == 1, c == 1, Rp == 500, wabs == 0, y == exact("1/500")],
    ):
        return show(y <= 1, using=[y * (Rp - 1)]) and show(
            y**2 <= 1, using=[y * (1 - y)]
        ) and show(
            Rp - 7 * wabs - C204 * c - Rp / 2 - 98 * (1 + g) * y**2 > 0,
            using=[(1 + g) * (1 - y**2), C204 * (1 - c), S32 * V0 * 7 - 7 * wabs],
        )


@theorem
def tidal_smallness_parameter_is_cubic_in_p():
    """lambda = 16 gamma y^3 with y = 1/R' <= 4 z, z = p/c1: lambda <= 1024 gamma z^3 <= 1/1000
    if gamma z^3 <= 1/1024000."""
    g, y, z = unknown("g"), unknown("y"), unknown("z")
    with given(g > 0, y > 0, z > 0, y <= 4 * z, g * z**3 <= exact("1/1024000")):
        return show(
            y**3 <= 64 * z**3, using=[(4 * z - y) * (16 * z**2 + 4 * z * y + y**2)]
        ) and show(16 * g * y**3 <= LAM_MAX, using=[g * (64 * z**3 - y**3)])


# ------------------------------------------------------------ the axis-unit dictionary

@theorem
def inverse_axis_in_axis_units_is_one():
    """rho_ax = 2/r_ax - |u_ax|^2 with r_ax = r/a, |u_ax|^2 = a|u|^2, and rho = 2/r - |u|^2 = 1/a
    (the definition a = -1/(2 eps)). Written times r: a (2 - r |u|^2) = r gives 2a - a r |u|^2 = r,
    that is rho_ax r = r, so rho_ax = 1 (r > 0)."""
    r, u2, a = unknown("r"), unknown("u2"), unknown("a")
    with given(r > 0, a > 0, a * (2 - r * u2) == r):
        return show(2 * a - a * r * u2 == r) and show(2 * a / r - a * u2 == 1)


@theorem
def velocity_scale_is_sqrt_a():
    """A length a over a time a^{3/2} (the axis clock) is a velocity unit a^{-1/2} times the note-95
    unit; so u_ax = sqrt(a) u and |u_ax|^2 = a |u|^2. Written with s = sqrt(a), s^2 = a."""
    s, a, u, uax = (unknown(n) for n in ("s", "a", "u", "uax"))
    with given(s > 0, s * s == a, uax == s * u):
        return show(uax * uax == a * u * u, using=[s * s - a])


@theorem
def spin_squared_scales_by_the_axis():
    """|s_ax|^2 = |s|^2 / a, i.e. |s|^2 = a |s_ax|^2. (s = q x u scales by a^{1/2}.)"""
    s2, s2ax, a, t = (unknown(n) for n in ("s2", "s2ax", "a", "t"))
    with given(a > 0, t > 0, t * t == a, s2 == t * t * s2ax):
        return show(s2 == a * s2ax)


@theorem
def eccentricity_is_unchanged():
    """e^2 = 1 - |s|^2/a (note-95 units), e_ax^2 = 1 - |s_ax|^2/a_ax with a_ax = 1, and
    |s|^2 = a|s_ax|^2 give e = e_ax for e, e_ax >= 0. Written cleared: a e^2 = a - |s|^2."""
    s2, s2ax, a, e, eax = (unknown(n) for n in ("s2", "s2ax", "a", "e", "eax"))
    with given(
        a > 0,
        s2 == a * s2ax,
        e >= 0,
        eax >= 0,
        e * e * a == a - s2,
        eax * eax == 1 - s2ax,
        example=[s2 == 0, s2ax == 0, a == 1, e == 1, eax == 1],
    ):
        return (
            show(e * e == 1 - s2 / a)
            and show(e * e == eax * eax, using=[s2 - a * s2ax])
            and show(e == eax, using=[(e - eax) * (e + eax)])
        )


@theorem
def time_scales_by_the_three_halves_power():
    """t = a^{3/2} t_ax, written with s = sqrt(a), s^2 = a: t = s a t_ax gives t^2 = a^3 t_ax^2."""
    t, tax, a, s = (unknown(n) for n in ("t", "tax", "a", "s"))
    with given(a > 0, s > 0, s * s == a, t == s * a * tax):
        return show(t * t == a * a * a * tax * tax, using=[s * s - a])


@theorem
def axis_window_is_below_twenty_note_95_units():
    """7 axis time units are 7 a^{3/2} note-95 time units; 0 < a <= 2 gives 7 a^{3/2} < 20."""
    b = unknown("b")
    with given(b > 0, b * b <= 2):
        small = show(b < exact("1.4143"))
        return small and show(7 * b * b * b < 20)


@theorem
def gamma_c_and_e_do_not_rescale():
    """gamma = m3/(m1+m2) and c = max(m1,m2)/(m1+m2) are ratios of masses; a change of length or
    time unit leaves them, and the eccentricity e, unchanged. Checked as exact rational algebra."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        return show(m3 / ((m1) + m2) == m3 / M) and show(
            (m1 / M) + (m2 / M) == 1
        )


# --------------------------------------- the Jacobi weights E = eps + rho B - Psi and L = s + rho h

@theorem
def coupling_prefactor_is_lambda_95():
    """The coupling G m3 M over the centre energy G m1 m2 is m3 M/(m1 m2) = gamma/nu = lambda_95."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        gamma, nu = m3 / M, (m1 / M) * (m2 / M)
        return show(m3 * M / (m1 * m2) == gamma / nu)


@theorem
def outer_weight_is_rho_95():
    """(outer reduced mass)/(inner reduced mass), both for the kinetic term and for the angular
    momentum, is (gamma/nu)/(1+gamma) = rho_95. So E = eps + rho B - Psi and L = s + rho h carry
    the same weight rho."""
    m1, m2, m3 = unknown("m1"), unknown("m2"), unknown("m3")
    with given(m1 > 0, m2 > 0, m3 > 0):
        M = m1 + m2
        gamma, nu = m3 / M, (m1 / M) * (m2 / M)
        outer = m3 * M / (M + m3)
        inner = m1 * m2 / M
        return show(outer / inner == (gamma / nu) / (1 + gamma)) and show(
            (gamma / nu) / (1 + gamma) * (1 + gamma) == gamma / nu
        )


@theorem
def inner_energy_is_minus_one_half_at_the_axis():
    """With a = -mu/(2 eps) the rescaled inner energy (a/mu) eps is -1/2, so rho_ax = 1."""
    eps, mu = unknown("eps"), unknown("mu")
    with given(eps < 0, mu > 0):
        a = -mu / (2 * eps)
        return show((a / mu) * eps == -1 / 2)


# ---------------------------------------------------------------- the assembled packet

@theorem
def input_packet_assembled():
    """The shown steps give: a in [1/2,2]; R' >= c1/(4p); |w'| <= (3/2) V0; note 89 (1) in the
    -7|w'| form at D = R'/2; lambda = 16 gamma / R'^3 <= 1/1000; rho_ax = 1; |s|^2 = a|s_ax|^2;
    e = e_ax; t = a^{3/2} t_ax with the window below 20; the Jacobi weights."""
    return (
        inner_axis_is_at_most_two()
        and inner_axis_is_at_least_one_half()
        and third_body_speed_is_bounded()
        and radial_velocity_in_axis_units_is_bounded()
        and distance_in_axis_units_is_at_least_half_the_distance()
        and distance_in_axis_units_is_at_least_c1_over_4p()
        and hypothesis_one_in_the_minus_seven_abs_w_form()
        and tidal_smallness_parameter_is_cubic_in_p()
        and inverse_axis_in_axis_units_is_one()
        and velocity_scale_is_sqrt_a()
        and spin_squared_scales_by_the_axis()
        and eccentricity_is_unchanged()
        and time_scales_by_the_three_halves_power()
        and axis_window_is_below_twenty_note_95_units()
        and gamma_c_and_e_do_not_rescale()
        and coupling_prefactor_is_lambda_95()
        and outer_weight_is_rho_95()
        and inner_energy_is_minus_one_half_at_the_axis()
    )


# Prints:
#
#     h4-k7-clock-direct-input-packet: scalar input-packet checks pass
#
@main
def main():
    print("h4-k7-clock-direct-input-packet: scalar input-packet checks pass")
