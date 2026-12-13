"""Exact algebra behind r2-g7-f3-pair-pericentre-knife-edge.md.

Checked here (identities and inequalities in the polynomial prover, exact fractions):
  - the pericentre q and apocentre q2 are the roots of 2 hn x^2 - 2 mu x + c2, so
    c2 + 2 hn d^2 - 2 mu d = 2 hn (d - q)(d - q2);
  - the exact clearance test of the osculating pair: d < q  iff  Phi(d) > 0 and 2 hn d < mu,
    where Phi(d) = c2 + 2 hn d^2 - 2 mu d (both directions);
  - the Claim K corollary: c2 >= 2 mu d gives q > d;
  - the knife-edge set {q = d} is the straight segment c2 = 2 mu d - 2 hn d^2 in the (c2, hn)
    plane, with eccentricity e = 1 - 2 hn d / mu on it, and it is tangent to e = 0 at the
    circular endpoint;
  - the scaling law x -> s^2 x, v -> v / s sends (c2, hn, q) to (s^2 c2, hn / s^2, s^2 q),
    keeps the energy relation, and the whole verdict flips across the ray (exponent arithmetic).
Not checked (named sorries): the limit pair with a rate, the passage minimum within a tidal
error of the osculating pericentre, the tail clearance for q_inf > d, the scaling symmetry of the
three-body flow, and the computability of the minimum gap m(x).
Joins by reading: all in the markdown file, J1 to J8. No float is used.
"""

from chemlean import *
from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr


def must(claim: bool) -> bool:
    """Exponent and rational arithmetic is exact; `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


q, q2, d = unknown("q", above=0), unknown("q2", above=0), unknown("d", above=0)
mu, hn, c2 = unknown("mu", above=0), unknown("hn", above=0), unknown("c2", above=0)

# Vieta for 2 hn x^2 - 2 mu x + c2 = 0 with roots q <= q2.
VIETA_SUM = hn * (q + q2) == mu
VIETA_PRODUCT = 2 * hn * q * q2 == c2


@theorem
def the_clearance_polynomial_factors_through_the_two_apsides():
    """c2 + 2 hn d^2 - 2 mu d = 2 hn (d - q)(d - q2)."""
    with given(VIETA_SUM, VIETA_PRODUCT):
        return show(c2 + 2 * hn * d**2 - 2 * mu * d == 2 * hn * (d - q) * (d - q2))


@theorem
def a_gap_below_the_pericentre_gives_a_positive_polynomial_and_a_small_two_hn_d():
    """d < q <= q2: Phi(d) > 0 and 2 hn d < mu."""
    with given(VIETA_SUM, VIETA_PRODUCT, q <= q2, d < q):
        phi = c2 + 2 * hn * d**2 - 2 * mu * d
        fact = phi == 2 * hn * (d - q) * (d - q2)
        pos = show(phi > 0, using=[fact])
        small = show(2 * hn * d < mu)
        return pos and small


@theorem
def a_positive_polynomial_and_a_small_two_hn_d_give_a_gap_below_the_pericentre():
    """q <= q2, Phi(d) > 0, 2 hn d < mu: d < q."""
    with given(
        VIETA_SUM,
        VIETA_PRODUCT,
        q <= q2,
        c2 + 2 * hn * d**2 - 2 * mu * d > 0,
        2 * hn * d < mu,
    ):
        below_q2 = show(d < q2)
        fact = c2 + 2 * hn * d**2 - 2 * mu * d == 2 * hn * (d - q) * (d - q2)
        return show(d < q, using=[below_q2, fact])


@theorem
def at_the_pericentre_the_polynomial_is_zero():
    """d = q gives Phi(d) = 0: the knife-edge is the zero set of Phi, for 2 hn q <= mu."""
    with given(VIETA_SUM, VIETA_PRODUCT):
        return show(c2 + 2 * hn * q**2 - 2 * mu * q == 0)


@theorem
def a_spin_squared_of_at_least_two_mu_d_clears_the_gap():
    """Claim K corollary: c2 >= 2 mu d, hn > 0, c2 = 2 mu q - 2 hn q^2: q > d."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2, c2 >= 2 * mu * d):
        step = hn * q**2 > 0
        return show(q > d, using=[step])


# --- The knife-edge line. ---


@theorem
def on_the_knife_edge_line_the_eccentricity_squared_is_a_perfect_square():
    """c2 = 2 mu d - 2 hn d^2 gives 1 - 2 hn c2 / mu^2 = (1 - 2 hn d / mu)^2."""
    with given(c2 == 2 * mu * d - 2 * hn * d**2):
        return show(mu**2 - 2 * hn * c2 == (mu - 2 * hn * d) ** 2)


@theorem
def on_the_knife_edge_line_the_pericentre_is_d():
    """With e = 1 - 2 hn d / mu: c2 / (mu (1 + e)) = d, i.e. c2 = d (2 mu - 2 hn d)."""
    with given(c2 == 2 * mu * d - 2 * hn * d**2):
        return show(c2 == d * (2 * mu - 2 * hn * d))


