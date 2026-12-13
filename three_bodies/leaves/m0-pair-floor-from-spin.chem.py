from chemlean import *

# Lemma m0-pair-floor-from-spin.  See m0-pair-floor-from-spin.md.
#
# Joins by reading, not checked here:
#  J1. |q x u|^2 <= |q|^2 |u|^2 (Lagrange identity, |q x u|^2 + (q.u)^2 = |q|^2 |u|^2).
#  J2. the tide step |ds/dt| <= r |U| and |U| <= 16 a / R^3 (note 41 section 1, read).
#  J3. the integral of dt/R^3 over the excursion is bounded by the caller.

r = unknown("r", "m", above=0)
kappa = unknown("kappa", "m^3 s^-2", above=0)
s2 = unknown("s2", "m^4 s^-2", above=0)  # |s|^2
u2 = unknown("u2", "m^2 s^-2", above=0)  # |u|^2


@theorem
def floor_non_strict():
    """eps <= 0 and s^2 <= r^2 u^2 give 2 kappa r >= s^2, i.e. r >= s^2/(2 kappa)."""
    # Step 1: eps <= 0 times 2 r is u2 r <= 2 kappa.  Step 2: s2 <= r (r u2) <= 2 kappa r.
    with given(u2 * r <= 2 * kappa, s2 <= r**2 * u2):
        step = r * (2 * kappa - u2 * r) >= 0  # r > 0 times a fact that is >= 0
        return show(2 * kappa * r >= s2, using=[step])


@theorem
def energy_sign_times_r():
    w = kappa / r  # w * r == kappa
    with given(u2 / 2 - w <= 0, w * r == kappa):
        step = r * (w - u2 / 2) >= 0
        return show(u2 * r <= 2 * kappa, using=[step])


@theorem
def floor_strict_when_bound():
    """eps < 0 gives the strict floor."""
    with given(u2 * r < 2 * kappa, s2 <= r**2 * u2):
        step = r * (2 * kappa - u2 * r) > 0
        return show(2 * kappa * r > s2, using=[step])


# The strict claim at eps = 0 is false: parabolic at pericentre (u perpendicular
# to q, u2 = 2 kappa / r, s2 = r^2 u2) gives 2 kappa r == s2 exactly.
@theorem
def equality_attained_at_parabolic_pericentre():
    u2_par = 2 * kappa / r
    s2_par = r**2 * u2_par
    return (u2_par / 2 - kappa / r == 0) and (s2_par == 2 * kappa * r)


# Exact rational test for the caller: the floor d against s^2/(2 kappa).
@theorem
def exact_test_example():
    d, k, s = exact("1/10"), exact("1"), exact("1/5")
    # d vs s^2/(2k): 1/10 vs 1/50, so a pair with eps <= 0 and spin s cannot be below 1/50.
    return s**2 / (2 * k) == exact("1/50") and d > s**2 / (2 * k)


# Spin floor on an excursion, then distance floor.  s0 = |s| at the start,
# T = elapsed time, M = sup of 16 a^2 / R^3 on the excursion (so |s'| <= M).
s0 = unknown("s0", "m^2 s^-1", above=0)
M = unknown("M", "m^2 s^-2", above=0)
T = unknown("T", "s", above=0)
sn = unknown("sn", "m^2 s^-1", above=0)  # |s| at time T


@theorem
def spin_lower_bound_gives_distance_floor():
    """|sn| >= s0 - M T (J2, J3) and eps <= 0 with s0 > M T give r > ... floor."""
    with given(sn >= s0 - M * T, s0 > M * T, sn**2 <= r**2 * u2, u2 * r <= 2 * kappa):
        a = s0 - M * T
        sq = sn**2 - a**2 >= 0  # (sn - a)(sn + a) >= 0, both factors >= 0
        step = r * (2 * kappa - u2 * r) >= 0
        return show(2 * kappa * r >= a**2, using=[sq, step])


@main
def show_it():
    print("floor_non_strict and companions checked")
