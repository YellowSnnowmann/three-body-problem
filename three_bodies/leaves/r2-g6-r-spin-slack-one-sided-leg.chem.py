"""Lemma r2-g6-r-spin-slack-one-sided-leg.  See r2-g6-r-spin-slack-one-sided-leg.md.

Checked here: the identities and inequalities the markdown uses.
Joins by reading, not checked here (named sorries below, and listed in the markdown):
  r1_tail_imports   the tidal bound |U| <= 16 m3 a / R^3 and the monotone clock with
                    v^2 >= 3K/(2R) on the leg (r1-parabolic-asymptotics.md, hand joins J1, J2).
  r_ode_contradiction  r'' <= -c < 0 for all later times contradicts r >= d (calculus).
No float run is used.
"""

from chemlean import *

# 1. The radial equation: r'' r^3 = s^2 - kappa r + r^3 (q.U)/r, from q'' = -kappa q/r^3 + U,
#    r r'' = |u|^2 - r'^2 + q.q'', |u|^2 r^2 - (q.u)^2 = s^2 (planar components).
q1, q2, u1, u2, k, r = (unknown(n) for n in ("q1", "q2", "u1", "u2", "k", "r"))
U1, U2 = unknown("U1"), unknown("U2")


@theorem
def the_second_derivative_of_the_gap_is_spin_term_minus_kepler_plus_tide():
    """r r'' = s^2/r^2 - k/r + q.U, with r' = q.u/r and q'' = -k q/r^3 + U."""
    s = q1 * u2 - q2 * u1
    with given(r > 0, r * r == q1**2 + q2**2):
        rdot = (q1 * u1 + q2 * u2) / r
        qpp1 = -k * q1 / r**3 + U1
        qpp2 = -k * q2 / r**3 + U2
        rr = (u1**2 + u2**2) - rdot**2 + q1 * qpp1 + q2 * qpp2
        return show(rr == s**2 / r**2 - k / r + q1 * U1 + q2 * U2)


# 2. Sign of the spin term.  With r >= d, r < a, s^2 < k d  (k = kappa):
#    s^2 - k r <= s^2 - k d < 0, hence (s^2 - k r)/r^3 <= (s^2 - k d)/a^3.
s2, kd, rr_, a3, d_ = (unknown(n) for n in ("s2", "kd", "rr", "a3", "dd"))


@theorem
def the_spin_term_is_negative_and_bounded_by_the_apocentre_cube():
    """s^2 < k d, d <= r, r^3 <= a3, r > 0 imply (s^2 - k r)/r^3 <= (s^2 - k d)/a3 < 0."""
    with given(s2 < k * d_, d_ <= rr_, rr_ > 0, rr_**3 <= a3, d_ > 0, k > 0):
        neg = show(s2 - k * rr_ < 0)
        upper = show((s2 - k * rr_) / rr_**3 <= (s2 - k * d_) / a3)
        return neg and upper


# 3. The numerical slack.  Let kk = k d (called kd), sigma = |s(t)|,
#    delta = c_s R^-3/2 <= sqrt(kd)/8.
#    If (sigma + delta)^2 > 15 kd/16 and sigma + delta > 0 then sigma + delta > (37/40) sqrt(kd),
#    because (37/40)^2 = 1369/1600 < 15/16.  Write w = sqrt(kd) > 0.
w, sig, dl = unknown("w"), unknown("sig"), unknown("dl")


@theorem
def the_square_root_step_gives_thirty_seven_fortieths():
    """(sig+dl)^2 > 15 w^2/16, sig+dl > 0, w > 0  imply  sig+dl > 37 w/40."""
    with given(sig + dl > 0, w > 0, (sig + dl) ** 2 > exact("15/16") * w**2):
        return show(sig + dl > exact("37/40") * w)


@theorem
def the_spin_floor_is_four_fifths_of_root_kd():
    """sig+dl > 37 w/40 and dl <= w/8  imply  sig > 4 w/5 and sig^2 > 16 w^2/25."""
    with given(sig + dl > exact("37/40") * w, dl <= w / 8, w > 0, sig >= 0):
        first = show(sig > exact("4/5") * w)
        second = show(sig**2 > exact("16/25") * w**2)
        return first and second


@theorem
def the_slack_numbers_are_consistent():
    """(37/40)^2 < 15/16, and 37/40 - 1/8 = 4/5."""
    first = show(exact("37/40") ** 2 < exact("15/16"))
    second = show(exact("37/40") - exact("1/8") == exact("4/5"))
    return first and second


# 4. Choice of R0.  32 m3 a^4 / R^3 <= kd/16 iff R^3 >= 512 m3 a^4 / kd.
m3, a, R = unknown("m3"), unknown("a"), unknown("R")


@theorem
def the_cube_condition_on_R_gives_the_tide_budget():
    """R^3 >= 512 m3 a^4 / kd, kd > 0, R > 0  imply  32 m3 a^4 <= (kd/16) R^3."""
    with given(kd > 0, R > 0, R**3 * kd >= 512 * m3 * a**4):
        return show(32 * m3 * a**4 * 16 <= kd * R**3)


# 5. Why the tide is below half the spin term.  If g >= 32 m3 a^4 / R^3 then
#    g/a^3 - 16 m3 a / R^3 >= g/(2 a^3), since 16 m3 a / R^3 <= g/(2 a^3).
g = unknown("g")
a_ = unknown("aa", above=0)


@theorem
def the_tide_is_at_most_half_the_spin_term_when_g_is_large():
    """g R^3 >= 32 m3 a^4, a > 0, R > 0  imply  16 m3 a/R^3 <= g/(2 a^3)."""
    with given(a_ > 0, R > 0, g * R**3 >= 32 * m3 * a_**4):
        return show(16 * m3 * a_ * 2 * a_**3 <= g * R**3)


# 6. The rate integral: d/drho of (-2/3) rho^(-3/2) is rho^(-5/2) (power rule on a monomial).
rho = unknown("rho", above=0)


@theorem
def the_rate_integral_constant_is_two_thirds():
    """sqrt(2/(3K)) * (2/3) = c_J of r1, squared: c_J^2 = 8/(27 K)."""
    K = unknown("K", above=0)
    return show(((exact("2/3")) ** 2) * (2 / (3 * K)) == 8 / (27 * K))


# 7. Eccentricity floor: e >= e_inf - c4 R^-3/2 >= e_inf/2 when c4 R^-3/2 <= e_inf/2.
e, einf, err = unknown("e"), unknown("einf"), unknown("err")


@theorem
def the_eccentricity_is_at_least_half_the_limit():
    """|e - einf| <= err, err <= einf/2  imply  e >= einf/2."""
    with given(e - einf >= -err, err <= einf / 2):
        return show(e >= einf / 2)


# Named sorries.
@theorem
def r1_tail_imports():
    """On the leg t >= t_* (R > S, nearest pair fixed): |U| <= 16 m3 a / R^3, R' > 0,
    v^2 >= 3K/(2R)."""
    return sorry(
        "r1-parabolic-asymptotics.md sections 2 to 3 "
        "(Taylor bound constant 6, integration in R): hand joins J1, J2"
    )


@theorem
def r_ode_contradiction():
    """r'' <= -c < 0 on [T, inf) forces r to -inf, contradicting r >= d."""
    return sorry("elementary calculus: r'(t) <= r'(T) - c (t - T)")
