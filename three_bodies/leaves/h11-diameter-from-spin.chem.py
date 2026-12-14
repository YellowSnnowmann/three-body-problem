"""Scalar and vector steps of the leaf h11-diameter-from-spin (H1, note 184 section 1).

Joins by reading, not checked here (each is a named sorry below):
  J1  E, L of notes 95/183 are the total energy and spin over the reduced
      mass mu12; so E = 1/2|u|^2 + rho/2 |V|^2 - sum_ij w_ij / r_ij with
      w_12 = 1, w_13 = m3/m2, w_23 = m3/m1 (checked by hand in the .md).
      The mass-ratio algebra is not reachable here: alpha = m1/(m1+m2) lies
      strictly between 0 and 1, and a chemlean `given` has to name a
      whole-number case, so no case witnesses the division. The velocity and
      spin transformation is a source join in any event.
  J3  The three gaps are continuous in time, so the set where pair 12 is the
      unique nearest pair is open and its complement is open. No chemlean rule
      shows that a continuous gap difference which is nonzero at one time stays
      nonzero on a connected interval: `hits` only shows a first zero of a level
      that rises at a fixed positive rate, which is the opposite direction.
  J2 (cross-product norms, the pair centre inside the diameter) and the
      triangle-inequality half of J3 are now checked below with vectors.
"""

from chemlean import *


@theorem
def speeds_are_bounded_by_the_total_weight():
    """T = E + sum w_i x_i, E <= 0, 0 < x_i <= 1 (gaps >= 1) give T <= W."""
    w1, w2, w3, x1, x2, x3, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= 1, x2 <= 1, x3 <= 1, E <= 0, T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, E == exact("-1/2"), T == exact("5/2")]):
        return show(T <= w1 + w2 + w3)


@theorem
def nearest_gap_is_bounded():
    """-E <= sum w_i x_i <= W xm, with xm the largest 1/gap and E <= -1/3."""
    w1, w2, w3, x1, x2, x3, xm, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "xm", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= xm, x2 <= xm, x3 <= xm, T >= 0, E <= exact("-1/3"),
               T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, xm == 1, E == exact("-1/2"), T == exact("5/2")]):
        # 1/3 <= -E <= sum w x <= W xm, i.e. the nearest gap 1/xm is <= 3 W
        return show(3 * (w1 + w2 + w3) * xm >= 1)


@theorem
def cauchy_step_for_the_spin_sum():
    """(a + rho b)^2 <= (1+rho)(a^2 + rho b^2)."""
    a, b, rho = unknown("a"), unknown("b"), unknown("rho")
    with given(rho > 0, example=[a == 1, b == 1, rho == 1]):
        return show((1 + rho) * (a**2 + rho * b**2) - (a + rho * b) ** 2 >= 0)


@theorem
def diameter_is_at_least_spin_over_speed():
    """Lc <= D (a + rho b), a^2 + rho b^2 <= 2W, Lc p = rho sqrtK give
    2 W (1+rho) D^2 p^2 >= rho^2 K.  Here k stands for sqrtK."""
    a, b, rho, D, Lc, p, W, k = (
        unknown(n) for n in ("a", "b", "rho", "D", "Lc", "p", "W", "k")
    )
    with given(a >= 0, b >= 0, rho > 0, D > 0, Lc > 0, p > 0, W > 0, k > 0,
               Lc <= D * (a + rho * b), a**2 + rho * b**2 <= 2 * W,
               Lc * p == rho * k,
               example=[a == 1, b == 0, rho == 1, D == 1, Lc == 1, p == 1, W == 1, k == 1]):
        S2 = (a + rho * b) ** 2
        step = cauchy_step_for_the_spin_sum()
        return step and show(S2 <= (1 + rho) * 2 * W) and show(
            2 * W * (1 + rho) * D**2 * p**2 >= rho**2 * k**2
        )


@theorem
def two_small_gaps_cap_the_diameter():
    """A tie g1 = g2 = m of the nearest gaps gives max gap <= 2m."""
    g1, g2, g3, m = (unknown(n) for n in ("g1", "g2", "g3", "m"))
    with given(g1 == m, g2 == m, g3 <= g1 + g2, g1 > 0,
               example=[g1 == 1, g2 == 1, g3 == 1, m == 1]):
        return show(g3 <= 2 * m)