@theorem
def the_line_touches_the_circular_curve_at_hn_mu_over_two_d():
    """At hn = mu/(2d): c2 = mu d, and 2 hn c2 = mu^2 (e = 0). Slopes agree: -2 d^2."""
    mu0, d0 = exact("3/7"), exact("5/11")
    hn0 = mu0 / (2 * d0)
    c20 = 2 * mu0 * d0 - 2 * hn0 * d0**2
    line_slope = -2 * d0**2
    circle_slope = -(mu0**2) / (2 * hn0**2)
    return must(c20 == mu0 * d0 and 2 * hn0 * c20 == mu0**2 and line_slope == circle_slope)


@theorem
def the_circular_point_is_the_end_of_the_segment_and_the_other_end_is_parabolic():
    """hn = 0 gives c2 = 2 mu d (parabolic, q = c2/(2 mu) = d). hn = mu/(2d) gives e = 0."""
    mu0, d0 = exact("2/5"), exact("7/3")
    return must(2 * mu0 * d0 / (2 * mu0) == d0 and 1 - 2 * (mu0 / (2 * d0)) * d0 / mu0 == 0)


# --- Scaling. ---

lam = unknown("lam", above=0)


@theorem
def scaling_keeps_the_energy_relation_and_sends_q_to_lam_q():
    """(c2, hn, q) -> (lam c2, hn / lam, lam q): c2 = 2 mu q - 2 hn q^2 is kept (mu fixed)."""
    with given(c2 == 2 * mu * q - 2 * hn * q**2):
        return show(lam * c2 == 2 * mu * (lam * q) - 2 * (hn / lam) * (lam * q) ** 2)


@theorem
def scaling_sends_the_polynomial_at_d_to_lam_times_the_polynomial_at_d_over_lam():
    """Phi_{c2,hn}(d) with scaled data equals lam Phi_{c2,hn}(d / lam): the sign flips with d."""
    with given(lam > 0):
        scaled = lam * c2 + 2 * (hn / lam) * d**2 - 2 * mu * d
        unscaled = c2 + 2 * hn * (d / lam) ** 2 - 2 * mu * (d / lam)
        return show(scaled == lam * unscaled)


@theorem
def the_newton_scaling_exponents_agree():
    """y(t) = L x(t / L^(3/2)): y'' ~ L^(1 - 3) = L^-2 and G m / |y|^2 ~ L^-2. Energy ~ L^-1."""
    return must(Frac(1) - 2 * Frac(3, 2) == -2 and -2 == -2 and Frac(2) - 3 == -1)


@theorem
def the_scaling_that_keeps_rational_data_has_ratio_a_square():
    """x -> s^2 x, v -> v / s: rational s gives a rational start. s = 1 + 1/n tends to 1."""
    return must(all(abs((1 + Frac(1, n)) ** 2 - 1) <= Frac(3, n) for n in range(1, 50)))


# --- Named sorries. ---


@theorem
def the_osculating_pair_has_limits_with_a_rate():
    """H_lim. On the positive-speed escape at E = 0: c(t) -> c_inf, hn(t) -> hn_inf > 0 with
    |c - c_inf| + |hn - hn_inf| <= K / t for t >= T0, K explicit from a certified enclosure."""
    return sorry(
        "hand join, read from p3-limit-binary-exists (zero-speed case, itself conditional) and"
        " the tide bound of f3-never-near-without-negative-pair-energy; for v_inf > 0 the tide is"
        " integrable (r / R^3 with R ~ v t) so a rate K / t is expected. Not proved here."
    )


@theorem
def a_passage_minimum_is_within_a_tidal_error_of_the_osculating_pericentre():
    """H_pass. Each pass n has min r_n with |min r_n - rho_n| <= delta_n -> 0 (hn_inf > 0 so the
    pair has infinitely many passes). The lower bound r(t) >= rho(t) is exact (p3 step 1)."""
    return sorry(
        "hand join: Kepler period is finite when hn_inf > 0; the perturbed arc over one period"
        " stays within tide * period^2 of the osculating arc. No explicit constants."
    )


@theorem
def the_tail_is_clear_when_the_limit_pericentre_exceeds_d():
    """p3-strict-limit-clearance, with H_conv, H_R, H_prefix. Only the pair gap is shown there."""
    return sorry("conditional on p3-strict-limit-clearance H_conv, H_R and H_prefix")


@theorem
def the_flow_has_the_scaling_symmetry():
    """If x(t) solves the three-body problem with masses and G fixed, so does s^2 x(t / s^3)."""
    return sorry("textbook, not read: Newton's law is homogeneous (see exponent check above)")


@theorem
def the_minimum_gap_is_a_computable_real_on_the_escape_branch():
    """Under H_lim with computable K, m(x) = min(prefix minimum, tail infimum) is computable."""
    return sorry("follows from H_lim and H_pass with explicit constants; not shown")


@theorem
def there_is_a_non_trivial_rational_tie_or_there_is_none():
    """OPEN. Whether a rational start with m(x) = d exists whose minimum is not at t = 0."""
    return sorry("open: needs an exact solution, symmetry or algebraic argument at a tie")


@main
def show_it():
    print("clearance polynomial, tie line and scaling checked; limit pair and tie existence are sorries")
