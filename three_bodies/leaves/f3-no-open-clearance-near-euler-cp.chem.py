from chemlean import *

# Lemma f3-no-open-clearance-near-euler-cp.  See f3-no-open-clearance-near-euler-cp.md.
#
# What this file checks: the Kepler step. A bound pair with spin c and energy -hn has its
# pericentre q between c^2/(2 mu) and c^2/mu. The task said "at most about c^2/(2 mu)". That is only
# the limit e -> 1. The exact upper bound is c^2/mu.
# What it does not check (named sorries): the hyperbolicity step and the pair-leaves step.
#
# Joins by reading, not checked here:
#  J1. The pericentre q of a bound Kepler pair solves 2 hn q^2 - 2 mu q + c^2 = 0, and is the
#      smaller root, so 2 hn q <= mu (the roots sum to mu/hn).
#  J2. Everything about McGehee blow-up, the Euler equilibrium and its manifolds is read.

q = unknown("q", "m", above=0)
mu = unknown("mu", "m^3 s^-2", above=0)
hn = unknown("hn", "m^2 s^-2", above=0)  # minus the pair energy per unit reduced mass
c2 = unknown("c2", "m^4 s^-2", above=0)  # c squared


@theorem
def pericentre_upper_bound_c2_over_mu():
    """c2 = 2 mu q - 2 hn q^2 and 2 hn q <= mu give mu q <= c2."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2, 2 * hn * q <= mu):
        step = q * (mu - 2 * hn * q) >= 0
        return show(mu * q <= c2, using=[step])


@theorem
def pericentre_lower_bound_c2_over_two_mu():
    """c2 = 2 mu q - 2 hn q^2 and hn q > 0 give c2 < 2 mu q, so q > c2/(2 mu)."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2):
        step = hn * q**2 > 0
        return show(c2 < 2 * mu * q, using=[step])


@theorem
def pair_hit_when_spin_is_small_example():
    """mu = 1, c = 1/10, d = 1/10. Then c^2/mu = 1/100 < d: the pericentre is under d."""
    cc, m, d = exact("1/10"), exact("1"), exact("1/10")
    return cc**2 / m < d and cc**2 / (2 * m) < d


@theorem
def euler_equilibrium_is_hyperbolic_in_the_shape_direction():
    """OPEN. The linearization of the expanding E = 0 flow at the Euler equilibrium of the
    infinity manifold has an unstable direction, and the stable set has codimension >= 1."""
    return sorry(
        "hand join, read from McGehee and Marchal-Saari, NOT read here: the eigenvalues at the"
        " Euler equilibrium, and that its stable set in {E=0, L small} is nowhere dense"
    )


@theorem
def unstable_branch_leaves_a_bound_pair_with_small_spin():
    """OPEN. A state near the CP orbit, on the unstable side, leaves with the pair bound,
    h_pair < 0, and spin c -> 0 as the start tends to the CP state."""
    return sorry(
        "open: continuity of the pair spin along the departure, the lambda lemma, and that the"
        " pair is bound (E = 0 and the leaver has positive speed)"
    )


@theorem
def no_open_clearance_near_euler_cp():
    """The lemma, for the planar problem with L small and the collinear one with L = 0."""
    return sorry(
        "reduced: follows from the two open theorems above and the two pericentre bounds, plus"
        " that the pair returns to pericentre after the departure (bound Kepler orbit)"
    )


@main
def show_it():
    print("pericentre bracket checked; hyperbolicity and departure are sorries")