@theorem
def inner_spin_is_bounded_by_the_norms():
    """J2a: |q x u| <= |q||u|, the inner pair's spin bounded by its lengths."""
    q = vector(unknown("qx"), unknown("qy"), unknown("qz"))
    u = vector(unknown("ux"), unknown("uy"), unknown("uz"))
    return show(
        sqrt(norm_squared(cross(q, u)))
        <= sqrt(norm_squared(q)) * sqrt(norm_squared(u))
    )


@theorem
def outer_spin_is_bounded_by_the_norms():
    """J2b: |Y x V| <= |Y||V|, the outer pair's spin about the pair centre."""
    Y = vector(unknown("Yx"), unknown("Yy"), unknown("Yz"))
    V = vector(unknown("Vx"), unknown("Vy"), unknown("Vz"))
    return show(
        sqrt(norm_squared(cross(Y, V)))
        <= sqrt(norm_squared(Y)) * sqrt(norm_squared(V))
    )


@theorem
def pair_centre_lies_inside_the_diameter():
    """J2c: Y = x3 - (alpha x1 + beta x2), alpha,beta >= 0, alpha+beta = 1,
    and |x3-x1|, |x3-x2| <= D give |Y|^2 <= D^2; r = |x1-x2| <= D is a gap."""
    x1 = vector(unknown("x1x"), unknown("x1y"), unknown("x1z"))
    x2 = vector(unknown("x2x"), unknown("x2y"), unknown("x2z"))
    x3 = vector(unknown("x3x"), unknown("x3y"), unknown("x3z"))
    al, be, D = unknown("al"), unknown("be"), unknown("D")
    Y = x3 - (x1 * al + x2 * be)
    with given(al >= 0, be >= 0, al + be == 1, D >= 0,
               norm_squared(x3 - x1) <= D**2, norm_squared(x3 - x2) <= D**2):
        return show(norm_squared(Y) <= D**2)


@theorem
def a_bounded_square_gives_a_bounded_length():
    """J2d: R >= 0, D >= 0 and R^2 <= D^2 give R <= D, so r <= D and R <= D."""
    R, D = unknown("R"), unknown("D")
    with given(R >= 0, D >= 0, R**2 <= D**2):
        return show(R <= D)


@theorem
def gaps_obey_the_triangle_inequality():
    """J3a: with a = x2-x1 and b = x1-x3, |a+b| <= |a|+|b|, so g23 <= g12+g13."""
    a = vector(unknown("ax"), unknown("ay"), unknown("az"))
    b = vector(unknown("bx"), unknown("by"), unknown("bz"))
    return show(
        sqrt(norm_squared(a + b)) <= sqrt(norm_squared(a)) + sqrt(norm_squared(b))
    )


@theorem
def jacobi_energy_and_spin_are_the_notes():
    """J1 (source join, not machine-checked): E and L of notes 95/183 are the
    total energy and spin over mu12, with weights 1, m3/m2, m3/m1."""
    return sorry(
        "J1: E and L of notes 95/183 are total energy and spin over mu12, "
        "weights 1, m3/m2, m3/m1; the mass ratios are positive proper fractions "
        "that no whole-number `given` case can witness, and the velocity and spin "
        "transformation is a source join"
    )


@theorem
def nearest_pair_tie_is_an_interval_crossing():
    """J3 (analytic join, not machine-checked): gaps are continuous, so a tie of
    nearest gaps is an interval-crossing. `hits` shows the opposite direction."""
    return sorry(
        "J3: gaps are continuous in time and the sets with a unique nearest pair "
        "are open, so a tie of nearest gaps is an interval-crossing; `hits` only "
        "shows a first zero of a level rising at a fixed positive rate and cannot "
        "show that a continuous gap difference that is nonzero at one time stays "
        "nonzero on the connected prefix"
    )


@theorem
def h11_chain():
    """Speeds, nearest gap, diameter and uniqueness of the nearest pair, from J1 to J3."""
    return (
        speeds_are_bounded_by_the_total_weight()
        and nearest_gap_is_bounded()
        and diameter_is_at_least_spin_over_speed()
        and two_small_gaps_cap_the_diameter()
        and inner_spin_is_bounded_by_the_norms()
        and outer_spin_is_bounded_by_the_norms()
        and pair_centre_lies_inside_the_diameter()
        and a_bounded_square_gives_a_bounded_length()
        and gaps_obey_the_triangle_inequality()
        and jacobi_energy_and_spin_are_the_notes()
        and nearest_pair_tie_is_an_interval_crossing()
    )
