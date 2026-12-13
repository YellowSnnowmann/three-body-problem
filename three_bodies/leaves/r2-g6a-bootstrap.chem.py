"""Scalar steps of the leaf r2-g6a-bootstrap (note 89 section 2; see r2-g6a-bootstrap.md).

Joins by reading, not checked here (each is a named sorry below):
  J1  The equations of motion in the units G(m1+m2)=1, and the algebra
      q'' = -q/r^3 + T, Y'' = -(1+g)(mu1 F(x1) + mu2 F(x2)), |x_i| <= c r.
  J2  |DF| = 2/|w|^3 (eigenvalues of the Hessian of 1/|w|), the mean value inequality along
      the segment, and R'' >= (|Y'|^2 - R'^2)/R + Y.Y''/R >= -|Y''| (Cauchy-Schwarz).
  J3  Continuity of rho and R, closedness of the set where the closed bounds hold, and the
      first-exit conclusion (the sup is 7). The topology is by hand in the .md.
  J4  Time reversal maps a solution to a solution and w0 to -w0.
No float is used. Every number is an exact rational.
"""

from chemlean import *

RHO_LO = exact("985/1000")  # rho >= 1 - .015


@theorem
def r_below_2_04():
    """r <= 2/rho <= 2/.985 < 2.04."""
    return exact("2") < exact("204/100") * RHO_LO


@theorem
def speed_below_1_008():
    """r^2 |u|^2 = 2r - rho r^2 <= 1/rho <= 1/.985 < 1.008^2."""
    return exact("1") < exact("1008/1000") ** 2 * RHO_LO


@theorem
def max_of_2r_minus_rho_r2():
    """rho (2r - rho r^2) = 1 - (1 - rho r)^2 <= 1."""
    r, rho = unknown("r"), unknown("rho")
    with given(r > 0, rho > 0):
        return show(rho * (2 * r - rho * r * r) == 1 - (1 - rho * r) ** 2) and show(
            rho * (2 * r - rho * r * r) <= 1
        )


@theorem
def rho_drift_below_15_lambda():
    """|rho'| <= 2 * 1.008 lambda = 2.016 lambda; 7 * 2.016 = 14.112 < 15.
    (The 14.1 of the task text is a rounding: 14.112 is the exact product.)"""
    return 2 * exact("1008/1000") == exact("2016/1000") and 7 * exact("2016/1000") < 15


@theorem
def lambda_small_gives_015():
    """15 lambda <= 15/1000 = .015 = 1 - .985, so |rho-1| < 15 lambda gives rho > .985 - ..."""
    return 15 * exact("1/1000") == exact("15/1000") and 1 - exact("15/1000") == RHO_LO


@theorem
def radial_trial_bound_closes():
    """For 0 <= t <= 7, K >= 0, R(t) >= R0 + w0 t - K t^2/2 > D + 2.04 c
    when R0 + 7 min(0,w0) - 2.04 c > D + 49 K/2 (here K = (1+g)/D^2). Two cases on the sign of w0."""
    R0, w0, t, K, D, c = (unknown(n) for n in ("R0", "w0", "t", "K", "D", "c"))
    with given(
        t >= 0,
        t <= 7,
        K >= 0,
        w0 >= 0,
        R0 - exact("204/100") * c > D + 49 * K / 2,
    ):
        a = show(R0 + w0 * t - K * t * t / 2 > D + exact("204/100") * c)
    with given(
        t >= 0,
        t <= 7,
        K >= 0,
        w0 <= 0,
        R0 + 7 * w0 - exact("204/100") * c > D + 49 * K / 2,
    ):
        b = show(R0 + w0 * t - K * t * t / 2 > D + exact("204/100") * c)
    return a and b


@theorem
def segment_distance_exceeds_D():
    """|Y - z| >= R - |z| >= R - c r > R - 2.04 c > D for z on the pair segment, c > 0, r < 2.04."""
    R, c, r, D = (unknown(n) for n in ("R", "c", "r", "D"))
    with given(c > 0, r < exact("204/100"), R - exact("204/100") * c > D):
        return show(R - c * r > D)


@theorem
def dynamical_joins():
    """J1 to J4 above."""
    return (
        sorry("J1: q'' = -q/r^3 + T, Y'' = -(1+g)(mu1 F(x1) + mu2 F(x2)), |x_i| <= c r")
        and sorry("J2: |DF| = 2/|w|^3, mean value inequality, R'' >= -|Y''|")
        and sorry("J3: continuity and first-exit conclusion on [0,7]")
        and sorry("J4: time reversal sends w0 to -w0 and keeps rho, r, |u|, T")
    )
