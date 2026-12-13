from chemlean import *

# Lemma f3-never-near-without-negative-pair-energy.
# See f3-never-near-without-negative-pair-energy.md.
#
# Joins by reading, not checked here:
#  J1. |x'|^2 = r'^2 + c^2/r^2 for r > 0 (polar split of the pair's velocity).
#  J2. r is continuous, so a path from r > d to r < d meets d (intermediate value).
#  J3. The pair is 2-body plus the perturbation f from the leaver.
# What is checked: the algebra at the moment r = d, and the tail integral.

d = unknown("d", "m", above=0)
g = unknown("g", "m^3 s^-2", above=0)
c = unknown("c", "m^2 s^-1", above=0)
p = unknown("p", "m^2 s^-1", above=0)
h = unknown("h", "m^2 s^-2")
q = unknown("q", "m^2 s^-2")  # any sign
rp2 = unknown("rp2", "m^2 s^-2", above=0)  # r'^2 >= 0


@theorem
def at_distance_d_the_inequality_would_fail():
    """At r = d: 2 h d^2 = d^2 r'^2 + c^2 - 2 g d (J1). With c >= p > 0, h <= q: p^2 <= 2 q d^2 + 2 g d."""
    with given(
        2 * h * d**2 == d**2 * rp2 + c**2 - 2 * g * d,
        c >= p,
        h <= q,
    ):
        cc = c**2 - p**2 >= 0  # (c - p)(c + p) >= 0, both factors >= 0
        hh = d**2 * (q - h) >= 0  # d^2 > 0 times a fact that is >= 0
        rr = d**2 * rp2 >= 0
        return show(p**2 <= 2 * q * d**2 + 2 * g * d, using=[cc, hh, rr])


@theorem
def the_test_says_the_opposite():
    """The test p^2 > 2 q d^2 + 2 g d. Nothing about the sign of q is used."""
    with given(p**2 > 2 * q * d**2 + 2 * g * d):
        return show(not (p**2 <= 2 * q * d**2 + 2 * g * d))


# The tail integral of the h-bound: I2 = k (A v + u L0) / (2 v^2 L0^2) for
# the integral from 0 to infinity of k (A + u t) / (L0 + v t)^3 dt.  By hand;
# checked here only as one exact number (all unknowns 1, value 1). This is a spot check of the
# closed form, not a proof of it.
@theorem
def tail_integral_closed_form_spot_check():
    # k = A = u = v = L0 = 1: integral of (1 + t)/(1 + t)^3 = 1/(1+t)^2 is 1.
    k_, A_, u_, v_, L_ = (exact("1"),) * 5
    return k_ * (A_ * v_ + u_ * L_) / (2 * v_**2 * L_**2) == exact("1")


# The spin tail. With r <= A + u t it is log divergent (coefficient k u^2 / v^3), so the
# crude bound gives no uniform p. What is open is named here, and is not shown.
@theorem
def spin_tail_is_finite_when_the_pair_grows_slower_than_linearly():
    """OPEN: the integral of k r(t)^2 / (L0 + v t)^3 is finite if r(t) <= C (1 + t)^a with a < 1."""
    return sorry("integral of r^2 / L^3 converges for sublinear r; and sublinear r is not shown for h up to q > 0")


@main
def show_it():
    print("core inequality checked")
